"""Censo da Educação Superior catalog.

Microdados anuais, publicados em download.inep.gov.br/microdados/. Padrão
de URL: ``microdados_censo_da_educacao_superior_{ano}.zip`` de 1995 a 2024;
a edição 2025 saiu como ``microdados_censo_educacao_superior_2025.zip`` (sem
"da"; HTTP 200, 26/11/2026). O catálogo é estático e o download usa a URL da
entrada, então o padrão é escolhido por ano (``_PRIMEIRO_ANO_SEM_DA``); os dois
nomes ficam em ``censo_superior_urls_candidatas`` para quem precisar tentar o
outro quando o INEP mudar o padrão de novo.
"""

from ._catalog_base import DatasetEntry, GroupInfo

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/microdados"


_PRIMEIRO_ANO_SEM_DA = 2025
ULTIMO_ANO_CENSO_SUPERIOR = 2025


def censo_superior_urls_candidatas(year: int) -> list[str]:
    """Os dois nomes possíveis do ZIP, o do padrão do ano primeiro."""
    com_da = f"{_BASE}/microdados_censo_da_educacao_superior_{year}.zip"
    sem_da = f"{_BASE}/microdados_censo_educacao_superior_{year}.zip"
    return [sem_da, com_da] if year >= _PRIMEIRO_ANO_SEM_DA else [com_da, sem_da]


def _censo_superior_entry(year: int) -> DatasetEntry:
    return DatasetEntry(
        id=f"censo-educacao-superior-microdados-{year}",
        base_id="censo-educacao-superior-microdados",
        name=f"Censo da Educação Superior Microdados — {year}",
        url=censo_superior_urls_candidatas(year)[0],
        ext="zip",
        group="censo_educacao_superior",
        source=_SOURCE,
        year=year,
        semester=None,
        month=None,
    )


_censo_superior_entries: list[DatasetEntry] = [
    _censo_superior_entry(year) for year in range(1995, ULTIMO_ANO_CENSO_SUPERIOR + 1)
]

GROUPS_CENSO_SUPERIOR: dict[str, GroupInfo] = {
    "censo_educacao_superior": {
        "name": "Censo da Educação Superior",
        "entries": _censo_superior_entries,
    },
}

GROUP_ALIASES_CENSO_SUPERIOR: dict[str, str] = {
    "censo-superior": "censo_educacao_superior",
}
