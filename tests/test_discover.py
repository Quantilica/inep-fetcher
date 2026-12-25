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
    DiscoverError,
    discover,
    parse_download_links,
    parse_subpages,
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


def _tabs_page(labels: list[str]) -> str:
    divs = "".join(
        f'<div class="tab-content" data-id="{label}" data-url="https://x/{label}"></div>'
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
        pages[f"{MICRODADOS_URL}/{slug}"] = _page(_entry_urls(group))
    for group, slug in INDICADORES_PAGES.items():
        labels = [lb.rstrip(".") for lb in _catalog_labels(group)]
        pages[f"{INDICADORES_URL}/{slug}"] = _tabs_page(labels)
    return pages


def _fetch(pages: dict[str, str]) -> Callable[[str], str]:
    def fetch(url: str) -> str:
        return pages[url]

    return fetch


def test_cobertura_das_paginas_e_o_catalogo_inteiro() -> None:
    """Todo grupo de microdados e de indicador (com abas) tem página mapeada."""
    from inep_fetcher.catalog import INDICADORES_GROUP_KEYS

    assert set(MICRODADOS_PAGES) == {
        g for g in GROUPS if g not in INDICADORES_GROUP_KEYS
    }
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
    slug = INDICADORES_PAGES["esforco_docente"]
    chave = f"{INDICADORES_URL}/{slug}"
    labels = [lb for lb in _catalog_labels("esforco_docente")]
    paginas[chave] = _tabs_page(["2026", *labels])
    r = discover(fetch=_fetch(paginas))
    assert r.new_tabs == [{"group": "esforco_docente", "tab": "2026"}]
    assert r.has_changes is True

    paginas[chave] = _tabs_page(labels[1:])  # só uma aba a menos
    r = discover(fetch=_fetch(paginas))
    assert r.removed_tabs == [{"group": "esforco_docente", "tab": labels[0]}]
    assert r.has_changes is False  # aba que sumiu não derruba nem alarma


def test_rotulos_de_aba_com_ponto_ou_espaco_casam(paginas) -> None:
    """``2023.`` e ``2012 - 2021`` (como a fonte os escreve) são o mesmo período."""
    slug = INDICADORES_PAGES["indicadores_trajetoria_educacao_superior"]
    chave = f"{INDICADORES_URL}/{slug}"
    labels = _catalog_labels("indicadores_trajetoria_educacao_superior")
    assert any(" - " in lb for lb in labels)
    paginas[chave] = _tabs_page([lb.replace(" - ", "-") + "." for lb in labels])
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
    assert len(visitadas) == 2 + len(MICRODADOS_PAGES) + len(INDICADORES_PAGES)
    assert len(set(visitadas)) == len(visitadas)  # cada página uma vez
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
