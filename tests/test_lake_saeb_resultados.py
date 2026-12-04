"""SAEB: planilhas de resultados (``PLANILHAS DE RESULTADOS/``) entram no lake."""

from __future__ import annotations

import zipfile
from pathlib import Path

import polars as pl
import xlsxwriter

from inep_fetcher.lake import LakeConverter

CSV = "ID_ESCOLA;NU_NOTA\n1;200,5\n2;210,1\n"


def _resultados(path: Path, titulo: str = "Médias de proficiência") -> Path:
    """Planilha como a do INEP: título, linha em branco e cabeçalho de dois níveis."""
    wb = xlsxwriter.Workbook(path)
    ws = wb.add_worksheet("Brasil")
    ws.write(0, 0, titulo)
    topo = ["REDE", "LOCALIZAÇÃO", "MÉDIAS - 5º ANO", "", "MÉDIAS - 9º ANO", ""]
    for c, v in enumerate(topo):
        ws.write(2, c, v)
    for c, v in enumerate(["", "", "LP", "MT", "LP", "MT"]):
        ws.write(3, c, v)
    linhas = [
        ("Federal", "Rural", 200.5, 210.25, 250.5, 260.25),
        ("Estadual", "Urbana", 190.75, 205.5, 240.75, 255.5),
        ("Total", "Total", 195.0, 207.0, 245.0, 257.0),
    ]
    for r, linha in enumerate(linhas, start=4):
        for c, v in enumerate(linha):
            ws.write(r, c, v)
    wb.close()
    return path


def _zip_saeb(raw: Path, ano: int, tmp: Path, nome: str = "TS_BRASIL") -> Path:
    xlsx = _resultados(tmp / f"{nome}.xlsx")
    dic = _resultados(tmp / "dic.xlsx", "Dicionário")
    raw.mkdir(parents=True, exist_ok=True)
    alvo = raw / f"saeb-microdados_{ano}@20230502.zip"
    with zipfile.ZipFile(alvo, "w") as zf:
        zf.writestr("DADOS/TS_ESCOLA.csv", CSV)
        zf.write(xlsx, f"PLANILHAS DE RESULTADOS/{nome}.xlsx")
        zf.writestr(f"PLANILHAS DE RESULTADOS/{nome}.ods", b"copia ods")
        zf.write(dic, "DICIONÁRIO/Dicionario_SAEB.xlsx")
        zf.writestr("LEIA-ME E DOCUMENTOS TÉCNICOS/Nota.pdf", b"%PDF")
    return alvo


def _nomes(lake: Path) -> list[str]:
    return sorted(p.name for p in (lake / "inep" / "saeb").rglob("*.parquet"))


def test_planilha_de_resultados_ao_lado_de_dados_vira_parquet(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "saeb"
    _zip_saeb(raw, 2015, tmp_path)
    lake = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake)

    assert res.errors == []
    # microdado + planilha; o dicionário, o .ods e o PDF ficam de fora
    assert _nomes(lake) == [
        "saeb-microdados_2015__ts_brasil.parquet",
        "saeb-microdados_2015__ts_escola.parquet",
    ]
    df = pl.read_parquet(
        lake / "inep/saeb/ano=2015/saeb-microdados_2015__ts_brasil.parquet"
    )
    # o título não vira cabeçalho e os dois níveis viram um nome só
    assert df.columns == [
        "REDE",
        "LOCALIZAÇÃO",
        "MÉDIAS - 5º ANO - LP",
        "MÉDIAS - 5º ANO - MT",
        "MÉDIAS - 9º ANO - LP",
        "MÉDIAS - 9º ANO - MT",
    ]
    assert df.shape == (3, 6)
    assert df["MÉDIAS - 5º ANO - LP"].dtype == pl.Float64


def test_ano_do_nome_da_planilha_que_difere_da_edicao_sai_da_chave(
    tmp_path: Path,
) -> None:
    """O ZIP de 2013 traz ``TS_BRASIL_2015.xlsx`` com resultados da edição 2013."""
    raw = tmp_path / "raw" / "saeb"
    _zip_saeb(raw, 2013, tmp_path, nome="TS_BRASIL_2015")
    lake = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake)

    assert res.errors == []
    assert _nomes(lake) == [
        "saeb-microdados_2013__ts_brasil.parquet",
        "saeb-microdados_2013__ts_escola.parquet",
    ]
    assert (lake / "inep/saeb/ano=2013").is_dir()
    assert not (lake / "inep/saeb/ano=2015").exists()


def test_ano_igual_ao_da_edicao_fica_na_chave(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "saeb"
    _zip_saeb(raw, 2015, tmp_path, nome="TS_BRASIL_2015")
    lake = tmp_path / "lake"

    LakeConverter().convert(tmp_path / "raw", lake)

    assert "saeb-microdados_2015__ts_brasil_2015.parquet" in _nomes(lake)


def test_segunda_rodada_pula_o_zip_com_planilhas(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "saeb"
    _zip_saeb(raw, 2015, tmp_path)
    lake = tmp_path / "lake"
    LakeConverter().convert(tmp_path / "raw", lake)

    res = LakeConverter().convert(tmp_path / "raw", lake)

    assert (res.converted, res.skipped, res.errors) == (0, 2, [])


def test_outros_datasets_seguem_so_com_a_pasta_dados(tmp_path: Path) -> None:
    """``PLANILHAS/`` do ENCCEJA guarda anexos; com ``DADOS/``, só ela vale."""
    raw = tmp_path / "raw" / "encceja"
    raw.mkdir(parents=True)
    xlsx = _resultados(tmp_path / "itens.xlsx")
    with zipfile.ZipFile(raw / "encceja-microdados_2014@20230101.zip", "w") as zf:
        zf.writestr("DADOS/MICRODADOS.csv", CSV)
        zf.write(xlsx, "PLANILHAS/ITENS_ENCCEJA_EXT_2014.xlsx")
    lake = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake)

    assert res.errors == []
    nomes = sorted(p.name for p in (lake / "inep" / "encceja").rglob("*.parquet"))
    assert nomes == ["encceja-microdados_2014__microdados.parquet"]
