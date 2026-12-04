"""Arquivos soltos no lake: ``.xls``, ``.rar``, gêmeos de formato e formato não lido.

Os nomes vêm do bruto real do INEP; o conteúdo é sintético e mínimo.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import polars as pl
import pytest

from inep_fetcher.lake import LakeConverter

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


def test_csv_xlsx_e_xls_do_mesmo_nome_viram_um_so_parquet(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    base = f"{PREFIXO}cpc-2012-site@20200217"
    _csv(raw, f"{base}.csv")
    _xlsx(raw, f"{base}.xlsx")
    shutil.copy(FIXTURE_XLS, raw / f"{base}.xls")
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert not res.errors
    assert res.converted == 1  # a melhor das três (xlsx); as outras são gêmeas
    assert _rel_parquets(lake_dir, "qualidade-educacao-superior") == [
        f"ano=2012/{PREFIXO}cpc-2012-site.parquet"
    ]
    # estável entre rodadas: a gêmea não reescreve o Parquet da outra
    again = LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert (again.converted, again.skipped, again.errors) == (0, 1, [])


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
