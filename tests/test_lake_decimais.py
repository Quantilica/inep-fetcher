"""Decimais com vírgula tipados como ``DOUBLE`` e revisão da conversão.

O conteúdo é sintético e mínimo; os nomes de arquivo e de coluna vêm do bruto real.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

import polars as pl
import pyarrow.parquet as pq
import pytest
import xlsxwriter

from inep_fetcher import lake
from inep_fetcher.lake import LakeConverter, _column_names


def _zip(path: Path, members: dict[str, bytes]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        for name, data in members.items():
            z.writestr(name, data)
    return path


def _convert(tmp_path: Path, dataset: str):
    result = LakeConverter().convert(
        tmp_path / "raw", tmp_path / "lake", datasets=[dataset]
    )
    return result, tmp_path / "lake" / "inep" / dataset


def _read(root: Path, key: str) -> pl.DataFrame:
    (path,) = list(root.rglob(f"*{key}.parquet"))
    return pl.read_parquet(path, hive_partitioning=False)


def _footer(root: Path, key: str) -> dict[str, str]:
    (path,) = list(root.rglob(f"*{key}.parquet"))
    meta = pq.read_metadata(path).metadata
    return {k.decode(): v.decode() for k, v in meta.items()}


# ---------------------------------------------------- decimais com vírgula

ARQ1 = (
    "NU_ANO;CO_GRUPO;DS_VT_GAB_OBJ;PROFICIENCIA;NT_OBJ;NT_GER;QT_ACERTOS;NT_DIS\r\n"
    "2025;702;ABC;-2,46117;0;19,6;0;NA\r\n"  # 0 inteiro ao lado dos decimais
    "2025;703;CBA;1,5;80;,6;12;NA\r\n"  # ",6": o SAS grava sem a parte inteira
    "2025;704;ACB;NA;NA;.;NA;NA\r\n"  # ausentes
    "2025;705;BAC; ; ; ; ;NA\r\n"  # o espaço também marca ausência (Enade)
).encode("latin-1")


@pytest.mark.parametrize(
    ("dataset", "pasta", "arquivo"),
    [
        ("pnd", "Microdados_PND_2025/2.DADOS", "microdados2025_pnd_arq1.txt"),
        (
            "enade-licenciaturas",
            "Microdados_Enade_Licenciaturas_2025/2.DADOS",
            "microdados2025_arq3.txt",
        ),
        ("talis", "DADOS/DADOS - Base Nacional", "BRASIL_PROFESSORES_AF_NAC.csv"),
    ],
)
def test_decimais_com_virgula_viram_double(
    tmp_path: Path, dataset: str, pasta: str, arquivo: str
) -> None:
    _zip(
        tmp_path / "raw" / dataset / f"{dataset}-microdados_2025@20260909.zip",
        {f"{pasta}/{arquivo}": ARQ1},
    )
    result, root = _convert(tmp_path, dataset)
    assert result.errors == []
    df = _read(root, Path(arquivo).stem.lower())
    # decimal: ao menos um valor com vírgula e todo o resto número ou ausente
    assert df.schema["proficiencia"] == pl.Float64
    assert df["proficiencia"].to_list() == [-2.46117, 1.5, None, None]
    assert df.schema["nt_ger"] == pl.Float64
    assert df["nt_ger"].to_list() == [19.6, 0.6, None, None]  # ",6", "." e " "
    # sem nenhum valor com vírgula (inteiros, códigos, texto, tudo ausente): texto
    for coluna in ("nu_ano", "co_grupo", "ds_vt_gab_obj", "qt_acertos", "nt_dis"):
        assert df.schema[coluna] == pl.String, coluna
    # inteiros sem nenhuma vírgula (``0``, ``80``) e ausentes: sem prova de decimal
    assert df.schema["nt_obj"] == pl.String
    assert df["co_grupo"].to_list() == ["702", "703", "704", "705"]
    # o que a fonte marca como ausente e não é número é contado no rodapé
    cast_nulls = _footer(root, Path(arquivo).stem.lower())["quantilica.cast_nulls"]
    assert '"proficiencia": 2' in cast_nulls  # o "NA" e o " "


def test_coluna_com_virgula_e_texto_fica_texto(tmp_path: Path) -> None:
    """Uma coluna que mistura decimal com texto não é tipada (nada se perde)."""
    csv = b"A;B\n1,5;x\n2,5;3,5\n"
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {"2.DADOS/microdados2025_pnd_arq1.txt": csv},
    )
    result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    df = _read(root, "pnd_arq1")
    assert df.schema["a"] == pl.Float64
    assert df.schema["b"] == pl.String
    assert df["b"].to_list() == ["x", "3,5"]


def test_dataset_fora_da_lista_nao_tipa_decimal(tmp_path: Path) -> None:
    """O ``enade`` usa ponto decimal e fica todo em texto, como sempre."""
    _zip(
        tmp_path / "raw" / "enade" / "enade-microdados_2019@20220629.zip",
        {"DADOS/microdados_enade_2019.arq3.txt": ARQ1},
    )
    result, root = _convert(tmp_path, "enade")
    assert result.errors == []
    df = _read(root, "arq3")
    assert set(df.schema.values()) == {pl.String}


def test_nomes_de_coluna_como_o_escritor() -> None:
    """A normalização local (que decide qual coluna recebe o tipo) é a do escritor."""
    from quantilica.analytics.lake import _unique_names

    raws = ["NU_ANO", "Nº Item", "Seção", "x y", "X_Y", "!!!", "  Ano  ", "x-y"]
    assert _column_names(raws) == _unique_names(raws)
    assert _column_names(raws)[:2] == ["nu_ano", "no_item"]


def test_contrato_acerta_o_nome_normalizado(tmp_path: Path) -> None:
    """Nome com acento, espaço e caixa mista: a coluna tipada é a do Parquet."""
    csv = "Nota Média;Coluna Código\n1,5;A\n2,5;B\n".encode("latin-1")
    _zip(
        tmp_path / "raw" / "talis" / "talis-microdados_2024@20251119.zip",
        {"DADOS/X.csv": csv},
    )
    result, root = _convert(tmp_path, "talis")
    assert result.errors == []
    df = _read(root, "x")
    assert df.columns == ["nota_media", "coluna_codigo"]
    assert df.schema["nota_media"] == pl.Float64
    assert df.schema["coluna_codigo"] == pl.String


# ---------------------------------------------------- revisão da conversão


def test_revisao_da_conversao_reconverte_o_que_mudou(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Parquet gravado pela revisão 1 (decimal em texto, BOM colado) é regravado."""
    assert lake.CONVERSAO_REVISAO == 2
    csv = "NU_ANO;NT_GER\r\n2025;19,6\r\n".encode("utf-8-sig")
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {"2.DADOS/microdados2025_pnd_arq1.txt": csv},
    )
    with monkeypatch.context() as m:
        # como a revisão 1: sem contrato de decimais e o BOM lido como latin-1
        m.setattr(lake, "CONVERSAO_REVISAO", 1)
        m.setattr(lake, "DATASETS_DECIMAL_VIRGULA", frozenset())
        m.setattr(lake, "_text_encoding", lambda path: "latin-1")
        result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    antigo = _read(root, "pnd_arq1")
    assert antigo.columns == ["inu_ano", "nt_ger"]
    assert antigo.schema["nt_ger"] == pl.String

    # a rodada nova, sem ``force``, vê a revisão 1 no rodapé e regrava
    result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    assert result.converted == 1
    novo = _read(root, "pnd_arq1")
    assert novo.columns == ["nu_ano", "nt_ger"]
    assert novo["nt_ger"].to_list() == [19.6]
    assert "conversao=2" in _footer(root, "pnd_arq1")["quantilica.converter"]
    # e a seguinte pula
    result, _ = _convert(tmp_path, "pnd")
    assert (result.converted, result.skipped, result.errors) == (0, 1, [])


# ------------------------------------- tabela de parâmetros com duas abas


@pytest.mark.parametrize(
    ("dataset", "pasta"),
    [
        ("pnd", "Microdados_PND_2025/2.DADOS"),
        ("enade-licenciaturas", "Microdados_Enade_Licenciaturas_2025/2.DADOS"),
    ],
)
def test_parametros_itens_de_duas_abas_gera_um_parquet_por_aba(
    tmp_path: Path, dataset: str, pasta: str
) -> None:
    """``microdados2025_parametros_itens.xlsx`` tem a aba da aplicação (10 colunas) e
    a da reaplicação (4 colunas, com ``NU_ITEM_PROVA_5``); as duas vão para o lake."""
    xlsx = tmp_path / "parametros.xlsx"
    wb = xlsxwriter.Workbook(xlsx)
    aplicacao = wb.add_worksheet("PND 2025 - Aplicacao")
    cab = [
        "CO_GRUPO",
        "NU_ITEM_PROVA_1",
        "NU_ITEM_PROVA_2",
        "NU_ITEM_PROVA_3",
        "NU_ITEM_PROVA_4",
        "ITEM_MANTIDO",
        "COR_BISSERIAL",
        "PARAMETRO_B",
        "INFIT",
        "OUTFIT",
    ]
    for c, v in enumerate(cab):
        aplicacao.write(0, c, v)
    for c, v in enumerate([702, 1, 5, 9, 13, 1, 0.22, 0.56338, 1.023, 1.021]):
        aplicacao.write(1, c, v)
    for c, v in enumerate([702, 2, 6, 10, 14, 0, -0.1, "NA", "NA", "NA"]):
        aplicacao.write(2, c, v)
    reaplicacao = wb.add_worksheet("PND 2025 - Reaplicacao")
    for c, v in enumerate(
        ["CO_GRUPO", "NU_ITEM_PROVA_5", "ITEM_MANTIDO", "PARAMETRO_B"]
    ):
        reaplicacao.write(0, c, v)
    for c, v in enumerate([702, 1, 1, 0.628501154]):
        reaplicacao.write(1, c, v)
    wb.close()
    _zip(
        tmp_path / "raw" / dataset / f"{dataset}-microdados_2025@20260909.zip",
        {f"{pasta}/microdados2025_parametros_itens.xlsx": xlsx.read_bytes()},
    )

    result, root = _convert(tmp_path, dataset)

    assert result.errors == []
    assert result.converted == 2
    nomes = sorted(p.name for p in root.rglob("*.parquet"))
    assert [n.split("__", 1)[1] for n in nomes] == [
        "microdados2025_parametros_itens_pnd_2025_aplicacao.parquet",
        "microdados2025_parametros_itens_pnd_2025_reaplicacao.parquet",
    ]
    aplicacao_df = _read(root, "parametros_itens_pnd_2025_aplicacao")
    assert aplicacao_df.columns == cab
    assert aplicacao_df["PARAMETRO_B"].to_list() == [0.56338, None]  # "NA" é nulo
    reaplicacao_df = _read(root, "parametros_itens_pnd_2025_reaplicacao")
    assert reaplicacao_df.columns == [
        "CO_GRUPO",
        "NU_ITEM_PROVA_5",
        "ITEM_MANTIDO",
        "PARAMETRO_B",
    ]
    assert reaplicacao_df.height == 1
    # reconversão: nada a refazer
    again, _ = _convert(tmp_path, dataset)
    assert (again.converted, again.errors) == (0, [])
