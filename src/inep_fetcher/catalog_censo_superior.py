"""Censo da Educação Superior catalog.

Microdados anuais, publicados em download.inep.gov.br/microdados/. Padrão
de URL: ``microdados_censo_da_educacao_superior_{ano}.zip`` de 1995 a 2024;
a edição 2025 saiu como ``microdados_censo_educacao_superior_2025.zip`` (sem
"da"; HTTP 200, 26/11/2026). O download usa a URL da entrada, então o padrão é
escolhido por ano (``_PRIMEIRO_ANO_SEM_DA``); os dois nomes ficam em
``censo_superior_urls_candidatas`` para quem precisar tentar o outro quando o INEP
mudar o padrão de novo.

O catálogo vai até o ano corrente, gerado na importação do módulo. A edição do ano
N sai no segundo semestre de N+1 (``CENSO_SUPERIOR_MES_DE_CORTE``): as edições além
da esperada pelo calendário levam ``pending_publication`` (um 404 nelas é "ainda
não publicado" e não derruba a coleta). Para a edição esperada e as anteriores,
404 continua sendo erro.
"""

import datetime as dt

from ._catalog_base import DatasetEntry, GroupInfo, ultimo_ano_esperado

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/microdados"


_PRIMEIRO_ANO_SEM_DA = 2025
PRIMEIRO_ANO = 1995
CENSO_SUPERIOR_MES_DE_CORTE = 12
"""Mês a partir do qual a edição do ano anterior já deveria estar publicada
(estimativa do calendário usual do INEP, sem consulta à fonte)."""


def censo_superior_urls_candidatas(year: int) -> list[str]:
    """Os dois nomes possíveis do ZIP, o do padrão do ano primeiro."""
    com_da = f"{_BASE}/microdados_censo_da_educacao_superior_{year}.zip"
    sem_da = f"{_BASE}/microdados_censo_educacao_superior_{year}.zip"
    return [sem_da, com_da] if year >= _PRIMEIRO_ANO_SEM_DA else [com_da, sem_da]


def _censo_superior_entry(
    year: int, *, pending_publication: bool = False
) -> DatasetEntry:
    entry = DatasetEntry(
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
    if pending_publication:
        entry["pending_publication"] = True
    return entry


def censo_superior_entries(hoje: dt.date | None = None) -> list[DatasetEntry]:
    """Edições de 1995 até o ano de ``hoje`` (padrão: data corrente)."""
    hoje = hoje or dt.date.today()
    esperado = ultimo_ano_esperado(hoje, CENSO_SUPERIOR_MES_DE_CORTE)
    return [
        _censo_superior_entry(year, pending_publication=year > esperado)
        for year in range(PRIMEIRO_ANO, hoje.year + 1)
    ]


_censo_superior_entries: list[DatasetEntry] = censo_superior_entries()

GROUPS_CENSO_SUPERIOR: dict[str, GroupInfo] = {
    "censo_educacao_superior": {
        "name": "Censo da Educação Superior",
        "entries": _censo_superior_entries,
    },
}

GROUP_ALIASES_CENSO_SUPERIOR: dict[str, str] = {
    "censo-superior": "censo_educacao_superior",
}
