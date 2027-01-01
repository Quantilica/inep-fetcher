"""Datasets do lake e o que se lê do nome de um bruto: dataset e ano.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import re
import unicodedata
from functools import cache
from pathlib import Path

from quantilica.core.lake import file_key

SOURCE_ID = "inep"

MICRODATA_GROUPS = [
    "enem",
    "competencias-redacao-enem",
    "censo-escolar",
    "censo-educacao-superior",
    "saeb",
    "enade",
    "ana",
    "encceja",
    "censo-magisterio",
    "enade-licenciaturas",
    "enamed",
    "pnd",
    "pnera",
    "pesquisa-discriminacao",
    "idd",
    "enem-por-escola",
    "talis",
]


INDICADORES_GROUPS = [
    "adequacao-formacao-docente",
    "complexidade-gestao-escola",
    "esforco-docente",
    "fluxo-educacao-superior",
    "qualidade-educacao-superior",
    "trajetoria-educacao-superior",
    "financeiros",
    "media-alunos-por-turma",
    "media-horas-aula-diaria",
    "nivel-socioeconomico",
    "docentes-curso-superior",
    "docentes-pos-graduacao",
    "regularidade-corpo-docente",
    "remuneracao-docentes",
    "taxas-distorcao-idade-serie",
    "taxas-nao-resposta",
    "taxas-rendimento-escolar",
    "taxas-transicao",
]


ALL_DATASETS = sorted(MICRODATA_GROUPS + INDICADORES_GROUPS)


_DOC_PATTERNS = (
    "dicionario",
    "leia_me",
    "leia-me",
    "leiame",
    "anexo",
    "manual",
    "documentacao",
)


# Ano de referência no nome: quatro dígitos (1900-2099) que não fazem parte de
# outro número. Pode vir colado em letras (``cpc2013``, ``enade2016``,
# ``edicao2018``), mas não de dígitos (``@20240820``, ``04122017``).
_YEAR = re.compile(r"(?<!\d)(?P<ano>(?:19|20)\d{2})(?!\d)")


# Dia e mês (1 a 2 dígitos cada) logo antes ou logo depois do ano: ``23-05-2011``,
# ``2014-03-14``. O ano de uma data de publicação não é o ano de referência.
_DATE_BEFORE = re.compile(r"(?<!\d)(\d{1,2})[-_.](\d{1,2})[-_.]$")


_DATE_AFTER = re.compile(r"^[-_.](\d{1,2})[-_.](\d{1,2})(?!\d)")


# Rótulo de período do catálogo (``Qualidade ... — 2013 (cpc2013_...)``): o ano
# que o INEP dá à edição, para o nome que não o traz (``conceito_enade_licenciaturas``).
_CATALOG_LABEL = re.compile(r"—\s*(?P<ano>(?:19|20)\d{2})\b")


#: Datasets que não se dividem por ano: um arquivo estático ou agregado de vários
#: anos. Os demais são particionados por ``ano=``, e arquivo sem ano identificável
#: neles é erro (``ConvertResult.errors``), nunca uma partição de outra
#: profundidade. Um dataset novo sem ano no nome entra aqui de propósito.
DATASETS_SEM_ANO = frozenset({"enem-por-escola", "financeiros"})


def resolve_dataset(path: Path) -> str | None:
    """Infer dataset id from parent directory or filename."""
    parent = path.parent.name.lower().replace("_", "-")
    if parent in ALL_DATASETS:
        return parent
    grandparent = path.parent.parent.name.lower().replace("_", "-")
    if grandparent in ALL_DATASETS:
        return grandparent
    # Pelo prefixo do nome: vale o mais longo (``enade-licenciaturas`` antes de
    # ``enade``) e o prefixo não pode ser seguido de letra (``ana`` não casa
    # ``analise``; ``enem2023`` casa ``enem``).
    norm_name = path.name.lower().replace("_", "-")
    for ds in sorted(ALL_DATASETS, key=len, reverse=True):
        if norm_name.startswith(ds) and (
            len(norm_name) == len(ds) or not norm_name[len(ds)].isalpha()
        ):
            return ds
    return None


def _is_date_part(a: str, b: str) -> bool:
    """Par ``dd``/``mm`` (em qualquer ordem) de uma data: 1-31 e 1-12."""
    first, second = int(a), int(b)
    return 1 <= first <= 31 and 1 <= second <= 31 and min(first, second) <= 12


def _year_of_name(name: str) -> int | None:
    """Ano de referência no nome do arquivo, ou ``None`` se o nome não tem.

    Vale o primeiro ano que não seja parte de uma data de publicação
    (``23-05-2011``, ``2014-03-14``); só com datas, o primeiro delas. Num
    intervalo (``2010-2024``, ``2007-2008``) vale o primeiro: é o ano de início, o
    mesmo de sempre.
    """
    # Tudo de ``@`` em diante é carimbo de versão (``@20240820``, ``@2024-v2``):
    # nunca é o ano de referência.
    stem = file_key(name).split("@", 1)[0]
    first: int | None = None
    for match in _YEAR.finditer(stem):
        year = int(match["ano"])
        before = _DATE_BEFORE.search(stem[: match.start()])
        after = _DATE_AFTER.match(stem[match.end() :])
        is_date = any(m and _is_date_part(m[1], m[2]) for m in (before, after))
        if not is_date:
            return year
        if first is None:
            first = year
    return first


def _slug(text: str) -> str:
    """Minúsculas sem acento, com cada trecho fora de ``a-z0-9`` virando ``-``.

    ``Indicador_INSE_por_Escola`` e ``indicador-inse-por-escola`` dão o mesmo.
    """
    return re.sub(r"[^a-z0-9]+", "-", _ascii_lower(text)).strip("-")


@cache
def _catalog_index() -> tuple[dict[str, int], dict[str, str]]:
    """Do catálogo, por nome-base do arquivo: ``(ano de referência, prefixo da URL)``.

    A chave é o ``base_id`` da edição (:func:`_slug`), que é o nome do arquivo bruto
    sem extensão nem ``@data``. Só entram as edições sem ``year`` (os indicadores);
    as demais levam o ano no nome. O ano é o rótulo de período do nome da edição
    (``— 2013 (...)``), o primeiro de um intervalo; a edição sem rótulo de ano não
    entra no primeiro dicionário. O prefixo da URL (sem a extensão) é o mesmo para
    as cópias de uma publicação em formatos diferentes (``X.csv`` e ``X.xls``, que
    o catálogo guarda como ``X`` e ``X-2``).
    """
    from inep_fetcher.catalog import GROUPS

    years: dict[str, int] = {}
    stems: dict[str, str] = {}
    for info in GROUPS.values():
        for entry in info["entries"]:
            if entry["year"] is not None:
                continue
            key = _slug(entry["base_id"])
            stems[key] = entry["url"].rsplit(".", 1)[0].lower()
            label = _CATALOG_LABEL.search(entry["name"])
            if label:
                years[key] = int(label["ano"])
    return years, stems


def resolve_year(path: Path) -> int | None:
    """Ano de referência de um arquivo bruto, ou ``None`` se não há como saber.

    Em ordem: o ano no nome do arquivo (:func:`_year_of_name`); a pasta de quatro
    dígitos que o contém; o rótulo de período da edição no catálogo (achada pelo
    nome-base do arquivo, sem diferença de caixa nem de separador), para o nome que
    não traz o ano (``conceito-enade-licenciaturas``,
    ``nivel-socioeconomico-indicador-inse-por-escola``).
    """
    year = _year_of_name(path.name)
    if year is not None:
        return year
    if path.parent.name.isdigit() and len(path.parent.name) == 4:
        return int(path.parent.name)
    return _catalog_index()[0].get(_slug(file_key(path.name)))


def _ascii_lower(text: str) -> str:
    """Minúsculas sem acento ("DICIONÁRIO" -> "dicionario")."""
    nfkd = unicodedata.normalize("NFKD", text)
    return nfkd.encode("ascii", "ignore").decode("ascii").lower()
