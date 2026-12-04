"""Cópias de aba, saídas antigas, gêmeos de carimbo novo e chave de membro longa."""

from __future__ import annotations

import logging
import zipfile
from pathlib import Path

import polars as pl
import pytest
import xlsxwriter
from quantilica.analytics.lake_audit import lake_audit
from quantilica.core.lake import composite_file_key

from inep_fetcher import lake
from inep_fetcher.lake import LakeConverter
from inep_fetcher.planilha import classify_sheets

AFD = "indicadores/adequacao-formacao-docente"
AFD_PREFIXO = "adequacao-formacao-docente-afd-2017-escolas"
QUALIDADE = "indicadores/qualidade-educacao-superior"
PREFIXO = "indicadores-qualidade-educacao-superior-"


def _afd_workbook(path: Path, schools: int = 40) -> Path:
    """O AFD 2017: aba legível com título e cabeçalho de níveis, e ``Plan1``.

    A segunda aba traz a mesma tabela só com os nomes técnicos e células vazias
    onde a primeira escreve ``--``; a primeira tem 5 linhas de cabeçalho a mais.
    """
    wb = xlsxwriter.Workbook(path)
    legivel = wb.add_worksheet("Ind. adeq. form. doc.")
    legivel.write(1, 0, "Percentual de docentes com formação adequada")
    topo = [
        "Ano",
        "Região",
        "UF",
        "Código da Escola",
        "Educação Infantil",
        "",
        "Ensino Médio",
        "",
    ]
    for c, v in enumerate(topo):
        legivel.write(2, c, v)
    for c, v in enumerate(["", "", "", "", "Total", "Grupo 1", "Total", "Grupo 1"]):
        legivel.write(3, c, v)
    codigos = [
        "Ano",
        "NO_REGIAO",
        "SIGLA",
        "PK_COD_ENTIDADE",
        "AFD_INF1",
        "AFD_INF2",
        "AFD_MED1",
        "AFD_MED2",
    ]
    for c, v in enumerate(codigos):
        legivel.write(4, c, v)
    plan1 = wb.add_worksheet("Plan1")
    for c, v in enumerate(
        [
            "NU_ANO_CENSO",
            "NO_REGIAO",
            "SG_UF",
            "CO_ENTIDADE",
            "AFD_INF1",
            "AFD_INF2",
            "AFD_MED1",
            "AFD_MED2",
        ]
    ):
        plan1.write(0, c, v)
    for i in range(schools):
        linha = [
            2017,
            "Norte" if i % 2 else "Sul",
            "RO" if i % 2 else "RS",
            11000000 + i,
        ]
        metricas = [
            None if i % 3 == 0 else 100.0,
            50.0 + i,
            None if i % 5 == 0 else float(i),
            0.0,
        ]
        for c, v in enumerate(linha):
            legivel.write(5 + i, c, v)
            plan1.write(1 + i, c, v)
        for c, v in enumerate(metricas, start=4):
            legivel.write(5 + i, c, "--" if v is None else v)
            if v is not None:
                plan1.write(1 + i, c, v)
    wb.close()
    return path


def _planilha(path: Path, sheets: dict[str, list[list]]) -> Path:
    """Planilha de abas ``nome -> linhas`` (a primeira linha é o cabeçalho)."""
    wb = xlsxwriter.Workbook(path)
    for name, rows in sheets.items():
        ws = wb.add_worksheet(name)
        for r, row in enumerate(rows):
            for c, v in enumerate(row):
                if v is not None:
                    ws.write(r, c, v)
    wb.close()
    return path


def test_aba_copia_do_afd_2017_sai_e_a_legivel_fica(tmp_path: Path) -> None:
    book = _afd_workbook(tmp_path / "afd.xlsx")
    decisoes = {d.name: d for d in classify_sheets(book)}
    assert decisoes["Ind. adeq. form. doc."].keep
    copia = decisoes["Plan1"]
    assert not copia.keep
    assert copia.reason == "cópia de outra aba"
    assert copia.copy_of == "Ind. adeq. form. doc."

    raw = tmp_path / "input" / "inep" / AFD
    raw.mkdir(parents=True)
    with zipfile.ZipFile(raw / f"{AFD_PREFIXO}@20180702.zip", "w") as zf:
        zf.write(book, "AFD_2017_ESCOLAS/AFD_ESCOLAS_2017.xlsx")
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "input" / "inep", lake_dir)

    assert (res.converted, res.errors) == (1, [])
    [parquet] = (lake_dir / "inep").rglob("*.parquet")
    df = pl.read_parquet(parquet)
    assert df.height == 40  # cada escola uma vez
    assert any("Regi" in c for c in df.columns)
    assert "NU_ANO_CENSO" not in df.columns
    # sem os leitores: a coluna ``Ano`` dos dados colide com a partição ``ano``
    report = lake_audit(
        lake_dir, input_dir=tmp_path / "input", sources=["inep"], readers=False
    )
    assert report.findings == []


def _regioes(path: Path) -> Path:
    def aba(base: int) -> list[list]:
        linhas: list[list] = [["Ano", "Código", "Município", "Taxa"]]
        linhas += [[2011, base + i, f"M{base + i}", 1.5 + i] for i in range(40)]
        return linhas

    return _planilha(path, {"Norte e Nordeste": aba(1000), "SE, Sul e CO": aba(5000)})


def test_abas_por_regiao_ficam_todas(tmp_path: Path) -> None:
    """Mesma altura e a coluna ``Ano`` igual nas duas: o resto das colunas difere."""
    decisoes = classify_sheets(_regioes(tmp_path / "r.xlsx"))
    assert [d.keep for d in decisoes] == [True, True]


def test_abas_de_fluxo_com_as_mesmas_chaves_e_taxas_diferentes_ficam(
    tmp_path: Path,
) -> None:
    chaves = [[2010 + i % 5, f"UF{i % 27}", f"Q{i}"] for i in range(40)]

    def aba(deslocamento: float) -> list[list]:
        return [["Ano", "UF", "Curso", "Taxa"]] + [
            [*k, deslocamento + i] for i, k in enumerate(chaves)
        ]

    book = _planilha(
        tmp_path / "f.xlsx",
        {
            "TX_EVASAO": aba(0.5),
            "TX_CONCLUSAO": aba(70.25),
            "TX_RETENCAO": aba(300.125),
        },
    )
    assert all(d.keep for d in classify_sheets(book))


def test_aba_com_coluna_propria_nao_e_copia(tmp_path: Path) -> None:
    """ENADE 2016: ``Sheet1`` repete as colunas da outra e traz ``nt_ger``."""
    comum = [[2016, 100 + i, 10.0 + i, 20.0 + i] for i in range(30)]
    legivel = [["Ano", "Código da IES", "Nota FG", "Nota CE"], *comum]
    tecnica = [["co_ies", "nt_fg", "nt_ce", "nt_ger"]] + [
        [r[1], r[2], r[3], 0.25 * r[2] + 0.7 * r[3]] for r in comum
    ]
    book = _planilha(tmp_path / "e.xlsx", {"Enade": legivel, "Sheet1": tecnica})
    assert [d.keep for d in classify_sheets(book)] == [True, True]


def test_projecao_de_colunas_de_outra_aba_sai(tmp_path: Path) -> None:
    comum = [[2016, 100 + i, 10.0 + i, 20.0 + i] for i in range(30)]
    larga = [["Ano", "Código da IES", "Nota FG", "Nota CE"], *comum]
    estreita = [["co_ies", "nt_fg"]] + [[r[1], r[2]] for r in comum]
    primeiro_a_projecao = _planilha(
        tmp_path / "p.xlsx", {"Resumo": estreita, "Dados": larga}
    )
    decisoes = {d.name: d.keep for d in classify_sheets(primeiro_a_projecao)}
    assert decisoes == {"Resumo": False, "Dados": True}


# ----------------------------------------------------------- saídas antigas


def _versao(raw: Path, carimbo: str, abas: dict[str, int]) -> Path:
    raw.mkdir(parents=True, exist_ok=True)
    sheets = {
        nome: [["id", "valor"], *[[100 * k + i, 1.5 * i + k] for i in range(linhas)]]
        for k, (nome, linhas) in enumerate(abas.items())
    }
    # 3 colunas: a aba deixa de parecer legenda
    sheets = {n: [r + [r[0] * 2] for r in rows] for n, rows in sheets.items()}
    return _planilha(raw / f"{PREFIXO}cpc-2022@{carimbo}.xlsx", sheets)


def _nomes(lake_dir: Path) -> list[str]:
    base = lake_dir / "inep" / "qualidade-educacao-superior" / "ano=2022"
    return sorted(
        p.name.removeprefix(f"{PREFIXO}cpc-2022") for p in base.glob("*.parquet")
    )


def test_versao_que_ganha_abas_apaga_o_parquet_de_uma_aba(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    lake_dir = tmp_path / "lake"
    _versao(raw, "20250101", {"Dados": 40})
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert _nomes(lake_dir) == [".parquet"]

    _versao(raw, "20250301", {"Cursos": 40, "Programas": 35})
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.errors == []
    assert _nomes(lake_dir) == ["__cursos.parquet", "__programas.parquet"]


def test_versao_que_perde_abas_apaga_as_antigas(tmp_path: Path, caplog) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    lake_dir = tmp_path / "lake"
    _versao(raw, "20250101", {"Cursos": 40, "Programas": 35, "Outros": 60})
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert len(_nomes(lake_dir)) == 3

    _versao(raw, "20250301", {"Cursos": 40, "Programas": 35})
    with caplog.at_level(logging.INFO, logger="inep_fetcher.lake"):
        res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.errors == []
    assert _nomes(lake_dir) == ["__cursos.parquet", "__programas.parquet"]
    removidos = [
        r.getMessage() for r in caplog.records if "saída antiga" in r.getMessage()
    ]
    assert len(removidos) == 1 and "outros" in removidos[0]

    _versao(raw, "20250501", {"Cursos": 40})
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert _nomes(lake_dir) == [".parquet"]  # volta ao nome de uma aba só


def test_saida_antiga_travada_vira_aviso_e_as_outras_saem(
    tmp_path: Path, caplog, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    lake_dir = tmp_path / "lake"
    _versao(raw, "20250101", {"Cursos": 40, "Programas": 35, "Outros": 60})
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    original = Path.unlink

    def travado(self: Path, *args, **kwargs):
        if "__programas" in self.name:
            raise PermissionError(13, "arquivo em uso", str(self))
        return original(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", travado)
    _versao(raw, "20250301", {"Cursos": 40})
    with caplog.at_level(logging.WARNING, logger="inep_fetcher.lake"):
        res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.errors == []  # a conversão não falha por causa da limpeza
    assert any("não consegui apagar" in r.getMessage() for r in caplog.records)
    assert _nomes(lake_dir) == [".parquet", "__programas.parquet"]  # só a travada sobra


def test_zip_com_menos_membros_na_versao_nova_apaga_o_membro_antigo(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    raw.mkdir(parents=True)
    lake_dir = tmp_path / "lake"

    def zip_com(carimbo: str, membros: list[str]) -> None:
        with zipfile.ZipFile(raw / f"taxas-transicao-tx-2021@{carimbo}.zip", "w") as zf:
            for m in membros:
                zf.writestr(f"TX/{m}.csv", "uf;taxa\nSP;1,5\nRJ;2,5\n")

    zip_com("20250101", ["a", "b"])
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    zip_com("20250301", ["a"])
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.errors == []
    nomes = sorted(p.name for p in (lake_dir / "inep").rglob("*.parquet"))
    assert nomes == ["taxas-transicao-tx-2021__a.parquet"]


# ------------------------------------------------- gêmeo de carimbo mais novo


def test_csv_mais_novo_que_a_planilha_perde_com_aviso(tmp_path: Path, caplog) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    raw.mkdir(parents=True)
    (raw / f"{PREFIXO}resultado-cpc-2017@20200217.csv").write_text("a;b\n1;2\n")
    _planilha(
        raw / f"{PREFIXO}resultado-cpc-2017-2@20191219.xlsx",
        {"CPC": [["a", "b", "c"], [1, 2, 3], [4, 5, 6]]},
    )
    with caplog.at_level(logging.WARNING, logger="inep_fetcher.lake"):
        res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert (res.converted, res.errors) == (1, [])  # a planilha, mesmo mais velha
    [aviso] = [r.getMessage() for r in caplog.records if "mais novo" in r.getMessage()]
    assert "resultado-cpc-2017@20200217.csv" in aviso


def test_csv_mais_velho_que_a_planilha_perde_sem_aviso(tmp_path: Path, caplog) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    raw.mkdir(parents=True)
    (raw / f"{PREFIXO}resultado-cpc-2017@20180101.csv").write_text("a;b\n1;2\n")
    _planilha(
        raw / f"{PREFIXO}resultado-cpc-2017-2@20191219.xlsx",
        {"CPC": [["a", "b", "c"], [1, 2, 3], [4, 5, 6]]},
    )
    with caplog.at_level(logging.WARNING, logger="inep_fetcher.lake"):
        LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert not [r for r in caplog.records if "mais novo" in r.getMessage()]


# ---------------------------------------------------- chave de membro longa


def test_chave_curta_de_membro_nao_muda() -> None:
    for membro in ("Dados", "tx_rend_escolas_2023", "a" * 60):
        assert lake._member_key("x@20250101.zip", membro) == composite_file_key(
            "x@20250101.zip", membro
        )
    assert lake._member_key("x@20250101.zip") == "x"


def test_chave_longa_de_membro_e_cortada_com_hash() -> None:
    longo = "TAXA_REND_2016_BRASIL_REGIOES_UFS_" + "ABCDEFGHIJ" * 8
    chave = lake._member_key("x@20250101.zip", longo)
    trecho = chave.removeprefix("x__")
    assert len(trecho) <= 60 + 1 + 8
    assert chave != composite_file_key("x@20250101.zip", longo)
    # é estável e distingue membros que só diferem depois do corte
    assert chave == lake._member_key("x@20250101.zip", longo)
    outro = lake._member_key("x@20250101.zip", longo + "Z")
    assert outro != chave and outro.split("_")[-1] != chave.split("_")[-1]


def test_membro_de_nome_longo_gera_chave_curta_ponta_a_ponta(tmp_path: Path) -> None:
    """Planilha de nome longo num ZIP, com duas abas de nomes parecidos."""
    stem = "TX_REND_ESCOLAS_BRASIL_REGIOES_UFS_MUNICIPIOS_2016_VERSAO_ATUALIZADA_FINAL"
    dados = {
        nome: [
            ["id", "valor", "dobro"],
            *[[100 * k + i, 1.5 * i + k, 2 * i] for i in range(40)],
        ]
        for k, nome in enumerate(("Norte e Nordeste", "Sul, Sudeste e CO"))
    }
    book = _planilha(tmp_path / "t.xlsx", dados)
    raw = tmp_path / "raw" / "indicadores" / "taxas-rendimento-escolar"
    raw.mkdir(parents=True)
    zpath = raw / "taxas-rendimento-escolar-tx-rendimento-2016@20250101.zip"
    with zipfile.ZipFile(zpath, "w") as zf:
        zf.write(book, f"T/{stem}.xlsx")

    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert (res.converted, res.errors) == (2, [])
    nomes = sorted(p.name for p in (tmp_path / "lake" / "inep").rglob("*.parquet"))
    assert len(set(nomes)) == 2
    for nome in nomes:
        membro = nome.removesuffix(".parquet").split("__", 1)[1]
        assert len(membro) <= 60 + 1 + 8
