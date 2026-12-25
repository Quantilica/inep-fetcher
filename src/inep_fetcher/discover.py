"""Descoberta de arquivos, edições e abas novos do INEP frente ao catálogo.

Só lê e relata: não baixa dado, não altera o catálogo e não grava nada em disco.

O INEP não publica um índice de diretório (``download.inep.gov.br`` não lista a
pasta), mas cada grupo de microdados tem uma página no gov.br com os links de
download. Esta rotina lê:

- a página-índice dos microdados e as 16 páginas dos grupos (``MICRODADOS_PAGES``;
  o grupo ``competencias_redacao_enem`` divide a página do ENEM, ver
  ``PAGINAS_COMPARTILHADAS``), e compara os links de download (``zip``, ``rar``,
  ``7z``) com o catálogo:
  ``new_files`` traz o que a página oferece e o catálogo não conhece (edição nova,
  arquivo de outro tipo, nome fora do padrão) e ``unlisted`` o que o catálogo
  manda baixar e a página já não lista (renomeado ou retirado: o ``sync`` daria
  404 nele). Entradas ``pending_publication`` não entram em ``unlisted``: a
  edição ainda não publicada é o caso esperado;
- a página-índice dos indicadores e as 17 páginas com abas por ano
  (``INDICADORES_PAGES``):
  ``new_tabs`` traz as abas (ano ou período) que o catálogo não tem. O conteúdo de
  cada aba só carrega por fragmento AJAX (o ``data-url`` da aba); a descoberta o
  busca para as abas novas e para as ``tabs_recentes`` mais recentes de cada
  indicador (as que costumam ganhar arquivo: uma planilha a mais no ano corrente),
  e ``new_tab_files`` traz os arquivos de aba que o catálogo não conhece (com
  ``tabs_recentes=None`` a varredura vai a todas as abas, cerca de 250
  requisições). Uma aba nova cujos arquivos o catálogo já tem inteiros (a fonte
  repete os arquivos de outra aba sob outro rótulo) vai para ``alias_tabs``, só
  informativo. Arquivo de aba antiga fora da janela não é visto.

Os grupos de edição fixa (todos menos ``enem``, ``censo_escolar`` e
``censo_educacao_superior``, que o catálogo gera até o ano corrente) ficam
atrás da fonte quando ela publica uma edição além da última do catálogo:
``behind_groups`` mostra, por grupo, o último ano do catálogo e o da fonte (só
informativo; o motivo, quando há, já está em ``new_files``).

Falha de leitura nunca vira "nada novo": fonte fora do ar, bloqueio ou página
sem o conteúdo esperado levantam :class:`DiscoverError`, com uma ``kind`` que
classifica a causa.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable
from dataclasses import asdict, dataclass, field
from html.parser import HTMLParser
from typing import Any
from urllib.parse import unquote, urljoin, urlsplit, urlunsplit

from ._catalog_base import DatasetEntry
from .catalog import GROUPS
from .catalog_censo_superior import censo_superior_urls_candidatas

__all__ = [
    "DiscoverError",
    "DiscoverReport",
    "INDICADORES_PAGES",
    "MICRODADOS_PAGES",
    "PAGINAS_COMPARTILHADAS",
    "TABS_RECENTES",
    "discover",
    "parse_download_links",
    "parse_subpages",
    "parse_tab_urls",
    "parse_tabs",
]

GOV_BASE = "https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos"
MICRODADOS_URL = f"{GOV_BASE}/microdados"
INDICADORES_URL = f"{GOV_BASE}/indicadores-educacionais"

# Grupo do catálogo -> página do gov.br (último trecho do caminho em /microdados/).
MICRODADOS_PAGES: dict[str, str] = {
    "ana": "ana",
    "censo_educacao_superior": "censo-da-educacao-superior",
    "censo_magisterio": "censo-dos-profissionais-do-magisterio-1",
    "censo_escolar": "censo-escolar",
    "enade": "enade",
    "enade_licenciaturas": "enade-das-licenciaturas",
    "enamed": "enamed",
    "encceja": "encceja",
    "enem": "enem",
    "enem_por_escola": "enem-por-escola",
    "idd": "idd",
    "pesquisa_discriminacao": "pesquisa-de-acoes-discriminatorias-no-ambito-escolar",
    "pnd": "pnd",
    "pnera": "pnera",
    "saeb": "saeb",
    "talis": "talis",
}

# Grupos que não têm página própria: os links deles estão na página de outro grupo
# (grupo -> última parte do caminho dessa página, que é uma chave de
# ``MICRODADOS_PAGES``). Os arquivos de competências da redação do ENEM ficam na
# página do ENEM.
PAGINAS_COMPARTILHADAS: dict[str, str] = {
    "competencias_redacao_enem": "enem",
}

# Quantas abas mais recentes de cada indicador (já no catálogo) têm o conteúdo lido
# para achar arquivo novo; as abas novas são sempre lidas.
TABS_RECENTES = 3

# Grupo do catálogo -> página do gov.br (último trecho do caminho em
# /indicadores-educacionais/). ``indicadores_financeiros_educacionais`` é estático
# (a página não tem abas) e fica de fora.
INDICADORES_PAGES: dict[str, str] = {
    "adequacao_formacao_docente": "adequacao-da-formacao-docente",
    "complexidade_gestao_escola": "complexidade-de-gestao-da-escola",
    "esforco_docente": "esforco-docente",
    "indicadores_fluxo_educacao_superior": "indicadores-de-fluxo-da-educacao-superior",
    "indicadores_qualidade_educacao_superior": (
        "indicadores-de-qualidade-da-educacao-superior"
    ),
    "indicadores_trajetoria_educacao_superior": (
        "indicadores-de-trajetoria-da-educacao-superior"
    ),
    "media_alunos_por_turma": "media-de-alunos-por-turma",
    "media_horas_aula_diaria": "media-de-horas-aula-diaria",
    "nivel_socioeconomico": "nivel-socioeconomico",
    "docentes_curso_superior": "percentual-de-docentes-com-curso-superior",
    "docentes_pos_graduacao": (
        "percentual-de-docentes-com-pos-graduacao-stricto-sensu"
    ),
    "regularidade_corpo_docente": "regularidade-do-corpo-docente",
    "remuneracao_docentes": "remuneracao-media-dos-docentes",
    "taxas_distorcao_idade_serie": "taxas-de-distorcao-idade-serie",
    "taxas_nao_resposta": "taxas-de-nao-resposta",
    "taxas_rendimento_escolar": "taxas-de-rendimento-escolar",
    "taxas_transicao": "taxas-de-transicao",
}
# Páginas de indicadores que não são de um grupo de abas (estático).
_INDICADORES_SEM_ABAS = {"indicadores-financeiros-educacionais"}
# Subpáginas de /microdados/ que são o próprio índice (alias do portal).
_PAGINAS_IGNORADAS = {"microdados-1"}

_DOWNLOAD_HOST = "download.inep.gov.br"
_DOWNLOAD_EXTS = {"zip", "rar", "7z"}
# Arquivos de dado que as abas dos indicadores oferecem (planilhas e CSV avulsos).
_TAB_FILE_EXTS = _DOWNLOAD_EXTS | {"xlsx", "xls", "csv"}
_YEAR_RE = re.compile(r"(?<!\d)((?:19|20)\d{2})(?!\d)")
_TAB_NAME_RE = re.compile(r"— (.+?) \(")

_TIMEOUT = 60.0


class DiscoverError(RuntimeError):
    """Falha ao ler a fonte, com a causa classificada em ``kind``.

    ``kind``: ``indisponivel`` (rede, tempo esgotado ou HTTP 5xx), ``bloqueado``
    (401, 403 ou 429: o gov.br barra cliente automatizado), ``nao_encontrada``
    (404) ou ``layout`` (a página veio, mas sem o conteúdo esperado).
    """

    def __init__(self, kind: str, message: str) -> None:
        super().__init__(f"[{kind}] {message}")
        self.kind = kind


class _Anchors(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.hrefs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            for name, value in attrs:
                if name == "href" and value:
                    self.hrefs.append(value.strip())


class _Tabs(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tabs: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "div":
            return
        d = {k: v for k, v in attrs}
        if "tab-content" in (d.get("class") or "").split() and d.get("data-id"):
            self.tabs.append(
                ((d["data-id"] or "").strip(), (d.get("data-url") or "").strip())
            )


def _normalize_url(url: str) -> str:
    """URL canônica para comparar: https, sem âncora nem consulta, host minúsculo."""
    parts = urlsplit(url.strip())
    scheme = "https" if parts.scheme in ("http", "https") else parts.scheme
    return urlunsplit((scheme, parts.netloc.lower(), unquote(parts.path), "", ""))


def parse_download_links(
    html: str,
    *,
    base_url: str = MICRODADOS_URL,
    exts: frozenset[str] | set[str] = frozenset(_DOWNLOAD_EXTS),
) -> list[str]:
    """Links de download de dado (``zip``, ``rar``, ``7z``) do ``download.inep.gov.br``.

    Args:
        html: Página do gov.br.
        base_url: Base para resolver link relativo.
        exts: Extensões que valem como dado (minúsculas, sem ponto).

    Returns:
        URLs normalizadas (https), sem repetição, na ordem em que aparecem.
    """
    parser = _Anchors()
    parser.feed(html)
    found: dict[str, None] = {}
    for href in parser.hrefs:
        url = _normalize_url(urljoin(base_url, href))
        parts = urlsplit(url)
        if parts.netloc != _DOWNLOAD_HOST:
            continue
        if parts.path.rsplit(".", 1)[-1].lower() not in exts:
            continue
        found[url] = None
    return list(found)


def parse_subpages(html: str, *, base_url: str) -> list[str]:
    """Últimos trechos dos links que apontam para subpáginas de ``base_url``.

    Args:
        html: Página-índice do gov.br.
        base_url: URL da página-índice (sem barra final); uma subpágina é
            ``base_url/<slug>``.

    Returns:
        Slugs ordenados e sem repetição.
    """
    parser = _Anchors()
    parser.feed(html)
    prefix = _normalize_url(base_url).rstrip("/") + "/"
    slugs: set[str] = set()
    for href in parser.hrefs:
        url = _normalize_url(urljoin(base_url + "/", href))
        if not url.startswith(prefix):
            continue
        rest = url[len(prefix) :].strip("/")
        if rest and "/" not in rest:
            slugs.add(rest)
    return sorted(slugs)


def parse_tab_urls(html: str, *, base_url: str = INDICADORES_URL) -> dict[str, str]:
    """Rótulo -> URL do fragmento (``data-url``) de cada aba de ano/período.

    A ordem é a da página (a aba mais recente primeiro). ``Sobre`` fica de fora, e a
    aba sem ``data-url`` traz ``""``.
    """
    parser = _Tabs()
    parser.feed(html)
    return {
        label: urljoin(base_url + "/", url) if url else ""
        for label, url in parser.tabs
        if label.lower() != "sobre"
    }


def parse_tabs(html: str) -> list[str]:
    """Rótulos das abas de ano/período de uma página de indicador (sem ``Sobre``)."""
    return list(parse_tab_urls(html))


def _tab_key(label: str) -> str:
    """Rótulo de aba comparável, sem espaço nem ponto (``2012 - 2021``)."""
    return re.sub(r"[\s.]+", "", label)


def _year_of(url: str) -> int | None:
    years = [int(y) for y in _YEAR_RE.findall(urlsplit(url).path)]
    return max(years) if years else None


def _entry_urls(entry: DatasetEntry) -> list[str]:
    """URLs que a entrada aceita como ela mesma (o nome principal e os alternativos)."""
    urls = [entry["url"]]
    if entry["group"] == "censo_educacao_superior" and entry["year"] is not None:
        urls.extend(censo_superior_urls_candidatas(entry["year"]))
    return [_normalize_url(u) for u in dict.fromkeys(urls)]


@dataclass
class DiscoverReport:
    """Resultado de :func:`discover`."""

    known: int = 0
    new_files: list[dict[str, Any]] = field(default_factory=list)
    unlisted: list[dict[str, Any]] = field(default_factory=list)
    behind_groups: list[dict[str, Any]] = field(default_factory=list)
    new_pages: list[str] = field(default_factory=list)
    new_tabs: list[dict[str, str]] = field(default_factory=list)
    new_tab_files: list[dict[str, str]] = field(default_factory=list)
    alias_tabs: list[dict[str, str]] = field(default_factory=list)
    removed_tabs: list[dict[str, str]] = field(default_factory=list)
    new_indicator_pages: list[str] = field(default_factory=list)

    @property
    def has_changes(self) -> bool:
        """Há arquivo, página ou aba nova, ou entrada do catálogo que a fonte retirou.

        ``behind_groups``, ``alias_tabs`` e ``removed_tabs`` são informativos e não
        contam.
        """
        return bool(
            self.new_files
            or self.unlisted
            or self.new_pages
            or self.new_tabs
            or self.new_tab_files
            or self.new_indicator_pages
        )

    def to_dict(self) -> dict[str, Any]:
        """Converte o relatório em dict serializável."""
        data = asdict(self)
        data["has_changes"] = self.has_changes
        return data


def _default_client() -> Any:
    """Cliente padrão do host (``QUANTILICA_HTTP_*``, SSL, CA), com plano B do core."""
    try:
        from quantilica.cli.sdk import default_client
    except ImportError:  # CLI autônoma, sem o host instalado
        from quantilica.core.http import HttpClient, resolve_verify_from_env

        return HttpClient(
            timeout=_TIMEOUT, verify=resolve_verify_from_env(), emulate_browser=True
        )
    return default_client()


def _fetch_page(client: Any, url: str) -> str:
    """GET da página; qualquer falha vira :class:`DiscoverError` classificado."""
    from quantilica.core.http import HttpStatusError

    try:
        text = client.get_text(url)
    except HttpStatusError as exc:
        status = exc.status_code
        if status in (401, 403, 429):
            kind = "bloqueado"
        elif status == 404:
            kind = "nao_encontrada"
        else:
            kind = "indisponivel"
        raise DiscoverError(kind, f"HTTP {status} em {url}") from exc
    except Exception as exc:
        raise DiscoverError(
            "indisponivel", f"{type(exc).__name__} ao ler {url}: {exc}"
        ) from exc
    if not text.strip():
        raise DiscoverError("layout", f"resposta vazia em {url}")
    return text


def _catalog_labels(entries: Iterable[DatasetEntry]) -> dict[str, str]:
    """Rótulo de aba (comparável) -> rótulo como o catálogo o escreve."""
    labels: dict[str, str] = {}
    for entry in entries:
        match = _TAB_NAME_RE.search(entry["name"])
        if match:
            labels.setdefault(_tab_key(match.group(1)), match.group(1))
    return labels


def _years_of(entries: Iterable[DatasetEntry]) -> list[int]:
    return [
        y
        for e in entries
        if (y := e["year"] if e["year"] is not None else _year_of(e["url"]))
    ]


def _discover_microdados(
    report: DiscoverReport,
    get: Callable[[str], str],
) -> None:
    index_html = get(MICRODADOS_URL)
    slugs = set(parse_subpages(index_html, base_url=MICRODADOS_URL))
    expected = set(MICRODADOS_PAGES.values())
    report.new_pages = sorted(slugs - expected - _PAGINAS_IGNORADAS)
    if not slugs & expected:
        raise DiscoverError(
            "layout",
            f"o índice dos microdados não aponta para nenhum grupo: {MICRODADOS_URL}",
        )

    known_urls: dict[str, DatasetEntry] = {}
    for info in GROUPS.values():
        for entry in info["entries"]:
            for url in _entry_urls(entry):
                known_urls.setdefault(url, entry)

    for group, slug in MICRODADOS_PAGES.items():
        page_url = f"{MICRODADOS_URL}/{slug}"
        links = parse_download_links(get(page_url), base_url=page_url)
        if not links:
            raise DiscoverError(
                "layout", f"a página não traz nenhum link de download: {page_url}"
            )
        on_page = set(links)
        # Os grupos que dividem esta página: o dono dela e os compartilhados.
        sharing = [group] + [g for g, s in PAGINAS_COMPARTILHADAS.items() if s == slug]
        for url in links:
            if url in known_urls:
                report.known += 1
                continue
            report.new_files.append({"group": group, "year": _year_of(url), "url": url})
        for name in sharing:
            for entry in GROUPS[name]["entries"]:
                if entry.get("pending_publication"):
                    continue
                if not on_page.intersection(_entry_urls(entry)):
                    report.unlisted.append(
                        {
                            "group": name,
                            "id": entry["id"],
                            "year": entry["year"],
                            "url": entry["url"],
                        }
                    )
            catalog_years = _years_of(GROUPS[name]["entries"])
            # Só os links do grupo (ou ainda sem dono): o link de outro grupo da
            # mesma página não diz nada sobre a edição mais nova deste.
            source_years = [
                y
                for u in links
                if (known_urls.get(u) is None or known_urls[u]["group"] == name)
                and (y := _year_of(u))
            ]
            if (
                catalog_years
                and source_years
                and max(source_years) > max(catalog_years)
            ):
                report.behind_groups.append(
                    {
                        "group": name,
                        "catalog_last_year": max(catalog_years),
                        "source_last_year": max(source_years),
                    }
                )


def _tab_file_urls(html: str, base_url: str) -> set[str]:
    return set(parse_download_links(html, base_url=base_url, exts=_TAB_FILE_EXTS))


def _discover_indicadores(
    report: DiscoverReport,
    get: Callable[[str], str],
    tabs_recentes: int | None,
) -> None:
    index_html = get(INDICADORES_URL)
    slugs = set(parse_subpages(index_html, base_url=INDICADORES_URL))
    expected = set(INDICADORES_PAGES.values()) | _INDICADORES_SEM_ABAS
    # A página repete o próprio caminho (``.../indicadores-educacionais``).
    report.new_indicator_pages = sorted(slugs - expected - {"indicadores-educacionais"})
    if not slugs & expected:
        raise DiscoverError(
            "layout",
            f"o índice dos indicadores não aponta para nenhum grupo: {INDICADORES_URL}",
        )
    known_urls = {
        _normalize_url(e["url"]) for info in GROUPS.values() for e in info["entries"]
    }
    for group, slug in INDICADORES_PAGES.items():
        page_url = f"{INDICADORES_URL}/{slug}"
        tab_urls = parse_tab_urls(get(page_url), base_url=page_url)
        if not tab_urls:
            raise DiscoverError(
                "layout", f"a página não traz nenhuma aba de ano: {page_url}"
            )
        on_page = {_tab_key(t): t for t in tab_urls}
        in_catalog = _catalog_labels(GROUPS[group]["entries"])
        recentes = [label for label in tab_urls if _tab_key(label) in in_catalog][
            : len(tab_urls) if tabs_recentes is None else tabs_recentes
        ]
        for key, label in on_page.items():
            is_new = key not in in_catalog
            if not is_new and label not in recentes:
                continue
            fragment_url = tab_urls[label]
            if not fragment_url:
                if is_new:
                    report.new_tabs.append({"group": group, "tab": label})
                continue
            unknown = sorted(
                _tab_file_urls(get(fragment_url), fragment_url) - known_urls
            )
            if is_new:
                if unknown:
                    report.new_tabs.append({"group": group, "tab": label})
                else:
                    report.alias_tabs.append({"group": group, "tab": label})
            report.new_tab_files.extend(
                {"group": group, "tab": label, "url": url} for url in unknown
            )
        for key, label in in_catalog.items():
            if key not in on_page:
                report.removed_tabs.append({"group": group, "tab": label})


def discover(
    *,
    client: Any | None = None,
    fetch: Callable[[str], str] | None = None,
    tabs_recentes: int | None = TABS_RECENTES,
) -> DiscoverReport:
    """Compara as páginas do INEP no gov.br com o catálogo.

    Args:
        client: ``HttpClient`` do core; se ``None``, cria o cliente padrão do host.
        fetch: Função ``url -> html`` (injetável em testes); tem precedência sobre
            ``client``.
        tabs_recentes: Quantas abas mais recentes de cada indicador, já no catálogo,
            têm o conteúdo lido para achar arquivo novo (as abas novas são sempre
            lidas); ``None`` lê todas.

    Returns:
        DiscoverReport: arquivos novos e retirados, grupos de edição fixa atrás da
        fonte, páginas novas, abas de indicador novas e arquivos novos dentro de
        abas.

    Raises:
        DiscoverError: Fonte fora do ar, bloqueada ou com layout inesperado.
    """
    own = fetch is None and client is None
    http = None
    get: Callable[[str], str]
    if fetch is None:
        http = client or _default_client()
        page_client = http

        def _get(url: str) -> str:
            return _fetch_page(page_client, url)

        get = _get
    else:
        get = fetch
    report = DiscoverReport()
    try:
        _discover_microdados(report, get)
        _discover_indicadores(report, get, tabs_recentes)
    finally:
        if own and http is not None:
            http.close()
    report.new_files.sort(key=lambda i: (i["group"], i["year"] or 0, i["url"]))
    report.unlisted.sort(key=lambda i: (i["group"], i["year"] or 0, i["id"]))
    report.new_tabs.sort(key=lambda i: (i["group"], i["tab"]))
    report.new_tab_files.sort(key=lambda i: (i["group"], i["tab"], i["url"]))
    report.alias_tabs.sort(key=lambda i: (i["group"], i["tab"]))
    report.removed_tabs.sort(key=lambda i: (i["group"], i["tab"]))
    return report
