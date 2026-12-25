"""Tests for inep_fetcher.catalog."""

import datetime as dt
import logging

import pytest

from inep_fetcher import catalog
from inep_fetcher.catalog import (
    ALL_GROUP_KEYS,
    GROUPS,
    INDICADORES_GROUP_KEYS,
    edicoes_possivelmente_novas,
    expand_group,
    list_datasets,
    resolve_group,
)

_EXPECTED_MICRODADOS_GROUPS = {
    "enem",
    "competencias_redacao_enem",
    "censo_escolar",
    "censo_educacao_superior",
    "saeb",
    "enade",
    "ana",
    "encceja",
    "censo_magisterio",
    "enade_licenciaturas",
    "enamed",
    "pnd",
    "pnera",
    "pesquisa_discriminacao",
    "idd",
    "enem_por_escola",
    "talis",
}

_EXPECTED_INDICADORES_GROUPS = {
    "adequacao_formacao_docente",
    "complexidade_gestao_escola",
    "esforco_docente",
    "indicadores_fluxo_educacao_superior",
    "indicadores_qualidade_educacao_superior",
    "indicadores_trajetoria_educacao_superior",
    "indicadores_financeiros_educacionais",
    "media_alunos_por_turma",
    "media_horas_aula_diaria",
    "nivel_socioeconomico",
    "docentes_curso_superior",
    "docentes_pos_graduacao",
    "regularidade_corpo_docente",
    "remuneracao_docentes",
    "taxas_distorcao_idade_serie",
    "taxas_nao_resposta",
    "taxas_rendimento_escolar",
    "taxas_transicao",
}

_EXPECTED_GROUPS = _EXPECTED_MICRODADOS_GROUPS | _EXPECTED_INDICADORES_GROUPS

_SINGLE_EDITION_GROUPS = {
    "censo_magisterio",
    "pnd",
    "pnera",
    "pesquisa_discriminacao",
}


def test_all_35_groups_present():
    assert set(GROUPS) == _EXPECTED_GROUPS
    assert set(ALL_GROUP_KEYS) == _EXPECTED_GROUPS
    assert len(GROUPS) == 35


def test_indicadores_group_keys_match_expected():
    assert set(INDICADORES_GROUP_KEYS) == _EXPECTED_INDICADORES_GROUPS
    assert len(INDICADORES_GROUP_KEYS) == 18


def test_each_group_has_name_and_entries():
    for key, info in GROUPS.items():
        assert info["name"], f"Group {key!r} missing name"
        assert len(info["entries"]) > 0, f"Group {key!r} has no entries"


def test_entry_fields_complete():
    required = {
        "id",
        "base_id",
        "name",
        "url",
        "ext",
        "group",
        "source",
        "year",
        "semester",
        "month",
    }
    for entry in list_datasets():
        missing = required - entry.keys()
        assert not missing, f"Entry {entry['id']!r} missing fields: {missing}"


def test_entry_urls_start_with_https():
    for entry in list_datasets():
        assert entry["url"].startswith("https://"), (
            f"Entry {entry['id']!r} has non-https URL: {entry['url']}"
        )


def test_entry_urls_have_no_raw_spaces_or_accents():
    for entry in list_datasets():
        for ch in entry["url"]:
            assert ch.isascii(), (
                f"Entry {entry['id']!r} has a non-ASCII char in URL: {entry['url']}"
            )
        assert " " not in entry["url"], f"Entry {entry['id']!r} has a raw space"


def test_no_duplicate_ids():
    all_entries = list_datasets()
    ids = [e["id"] for e in all_entries]
    assert len(ids) == len(set(ids)), "Duplicate entry IDs found"


def test_no_duplicate_urls_within_group():
    for group_id, info in GROUPS.items():
        urls = [e["url"] for e in info["entries"]]
        assert len(urls) == len(set(urls)), f"Duplicate URLs in group {group_id!r}"


def test_semester_and_month_always_none():
    """INEP não tem séries semestrais/mensais — todos os campos devem ser None."""
    for entry in list_datasets():
        assert entry["semester"] is None
        assert entry["month"] is None


def test_total_dataset_count():
    """Contagem exata confirmada durante a implementação (regressão).

    168 = microdados (17 grupos, com o ENADE 2004-2009 e 2025, o IDD 2014-2019, o
    SAEB 2025, o ENADE das licenciaturas 2024, o ENAMED 2026, o Encceja exterior 2024
    e 2025 e as competências da redação do ENEM 2019-2024) +
    657 = indicadores educacionais (18 grupos). O ENEM, o Censo Escolar e o Censo da
    Educação Superior crescem um por ano cada (o catálogo vai até o ano corrente;
    168 vale para 2025).
    """
    extra_anual = 3 * (dt.date.today().year - 2025)
    assert len(list_datasets()) == 168 + extra_anual + 659
    assert len(list_datasets()) == 827 + extra_anual


# ---------------------------------------------------------------------------
# ENEM / Censo Escolar / Censo Educação Superior (grupos "limpos")
# ---------------------------------------------------------------------------


def test_enem_covers_1998_to_current_year_with_no_exceptions():
    # O catálogo do ENEM vai até o ano corrente (ver test_catalog_enem.py).
    entries = GROUPS["enem"]["entries"]
    ano = dt.date.today().year
    assert len(entries) == ano - 1998 + 1
    years = {e["year"] for e in entries}
    assert years == set(range(1998, ano + 1))
    for e in entries:
        assert (
            e["url"]
            == f"https://download.inep.gov.br/microdados/microdados_enem_{e['year']}.zip"
        )
        assert e["ext"] == "zip"


def test_censo_escolar_2025_has_trailing_underscore():
    entry = next(e for e in GROUPS["censo_escolar"]["entries"] if e["year"] == 2025)
    assert entry["url"].endswith("microdados_censo_escolar_2025_.zip")


def test_censo_escolar_other_years_have_no_trailing_underscore():
    for e in GROUPS["censo_escolar"]["entries"]:
        if e["year"] != 2025:
            assert not e["url"].endswith("_.zip")


def test_censo_educacao_superior_covers_1995_to_current_year():
    years = {e["year"] for e in GROUPS["censo_educacao_superior"]["entries"]}
    assert years == set(range(1995, dt.date.today().year + 1))


def test_censo_educacao_superior_2025_url_sem_da():
    entry = next(
        e for e in GROUPS["censo_educacao_superior"]["entries"] if e["year"] == 2025
    )
    assert entry["url"].endswith("/microdados_censo_educacao_superior_2025.zip")


def test_censo_educacao_superior_anos_anteriores_mantem_da():
    for e in GROUPS["censo_educacao_superior"]["entries"]:
        if e["year"] < 2025:
            assert "microdados_censo_da_educacao_superior_" in e["url"]


def test_censo_educacao_superior_candidatas_trazem_os_dois_padroes():
    from inep_fetcher.catalog_censo_superior import censo_superior_urls_candidatas

    assert [u.rsplit("/", 1)[1] for u in censo_superior_urls_candidatas(2025)] == [
        "microdados_censo_educacao_superior_2025.zip",
        "microdados_censo_da_educacao_superior_2025.zip",
    ]
    assert censo_superior_urls_candidatas(2024)[0].endswith(
        "microdados_censo_da_educacao_superior_2024.zip"
    )


# ---------------------------------------------------------------------------
# SAEB (nomenclatura irregular)
# ---------------------------------------------------------------------------


def test_saeb_2021_has_two_entries():
    entries = [e for e in GROUPS["saeb"]["entries"] if e["year"] == 2021]
    assert len(entries) == 2
    urls = {e["url"] for e in entries}
    assert any("educacao_infantil" in u for u in urls)
    assert any("ensino_fundamental_e_medio" in u for u in urls)


def test_saeb_2023_has_two_entries():
    entries = [e for e in GROUPS["saeb"]["entries"] if e["year"] == 2023]
    assert len(entries) == 2
    urls = {e["url"] for e in entries}
    assert any("educacao_infantil" in u for u in urls)
    assert any(u.endswith("microdados_saeb_2023.zip") for u in urls)


def test_saeb_2007_2009_are_uppercase_recalculado():
    for year in (2007, 2009):
        entry = next(e for e in GROUPS["saeb"]["entries"] if e["year"] == year)
        assert f"MICRODADOS_SAEB_{year}_RECALCULADO.zip" in entry["url"]


def test_saeb_early_years_use_micro_saeb_prefix():
    for year in (1995, 1997, 1999, 2001):
        entry = next(e for e in GROUPS["saeb"]["entries"] if e["year"] == year)
        assert entry["url"].endswith(f"micro_saeb{year}.zip")


def test_saeb_total_entry_count():
    assert len(GROUPS["saeb"]["entries"]) == 18


# ---------------------------------------------------------------------------
# ENADE (sufixos LGPD, sem 2020, 2022=.rar)
# ---------------------------------------------------------------------------


def test_enade_2004_2009_usam_o_sufixo_lgpd():
    """ENADE 2004–2009 estão na fonte, só com o sufixo ``_LGPD`` (o nome sem ele,
    ``microdados_enade_2004.zip``, dá 404: por isso foram tomadas por removidas)."""
    entries = {e["year"]: e for e in GROUPS["enade"]["entries"]}
    assert set(range(2004, 2010)) <= set(entries)
    assert min(entries) == 2004
    for year in range(2004, 2010):
        entry = entries[year]
        assert (
            entry["url"]
            == f"https://download.inep.gov.br/microdados/microdados_enade_{year}_LGPD.zip"
        )
        assert entry["ext"] == "zip"
        assert entry["id"] == f"enade-microdados-{year}"
        assert entry["base_id"] == "enade-microdados"
        assert entry["name"] == f"ENADE Microdados — {year}"


def test_enade_has_no_2020_entry():
    years = {e["year"] for e in GROUPS["enade"]["entries"]}
    assert 2020 not in years


def test_enade_2025_bacharelado_cst():
    """O Enade 2025 de bacharelados e CST tem o nome ``bacharelado_CST`` no
    arquivo, sem sufixo ``_LGPD``; as licenciaturas de 2025 ficam em outro grupo."""
    entry = next(e for e in GROUPS["enade"]["entries"] if e["year"] == 2025)
    assert (
        entry["url"]
        == "https://download.inep.gov.br/microdados/microdados_enade_bacharelado_CST_2025.zip"
    )
    assert entry["ext"] == "zip"
    assert entry["id"] == "enade-microdados-2025"
    assert entry["base_id"] == "enade-microdados"
    assert entry["name"] == "ENADE Microdados — 2025"
    assert entry["group"] == "enade"
    lic = GROUPS["enade_licenciaturas"]["entries"]
    assert [e["year"] for e in lic] == [2024, 2025]
    assert all("licenciaturas" in e["url"] for e in lic)
    assert 2024 not in {e["year"] for e in GROUPS["enade"]["entries"]}


def test_enade_2022_is_rar():
    entry = next(e for e in GROUPS["enade"]["entries"] if e["year"] == 2022)
    assert entry["ext"] == "rar"
    assert entry["url"].endswith(".rar")


def test_enade_only_2022_is_rar():
    # (a PND 2025 também é .rar, mas é de outro grupo)
    for e in GROUPS["enade"]["entries"]:
        if e["year"] != 2022:
            assert e["ext"] == "zip"


def test_enade_lgpd_suffix_years():
    lgpd_years = {e["year"] for e in GROUPS["enade"]["entries"] if "_LGPD" in e["url"]}
    assert lgpd_years == set(range(2004, 2010)) | set(range(2012, 2020)) | {2022}


def test_enade_total_entry_count():
    """2004-2009 (6) + 2010-2019 (10) + 2021, 2022, 2023 e 2025 (4); sem 2020 e 2024."""
    assert len(GROUPS["enade"]["entries"]) == 20


# ---------------------------------------------------------------------------
# Encceja (anos não sequenciais)
# ---------------------------------------------------------------------------


def test_encceja_has_gaps_in_2015_2016_2021():
    years = {e["year"] for e in GROUPS["encceja"]["entries"]}
    assert 2015 not in years
    assert 2016 not in years
    assert 2021 not in years
    assert 2014 in years
    assert 2025 in years


def test_encceja_total_entry_count():
    assert len(GROUPS["encceja"]["entries"]) == 12


# ---------------------------------------------------------------------------
# ANA / IDD (poucas edições)
# ---------------------------------------------------------------------------


def test_ana_has_exactly_2014_and_2016():
    years = {e["year"] for e in GROUPS["ana"]["entries"]}
    assert years == {2014, 2016}


def test_idd_has_2014_2019_and_2021_2023():
    years = {e["year"] for e in GROUPS["idd"]["entries"]}
    assert years == set(range(2014, 2020)) | {2021, 2022, 2023}


def test_idd_2014_2019_sao_7z():
    """As edições de 2014 a 2019 são ``.7z`` (``.zip`` dá 404); as de 2021 a 2023,
    ``.zip`` (a de 2022 é um RAR5 com essa extensão)."""
    for e in GROUPS["idd"]["entries"]:
        ext = "7z" if e["year"] <= 2019 else "zip"
        assert e["ext"] == ext
        assert (
            e["url"]
            == f"https://download.inep.gov.br/microdados/microdados_IDD_{e['year']}.{ext}"
        )
        assert e["id"] == f"idd-microdados-{e['year']}"
        assert e["name"] == f"IDD {e['year']}"


def test_idd_url_uses_uppercase_idd():
    for e in GROUPS["idd"]["entries"]:
        assert "microdados_IDD_" in e["url"]


# ---------------------------------------------------------------------------
# ENEM por Escola / TALIS (path aninhado)
# ---------------------------------------------------------------------------


def test_enem_por_escola_is_single_aggregate_entry():
    entries = GROUPS["enem_por_escola"]["entries"]
    assert len(entries) == 1
    assert entries[0]["year"] is None
    assert "2005_a_2015" in entries[0]["url"]


def test_talis_has_two_editions_with_different_url_patterns():
    entries = GROUPS["talis"]["entries"]
    assert len(entries) == 2
    years = {e["year"] for e in entries}
    assert years == {2018, 2024}
    entry_2024 = next(e for e in entries if e["year"] == 2024)
    assert "microdados_do_brasil_na_talis_2024_v2" in entry_2024["url"]


def test_talis_2018_e_rar():
    """A página da fonte linka ``microdados_talis_2018.zip`` (404); o arquivo
    publicado é ``microdados_talis_2018.rar``."""
    entry = next(e for e in GROUPS["talis"]["entries"] if e["year"] == 2018)
    assert (
        entry["url"]
        == "https://download.inep.gov.br/microdados/talis/microdados_talis_2018.rar"
    )
    assert entry["ext"] == "rar"


# ---------------------------------------------------------------------------
# Grupos de edição única
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("group_id", sorted(_SINGLE_EDITION_GROUPS))
def test_single_edition_groups_have_exactly_one_entry(group_id):
    assert len(GROUPS[group_id]["entries"]) == 1


# ---------------------------------------------------------------------------
# resolve_group / expand_group / list_datasets
# ---------------------------------------------------------------------------


def test_resolve_canonical_keys():
    for key in ALL_GROUP_KEYS:
        assert resolve_group(key) == key


def test_resolve_unknown_returns_none():
    assert resolve_group("nonexistent") is None


def test_resolve_aliases():
    assert resolve_group("censo") == "censo_escolar"
    assert resolve_group("censo-superior") == "censo_educacao_superior"
    assert resolve_group("magisterio") == "censo_magisterio"
    assert resolve_group("licenciaturas") == "enade_licenciaturas"
    assert resolve_group("discriminacao") == "pesquisa_discriminacao"
    assert resolve_group("docente") == "pnd"


def test_expand_group_unknown_returns_empty():
    assert expand_group("nonexistent") == []


def test_expand_group_single_group_is_singleton_list():
    assert expand_group("enem") == ["enem"]


def test_list_datasets_all():
    all_entries = list_datasets()
    assert len(all_entries) > 0
    groups_present = {e["group"] for e in all_entries}
    assert groups_present == set(ALL_GROUP_KEYS)


def test_list_datasets_filtered():
    entries = list_datasets("ana")
    assert all(e["group"] == "ana" for e in entries)
    assert len(entries) == 2

    via_alias = list_datasets("censo")
    assert via_alias == list_datasets("censo_escolar")


def test_list_datasets_unknown_group_raises():
    with pytest.raises(ValueError, match="Unknown group"):
        list_datasets("bogus")


# ---------------------------------------------------------------------------
# Aviso de edição nova possivelmente não catalogada
# ---------------------------------------------------------------------------


@pytest.fixture
def grupos_anuais_fixos(monkeypatch):
    """Catálogo fixo (último ano por grupo anual), independente do real."""
    anos = {"enem": 2025, "censo_escolar": 2025, "censo_educacao_superior": 2024}
    monkeypatch.setattr(
        catalog,
        "GROUPS",
        {
            g: {"name": g, "entries": [{"year": a - 1}, {"year": a}]}
            for g, a in anos.items()
        },
    )


def test_edicao_em_dia_nao_avisa(grupos_anuais_fixos):
    # Nov/2026: ENEM e Censo Escolar vão até 2025; o Superior (2024) só é cobrado
    # a partir de dezembro.
    assert edicoes_possivelmente_novas(dt.date(2026, 11, 28)) == []


def test_edicao_atrasada_depois_do_mes_de_corte_avisa(grupos_anuais_fixos):
    assert edicoes_possivelmente_novas(dt.date(2026, 12, 1)) == [
        ("censo_educacao_superior", 2024, 2025)
    ]
    # Um ano depois, sem ninguém atualizar o catálogo: os três grupos anuais.
    assert [g for g, _, _ in edicoes_possivelmente_novas(dt.date(2027, 12, 1))] == [
        "enem",
        "censo_escolar",
        "censo_educacao_superior",
    ]


def test_antes_do_mes_de_corte_cobra_so_o_ano_anterior_ao_anterior(grupos_anuais_fixos):
    # Em março/2027 a edição 2026 ainda não é esperada, a de 2025 sim.
    assert edicoes_possivelmente_novas(dt.date(2027, 3, 1)) == [
        ("censo_educacao_superior", 2024, 2025)
    ]
    # Em junho/2026 ENEM e Censo Escolar 2025 são esperados (e estão); o Superior
    # só é cobrado em 2024.
    assert edicoes_possivelmente_novas(dt.date(2026, 6, 1)) == []


def test_list_datasets_avisa_uma_vez_por_execucao(monkeypatch, caplog):
    monkeypatch.setattr(catalog, "_aviso_edicao_emitido", False)
    monkeypatch.setattr(
        catalog,
        "edicoes_possivelmente_novas",
        lambda hoje=None: [("enem", 2025, 2026)],
    )
    with caplog.at_level(logging.WARNING, logger="inep_fetcher.catalog"):
        list_datasets("ana")
        list_datasets("enem")
    avisos = [r for r in caplog.records if "edição nova não catalogada" in r.message]
    assert len(avisos) == 1
    assert "'enem'" in avisos[0].message
    assert "2025" in avisos[0].message and "2026" in avisos[0].message


# ---------------------------------------------------------------------------
# Indicadores Educacionais (18 grupos derivados — descoberta via fragmento
# AJAX por ano, não da página estática; ver catalog_indicadores.py)
# ---------------------------------------------------------------------------


def test_indicadores_macro_alias_expands_to_18_groups():
    expanded = expand_group("indicadores_educacionais")
    assert set(expanded) == _EXPECTED_INDICADORES_GROUPS


def test_indicadores_macro_alias_datasets_count():
    entries = [
        e for g in expand_group("indicadores_educacionais") for e in list_datasets(g)
    ]
    assert len(entries) == 659


def test_indicadores_entries_have_year_none():
    """O nome público do arquivo já embute o período (ano único ou
    intervalo, varia por indicador) — year fica None para não duplicar/
    ambiguar; o período vive em `name`/`base_id`."""
    entries = [e for g in INDICADORES_GROUP_KEYS for e in list_datasets(g)]
    assert all(e["year"] is None for e in entries)


def test_indicadores_source_is_distinct_from_microdados():
    entries = [e for g in INDICADORES_GROUP_KEYS for e in list_datasets(g)]
    assert all(e["source"] == "inep-indicadores-educacionais" for e in entries)
    microdados_entries = [
        e for g in _EXPECTED_MICRODADOS_GROUPS for e in list_datasets(g)
    ]
    assert all(e["source"] == "inep-microdados" for e in microdados_entries)


def test_taxas_rendimento_escolar_has_3_files_for_2025():
    entries = [
        e for e in list_datasets("taxas_rendimento_escolar") if "2025" in e["url"]
    ]
    assert len(entries) == 3
    levels = {e["url"].rsplit("/", 1)[-1] for e in entries}
    assert levels == {
        "tx_rend_brasil_regioes_ufs_2025.zip",
        "tx_rend_escolas_2025.zip",
        "tx_rend_municipios_2025.zip",
    }


def test_taxas_nao_resposta_has_no_spurious_2010_duplicate():
    """Achado da coleta: a aba "2010" de taxas-de-nao-resposta no site do
    INEP na verdade serve os MESMOS arquivos de 2011 (bug do próprio site,
    confirmado por re-fetch) — removido do catálogo para não duplicar dados
    de 2011 sob um rótulo de ano incorreto."""
    urls = {e["url"] for e in list_datasets("taxas_nao_resposta")}
    assert not any("/2010/" in u for u in urls)
    assert any("2011" in u for u in urls)


def test_nivel_socioeconomico_has_4_files_per_year():
    entries = [e for e in list_datasets("nivel_socioeconomico") if "2023" in e["url"]]
    assert len(entries) == 4


def test_indicadores_financeiros_is_static_without_year_in_filename():
    """Os 10 arquivos de indicadores financeiros não têm aba por ano — são
    séries históricas completas em um único arquivo cada."""
    entries = list_datasets("indicadores_financeiros_educacionais")
    assert len(entries) == 10
    for e in entries:
        assert e["year"] is None


def test_indicadores_urls_start_with_https():
    entries = [e for g in INDICADORES_GROUP_KEYS for e in list_datasets(g)]
    for e in entries:
        assert e["url"].startswith("https://download.inep.gov.br/")


def test_indicadores_no_duplicate_ids_globally():
    """Os ids dos 18 grupos de indicadores não colidem entre si nem com os
    17 grupos de microdados."""
    all_entries = list_datasets()
    ids = [e["id"] for e in all_entries]
    assert len(ids) == len(set(ids))


def test_indicadores_naming_era_shift_within_same_group():
    """Regressão do achado principal: dentro de um MESMO indicador, a
    nomenclatura muda de era (prefixo maiúsculo compacto nos anos recentes
    vs. nome descritivo em português com subdiretório extra nos anos
    antigos) — não existe fórmula única por range()."""
    urls = [e["url"] for e in list_datasets("media_horas_aula_diaria")]
    recent = [u for u in urls if "/2025/HAD_2025" in u]
    old = [u for u in urls if "media_hora_aula_diaria/2010" in u]
    assert recent, "formato recente (HAD_2025_*) não encontrado"
    assert old, "formato antigo (media_hora_aula_diaria/2010/*) não encontrado"


def test_pnd_2025_e_rar():
    """A fonte publica ``microdados_pnd_2025.rar``; o ``.zip`` dá 404 (2026-12-09)."""
    (entry,) = GROUPS["pnd"]["entries"]
    assert (
        entry["url"]
        == "https://download.inep.gov.br/microdados/microdados_pnd_2025.rar"
    )
    assert entry["ext"] == "rar"


# ---------------------------------------------------------------------------
# Edições e arquivos que a descoberta achou na fonte em 25/12/2026
# ---------------------------------------------------------------------------

_DL = "https://download.inep.gov.br/microdados"


def test_saeb_2025_e_um_arquivo_no_padrao_normal():
    entry = next(e for e in GROUPS["saeb"]["entries"] if e["year"] == 2025)
    assert entry["url"] == f"{_DL}/microdados_saeb_2025.zip"
    assert entry["id"] == "saeb-microdados-2025"
    assert entry["base_id"] == "saeb-microdados"
    assert [e["year"] for e in GROUPS["saeb"]["entries"]].count(2025) == 1


def test_enamed_tem_as_edicoes_2025_e_2026():
    entries = GROUPS["enamed"]["entries"]
    assert [e["year"] for e in entries] == [2025, 2026]
    assert entries[1]["url"] == f"{_DL}/microdados_enamed_2026.zip"
    assert entries[1]["id"] == "enamed-microdados-2026"
    assert {e["base_id"] for e in entries} == {"enamed-microdados"}


def test_enade_licenciaturas_tem_as_edicoes_2024_e_2025():
    entries = GROUPS["enade_licenciaturas"]["entries"]
    assert [e["year"] for e in entries] == [2024, 2025]
    assert entries[0]["url"] == f"{_DL}/microdados_enade_licenciaturas_2024.zip"
    assert entries[0]["id"] == "enade-licenciaturas-microdados-2024"


def test_encceja_exterior_e_um_arquivo_a_parte_no_mesmo_grupo():
    entries = [e for e in GROUPS["encceja"]["entries"] if "exterior" in e["base_id"]]
    assert [e["year"] for e in entries] == [2024, 2025]
    assert {e["base_id"] for e in entries} == {"encceja-exterior-microdados"}
    assert entries[0]["url"] == f"{_DL}/microdados_encceja_exterior_2024.zip"
    # o nacional de 2024 e 2025 segue lá, com outro nome de arquivo
    nacionais = [
        e
        for e in GROUPS["encceja"]["entries"]
        if e["base_id"] == "encceja-microdados" and e["year"] in (2024, 2025)
    ]
    assert len(nacionais) == 2
    assert len({e["id"] for e in GROUPS["encceja"]["entries"]}) == 12


def test_competencias_redacao_enem_2019_a_2024():
    group = GROUPS["competencias_redacao_enem"]
    assert [e["year"] for e in group["entries"]] == list(range(2019, 2025))
    for e in group["entries"]:
        assert e["url"] == f"{_DL}/competencias_redacao_enem_{e['year']}.zip"
        assert e["id"] == f"competencias-redacao-enem-microdados-{e['year']}"
        assert e["base_id"] == "competencias-redacao-enem-microdados"
        assert e["group"] == "competencias_redacao_enem"
        assert e["ext"] == "zip"
    assert resolve_group("redacao") == "competencias_redacao_enem"
    # não é um grupo anual de calendário: nunca entra no aviso de edição nova
    assert "competencias_redacao_enem" not in {
        g for g, _, _ in edicoes_possivelmente_novas(dt.date(2030, 1, 1))
    }


def test_indicadores_com_edicao_nova_de_dezembro_de_2026():
    pos = [e["url"] for e in GROUPS["docentes_pos_graduacao"]["entries"]]
    assert pos[0].endswith("/percentual_docente_2025.zip")
    fluxo = [e["url"] for e in GROUPS["indicadores_fluxo_educacao_superior"]["entries"]]
    base = (
        "https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais"
    )
    for tipo in ("uf", "brasil", "regiao"):
        assert f"{base}/indicadores_fluxo_{tipo}_2010_2025.zip" in fluxo
        # a edição de 2010-2024 segue no catálogo (já está no lake)
        assert any(
            u.lower().endswith(f"indicadores_fluxo_{tipo}_2010_2024.zip") for u in fluxo
        )
    traj = [
        e["url"] for e in GROUPS["indicadores_trajetoria_educacao_superior"]["entries"]
    ]
    for inicio in range(2016, 2022):
        assert f"{base}/indicadores_trajetoria_es_{inicio}-2025.zip" in traj
        if inicio <= 2020:
            assert f"{base}/indicadores_trajetoria_es_{inicio}_2024.zip" in traj


def test_talis_2018_zip_da_pagina_nao_entra_no_catalogo():
    """A página lista o ``.zip`` do TALIS 2018 (404); o catálogo baixa o ``.rar``."""
    urls = {e["url"] for g in GROUPS.values() for e in g["entries"]}
    assert f"{_DL}/talis/microdados_talis_2018.zip" not in urls
    assert f"{_DL}/talis/microdados_talis_2018.rar" in urls
