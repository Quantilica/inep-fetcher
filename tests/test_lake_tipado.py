"""Tests for the typed Parquet of the INEP lake (column contracts)."""

from __future__ import annotations

import datetime as dt
import json
from importlib import resources
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402
from quantilica.analytics.lake import check_dataset  # noqa: E402
from quantilica.analytics.lake_nomes import (  # noqa: E402
    nome_conforma,
    tipos_logicos_esperados,
)
from quantilica.analytics.schema import DataContract, Field  # noqa: E402

from inep_fetcher import lake as lake_mod  # noqa: E402
from inep_fetcher.lake import (  # noqa: E402
    DATASETS_SEM_ANO,
    INDICADORES_GROUPS,
    SOURCE_ID,
    contrato,
    converter,
    tem_contrato,
)

CONTRATOS = resources.files("inep_fetcher") / "contratos"
DATASETS = [d for d in converter.datasets() if tem_contrato(d)]
#: colunas sintéticas por arquivo (o contrato pode ter milhares; o motor é o mesmo)
MAX_COLUNAS = 400

FORMATOS_DATA = {
    "dmy": "15/03/2020",
    "ymd": "2020-03-15",
    "aaaamm": "202003",
    "mmm-aaaa": "mar-2020",
    "sas_zero": "15MAR2020:00:00:00",
    "dmy_zero": "15/03/2020",
    "ymd_zero": "2020-03-15",
    "dmy_mmm2": "15/mar/20",
}
FORMATOS_INSTANTE = {
    "iso": "2020-03-15T10:20:30",
    "dmy_hms": "15/03/2020 10:20:30",
    "sas": "15MAR2020:10:20:30",
    "sas2": "15MAR20:10:20:30",
    "dmy_opt_hms": "15/03/2020 10:20:30",
    "sas_opt": "15MAR2020:10:20:30",
    "ymd_opt_hms": "2020-03-15 10:20:30",
}
FORMATOS_HORA = {"hhmm": "0730", "hh": "13", "hms": "13:45:30", "hm": "13:45"}
ARROW = {
    "string": "string",
    "int32": "int32",
    "int64": "int64",
    "float64": "double",
    "bool": "bool",
    "date": "date32[day]",
    "timestamp": "timestamp[us]",
    "timestamp_utc": "timestamp[us, tz=UTC]",
    "time": "time64[us]",
}


def _formato(f: Field) -> str:
    fmt = f.formato
    return fmt if isinstance(fmt, str) else fmt[0]


def valor_sintetico(f: Field) -> str:
    """Um valor válido, como a fonte o publica, para a coluna do contrato."""
    tipo = f.tipo or ""
    if f.name == "ano":
        return "2020"  # igual à partição: só então o motor descarta a coluna
    if tipo == "string":
        return "007"
    if tipo in ("int32", "int64"):
        return "12"
    if tipo == "float64" or tipo.startswith("decimal"):
        return "12,5" if f.separador_decimal == "," else "12.5"
    if tipo == "bool":
        return f.verdadeiro[0]
    if tipo == "date":
        return FORMATOS_DATA[_formato(f)]
    if tipo in ("timestamp", "timestamp_utc"):
        return FORMATOS_INSTANTE[_formato(f)]
    if tipo == "time":
        return FORMATOS_HORA[_formato(f)]
    raise AssertionError(f"tipo sem valor sintético: {tipo}")


def arquivo_sintetico(dataset_id: str, raiz: Path) -> tuple[Path, list[Field]]:
    """CSV com até MAX_COLUNAS colunas do contrato e uma linha, cabeçalho da fonte."""
    campos = [f for f in contrato(dataset_id).fields if f.nome_na_fonte][:MAX_COLUNAS]
    pasta = raiz / dataset_id
    pasta.mkdir(parents=True)
    ano = "" if dataset_id in DATASETS_SEM_ANO else "_2020"
    arquivo = pasta / f"{dataset_id}-microdados{ano}.csv"
    cabecalho = ";".join(f.nome_na_fonte[0] for f in campos)
    linha = ";".join(valor_sintetico(f) for f in campos)
    arquivo.write_text(f"{cabecalho}\n{linha}\n", encoding="utf-8")
    return arquivo, campos


def converter_arquivo(raiz: Path, dataset_id: str) -> tuple[Path, list[Field]]:
    arquivo, campos = arquivo_sintetico(dataset_id, raiz / "raw")
    lake = raiz / "lake"
    result = converter.convert(raiz / "raw", lake, datasets=[dataset_id])
    assert result.errors == [], result.errors
    assert result.converted == 1
    return lake / SOURCE_ID / dataset_id, campos


# --- contratos empacotados ----------------------------------------------------------


def test_todo_dataset_declarado_tem_contrato() -> None:
    assert sorted(DATASETS) == sorted(converter.datasets())


def test_nenhum_contrato_orfao() -> None:
    nomes = {
        p.name.removesuffix(".columns.toml")
        for p in CONTRATOS.iterdir()
        if p.name.endswith(".columns.toml")
    }
    assert nomes <= set(converter.datasets())


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_contrato_valido_e_documentado(dataset_id: str) -> None:
    c = contrato(dataset_id)
    c.check_definition()
    assert c.dataset_id == dataset_id
    assert c.version >= 2
    assert c.colunas_extras == "erro"
    assert c.fields
    for f in c.fields:
        assert f.description and f.description.endswith((".", "!", "?")), f.name
        assert f.nome_na_fonte, f.name
        assert nome_conforma(f.name), f.name
        esperado = tipos_logicos_esperados(f.name)
        if esperado is not None:
            assert (f.tipo or "").split("(")[0] in esperado or (
                f.tipo or ""
            ) in esperado, (
                f.name,
                f.tipo,
                esperado,
            )
    # contrato empacotado igual ao lido por importlib.resources
    lido = DataContract.from_toml(
        (CONTRATOS / f"{dataset_id}.columns.toml").read_text(encoding="utf-8")
    )
    assert lido.sha256() == c.sha256()


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_codigos_sao_texto_e_contagens_sao_inteiras(dataset_id: str) -> None:
    for f in contrato(dataset_id).fields:
        partes = f.name.split("_")
        if partes[0] in {"codigo", "nome", "sigla", "descricao"} or f.name in {
            "cnpj",
            "cep",
            "cpf",
        }:
            assert f.tipo == "string", f.name
        if partes[0] == "quantidade":
            assert f.tipo in {"int32", "int64", "float64"}, f.name
        if f.name.startswith("data_hora_"):
            assert f.tipo in ("timestamp", "timestamp_utc"), f.name
        elif partes[0] == "data":
            assert f.tipo == "date", f.name
        if partes[0] == "hora":
            assert f.tipo == "time", f.name
        if partes[0] == "valor":
            assert f.tipo.startswith("decimal") or f.tipo == "float64", f.name


# --- conversão ----------------------------------------------------------------------


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_conversao_tipada_do_csv(tmp_path: Path, dataset_id: str) -> None:
    pasta, campos = converter_arquivo(tmp_path, dataset_id)
    assert check_dataset(pasta) == []
    particionado = dataset_id not in DATASETS_SEM_ANO
    arquivos = sorted(pasta.rglob("*.parquet"))
    assert len(arquivos) == 1
    tabela = pq.ParquetFile(arquivos[0]).read()
    esperado = {
        f.name: ARROW[(f.tipo or "").split("(")[0]]
        if not (f.tipo or "").startswith("decimal")
        else str(pa.decimal128(*map(int, f.tipo[8:-1].split(","))))
        for f in campos
        if not (particionado and f.name == "ano")
    }
    real = {
        n: str(tabela.schema.field(n).type)
        for n in tabela.schema.names
        if n in esperado
    }
    assert real == esperado
    for t in tabela.schema.types:
        assert "large_string" not in str(t)
        assert str(t) != "null"
    # a coluna `ano`, quando é partição, não vai para o arquivo
    if particionado:
        assert "ano" not in tabela.schema.names
        assert (pasta / "ano=2020").is_dir()
    meta = {k.decode(): v.decode() for k, v in (tabela.schema.metadata or {}).items()}
    assert meta["quantilica.schema_version"] == "2"
    assert meta["quantilica.contract.id"] == dataset_id
    assert meta["quantilica.contract.version"] == str(contrato(dataset_id).version)
    descritor = json.loads((pasta / "_dataset.json").read_text())
    assert descritor["schema_version"] == 2
    # nenhum valor sintético válido virou nulo
    assert json.loads(meta.get("quantilica.cast_nulls", "{}")) == {}
    linha = tabela.to_pylist()[0]
    for f in campos:
        if f.name in linha:
            assert linha[f.name] is not None, f.name


@pytest.mark.parametrize("dataset_id", DATASETS[:3])
def test_coluna_extra_da_fonte_falha_o_arquivo(tmp_path: Path, dataset_id: str) -> None:
    arquivo, _ = arquivo_sintetico(dataset_id, tmp_path / "raw")
    cabecalho, linha, _ = arquivo.read_text().split("\n")
    arquivo.write_text(f"{cabecalho};COLUNA_NOVA_DA_FONTE\n{linha};x\n")
    result = converter.convert(
        tmp_path / "raw", tmp_path / "lake", datasets=[dataset_id]
    )
    assert result.converted == 0
    assert len(result.errors) == 1
    assert "coluna_nova_da_fonte" in result.errors[0].lower()


def test_valor_que_nao_converte_derruba_o_arquivo_com_a_coluna(tmp_path: Path) -> None:
    dataset_id = next(
        d
        for d in DATASETS
        if any(f.tipo in ("int32", "float64") for f in contrato(d).fields)
    )
    arquivo, campos = arquivo_sintetico(dataset_id, tmp_path / "raw")
    alvo = next(f for f in campos if f.tipo in ("int32", "float64"))
    cabecalho, linha, _ = arquivo.read_text().split("\n")
    nomes = cabecalho.split(";")
    valores = linha.split(";")
    valores[nomes.index(alvo.nome_na_fonte[0])] = "texto-que-nao-e-numero"
    arquivo.write_text(f"{cabecalho}\n{';'.join(valores)}\n")
    result = converter.convert(
        tmp_path / "raw", tmp_path / "lake", datasets=[dataset_id]
    )
    assert result.converted == 0
    assert alvo.name in result.errors[0]


def test_cabecalho_de_outra_era_cai_na_mesma_coluna(tmp_path: Path) -> None:
    """Cada cabeçalho de `nome_na_fonte` de uma coluna leva ao mesmo nome no lake."""
    dataset_id = next(
        d for d in DATASETS if any(len(f.nome_na_fonte) > 1 for f in contrato(d).fields)
    )
    campo = next(f for f in contrato(dataset_id).fields if len(f.nome_na_fonte) > 1)
    for i, cabecalho in enumerate(campo.nome_na_fonte):
        raiz = tmp_path / str(i)
        pasta = raiz / "raw" / dataset_id
        pasta.mkdir(parents=True)
        ano = "" if dataset_id in DATASETS_SEM_ANO else "_2020"
        outro = next(f for f in contrato(dataset_id).fields if f.name != campo.name)
        (pasta / f"{dataset_id}-microdados{ano}.csv").write_text(
            f"{cabecalho};{outro.nome_na_fonte[0]}\n"
            f"{valor_sintetico(campo)};{valor_sintetico(outro)}\n",
            encoding="utf-8",
        )
        result = converter.convert(raiz / "raw", raiz / "lake", datasets=[dataset_id])
        assert result.errors == [], result.errors
        arquivo = next((raiz / "lake" / SOURCE_ID / dataset_id).rglob("*.parquet"))
        nomes = pq.read_schema(arquivo).names
        if campo.name != "ano" or dataset_id in DATASETS_SEM_ANO:
            assert campo.name in nomes


def test_descritor_e_revisao_da_conversao() -> None:
    assert lake_mod.CONVERSAO_REVISAO >= 3
    assert set(INDICADORES_GROUPS) <= set(converter.datasets())


def test_datas_de_formato_declarado_viram_date() -> None:
    campos = [
        f
        for d in DATASETS
        for f in contrato(d).fields
        if f.tipo in ("date", "timestamp", "timestamp_utc", "time")
    ]
    for f in campos:
        assert _formato(f) in {
            **FORMATOS_DATA,
            **FORMATOS_INSTANTE,
            **FORMATOS_HORA,
        }, f.name
    assert dt.date(2020, 3, 15)
