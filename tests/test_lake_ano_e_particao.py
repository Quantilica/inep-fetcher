"""Ano de referência e profundidade de partição no lake.

Os nomes vêm do bruto real do INEP; o conteúdo é sintético e mínimo.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

import polars as pl
import pytest
from quantilica.analytics.lake import check_dataset
from quantilica.core.lake import DatasetDescriptor

from inep_fetcher import lake
from inep_fetcher.catalog import GROUPS
from inep_fetcher.lake import (
    DATASETS_SEM_ANO,
    LakeConverter,
    resolve_dataset,
    resolve_year,
)
from inep_fetcher.storage import DataRepository

QUALIDADE = "indicadores/qualidade-educacao-superior"
PREFIXO = "indicadores-qualidade-educacao-superior-"
CSV = "co_ies;cpc\n1;2,5\n2;3,1\n"


def _year(rel: str) -> int | None:
    return resolve_year(Path("/raw/inep") / rel)


# -------------------------------------------------------------- ano pelo nome


@pytest.mark.parametrize(
    ("nome", "ano"),
    [
        # sem hífen antes do ano: era o que deixava o arquivo sem partição
        ("cpc2013-atualizado-em-27112017@20200217.csv", 2013),
        ("cpc2014-atualizado-em-04122017-2@20171204.xlsx", 2014),
        ("portal-cpc-edicao2018@20200217.csv", 2018),
        ("portal-igc-edicao2018@20210503.xlsx", 2018),
        # o ano colado em letras vem antes da data de publicação: era 2017
        ("resultado-enade2016-portal-06-09-2017@20200217.csv", 2016),
        ("resultado-idd2016-portal-06-09-2017-2@20171010.xlsx", 2016),
        # a data de publicação depois do ano não conta
        ("2008-enade-cpc-decomposto-23-05-2011-2@20110523.xls", 2008),
        ("conceito-enade-2006-29-03-2018@20200217.csv", 2006),
        ("cpc-2012-site-2014-03-14@20200217.csv", 2012),
        ("igc-2008-03-04-2018@20180403.xlsx", 2008),
        ("tabela-igc-2010-16-10-2012@20121019.xls", 2010),
        ("tabela-igc-2012-30012014@20140226.xls", 2012),
        ("igc-2013-09022015@20150210.xlsx", 2013),
        # intervalo: o ano de início, como sempre
        ("indicadores-fluxo-brasil-2010-2024@20250101.zip", 2010),
        ("tx-transicao-municipios-2007-2008@20250101.zip", 2007),
        # o carimbo @AAAAMMDD nunca é o ano
        ("cpc-2022@20250708.xlsx", 2022),
        ("enade-microdados_2022@20240820.rar", 2022),
        ("microdados_2023@20240820T101010.zip", 2023),
    ],
)
def test_ano_pelo_nome(nome: str, ano: int) -> None:
    assert _year(f"{QUALIDADE}/{PREFIXO}{nome}") == ano


def test_data_antes_do_ano_nao_e_o_ano() -> None:
    # nome hipotético: a data vem primeiro, mas só a segunda é ano de referência
    assert _year(f"{QUALIDADE}/x-23-05-2011-cpc-2008@20200101.csv") == 2008
    # só datas: vale a primeira, como num nome sem outra pista
    assert _year(f"{QUALIDADE}/x-2008-03-04-2018@20200101.csv") == 2008


@pytest.mark.parametrize(
    "nome",
    [
        "x@2024-v2.csv",  # carimbo que não é só dígitos
        "x@2024.csv",
        "x@2024-01-02.csv",
        "x@2024_rev.xlsx",
        "x@2024",
    ],
)
def test_carimbo_apos_arroba_nunca_e_ano(nome: str) -> None:
    assert _year(f"{QUALIDADE}/{nome}") is None
    # o ano do nome vence o do carimbo
    assert _year(f"{QUALIDADE}/x-2019{nome[1:]}") == 2019


def test_numero_maior_que_ano_nao_e_ano() -> None:
    assert _year(f"{QUALIDADE}/x-20240820@20200101.csv") is None
    assert _year(f"{QUALIDADE}/x-12023@20200101.csv") is None


def test_ano_pela_pasta_e_depois_pelo_catalogo() -> None:
    assert resolve_year(Path("/raw/inep/enem/2019/dados@20200101.csv")) == 2019
    # sem ano no nome, o rótulo de período do catálogo (primeiro ano do intervalo)
    assert _year(
        f"{QUALIDADE}/{PREFIXO}conceito-enade-licenciaturas@20260526.xlsx"
    ) == (2025)
    nome = "nivel-socioeconomico-indicador-inse-por-escola@20150902.zip"
    assert _year(f"indicadores/nivel-socioeconomico/{nome}") == 2011
    # a chave do catálogo não depende de caixa nem de separador
    for nome in (
        "Nivel_Socioeconomico_Indicador_INSE_por_Escola@20150902.zip",
        "nivel socioeconomico indicador inse por escola@20150902.zip",
    ):
        assert _year(f"indicadores/nivel-socioeconomico/{nome}") == 2011
    # fora do catálogo e sem pista: nenhum ano (o conversor reclama, não adivinha)
    assert _year(f"{QUALIDADE}/{PREFIXO}tabela-nova@20260101.xlsx") is None
    assert _year("indicadores/financeiros/investimento-pib-direto@20240911.zip") is None


def test_todo_arquivo_do_catalogo_tem_ano(tmp_path: Path) -> None:
    """Edição nova no catálogo que o conversor não saiba datar quebra aqui."""
    repo = DataRepository(tmp_path)
    sem_ano: list[str] = []
    divergentes: list[str] = []
    for info in GROUPS.values():
        for entry in info["entries"]:
            path = repo.path_for_entry(entry)
            dataset = resolve_dataset(path)
            assert dataset is not None, path.name
            if dataset in DATASETS_SEM_ANO:
                continue
            ano = resolve_year(path)
            if ano is None:
                sem_ano.append(path.name)
                continue
            rotulo = lake._CATALOG_LABEL.search(entry["name"])
            if rotulo and int(rotulo["ano"]) != ano:
                divergentes.append(f"{path.name}: nome {ano}, catálogo {rotulo['ano']}")
    assert not sem_ano
    assert not divergentes


def test_datasets_sem_ano_sao_os_estaticos_do_catalogo() -> None:
    for chave in ("indicadores_financeiros_educacionais", "enem_por_escola"):
        for entry in GROUPS[chave]["entries"]:
            assert entry["year"] is None
    assert {"financeiros", "enem-por-escola"} == set(DATASETS_SEM_ANO)


# ------------------------------------------------------------ dataset pelo nome


def test_dataset_pelo_prefixo_vale_o_mais_longo() -> None:
    assert resolve_dataset(Path("/raw/enade-licenciaturas_2025@20260101.zip")) == (
        "enade-licenciaturas"
    )
    assert resolve_dataset(Path("/raw/enade-microdados_2022@20240820.rar")) == "enade"
    assert resolve_dataset(Path("/raw/enem_por_escola@20220517.zip")) == (
        "enem-por-escola"
    )
    assert resolve_dataset(Path("/raw/enem2023.csv")) == "enem"
    assert resolve_dataset(Path("/raw/analise-geral@20260101.csv")) is None


# ------------------------------------------------------------ conversão ponta a ponta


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


def test_qualidade_nomes_sem_hifen_ficam_na_particao_do_ano(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _csv(raw, f"{PREFIXO}cpc2013-atualizado-em-27112017@20200217.csv")
    _xlsx(raw, f"{PREFIXO}cpc2014-atualizado-em-04122017-2@20171204.xlsx")
    _xlsx(raw, f"{PREFIXO}portal-cpc-edicao2018-2@20210430.xlsx")
    _xlsx(raw, f"{PREFIXO}conceito-enade-licenciaturas@20260526.xlsx")
    _csv(raw, f"{PREFIXO}resultado-enade2016-portal-06-09-2017@20200217.csv")
    _csv(raw, f"{PREFIXO}resultado-cpc-2017@20200217.csv")
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert not res.errors
    assert res.converted == 6
    assert _rel_parquets(lake_dir, "qualidade-educacao-superior") == [
        f"ano=2013/{PREFIXO}cpc2013-atualizado-em-27112017.parquet",
        f"ano=2014/{PREFIXO}cpc2014-atualizado-em-04122017-2.parquet",
        f"ano=2016/{PREFIXO}resultado-enade2016-portal-06-09-2017.parquet",
        f"ano=2017/{PREFIXO}resultado-cpc-2017.parquet",
        f"ano=2018/{PREFIXO}portal-cpc-edicao2018-2.parquet",
        f"ano=2025/{PREFIXO}conceito-enade-licenciaturas.parquet",
    ]
    dataset_dir = lake_dir / "inep" / "qualidade-educacao-superior"
    assert DatasetDescriptor.load(dataset_dir).partition_keys == ["ano"]
    assert not check_dataset(dataset_dir)


def test_arquivo_sem_ano_em_dataset_particionado_e_erro_e_nao_outra_profundidade(
    tmp_path: Path,
) -> None:
    raw = tmp_path / "raw" / QUALIDADE
    _csv(raw, f"{PREFIXO}cpc-2022@20250708.csv")
    _csv(raw, f"{PREFIXO}tabela-nova-sem-pista@20260101.csv")
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert res.converted == 1
    assert len(res.errors) == 1
    assert "tabela-nova-sem-pista" in res.errors[0]
    assert "ano não identificado" in res.errors[0]
    assert _rel_parquets(lake_dir, "qualidade-educacao-superior") == [
        f"ano=2022/{PREFIXO}cpc-2022.parquet"
    ]
    descritor = lake_dir / "inep" / "qualidade-educacao-superior"
    assert DatasetDescriptor.load(descritor).partition_keys == ["ano"]


def test_dataset_estatico_nunca_leva_ano(tmp_path: Path) -> None:
    raw = tmp_path / "raw" / "indicadores" / "financeiros"
    pref = "indicadores-financeiros-educacionais-"
    _csv(raw, f"{pref}investimento-pib-direto@20240911.csv")
    # mesmo com um ano no nome, o dataset segue sem partição (uma só profundidade)
    _csv(raw, f"{pref}variacao-investimento-2024@20240911.csv")
    lake_dir = tmp_path / "lake"

    res = LakeConverter().convert(tmp_path / "raw", lake_dir)

    assert not res.errors
    assert _rel_parquets(lake_dir, "financeiros") == [
        f"{pref}investimento-pib-direto.parquet",
        f"{pref}variacao-investimento-2024.parquet",
    ]
    assert (
        DatasetDescriptor.load(lake_dir / "inep" / "financeiros").partition_keys == []
    )


# ------------------------------------------- coluna ``ANO`` e a partição ``ano=``


def test_coluna_ano_igual_a_particao_sai_do_parquet_e_diferente_vira_ano_dado(
    tmp_path: Path,
) -> None:
    """Os CSV de 1996 a 2006 do Censo Escolar têm a coluna ``ANO``. Igual à partição
    em todas as linhas, o valor já está em ``ano=``: a coluna não se repete. Se ao
    menos uma linha difere, o valor é do dado e vai para ``ano_dado``."""
    igual = "MASCARA;ANO;UF\n1;1996;11\n2;1996;12\n".encode("latin-1")
    difere = "MASCARA;ANO;UF\n1;1996;11\n2;1995;12\n".encode("latin-1")
    raw = tmp_path / "raw" / "censo-escolar"
    raw.mkdir(parents=True)
    with zipfile.ZipFile(raw / "censo-escolar-microdados_1996@20220331.zip", "w") as z:
        z.writestr("Dados/CENSOESC_1996.CSV", igual)
        z.writestr("Dados/EM8_1996.CSV", difere)

    res = LakeConverter().convert(tmp_path / "raw", tmp_path / "lake")

    assert res.errors == []
    root = tmp_path / "lake" / "inep" / "censo-escolar" / "ano=1996"
    (censoesc,) = root.glob("*censoesc_1996.parquet")
    (em8,) = root.glob("*em8_1996.parquet")
    assert pl.read_parquet(censoesc, hive_partitioning=False).columns == [
        "mascara",
        "uf",
    ]
    dados = pl.read_parquet(em8, hive_partitioning=False)
    assert dados.columns == ["mascara", "ano_dado", "uf"]
    assert dados["ano_dado"].to_list() == ["1996", "1995"]
