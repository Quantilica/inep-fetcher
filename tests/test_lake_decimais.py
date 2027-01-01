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

from .lake_modulos import remendar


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


# ---------------------------------------------------- decimais: lista fixa por nome

ARQ1 = (
    "NU_ANO;CO_GRUPO;DS_VT_GAB_OBJ;PROFICIENCIA;NT_OBJ;NT_GER;QT_ACERTOS;NT_DIS\r\n"
    "2025;702;ABC;-2,46117;0;19,6;0;NA\r\n"  # 0 inteiro ao lado dos decimais
    "2025;703;CBA;1,5;80;,6;12;NA\r\n"  # ",6": o SAS grava sem a parte inteira
    "2025;704;ACB;NA;NA;.;NA;NA\r\n"  # ausentes
    "2025;705;BAC; ; ; ; ;NA\r\n"  # o espaço também marca ausência (Enade)
).encode("latin-1")
NOTAS = ("proficiencia", "nt_obj", "nt_dis", "nt_ger")


@pytest.mark.parametrize(
    ("dataset", "pasta", "arquivo"),
    [
        ("pnd", "Microdados_PND_2025/2.DADOS", "microdados2025_pnd_arq1.txt"),
        (
            "enade-licenciaturas",
            "Microdados_Enade_Licenciaturas_2025/2.DADOS",
            "microdados2025_arq3.txt",
        ),
    ],
)
def test_notas_sao_double_pelo_nome(
    tmp_path: Path,
    caplog: pytest.LogCaptureFixture,
    dataset: str,
    pasta: str,
    arquivo: str,
) -> None:
    """``proficiencia`` e ``nt_*`` são ``DOUBLE`` sempre, mesmo a coluna só de
    inteiros (``nt_obj``) ou só de ausentes (``nt_dis``); o resto segue texto."""
    _zip(
        tmp_path / "raw" / dataset / f"{dataset}-microdados_2025@20260909.zip",
        {f"{pasta}/{arquivo}": ARQ1},
    )
    with caplog.at_level("WARNING", logger="inep_fetcher.lake"):
        result, root = _convert(tmp_path, dataset)
    assert result.errors == []
    # NA, "." e espaço são ausência: viram nulo sem aviso
    assert "não são número" not in caplog.text
    df = _read(root, Path(arquivo).stem.lower())
    for coluna in NOTAS:
        assert df.schema[coluna] == pl.Float64, coluna
    assert df["proficiencia"].to_list() == [-2.46117, 1.5, None, None]
    assert df["nt_ger"].to_list() == [19.6, 0.6, None, None]  # ",6", "." e " "
    assert df["nt_obj"].to_list() == [0.0, 80.0, None, None]
    assert df["nt_dis"].to_list() == [None] * 4
    for coluna in ("nu_ano", "co_grupo", "ds_vt_gab_obj", "qt_acertos"):
        assert df.schema[coluna] == pl.String, coluna
    assert df["co_grupo"].to_list() == ["702", "703", "704", "705"]
    # a ausência (NA e espaço) vira nulo e entra na contagem do rodapé
    cast_nulls = _footer(root, Path(arquivo).stem.lower())["quantilica.cast_nulls"]
    assert '"proficiencia": 2' in cast_nulls


def test_valor_que_nao_e_numero_vira_nulo_com_aviso_e_nao_muda_o_tipo(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    csv = b"NT_GER;NT_OBJ;OUTRA\n1,5;x;3,5\n2,5;7;y\n3,5;NA;z\n"
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {"2.DADOS/microdados2025_pnd_arq1.txt": csv},
    )
    with caplog.at_level("WARNING", logger="inep_fetcher.lake"):
        result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    df = _read(root, "pnd_arq1")
    assert df["nt_ger"].to_list() == [1.5, 2.5, 3.5]
    assert df["nt_obj"].to_list() == [None, 7.0, None]
    assert df.schema["nt_obj"] == pl.Float64
    assert df["outra"].to_list() == ["3,5", "y", "z"]  # fora da lista: texto, intacta
    assert "nt_obj=1" in caplog.text  # o "x"; o "NA" não conta
    assert "nt_ger" not in caplog.text


# talis: a edição de 2018 tem decimal com ponto e vírgula como separador de campo;
# a de 2024, decimal com vírgula e ponto e vírgula como separador de campo.
TALIS_2018 = (
    "IDTEACH,TCHWGT,TRWGT1,T3COOP,T3PLACMA,STRATIO,VERSION\n"
    "1,299.26258,300.1,1,2,12.5,30\n"
    "2,310.5,301,2,1,.,30\n"
).encode("latin-1")
TALIS_2024 = (
    "IDTEACH;TCHWGT;TRWGT1;T4PLEADS;T4TAGEGR;T4STRATIO;VERSION\r\n"
    "1;304,64572547;,6;12;3;15,5;3,2\r\n"
    "2;310;NA;12;4;NA;3,2\r\n"
).encode("latin-1")


def test_talis_2018_e_2024_saem_com_os_mesmos_tipos(tmp_path: Path) -> None:
    """Ponto numa edição e vírgula na outra: a mesma coluna tem o mesmo tipo, e
    ``version`` (código do arquivo, ``30`` ou ``3,2``) e as derivadas de código
    (``t3placma``, ``t4tagegr``) seguem texto nas duas."""
    raw = tmp_path / "raw" / "talis"
    _zip(raw / "talis-microdados_2018@20220712.zip", {"DADOS/CTGBRAT3.CSV": TALIS_2018})
    _zip(
        raw / "talis-microdados_2024@20251119.zip",
        {"DADOS/BRASIL_PROFESSORES_AF_INTERN.csv": TALIS_2024},
    )
    result, root = _convert(tmp_path, "talis")
    assert result.errors == []
    d18 = _read(root, "ctgbrat3")
    d24 = _read(root, "brasil_professores_af_intern")
    for coluna in ("tchwgt", "trwgt1", "stratio", "t3coop"):
        assert d18.schema[coluna] == pl.Float64, coluna
    for coluna in ("tchwgt", "trwgt1", "t4pleads", "t4stratio"):
        assert d24.schema[coluna] == pl.Float64, coluna
    for df in (d18, d24):
        assert df.schema["version"] == pl.String
        assert df.schema["idteach"] == pl.String
    assert d18.schema["t3placma"] == pl.String
    assert d24.schema["t4tagegr"] == pl.String
    comuns = set(d18.columns) & set(d24.columns)
    assert comuns == {"idteach", "tchwgt", "trwgt1", "version"}
    assert all(d18.schema[c] == d24.schema[c] for c in comuns)
    assert d18["tchwgt"].to_list() == [299.26258, 310.5]
    assert d24["trwgt1"].to_list() == [0.6, None]
    assert d24["version"].to_list() == ["3,2", "3,2"]
    # os dois lidos juntos pelo DuckDB: sem coluna que vire VARCHAR
    import duckdb

    rel = duckdb.sql(
        "SELECT column_name, column_type FROM (DESCRIBE SELECT * FROM "
        f"read_parquet('{root.as_posix()}/**/*.parquet', union_by_name=true))"
    ).fetchall()
    assert dict(rel)["tchwgt"] == "DOUBLE"
    assert dict(rel)["trwgt1"] == "DOUBLE"


def test_lista_de_colunas_decimais_do_talis() -> None:
    """Pesos, escalas e razões de 2018 e 2024 entram; códigos e questionário não."""
    padrao = lake.COLUNAS_DECIMAIS["talis"]
    for nome in (
        "tchwgt",
        "schwgtc",
        "crwgt100",
        "srwgt7",
        "t4stratio",
        "t3coop",
        "t4pdsubmp",
        "t4ttnratio",
        "stratio",
        "taratio",
        "tpratio",
    ):
        assert padrao.fullmatch(nome), nome
    for nome in (
        "version",
        "idteach",
        "idschool",
        "t4tagegr",
        "t3placma",
        "t4pyexpt",
        "tt4g05",
        "tc4g03a",
        "ieadate",
        "t4tyqual",
        "nat_question_1_x_br",
    ):
        assert not padrao.fullmatch(nome), nome


def test_lista_de_colunas_decimais_do_enade() -> None:
    """As 16 notas ``nt_*`` de 2010 a 2025 entram; contagens, idade e códigos não."""
    padrao = lake.COLUNAS_DECIMAIS["enade"]
    notas = (
        "nt_ger nt_fg nt_obj_fg nt_dis_fg nt_fg_d1 nt_fg_d1_pt nt_fg_d1_ct nt_fg_d2"
        " nt_fg_d2_pt nt_fg_d2_ct nt_ce nt_obj_ce nt_dis_ce nt_ce_d1 nt_ce_d2"
        " nt_ce_d3 nt_obj nt_dis"
    ).split()
    for nome in notas:
        assert padrao.fullmatch(nome), nome
    for nome in (
        "nu_ano",
        "co_curso",
        "nu_item_ofg",
        "nu_item_oce_z",
        "nu_idade",
        "qt_acertos",
        "ds_vt_ace_ofg",
        "tp_pr_ger",
        "tp_sfg_d1",
        "ano_fim_em",
        "qe_i08",
        "01",
    ):
        assert not padrao.fullmatch(nome), nome


def test_dataset_fora_da_lista_nao_tipa_decimal(tmp_path: Path) -> None:
    """Dataset sem lista (``enamed``) fica todo em texto, mesmo com ``nt_*``."""
    _zip(
        tmp_path / "raw" / "enamed" / "enamed-microdados_2025@20260514.zip",
        {"DADOS/Enade/microdados_enade_2025_arq3.txt": ARQ1},
    )
    result, root = _convert(tmp_path, "enamed")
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
    csv = "Peso Médio WGT;Coluna Código\n1,5;A\n2,5;B\n".encode("latin-1")
    _zip(
        tmp_path / "raw" / "talis" / "talis-microdados_2024@20251119.zip",
        {"DADOS/X.csv": csv},
    )
    result, root = _convert(tmp_path, "talis")
    assert result.errors == []
    df = _read(root, "x")
    assert df.columns == ["peso_medio_wgt", "coluna_codigo"]
    assert df.schema["peso_medio_wgt"] == pl.Float64
    assert df.schema["coluna_codigo"] == pl.String


# ---------------------------------------------------- revisão da conversão


def test_revisao_da_conversao_reconverte_o_que_mudou(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Parquet gravado pela revisão 1 (decimal em texto, BOM colado) é regravado."""
    assert lake.CONVERSAO_REVISAO >= 2
    csv = "NU_ANO;NT_GER\r\n2025;19,6\r\n".encode("utf-8-sig")
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {"2.DADOS/microdados2025_pnd_arq1.txt": csv},
    )
    with monkeypatch.context() as m:
        # como a revisão 1: sem contrato de decimais e o BOM lido como latin-1
        remendar(m, "CONVERSAO_REVISAO", 1)
        remendar(m, "COLUNAS_DECIMAIS", {})
        remendar(m, "_text_encoding", lambda path: "latin-1")
        remendar(m, "_has_bom", lambda path: False)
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
    assert (
        f"conversao={lake.CONVERSAO_REVISAO}"
        in _footer(root, "pnd_arq1")["quantilica.converter"]
    )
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


# ------------------------------------------ pulo, descritor, BOM inválido, C1


def _pnd_com_planilha(tmp_path: Path) -> None:
    xlsx = tmp_path / "parametros.xlsx"
    wb = xlsxwriter.Workbook(xlsx)
    ws = wb.add_worksheet("PND 2025 - Aplicacao")
    for c, v in enumerate(["CO_GRUPO", "PARAMETRO_B"]):
        ws.write(0, c, v)
    for c, v in enumerate([702, 0.5]):
        ws.write(1, c, v)
    wb.close()
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {
            "2.DADOS/microdados2025_pnd_arq1.txt": ARQ1,
            "2.DADOS/microdados2025_pnd_arq2.txt": b"NU_ANO;CO_GRUPO\n2025;702\n",
            "2.DADOS/microdados2025_parametros_itens.xlsx": xlsx.read_bytes(),
        },
    )


def test_segunda_rodada_pula_o_compactado_sem_reabri_lo(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Todo Parquet do dataset (CSV com e sem coluna decimal, planilha) grava a
    versão do contrato, e ``origin_complete`` a confere: o ZIP não é reaberto."""
    _pnd_com_planilha(tmp_path)
    result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    assert result.converted == 3
    for chave in ("pnd_arq1", "pnd_arq2", "parametros_itens"):
        assert _footer(root, chave)["quantilica.contract.version"] == str(
            lake.CONTRATO_VERSAO
        )

    abertos: list[Path] = []
    original = lake.extract_archive

    def contando(path: Path, *args, **kwargs):
        abertos.append(path)
        return original(path, *args, **kwargs)

    remendar(monkeypatch, "extract_archive", contando)
    result, _ = _convert(tmp_path, "pnd")
    assert (result.converted, result.errors) == (0, [])
    assert result.skipped == 3
    assert abertos == []


def test_descritor_tem_contrato_fixo_qualquer_que_seja_o_ultimo_arquivo(
    tmp_path: Path,
) -> None:
    """``contract_id`` e ``contract_version`` do ``_dataset.json`` não alternam."""
    _pnd_com_planilha(tmp_path)
    _, root = _convert(tmp_path, "pnd")
    desc = (root / "_dataset.json").read_text()
    assert '"contract_id": "inep.pnd"' in desc
    assert f'"contract_version": {lake.CONTRATO_VERSAO}' in desc


def test_bom_com_bytes_que_nao_sao_utf8_le_como_latin1_sem_o_bom(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    txt = b"\xef\xbb\xbfNU_ANO;NO_CURSO\r\n2025;Educa\xe7\xe3o\r\n"
    _zip(
        tmp_path / "raw" / "enamed" / "enamed-microdados_2025@20260514.zip",
        {"DADOS/Enade/microdados_enade_2025_arq1.txt": txt},
    )
    with caplog.at_level("WARNING", logger="inep_fetcher.lake"):
        result, root = _convert(tmp_path, "enamed")
    assert result.errors == []
    df = _read(root, "microdados_enade_2025_arq1")
    assert df.columns == ["nu_ano", "no_curso"]
    assert df["no_curso"].to_list() == ["Educação"]
    assert "BOM" in caplog.text


def test_bytes_c1_do_cp1252_nao_derrubam_o_compactado_de_decimais(
    tmp_path: Path,
) -> None:
    """Aspas curvas do cp1252 (0x93, 0x94) num TXT de dataset decimal."""
    txt = b"NT_GER;NO_CURSO\r\n1,5;\x93Letras\x94\r\n"
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {"2.DADOS/microdados2025_pnd_arq1.txt": txt},
    )
    result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    df = _read(root, "pnd_arq1")
    assert df["nt_ger"].to_list() == [1.5]
    assert df["no_curso"].to_list() == ["\x93Letras\x94"]


def test_coluna_da_lista_so_com_texto_e_erro_do_membro_e_nao_grava_nada(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    """Anular a coluna em silêncio perderia o dado, e deixá-la texto misturaria tipos
    entre as partições: o membro é um erro claro do build, os outros seguem."""
    _zip(
        tmp_path / "raw" / "pnd" / "pnd-microdados_2025@20260909.zip",
        {
            "2.DADOS/microdados2025_pnd_arq1.txt": b"NT_GER;NT_OBJ\nbom;1,5\nruim;2\n",
            "2.DADOS/microdados2025_pnd_arq2.txt": b"NT_GER;CO\n1,5;1\n",
        },
    )
    result, root = _convert(tmp_path, "pnd")
    assert len(result.errors) == 1
    assert "nt_ger" in result.errors[0]
    assert "pnd_arq1" in result.errors[0] or "arq1.txt" in result.errors[0]
    assert sorted(p.name.split("__")[1] for p in root.rglob("*.parquet")) == [
        "microdados2025_pnd_arq2.parquet"
    ]
    # o ZIP fica incompleto: a próxima rodada reabre e repete o erro
    again, _ = _convert(tmp_path, "pnd")
    assert len(again.errors) == 1


def test_contrato_de_versao_antiga_e_regravado(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Um lake gravado com a decisão por arquivo (contrato 1) não fica preso."""
    _pnd_com_planilha(tmp_path)
    with monkeypatch.context() as m:
        remendar(m, "CONTRATO_VERSAO", lake.CONTRATO_VERSAO - 1)
        result, root = _convert(tmp_path, "pnd")
    assert result.errors == []
    assert _footer(root, "pnd_arq1")["quantilica.contract.version"] == "1"

    result, root = _convert(tmp_path, "pnd")
    assert (result.converted, result.errors) == (3, [])
    for chave in ("pnd_arq1", "pnd_arq2", "parametros_itens"):
        versao = _footer(root, chave)["quantilica.contract.version"]
        assert versao == str(lake.CONTRATO_VERSAO)
    result, _ = _convert(tmp_path, "pnd")
    assert (result.converted, result.skipped) == (0, 3)


# ------------------------------------------------ enade: texto antigo vira número

ENADE_2013 = (
    '"NU_ANO";"CO_CURSO";"NU_ITEM_OFG";"DS_VT_ACE_OFG";"TP_PRES";"NT_GER";"NT_FG";'
    '"NT_OBJ_FG";"NT_FG_D1_PT";"NT_CE_D3"\r\n'
    '2013;7;8;"0010";555;47.9;62.5;70;0;33.3\r\n'
    "2013;7;8;0100;555;;;;;\r\n"  # sem prova: vazio
    "2013;8;8;1111;555;100;88.8;90;50;75.25\r\n"
).encode("latin-1")
ENADE_2025 = (
    "NU_ANO;CO_CURSO;NT_OBJ;NT_DIS;NT_GER;QT_ACERTOS;NU_IDADE\r\n"
    "2025;7;10,287;15,5;11,3;12;22\r\n"
    "2025;7;0;NA;;3;30\r\n"
    "2025;8;100;20;100;27;41\r\n"
).encode("latin-1")
ENADE_NOTAS = ("nt_ger", "nt_fg", "nt_obj_fg", "nt_fg_d1_pt", "nt_ce_d3", "nt_obj")


def _enade_raw(tmp_path: Path) -> None:
    _zip(
        tmp_path / "raw" / "enade" / "enade-microdados_2013@20220729.zip",
        {"microdados_Enade_2013_LGPD/2.DADOS/microdados2013_arq3.txt": ENADE_2013},
    )
    xlsx = tmp_path / "mapa.xlsx"
    wb = xlsxwriter.Workbook(xlsx)
    ws = wb.add_worksheet("Mapa")
    ws.write_row(0, 0, ["CO_CADERNO", "ITEM"])
    ws.write_row(1, 0, [1, 2.5])
    wb.close()
    _zip(
        tmp_path / "raw" / "enade" / "enade-microdados_2025@20261210.zip",
        {
            "Microdados_Enade_Bach_CST_2025/2. DADOS/microdados2025_arq3.txt": (
                ENADE_2025
            ),
            "Microdados_Enade_Bach_CST_2025/2. DADOS/Mapa de rotação.xlsx": (
                xlsx.read_bytes()
            ),
        },
    )


def _notas_enade(root: Path) -> dict[str, pl.DataFrame]:
    return {
        "2013": _read(root, "microdados2013_arq3"),
        "2025": _read(root, "microdados2025_arq3"),
    }


def test_enade_notas_sao_double_nas_duas_edicoes(tmp_path: Path) -> None:
    """Ponto (2010-2023) e vírgula (2025) viram ``DOUBLE``; contagens, idade e
    códigos seguem texto, e as duas edições têm o mesmo tipo por coluna."""
    _enade_raw(tmp_path)
    result, root = _convert(tmp_path, "enade")
    assert result.errors == []
    dfs = _notas_enade(root)
    for ano, df in dfs.items():
        for coluna in ENADE_NOTAS:
            if coluna in df.columns:
                assert df.schema[coluna] == pl.Float64, (ano, coluna)
        for coluna in ("nu_ano", "co_curso", "nu_item_ofg", "ds_vt_ace_ofg", "tp_pres"):
            if coluna in df.columns:
                assert df.schema[coluna] == pl.String, (ano, coluna)
    assert dfs["2013"]["nt_ger"].to_list() == [47.9, None, 100.0]
    assert dfs["2013"]["nt_ce_d3"].to_list() == [33.3, None, 75.25]
    assert dfs["2013"]["ds_vt_ace_ofg"].to_list() == ["0010", "0100", "1111"]
    assert dfs["2025"]["nt_obj"].to_list() == [10.287, 0.0, 100.0]
    assert dfs["2025"]["nt_dis"].to_list() == [15.5, None, 20.0]
    assert dfs["2025"]["qt_acertos"].dtype == pl.String
    assert dfs["2025"]["nu_idade"].dtype == pl.String
    # a leitura conjunta das duas edições tem um tipo só por coluna
    unido = pl.concat(list(dfs.values()), how="diagonal")
    assert unido.schema["nt_ger"] == pl.Float64


def test_enade_com_lake_antigo_em_texto_regrava_tudo_sem_force(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Lake do ``enade`` gravado sem contrato (notas em texto): a conversão nova, sem
    ``force``, regrava todas as partições, e a seguinte pula sem abrir o compactado.
    O contrato dos outros datasets não é tocado (a versão segue a mesma)."""
    _enade_raw(tmp_path)
    with monkeypatch.context() as m:
        m.delitem(lake.COLUNAS_DECIMAIS, "enade")  # como o conversor anterior
        result, root = _convert(tmp_path, "enade")
    assert result.errors == []
    for df in _notas_enade(root).values():
        assert df.schema["nt_ger"] == pl.String
    assert "quantilica.contract.version" not in _footer(root, "microdados2013_arq3")
    assert lake.CONTRATO_VERSAO == 2

    result, root = _convert(tmp_path, "enade")
    assert result.errors == []
    assert result.converted == 3  # os dois TXT e a planilha
    dfs = _notas_enade(root)
    assert dfs["2013"].schema["nt_ger"] == pl.Float64
    assert dfs["2025"].schema["nt_ger"] == pl.Float64
    assert dfs["2025"]["nt_ger"].to_list() == [11.3, None, 100.0]
    for chave in ("microdados2013_arq3", "microdados2025_arq3"):
        assert _footer(root, chave)["quantilica.contract.version"] == "2"
    # nenhum Parquet de textos antigos sobrou ao lado dos novos
    assert len(list(root.rglob("*.parquet"))) == 3

    abertos: list[Path] = []
    original = lake.extract_archive

    def contando(path: Path, *args, **kwargs):
        abertos.append(path)
        return original(path, *args, **kwargs)

    remendar(monkeypatch, "extract_archive", contando)
    result, _ = _convert(tmp_path, "enade")
    assert (result.converted, result.errors) == (0, [])
    assert result.skipped == 3
    assert abertos == []


def test_enade_nao_reabre_os_outros_datasets(tmp_path: Path) -> None:
    """``pnd`` gravado antes da lista do ``enade`` segue pulado: a versão do contrato
    (2) não mudou, só o ``enade`` entrou na lista."""
    _pnd_com_planilha(tmp_path)
    _convert(tmp_path, "pnd")
    result, _ = _convert(tmp_path, "pnd")
    assert (result.converted, result.errors) == (0, [])
    assert result.skipped == 3
