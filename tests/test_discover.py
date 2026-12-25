"""Descoberta do INEP (sem rede: páginas sintéticas montadas a partir do catálogo)."""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest
from quantilica.core.http import HttpStatusError
from typer.testing import CliRunner

from inep_fetcher import discover as d
from inep_fetcher import plugin
from inep_fetcher.catalog import GROUPS
from inep_fetcher.discover import (
    INDICADORES_PAGES,
    INDICADORES_URL,
    MICRODADOS_PAGES,
    MICRODADOS_URL,
    PAGINAS_COMPARTILHADAS,
    TABS_RECENTES,
    DiscoverError,
    discover,
    parse_download_links,
    parse_subpages,
    parse_tab_urls,
    parse_tabs,
)

DL = "https://download.inep.gov.br/microdados"


def _entry_urls(group: str) -> list[str]:
    """URLs que a página de um grupo lista: o catálogo sem as edições pendentes."""
    urls = []
    for entry in GROUPS[group]["entries"]:
        if entry.get("pending_publication"):
            continue
        urls.append(entry["url"])
    return urls


def _page(links: list[str]) -> str:
    anchors = "".join(f'<li><a href="{u}">arquivo</a></li>' for u in links)
    return f"<html><body><ul>{anchors}</ul></body></html>"


def _tabs_page(labels: list[str], base: str = "https://x") -> str:
    divs = "".join(
        f'<div class="tab-content" data-id="{label}" data-url="{base}/{label}"></div>'
        for label in ["Sobre", *labels]
    )
    return f'<html><body><div class="tabs-content">{divs}</div></body></html>'


def _index(base: str, slugs: list[str]) -> str:
    return (
        "<html><body>"
        + "".join(f'<a href="{base}/{s}">x</a>' for s in slugs)
        + "</body></html>"
    )


def _catalog_labels(group: str) -> list[str]:
    import re

    labels = []
    for e in GROUPS[group]["entries"]:
        m = re.search(r"— (.+?) \(", e["name"])
        if m and m.group(1) not in labels:
            labels.append(m.group(1))
    return labels


def _catalog_tab_urls(group: str) -> dict[str, list[str]]:
    """Rótulo de aba (sem ponto final) -> URLs do catálogo nessa aba."""
    import re

    urls: dict[str, list[str]] = {}
    for e in GROUPS[group]["entries"]:
        m = re.search(r"— (.+?) \(", e["name"])
        if m:
            urls.setdefault(m.group(1).rstrip("."), []).append(e["url"])
    return urls


def _set_tabs(
    paginas: dict[str, str], group: str, labels: list[str], novas=None
) -> str:
    """Página de abas do grupo com o fragmento de cada aba (o que o catálogo tem).

    ``novas`` dá os links das abas que o catálogo não conhece (rótulo -> URLs).
    """
    chave = f"{INDICADORES_URL}/{INDICADORES_PAGES[group]}"
    paginas[chave] = _tabs_page(labels, base=chave)
    por_aba = _catalog_tab_urls(group)
    for label in labels:
        urls = (novas or {}).get(label) or por_aba.get(label.rstrip("."), [])
        paginas[f"{chave}/{label}"] = _page(urls)
    return chave


@pytest.fixture
def paginas() -> dict[str, str]:
    """A fonte "em dia": cada página lista exatamente o que o catálogo coleta."""
    pages: dict[str, str] = {
        MICRODADOS_URL: _index(
            MICRODADOS_URL, [*MICRODADOS_PAGES.values(), "microdados-1"]
        ),
        INDICADORES_URL: _index(
            INDICADORES_URL,
            [
                *INDICADORES_PAGES.values(),
                "indicadores-financeiros-educacionais",
                "indicadores-educacionais",
            ],
        ),
    }
    for group, slug in MICRODADOS_PAGES.items():
        urls = _entry_urls(group)
        for outro, pagina in PAGINAS_COMPARTILHADAS.items():
            if pagina == slug:
                urls += _entry_urls(outro)
        pages[f"{MICRODADOS_URL}/{slug}"] = _page(urls)
    for group in INDICADORES_PAGES:
        _set_tabs(pages, group, [lb.rstrip(".") for lb in _catalog_labels(group)])
    return pages


def _fetch(pages: dict[str, str]) -> Callable[[str], str]:
    def fetch(url: str) -> str:
        return pages[url]

    return fetch


def test_cobertura_das_paginas_e_o_catalogo_inteiro() -> None:
    """Todo grupo de microdados e de indicador (com abas) tem página mapeada."""
    from inep_fetcher.catalog import INDICADORES_GROUP_KEYS

    assert set(MICRODADOS_PAGES) | set(PAGINAS_COMPARTILHADAS) == {
        g for g in GROUPS if g not in INDICADORES_GROUP_KEYS
    }
    assert set(PAGINAS_COMPARTILHADAS.values()) <= set(MICRODADOS_PAGES.values())
    sem_aba = set(INDICADORES_GROUP_KEYS) - set(INDICADORES_PAGES)
    assert sem_aba == {"indicadores_financeiros_educacionais"}


def test_fonte_em_dia_nao_acha_nada(paginas) -> None:
    r = discover(fetch=_fetch(paginas))
    assert r.has_changes is False
    assert r.new_files == r.unlisted == r.new_tabs == r.removed_tabs == []
    assert r.new_pages == r.new_indicator_pages == r.behind_groups == []
    assert r.known > 100  # o ``known`` > 0 é a guarda do job contra resposta vazia


def test_edicao_nova_de_grupo_de_edicao_fixa_e_grupo_atrasado(paginas) -> None:
    chave = f"{MICRODADOS_URL}/encceja"
    paginas[chave] = paginas[chave].replace(
        "</ul>", f'<li><a href="{DL}/microdados_encceja_2026.zip">x</a></li></ul>'
    )
    r = discover(fetch=_fetch(paginas))
    assert r.has_changes is True
    assert r.new_files == [
        {"group": "encceja", "year": 2026, "url": f"{DL}/microdados_encceja_2026.zip"}
    ]
    assert r.behind_groups == [
        {"group": "encceja", "catalog_last_year": 2025, "source_last_year": 2026}
    ]


def test_http_do_catalogo_e_o_mesmo_arquivo_que_https(paginas) -> None:
    chave = f"{MICRODADOS_URL}/idd"
    paginas[chave] = paginas[chave].replace("https://", "http://")
    assert discover(fetch=_fetch(paginas)).has_changes is False


def test_grupo_dinamico_com_nome_novo_aparece(paginas) -> None:
    """O catálogo presume ``..._2026.zip``; a fonte publicar outro nome é achado."""
    chave = f"{MICRODADOS_URL}/censo-escolar"
    paginas[chave] = paginas[chave].replace(
        "</ul>",
        '<li><a href="https://download.inep.gov.br/dados_abertos/'
        'microdados_censo_escolar_2026_v2.zip">x</a></li></ul>',
    )
    r = discover(fetch=_fetch(paginas))
    assert [i["group"] for i in r.new_files] == ["censo_escolar"]
    assert r.new_files[0]["year"] == 2026


def test_edicao_pendente_que_a_fonte_ja_publicou_nao_e_achado(paginas) -> None:
    """O link com o nome que o catálogo presumiu para a edição pendente é conhecido."""
    pendente = next(
        e for e in GROUPS["censo_escolar"]["entries"] if e.get("pending_publication")
    )
    chave = f"{MICRODADOS_URL}/censo-escolar"
    paginas[chave] = paginas[chave].replace(
        "</ul>", f'<li><a href="{pendente["url"]}">x</a></li></ul>'
    )
    r = discover(fetch=_fetch(paginas))
    assert r.has_changes is False


def test_nome_alternativo_do_censo_superior_vale(paginas) -> None:
    from inep_fetcher.catalog_censo_superior import censo_superior_urls_candidatas

    alt = censo_superior_urls_candidatas(2024)[1]  # o nome do padrão antigo
    principal = censo_superior_urls_candidatas(2024)[0]
    chave = f"{MICRODADOS_URL}/censo-da-educacao-superior"
    # a página lista o nome que o catálogo não usa para 2024: ainda é a mesma edição
    paginas[chave] = paginas[chave].replace(principal, alt)
    r = discover(fetch=_fetch(paginas))
    assert r.new_files == []
    assert r.unlisted == []


def test_catalogo_baixa_e_a_pagina_nao_lista_vira_unlisted(paginas) -> None:
    alvo = f"{DL}/microdados_enamed_2025.zip"
    chave = f"{MICRODADOS_URL}/enamed"
    paginas[chave] = paginas[chave].replace(alvo, f"{DL}/microdados_enamed_2025_v2.zip")
    r = discover(fetch=_fetch(paginas))
    assert r.has_changes is True
    assert [i["url"] for i in r.unlisted] == [alvo]
    assert [i["url"] for i in r.new_files] == [f"{DL}/microdados_enamed_2025_v2.zip"]


def test_pagina_nova_de_microdados_e_de_indicador(paginas) -> None:
    paginas[MICRODADOS_URL] = _index(
        MICRODADOS_URL, [*MICRODADOS_PAGES.values(), "microdados-1", "novo-exame"]
    )
    paginas[INDICADORES_URL] = paginas[INDICADORES_URL].replace(
        "</body>", f'<a href="{INDICADORES_URL}/indicador-novo">x</a></body>'
    )
    r = discover(fetch=_fetch(paginas))
    assert r.new_pages == ["novo-exame"]
    assert r.new_indicator_pages == ["indicador-novo"]
    assert r.has_changes is True


def test_aba_nova_de_indicador_e_aba_que_sumiu_so_informativa(paginas) -> None:
    labels = [lb for lb in _catalog_labels("esforco_docente")]
    novo = f"{DL}/indicadores/esforco_2026.zip"
    _set_tabs(paginas, "esforco_docente", ["2026", *labels], novas={"2026": [novo]})
    r = discover(fetch=_fetch(paginas))
    assert r.new_tabs == [{"group": "esforco_docente", "tab": "2026"}]
    assert r.new_tab_files == [
        {
            "group": "esforco_docente",
            "tab": "2026",
            "url": novo,
        }
    ]
    assert r.has_changes is True

    _set_tabs(paginas, "esforco_docente", labels[1:])  # só uma aba a menos
    r = discover(fetch=_fetch(paginas))
    assert r.removed_tabs == [{"group": "esforco_docente", "tab": labels[0]}]
    assert r.has_changes is False  # aba que sumiu não derruba nem alarma


def test_rotulos_de_aba_com_ponto_ou_espaco_casam(paginas) -> None:
    """``2023.`` e ``2012 - 2021`` (como a fonte os escreve) são o mesmo período."""
    group = "indicadores_trajetoria_educacao_superior"
    labels = _catalog_labels(group)
    assert any(" - " in lb for lb in labels)
    por_aba = _catalog_tab_urls(group)
    rotulos = [lb.replace(" - ", "-") + "." for lb in labels]
    # o fragmento de cada aba é o que o catálogo tem nela, mesmo com o rótulo
    # escrito de outro jeito
    novas = {r: por_aba[lb.rstrip(".")] for r, lb in zip(rotulos, labels, strict=True)}
    _set_tabs(paginas, group, rotulos, novas=novas)
    assert discover(fetch=_fetch(paginas)).has_changes is False


@pytest.mark.parametrize(
    ("status", "kind"),
    [
        (403, "bloqueado"),
        (429, "bloqueado"),
        (404, "nao_encontrada"),
        (503, "indisponivel"),
    ],
)
def test_http_com_erro_e_erro_classificado(status, kind) -> None:
    class Cliente:
        def get_text(self, url: str) -> str:
            raise HttpStatusError(url, status)

    with pytest.raises(DiscoverError) as exc:
        discover(client=Cliente())
    assert exc.value.kind == kind
    assert str(status) in str(exc.value)


def test_rede_fora_do_ar_e_erro_nao_nada_novo() -> None:
    class Cliente:
        def get_text(self, url: str) -> str:
            raise ConnectionError("sem rota")

    with pytest.raises(DiscoverError) as exc:
        discover(client=Cliente())
    assert exc.value.kind == "indisponivel"
    assert "sem rota" in str(exc.value)


def test_pagina_de_grupo_sem_link_de_download_e_layout(paginas) -> None:
    paginas[f"{MICRODADOS_URL}/enem"] = "<html><body>Em manutenção</body></html>"
    with pytest.raises(DiscoverError) as exc:
        discover(fetch=_fetch(paginas))
    assert exc.value.kind == "layout"
    assert "enem" in str(exc.value)


def test_indice_sem_nenhuma_pagina_conhecida_e_layout(paginas) -> None:
    paginas[MICRODADOS_URL] = "<html><body>403 Forbidden</body></html>"
    with pytest.raises(DiscoverError) as exc:
        discover(fetch=_fetch(paginas))
    assert exc.value.kind == "layout"


def test_pagina_de_indicador_sem_abas_e_layout(paginas) -> None:
    slug = INDICADORES_PAGES["taxas_transicao"]
    paginas[f"{INDICADORES_URL}/{slug}"] = "<html><body></body></html>"
    with pytest.raises(DiscoverError) as exc:
        discover(fetch=_fetch(paginas))
    assert exc.value.kind == "layout"


def test_resposta_vazia_e_layout() -> None:
    class Cliente:
        def get_text(self, url: str) -> str:
            return "  \n"

    with pytest.raises(DiscoverError) as exc:
        discover(client=Cliente())
    assert exc.value.kind == "layout"


def test_discover_com_client_so_le_com_get_text(paginas) -> None:
    visitadas: list[str] = []

    class Cliente:
        closed = False

        def get_text(self, url: str) -> str:
            visitadas.append(url)
            return paginas[url]

        def close(self) -> None:
            self.closed = True

    c = Cliente()
    discover(client=c)
    paginas_lidas = [u for u in visitadas if "/indicadores-educacionais/" not in u]
    assert len(paginas_lidas) == 2 - 1 + len(MICRODADOS_PAGES) + 1  # índices e grupos
    assert len(set(visitadas)) == len(visitadas)  # cada página uma vez
    # os fragmentos das abas mais recentes de cada indicador são lidos
    fragmentos = [u for u in visitadas if u.count("/") > INDICADORES_URL.count("/") + 1]
    esperado = sum(
        min(TABS_RECENTES, len(_catalog_labels(g))) for g in INDICADORES_PAGES
    )
    assert len(fragmentos) == esperado
    assert c.closed is False  # o cliente recebido não é fechado


def test_parsers() -> None:
    html = (
        f'<a href="{DL}/a_2024.zip#x">a</a><a href="http://download.inep.gov.br/microdados/b.7z">b</a>'
        f'<a href="{DL}/nota.pdf">pdf</a><a href="https://outro.gov.br/c.zip">c</a>'
        '<a href="/microdados/d.rar">d</a>'
    )
    assert parse_download_links(html, base_url="https://download.inep.gov.br/") == [
        f"{DL}/a_2024.zip",
        f"{DL}/b.7z",
        f"{DL}/d.rar",
    ]
    idx = (
        _index(MICRODADOS_URL, ["a", "b"]) + f'<a href="{MICRODADOS_URL}/a/x">fundo</a>'
    )
    assert parse_subpages(idx, base_url=MICRODADOS_URL) == ["a", "b"]
    assert parse_tabs(_tabs_page(["2025", "2024"])) == ["2025", "2024"]
    assert parse_tab_urls(_tabs_page(["2025", "2024"], base="https://x/ind")) == {
        "2025": "https://x/ind/2025",
        "2024": "https://x/ind/2024",
    }
    # ``exts`` amplia o que vale como dado (planilhas das abas de indicador)
    plan = f'<a href="{DL}/a.xlsx">a</a><a href="{DL}/b.zip">b</a>'
    assert parse_download_links(plan) == [f"{DL}/b.zip"]
    assert parse_download_links(plan, exts={"xlsx", "zip"}) == [
        f"{DL}/a.xlsx",
        f"{DL}/b.zip",
    ]


def _cli(monkeypatch, pages_ou_erro, *args: str):
    if isinstance(pages_ou_erro, Exception):

        def falha(client, url):
            raise pages_ou_erro

        monkeypatch.setattr(d, "_fetch_page", falha)
    else:
        monkeypatch.setattr(d, "_fetch_page", lambda client, url: pages_ou_erro[url])
    monkeypatch.setattr(
        d, "_default_client", lambda: type("C", (), {"close": lambda s: None})()
    )
    return CliRunner().invoke(plugin.app, ["discover", *args])


def test_comando_sem_novidade_texto_json_e_fail_on_change(monkeypatch, paginas) -> None:
    r = _cli(monkeypatch, paginas)
    assert r.exit_code == 0, r.output
    assert "Sem novidades em relação ao catálogo." in r.output
    r = _cli(monkeypatch, paginas, "--json", "--fail-on-change")
    assert r.exit_code == 0, r.output
    dados = json.loads(r.output)
    assert dados["has_changes"] is False
    assert isinstance(dados["known"], int) and dados["known"] > 0


def test_comando_com_novidade(monkeypatch, paginas) -> None:
    chave = f"{MICRODADOS_URL}/saeb"
    paginas[chave] = paginas[chave].replace(
        "</ul>", f'<li><a href="{DL}/microdados_saeb_2027.zip">x</a></li></ul>'
    )
    r = _cli(monkeypatch, paginas)
    assert r.exit_code == 0, r.output
    assert f"NOVO     saeb 2027: {DL}/microdados_saeb_2027.zip" in r.output
    assert "ATRASADO saeb" in r.output
    r = _cli(monkeypatch, paginas, "--fail-on-change")
    assert r.exit_code == 1
    r = _cli(monkeypatch, paginas, "--json")
    assert json.loads(r.output)["has_changes"] is True


def test_comando_fonte_fora_do_ar_sai_2_com_a_causa(monkeypatch) -> None:
    r = _cli(monkeypatch, DiscoverError("bloqueado", "HTTP 403 em https://x"))
    assert r.exit_code == 2
    assert "bloqueado" in r.output
    r = _cli(monkeypatch, OSError("fora do ar"))
    assert r.exit_code == 2
    assert "fora do ar" in r.output


def test_arquivo_novo_em_aba_ja_catalogada_aparece(paginas) -> None:
    """O catálogo tem a aba, mas a fonte pôs mais uma planilha nela."""
    group = "indicadores_qualidade_educacao_superior"
    labels = [lb.rstrip(".") for lb in _catalog_labels(group)]
    recente = labels[0]
    novo = f"{DL}/educacao_superior/{recente}/planilha_nova.xlsx"
    chave = _set_tabs(paginas, group, labels)
    paginas[f"{chave}/{recente}"] = _page([*_catalog_tab_urls(group)[recente], novo])
    r = discover(fetch=_fetch(paginas))
    assert r.new_tab_files == [{"group": group, "tab": recente, "url": novo}]
    assert r.new_tabs == []
    assert r.has_changes is True


def test_aba_antiga_so_e_lida_com_todas_as_abas(paginas) -> None:
    group = "indicadores_qualidade_educacao_superior"
    labels = [lb.rstrip(".") for lb in _catalog_labels(group)]
    antiga = labels[-1]
    assert labels.index(antiga) >= TABS_RECENTES
    novo = f"{DL}/educacao_superior/{antiga}/planilha_nova.xlsx"
    chave = _set_tabs(paginas, group, labels)
    paginas[f"{chave}/{antiga}"] = _page([*_catalog_tab_urls(group)[antiga], novo])
    assert discover(fetch=_fetch(paginas)).new_tab_files == []
    r = discover(fetch=_fetch(paginas), tabs_recentes=None)
    assert r.new_tab_files == [{"group": group, "tab": antiga, "url": novo}]


def test_aba_nova_que_repete_arquivos_do_catalogo_e_so_informativa(paginas) -> None:
    """A aba ``2010`` de não resposta traz os arquivos de 2011, que o catálogo tem."""
    group = "taxas_nao_resposta"
    labels = [lb.rstrip(".") for lb in _catalog_labels(group)]
    repetidos = _catalog_tab_urls(group)["2011"]
    _set_tabs(paginas, group, [*labels, "2010"], novas={"2010": repetidos})
    r = discover(fetch=_fetch(paginas))
    assert r.new_tabs == []
    assert r.new_tab_files == []
    assert r.alias_tabs == [{"group": group, "tab": "2010"}]
    assert r.has_changes is False


def test_fragmento_com_falha_e_erro_nao_nada_novo(paginas) -> None:
    group = "esforco_docente"
    labels = [lb.rstrip(".") for lb in _catalog_labels(group)]
    chave = _set_tabs(paginas, group, labels)
    del paginas[f"{chave}/{labels[0]}"]
    with pytest.raises(KeyError):  # o ``fetch`` do teste levanta
        discover(fetch=_fetch(paginas))

    class Cliente:
        def get_text(self, url: str) -> str:
            if url == f"{chave}/{labels[0]}":
                raise HttpStatusError(url, 503)
            return paginas[url]

    with pytest.raises(DiscoverError) as exc:
        discover(client=Cliente())
    assert exc.value.kind == "indisponivel"


def test_competencias_da_redacao_dividem_a_pagina_do_enem(paginas) -> None:
    """Os links da redação estão na página do ENEM e não são achado nem atraso."""
    assert PAGINAS_COMPARTILHADAS == {"competencias_redacao_enem": "enem"}
    r = discover(fetch=_fetch(paginas))
    assert r.has_changes is False
    assert r.behind_groups == []
    # a edição retirada da página aparece como retirada do grupo certo
    alvo = f"{DL}/competencias_redacao_enem_2019.zip"
    chave = f"{MICRODADOS_URL}/enem"
    paginas[chave] = paginas[chave].replace(
        alvo, f"{DL}/competencias_redacao_enem_2019_v2.zip"
    )
    r = discover(fetch=_fetch(paginas))
    assert [(i["group"], i["url"]) for i in r.unlisted] == [
        ("competencias_redacao_enem", alvo)
    ]
    assert [i["group"] for i in r.new_files] == ["enem"]
    # uma edição nova da redação não deixa o ``enem`` "atrasado"
    paginas[chave] = paginas[chave].replace(
        "</ul>",
        f'<li><a href="{DL}/competencias_redacao_enem_2025.zip">x</a></li></ul>',
    )
    r = discover(fetch=_fetch(paginas))
    assert {i["group"] for i in r.behind_groups} <= {"competencias_redacao_enem"}


def test_comando_mostra_arquivo_novo_em_aba_e_aba_repetida(
    monkeypatch, paginas
) -> None:
    group = "taxas_nao_resposta"
    labels = [lb.rstrip(".") for lb in _catalog_labels(group)]
    repetidos = _catalog_tab_urls(group)["2011"]
    _set_tabs(paginas, group, [*labels, "2010"], novas={"2010": repetidos})
    r = _cli(monkeypatch, paginas)
    assert r.exit_code == 0, r.output
    assert "ABA REPETIDA (informativo) taxas_nao_resposta: 2010" in r.output
    assert "Sem novidades em relação ao catálogo." in r.output
    novo = f"{DL}/x/novo.xlsx"
    _set_tabs(paginas, group, labels, novas={labels[0]: [novo]})
    r = _cli(monkeypatch, paginas)
    assert f"ARQUIVO NOVO NA ABA {group} {labels[0]}: {novo}" in r.output
    r = _cli(monkeypatch, paginas, "--todas-as-abas", "--fail-on-change")
    assert r.exit_code == 1
