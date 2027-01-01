"""Cópias de aba, saídas antigas, gêmeos de carimbo novo e chave de membro longa."""

from __future__ import annotations

import logging
import zipfile
from pathlib import Path

import polars as pl
import pyarrow.parquet as pq
import pytest
import xlsxwriter
from quantilica.analytics.lake_audit import lake_audit
from quantilica.core.lake import composite_file_key

from inep_fetcher import lake
from inep_fetcher.lake import LakeConverter
from inep_fetcher.planilha import classify_sheets

from .lake_modulos import remendar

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


def _par(raw: Path, csv_carimbo: str) -> None:
    raw.mkdir(parents=True, exist_ok=True)
    (raw / f"{PREFIXO}resultado-cpc-2017@{csv_carimbo}.csv").write_text("a;b\n1;2\n")
    _planilha(
        raw / f"{PREFIXO}resultado-cpc-2017-2@20191219.xlsx",
        {"CPC": [["a", "b", "c"], [1, 2, 3], [4, 5, 6]]},
    )


def _avisos(caplog, trecho: str) -> list[str]:
    return [
        r.getMessage()
        for r in caplog.records
        if r.levelno >= logging.WARNING and trecho in r.getMessage()
    ]


def test_gemeo_mais_novo_sem_conversao_anterior_so_entra_no_resumo(
    tmp_path: Path, caplog
) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _par(raw, "20200217")
    with caplog.at_level(logging.INFO, logger="inep_fetcher.lake"):
        res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert (res.converted, res.errors) == (1, [])  # a planilha, mesmo mais velha
    assert _avisos(caplog, "depois da última conversão") == []
    resumo = [
        r for r in caplog.records if "ficam sem Parquet de propósito" in r.getMessage()
    ]
    assert len(resumo) == 1 and resumo[0].levelno == logging.INFO


def test_gemeo_ja_conhecido_nao_avisa_a_cada_rodada(tmp_path: Path, caplog) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _par(raw, "20200217")
    LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    for _ in range(2):
        caplog.clear()
        with caplog.at_level(logging.INFO, logger="inep_fetcher.lake"):
            LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
        assert _avisos(caplog, "csv") == []
        assert len([r for r in caplog.records if "de propósito" in r.getMessage()]) == 1


def test_csv_publicado_depois_da_ultima_conversao_avisa(tmp_path: Path, caplog) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _par(raw, "20200217")
    LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    # o CSV é republicado depois de o lake ter lido a planilha
    (raw / f"{PREFIXO}resultado-cpc-2017@20991231.csv").write_text("a;b\n7;8\n")
    with caplog.at_level(logging.INFO, logger="inep_fetcher.lake"):
        res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert res.errors == []
    [aviso] = _avisos(caplog, "depois da última conversão")
    assert "resultado-cpc-2017@20991231.csv" in aviso


def test_csv_mais_velho_que_a_planilha_perde_sem_aviso(tmp_path: Path, caplog) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _par(raw, "20180101")
    LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    with caplog.at_level(logging.INFO, logger="inep_fetcher.lake"):
        LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert _avisos(caplog, "csv") == []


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


# ---------------------------- origens vigentes de mesmo nome-base não se apagam

MESMA = f"{PREFIXO}cpc-2022@20250101"


def _tres_rodadas(raw: Path, lake_dir: Path, esperado: list[str]) -> None:
    primeira = LakeConverter().convert(raw.parents[1], lake_dir)
    assert primeira.errors == []
    for _ in range(2):  # a seguinte e a outra: tudo pulado, nada apagado
        res = LakeConverter().convert(raw.parents[1], lake_dir)
        assert (res.converted, res.errors) == (0, [])
        assert res.skipped == len(esperado)
    assert _nomes(lake_dir) == esperado


def test_csv_e_zip_de_mesmo_nome_base_convivem(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    raw.mkdir(parents=True)
    (raw / f"{MESMA}.csv").write_text("a;b\n1;2\n")
    with zipfile.ZipFile(raw / f"{MESMA}.zip", "w") as zf:
        zf.writestr("DADOS/dados.csv", "a;b\n3;4\n")
    _tres_rodadas(raw, tmp_path / "lake", [".parquet", "__dados.parquet"])


def test_xlsx_e_zip_de_mesmo_nome_base_convivem(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    raw.mkdir(parents=True)
    _planilha(raw / f"{MESMA}.xlsx", {"Dados": [["a", "b", "c"], [1, 2, 3], [4, 5, 6]]})
    with zipfile.ZipFile(raw / f"{MESMA}.zip", "w") as zf:
        zf.writestr("DADOS/dados.csv", "a;b\n3;4\n")
    _tres_rodadas(raw, tmp_path / "lake", [".parquet", "__dados.parquet"])


# ------------------------ a limpeza também roda no CSV, no TXT e quando se pula


def test_mudanca_de_formato_entre_versoes_nao_duplica_linhas(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    raw.mkdir(parents=True)
    lake_dir = tmp_path / "lake"
    _planilha(
        raw / f"{PREFIXO}cpc-2022@20190101.xlsx",
        {
            "A": [["id", "v", "w"], *[[i, i * 2, i * 3] for i in range(40)]],
            "B": [["id", "v", "w"], *[[i + 500, i, i] for i in range(35)]],
        },
    )
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert _nomes(lake_dir) == ["__a.parquet", "__b.parquet"]

    (raw / f"{PREFIXO}cpc-2022@20240101.csv").write_text(
        "id;v;w\n" + "".join(f"{i};{i};{i}\n" for i in range(50))
    )
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.errors == []
    assert _nomes(lake_dir) == [".parquet"]


def _txt_saeb(raw: Path, carimbo: str, membros: list[str]) -> None:
    fx = Path(__file__).parent / "fixtures" / "saeb"
    pares = {
        "diretor": ("INPUT_SAS_DIRETOR_95.sas", "DIRETOR_95.TXT"),
        "escola": ("INPUT_SAS_ESCOLA_05.sas", "ESCOLA_05.TXT"),
    }
    with zipfile.ZipFile(raw / f"saeb-microdados_1995@{carimbo}.zip", "w") as z:
        for m in membros:
            sas, txt = pares[m]
            z.writestr(f"INPUTS/{sas}", (fx / sas).read_bytes())
            z.writestr(f"DADOS/{txt}", (fx / txt).read_bytes())


def test_zip_de_largura_fixa_que_perde_membro_apaga_o_antigo(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "saeb"
    raw.mkdir(parents=True)
    lake_dir = tmp_path / "lake"
    _txt_saeb(raw, "20240101", ["diretor", "escola"])
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert res.errors == []
    base = lake_dir / "inep" / "saeb" / "ano=1995"
    assert sorted(p.name for p in base.glob("*.parquet")) == [
        "saeb-microdados_1995__diretor_95.parquet",
        "saeb-microdados_1995__escola_05.parquet",
    ]

    _txt_saeb(raw, "20250101", ["diretor"])
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.errors == []
    assert sorted(p.name for p in base.glob("*.parquet")) == [
        "saeb-microdados_1995__diretor_95.parquet"
    ]
    again = LakeConverter().convert(tmp_path / "raw", lake_dir)
    # o ZIP vigente (1 saída) e a versão superada (1) contam como pulados
    assert (again.converted, again.skipped) == (0, 2)


def _travar(monkeypatch: pytest.MonkeyPatch, trecho: str) -> None:
    """Faz ``Path.unlink`` falhar (arquivo em uso) para o nome com ``trecho``."""
    original = Path.unlink

    def travado(self: Path, *args, **kwargs):
        if trecho in self.name:
            raise PermissionError(13, "arquivo em uso", str(self))
        return original(self, *args, **kwargs)

    monkeypatch.setattr(Path, "unlink", travado)


def test_saida_antiga_que_nao_saiu_e_apagada_na_rodada_seguinte_que_pula(
    tmp_path: Path, caplog, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    lake_dir = tmp_path / "lake"
    _versao(raw, "20250101", {"Cursos": 40, "Programas": 35})
    LakeConverter().convert(tmp_path / "raw", lake_dir)
    _versao(raw, "20250301", {"Cursos": 40})

    with monkeypatch.context() as m:
        _travar(m, "__programas")
        with caplog.at_level(logging.WARNING, logger="inep_fetcher.lake"):
            res = LakeConverter().convert(tmp_path / "raw", lake_dir)
        assert res.errors == []
        assert _nomes(lake_dir) == [".parquet", "__programas.parquet"]
        assert _avisos(caplog, "não consegui apagar")

    # destravado: a planilha atual está em dia (rodada que só pula) e mesmo assim
    # a varredura de rodapés tira a saída antiga
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)
    assert (res.converted, res.errors) == (0, [])
    assert _nomes(lake_dir) == [".parquet"]


def test_zip_com_saida_antiga_que_nao_saiu_limpa_ao_pular(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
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
    with monkeypatch.context() as m:
        _travar(m, "__b")
        LakeConverter().convert(tmp_path / "raw", lake_dir)
    base = lake_dir / "inep" / "taxas-transicao" / "ano=2021"
    assert len(list(base.glob("*.parquet"))) == 2

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert (res.converted, res.errors) == (0, [])
    assert [p.name for p in base.glob("*.parquet")] == [
        "taxas-transicao-tx-2021__a.parquet"
    ]


def test_varredura_ao_pular_so_le_rodape_e_nao_trava_sem_candidato(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    lake_dir = tmp_path / "lake"
    _versao(raw, "20250101", {"Cursos": 40, "Programas": 35})
    LakeConverter().convert(tmp_path / "raw", lake_dir)

    travas: list[Path] = []
    original = lake.dataset_lock

    def espia(dataset_dir, **kwargs):
        travas.append(dataset_dir)
        return original(dataset_dir, **kwargs)

    remendar(monkeypatch, "dataset_lock", espia)
    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert (res.converted, res.skipped, res.errors) == (0, 2, [])
    assert travas == []  # sem saída antiga, ninguém pega a trava do dataset


# ------------------------------------- órfão de conversor mais velho, ao pular


def _zip_com_md5(raw: Path) -> None:
    raw.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(raw / "taxas-transicao-tx-2021@20250101.zip", "w") as zf:
        zf.writestr("TX/a.csv", "uf;taxa\nSP;1,5\nRJ;2,5\n")
        zf.writestr("TX/md5_a.txt", "hash;nome\n1;a.csv\n")


def _gravado_pelo_conversor_velho(
    monkeypatch: pytest.MonkeyPatch,
    raw: Path,
    lake_dir: Path,
    tag: str | None = None,
) -> Path:
    """Lake como o de um conversor que ainda lia ``md5_*.txt`` como dado.

    ``tag``: o ``quantilica.converter`` que ele gravou (``None``: o de agora).
    """
    _zip_com_md5(raw)
    with monkeypatch.context() as m:
        remendar(m, "_is_lock_or_checksum", lambda _path: False)
        if tag is not None:
            remendar(m, "_converter_tag", lambda: tag)
        res = LakeConverter().convert(raw.parent.parent, lake_dir)
    assert res.errors == []
    base = lake_dir / "inep" / "taxas-transicao" / "ano=2021"
    assert sorted(p.name for p in base.glob("*.parquet")) == [
        "taxas-transicao-tx-2021__a.parquet",
        "taxas-transicao-tx-2021__md5_a.parquet",
    ]
    return base


def _nomes_do_zip(base: Path) -> list[str]:
    return sorted(p.name for p in base.glob("*.parquet"))


def test_rodape_sem_revisao_reabre_e_varre_o_orfao(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    base = _gravado_pelo_conversor_velho(
        monkeypatch, raw, tmp_path / "lake", tag="inep-fetcher 0.11.0"
    )

    # o mesmo ZIP, sem ``force``: o rodapé declara o ``md5_a`` e o pulo o manteria
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert res.errors == []
    assert _nomes_do_zip(base) == ["taxas-transicao-tx-2021__a.parquet"]
    # regravado com a revisão de agora: a rodada seguinte pula sem reabrir
    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
    assert (res.converted, res.skipped, res.errors) == (0, 1, [])


def test_revisao_menor_reabre_e_varre_e_a_seguinte_pula(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    base = _gravado_pelo_conversor_velho(monkeypatch, raw, tmp_path / "lake")

    with monkeypatch.context() as m:
        remendar(m, "CONVERSAO_REVISAO", lake.CONVERSAO_REVISAO + 1)
        res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
        assert res.errors == []
        assert _nomes_do_zip(base) == ["taxas-transicao-tx-2021__a.parquet"]
        meta = pq.read_metadata(base / "taxas-transicao-tx-2021__a.parquet").metadata
        assert (
            f"conversao={lake.CONVERSAO_REVISAO}"
            in meta[b"quantilica.converter"].decode()
        )
        res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
        assert (res.converted, res.skipped, res.errors) == (0, 1, [])


def test_mesma_revisao_pula_mesmo_com_outra_versao_do_pacote(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    base = _gravado_pelo_conversor_velho(monkeypatch, raw, tmp_path / "lake")

    for versao in ("0.11.3", "0.12.0", "1.0.0"):  # correção, minor e major
        with monkeypatch.context() as m:
            remendar(m, "__version__", versao)
            res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")
        # mesma revisão: o pulo vale e o órfão fica até a revisão subir
        assert (res.converted, res.skipped, res.errors) == (0, 2, [])
        assert len(list(base.glob("*.parquet"))) == 2


def test_rodape_de_revisao_mais_nova_nao_reabre(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    base = _gravado_pelo_conversor_velho(
        monkeypatch, raw, tmp_path / "lake", tag="inep-fetcher 9.0.0 conversao=99"
    )

    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert (res.converted, res.skipped, res.errors) == (0, 2, [])
    assert len(list(base.glob("*.parquet"))) == 2


def test_parquet_sem_chave_que_cita_a_origem_nao_forca_regravacao(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Sem ``quantilica.file_key`` o ``stale`` não o varre: reabrir não resolveria."""
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    base = _gravado_pelo_conversor_velho(monkeypatch, raw, tmp_path / "lake")
    tabela = pq.read_table(base / "taxas-transicao-tx-2021__md5_a.parquet")
    meta = {
        k: v
        for k, v in (tabela.schema.metadata or {}).items()
        if k != lake.META_FILE_KEY.encode()
    }
    meta[b"quantilica.converter"] = b"inep-fetcher 0.11.0"
    pq.write_table(tabela.replace_schema_metadata(meta), base / "avulso.parquet")
    # os Parquets do ZIP são da revisão de agora; só o avulso, sem chave, é "velho"

    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert (res.converted, res.skipped, res.errors) == (0, 2, [])
    assert (base / "avulso.parquet").exists()


def test_oserror_ao_ler_rodape_e_erro_do_arquivo_e_nao_aborta(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw" / "indicadores" / "taxas-transicao"
    _gravado_pelo_conversor_velho(monkeypatch, raw, tmp_path / "lake")
    with zipfile.ZipFile(raw / "taxas-transicao-tx-2020@20250101.zip", "w") as zf:
        zf.writestr("TX/a.csv", "uf;taxa\nSP;1,5\nRJ;2,5\n")

    original = lake._Sweeper.written_by_older

    def falha(self, directory: Path, origin: Path) -> bool:
        if "2021" in origin.name:
            raise OSError(5, "erro de E/S", str(directory))
        return original(self, directory, origin)

    monkeypatch.setattr(lake._Sweeper, "written_by_older", falha)

    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert len(res.errors) == 1
    assert res.errors[0].startswith("taxas-transicao-tx-2021@20250101.zip")
    assert res.converted == 1  # o ZIP de 2020 foi convertido
