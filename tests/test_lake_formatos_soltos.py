"""Arquivos soltos no lake: ``.xls``, ``.rar``, gêmeos de formato e formato não lido.

Os nomes vêm do bruto real do INEP; o conteúdo é sintético e mínimo.
"""

from __future__ import annotations

import shutil
import zipfile
from pathlib import Path

import polars as pl
import pytest
import xlsxwriter
from quantilica.analytics.lake_audit import lake_audit

from inep_fetcher.lake import LakeConverter
from inep_fetcher.planilha import is_data_sheet

from .rar_fixture import build_rar5

QUALIDADE = "indicadores/qualidade-educacao-superior"
PREFIXO = "indicadores-qualidade-educacao-superior-"
FIXTURE_XLS = Path(__file__).parent / "fixtures" / "indicador_minimo.xls"
CSV = "co_ies;cpc\n1;2,5\n2;3,1\n"


def _csv(dir_: Path, name: str, text: str = CSV) -> Path:
    dir_.mkdir(parents=True, exist_ok=True)
    path = dir_ / name
    path.write_text(text, encoding="latin-1")
    return path


def _xlsx(dir_: Path, name: str) -> Path:
    dir_.mkdir(parents=True, exist_ok=True)
    path = dir_ / name
    pl.DataFrame({"co_ies": [1, 2], "cpc": [2.5, 3.1]}).write_excel(path)
    return path


def _rel_parquets(lake_dir: Path, dataset: str) -> list[str]:
    root = lake_dir / "inep" / dataset
    return sorted(p.relative_to(root).as_posix() for p in root.rglob("*.parquet"))


# -------------------------------------------------------------------- .xls solto


def test_xls_solto_e_convertido(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    raw.mkdir(parents=True)
    nome = f"{PREFIXO}2004-enade-2@20090415.xls"
    shutil.copy(FIXTURE_XLS, raw / nome)
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert not res.errors
    assert res.converted == 1
    [parquet] = (lake_dir / "inep").rglob("*.parquet")
    assert parquet.relative_to(lake_dir / "inep" / "qualidade-educacao-superior") == (
        Path(f"ano=2004/{PREFIXO}2004-enade-2.parquet")
    )
    df = pl.read_parquet(parquet)
    assert df.columns == ["CO_IES", "NO_IES", "CPC_CONTINUO"]
    assert df.height == 2
    # segunda rodada: nada a refazer
    again = LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert (again.converted, again.skipped, again.errors) == (0, 1, [])


def _twin_pair(raw: Path) -> tuple[str, str]:
    """Par real do INEP: a mesma publicação em CSV (2020) e em XLS (2009)."""
    csv = f"{PREFIXO}2004-enade@20200217.csv"
    xls = f"{PREFIXO}2004-enade-2@20090415.xls"
    _csv(raw, csv)
    shutil.copy(FIXTURE_XLS, raw / xls)
    return csv, xls


def test_csv_e_xls_da_mesma_publicacao_viram_um_so_parquet(tmp_path: Path) -> None:
    """``X@...csv`` e ``X-2@...xls``: ids do catálogo diferentes, mesma URL."""
    raw = tmp_path / "raw" / QUALIDADE
    _twin_pair(raw)
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert not res.errors
    assert res.converted == 1  # a planilha; o CSV é gêmeo e fica sem Parquet
    assert res.skipped == 1
    assert _rel_parquets(lake_dir, "qualidade-educacao-superior") == [
        f"ano=2004/{PREFIXO}2004-enade-2.parquet"
    ]
    again = LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert (again.converted, again.skipped, again.errors) == (0, 2, [])


def test_xlsx_vale_mais_que_xls_e_csv(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    stem = f"{PREFIXO}resultado-cpc-2017"
    _csv(raw, f"{stem}@20200217.csv")
    _xlsx(raw, f"{stem}-2@20191219.xlsx")
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.skipped, res.errors) == (1, 1, [])
    assert _rel_parquets(tmp_path / "lake", "qualidade-educacao-superior") == [
        f"ano=2017/{stem}-2.parquet"
    ]


def test_inventory_declara_o_csv_gemeo_e_a_auditoria_nao_o_espera(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "input" / "inep" / QUALIDADE
    csv, xls = _twin_pair(raw)
    lake_dir = tmp_path / "lake"
    converter = LakeConverter()

    planned = converter.inventory(tmp_path / "input" / "inep")
    assert [(p.path.name, p.skip_reason) for p in planned] == [(csv, "gemeo")]

    res = converter.convert(tmp_path / "input" / "inep", lake_dir)
    assert not res.errors
    report = lake_audit(lake_dir, input_dir=tmp_path / "input", sources=["inep"])
    assert report.findings == []
    assert report.ignored == {"gemeo": 1}
    assert report.counts["with_parquet"] == 1


def test_arquivo_sem_gemeo_no_catalogo_nao_e_declarado(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _csv(raw, f"{PREFIXO}cpc-2022@20250708.csv")
    _xlsx(raw, f"{PREFIXO}idd-2022@20250708.xlsx")
    assert LakeConverter().inventory(tmp_path / "raw") == []


def test_versao_mais_antiga_nao_e_gemea_e_nao_converte(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _csv(raw, f"{PREFIXO}cpc-2012-site@20100101.csv")
    _xlsx(raw, f"{PREFIXO}cpc-2012-site@20200217.xlsx")
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.skipped, res.errors) == (1, 1, [])


# ------------------------------------------------------------------ formatos


def test_formato_de_dado_que_nao_se_le_e_erro_com_o_nome(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _csv(raw, f"{PREFIXO}cpc-2022@20250708.csv")
    (raw / f"{PREFIXO}cpc-2023@20250708.ods").write_bytes(b"ods")
    other = tmp_path / "raw" / "enem"
    other.mkdir(parents=True)
    (other / "enem-microdados_2022@20240101.tar").write_bytes(b"tar")

    res = LakeConverter().convert(
        tmp_path / "raw", tmp_path / "lake", datasets=["qualidade-educacao-superior"]
    )

    assert res.converted == 1
    assert res.errors == [
        f"{PREFIXO}cpc-2023@20250708.ods: formato .ods não suportado pelo conversor"
    ]  # o .tar é do ENEM, que esta rodada não pediu


def test_ods_ao_lado_da_planilha_que_se_le_e_copia_nao_erro(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _xlsx(raw, f"{PREFIXO}cpc-2022@20250708.xlsx")
    (raw / f"{PREFIXO}cpc-2022@20250708.ods").write_bytes(b"ods")
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.errors) == (1, [])


# ------------------------------------------------------------------- .rar solto


def _rar_legivel(tmp_path: Path) -> bool:
    from inep_fetcher._archive import (
        RarUnavailableError,
        SevenZipUnavailableError,
        extract_archive,
    )

    probe = tmp_path / "probe.rar"
    probe.write_bytes(build_rar5({"a.txt": b"x"}))
    try:
        extract_archive(probe, tmp_path / "probe_out")
    except (SevenZipUnavailableError, RarUnavailableError):
        return False
    return True


def test_rar_com_extensao_rar_e_convertido(tmp_path: Path) -> None:
    if not _rar_legivel(tmp_path):
        pytest.skip("nem 7-Zip com codec RAR nem libarchive disponíveis")
    raw = tmp_path / "raw" / "enade"
    raw.mkdir(parents=True)
    (raw / "enade-microdados_2022@20240820.rar").write_bytes(
        build_rar5(
            {
                "Microdados_Enade_2022/1.LEIA-ME/Manual.txt": b"leia-me",
                "Microdados_Enade_2022/DADOS/microdados2022_arq1.txt": CSV.encode(),
                "Microdados_Enade_2022/DADOS/microdados2022_arq2.txt": CSV.encode(),
            }
        )
    )
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert not res.errors
    assert res.converted == 2
    assert _rel_parquets(lake_dir, "enade") == [
        "ano=2022/enade-microdados_2022__microdados2022_arq1.parquet",
        "ano=2022/enade-microdados_2022__microdados2022_arq2.parquet",
    ]
    again = LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert (again.converted, again.skipped, again.errors) == (0, 2, [])


# ------------------------------------------------------------- várias abas


def _workbook(
    path: Path, sheets: dict[str, tuple[int, int]], hidden=(), like=None
) -> Path:
    """Planilha com abas ``nome -> (linhas de dado, colunas)``.

    Cada aba tem valores próprios (``1000 * posição + 10 * linha + coluna``); ``like``
    (``{aba: outra}``) dá a uma aba os valores da outra, ou seja, uma cópia.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    like = like or {}
    base = {name: 1000 * i for i, name in enumerate(sheets)}
    wb = xlsxwriter.Workbook(path)
    for name, (rows, cols) in sheets.items():
        ws = wb.add_worksheet(name)
        offset = base[like.get(name, name)]
        for c in range(cols):
            ws.write(0, c, f"coluna{c}")
        for r in range(1, rows + 1):
            for c in range(cols):
                ws.write(r, c, offset + r * 10 + c)
        if name in hidden:
            ws.hide()
    wb.close()
    return path


def test_aba_de_dado_e_aba_de_nota(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    nome = f"{PREFIXO}conceito-enade-2021@20250708.xlsx"
    # a legenda (oculta) vem antes do dado, e o controle de atualizações depois
    _workbook(
        raw / nome,
        {"Planilha2": (3, 2), "PLANILHA_ENADE": (40, 6), "Atualizações": (4, 2)},
        hidden={"Planilha2"},
    )
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert (res.converted, res.errors) == (1, [])
    [parquet] = (lake_dir / "inep").rglob("*.parquet")
    assert parquet.name == f"{PREFIXO}conceito-enade-2021.parquet"  # nome de sempre
    assert pl.read_parquet(parquet).shape == (40, 6)


def test_planilha_de_varias_abas_vira_um_parquet_por_aba(tmp_path: Path) -> None:
    raw = tmp_path / "input" / "inep" / QUALIDADE
    nome = f"{PREFIXO}igc-2013-09022015@20150210.xlsx"
    _workbook(
        raw / nome,
        {
            "Universidades e Ifet": (5, 6),
            "Centros Univ e Cefet": (4, 6),
            "Faculdades": (30, 6),
            "Cursos com CPC": (60, 4),
            "Plan2": (0, 0),
            "Atualizações": (4, 2),
        },
    )
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "input" / "inep", lake_dir)

    assert (res.converted, res.skipped, res.errors) == (4, 0, [])
    base = f"{PREFIXO}igc-2013-09022015"
    assert _rel_parquets(lake_dir, "qualidade-educacao-superior") == [
        f"ano=2013/{base}__centros_univ_e_cefet.parquet",
        f"ano=2013/{base}__cursos_com_cpc.parquet",
        f"ano=2013/{base}__faculdades.parquet",
        f"ano=2013/{base}__universidades_e_ifet.parquet",
    ]
    rows = {
        p.name.split("__")[1]: pl.read_parquet(p).height
        for p in (lake_dir / "inep").rglob("*.parquet")
    }
    assert rows == {
        "centros_univ_e_cefet.parquet": 4,
        "cursos_com_cpc.parquet": 60,
        "faculdades.parquet": 30,
        "universidades_e_ifet.parquet": 5,
    }
    # idempotente, e a auditoria (origem, proveniência, cobertura) fecha
    again = LakeConverter().convert(tmp_path / "input" / "inep", lake_dir)
    assert (again.converted, again.skipped, again.errors) == (0, 4, [])
    report = lake_audit(lake_dir, input_dir=tmp_path / "input", sources=["inep"])
    assert report.findings == []


def test_abas_que_normalizam_para_o_mesmo_nome_nao_se_sobrescrevem(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    nome = f"{PREFIXO}igc-2023@20251017.xlsx"
    _workbook(
        raw / nome,
        {"IGC": (30, 5), "Programas_CAPES": (20, 5), "Programas CAPES": (19, 5)},
    )
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.errors) == (3, [])
    nomes = _rel_parquets(tmp_path / "lake", "qualidade-educacao-superior")
    assert [n.split("__")[1] for n in nomes] == [
        "igc.parquet",
        "programas_capes.parquet",
        "programas_capes_2.parquet",
    ]


def test_copia_oculta_de_aba_visivel_nao_vira_parquet(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _workbook(
        raw / f"{PREFIXO}igc-2023@20251017.xlsx",
        {"IGC": (30, 5), "matrículas_2021": (20, 4), "matriculas_2021": (20, 4)},
        hidden={"matrículas_2021"},
        like={"matrículas_2021": "matriculas_2021"},
    )
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.errors) == (2, [])
    nomes = _rel_parquets(tmp_path / "lake", "qualidade-educacao-superior")
    assert [n.split("__")[1] for n in nomes] == [
        "igc.parquet",
        "matriculas_2021.parquet",
    ]


def test_aba_oculta_so_oculta_e_dado(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _workbook(
        raw / f"{PREFIXO}igc-2021@20250708.xlsx",
        {"IGC_2021": (30, 5), "CPC_2018_2019_2021": (40, 5)},
        hidden={"CPC_2018_2019_2021"},
    )
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.errors) == (2, [])


def test_planilha_so_com_abas_pequenas_nao_se_perde(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _workbook(raw / f"{PREFIXO}cpc-2022@20250708.xlsx", {"Notas": (4, 2), "A": (3, 2)})
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.errors) == (1, [])


def test_zip_com_planilha_de_varias_abas(tmp_path: Path) -> None:
    raw = tmp_path / "input" / "inep" / "indicadores" / "taxas-transicao"
    raw.mkdir(parents=True)
    book = _workbook(
        tmp_path / "t.xlsx", {"Brasil": (10, 5), "Regiões": (12, 5), "Notas": (3, 2)}
    )
    with zipfile.ZipFile(raw / "taxas-transicao-tx-2021@20250826.zip", "w") as zf:
        zf.write(book, "TX_2021/TX_2021.xlsx")
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "input" / "inep", lake_dir)

    assert (res.converted, res.errors) == (2, [])
    assert _rel_parquets(lake_dir, "taxas-transicao") == [
        "ano=2021/taxas-transicao-tx-2021__tx_2021_brasil.parquet",
        "ano=2021/taxas-transicao-tx-2021__tx_2021_regioes.parquet",
    ]
    again = LakeConverter().convert(tmp_path / "input" / "inep", lake_dir)
    assert (again.converted, again.skipped) == (0, 2)
    report = lake_audit(lake_dir, input_dir=tmp_path / "input", sources=["inep"])
    assert report.findings == []


@pytest.mark.parametrize(
    ("nome", "linhas", "colunas", "dado"),
    [
        ("Plan2", 0, 0, False),  # vazia
        ("Plan3", 1, 5, False),  # só uma linha
        ("Atualizações", 5, 2, False),  # controle de atualizações
        ("Dicionário", 23, 2, False),
        ("Planilha2", 4, 2, False),  # legenda
        ("Legenda", 80, 5, False),  # nome de documentação, aba curta
        ("Legenda", 5000, 5, True),  # nome de documentação, mas é tabela grande
        ("PLANILHA_ENADE", 8001, 24, True),
        ("Brasil", 64, 14, True),  # tabela pequena e larga
        ("Cursos com CPC", 10466, 6, True),
        ("CPC_2018_2019_2021", 23586, 5, True),  # oculta no arquivo, mas é dado
    ],
)
def test_regra_de_aba_de_dado(nome: str, linhas: int, colunas: int, dado: bool) -> None:
    assert is_data_sheet(nome, linhas, colunas) is dado
