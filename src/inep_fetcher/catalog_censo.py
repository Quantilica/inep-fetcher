"""Censo Escolar (Educação Básica) catalog.

Microdados anuais do Censo Escolar, servidos em
download.inep.gov.br/dados_abertos/ (domínio diferente do ENEM, que usa
/microdados/). EXCEÇÃO confirmada: o arquivo de 2025 tem um underscore
extra antes da extensão (microdados_censo_escolar_2025_.zip).

O catálogo vai até o ano corrente, gerado na importação do módulo. A edição do
ano N sai no primeiro semestre de N+1 (``CENSO_ESCOLAR_MES_DE_CORTE``): as edições
além da esperada pelo calendário levam ``pending_publication`` (um 404 nelas é
"ainda não publicado" e não derruba a coleta). Para a edição esperada e as
anteriores, 404 continua sendo erro. O padrão de nome das edições novas é o
regular (``microdados_censo_escolar_AAAA.zip``); se o INEP o trocar de novo, o 404
depois do mês de corte avisa.
"""

import datetime as dt

from ._catalog_base import DatasetEntry, GroupInfo, ultimo_ano_esperado

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/dados_abertos"

PRIMEIRO_ANO = 1995
CENSO_ESCOLAR_MES_DE_CORTE = 6
"""Mês a partir do qual a edição do ano anterior já deveria estar publicada
(estimativa do calendário usual do INEP, sem consulta à fonte)."""


def _censo_url(year: int) -> str:
    if year == 2025:
        return f"{_BASE}/microdados_censo_escolar_{year}_.zip"
    return f"{_BASE}/microdados_censo_escolar_{year}.zip"


def _censo_entry(year: int, *, pending_publication: bool = False) -> DatasetEntry:
    entry = DatasetEntry(
        id=f"censo-escolar-microdados-{year}",
        base_id="censo-escolar-microdados",
        name=f"Censo Escolar Microdados — {year}",
        url=_censo_url(year),
        ext="zip",
        group="censo_escolar",
        source=_SOURCE,
        year=year,
        semester=None,
        month=None,
    )
    if pending_publication:
        entry["pending_publication"] = True
    return entry


def censo_escolar_entries(hoje: dt.date | None = None) -> list[DatasetEntry]:
    """Edições de 1995 até o ano de ``hoje`` (padrão: data corrente)."""
    hoje = hoje or dt.date.today()
    esperado = ultimo_ano_esperado(hoje, CENSO_ESCOLAR_MES_DE_CORTE)
    return [
        _censo_entry(year, pending_publication=year > esperado)
        for year in range(PRIMEIRO_ANO, hoje.year + 1)
    ]


_censo_entries: list[DatasetEntry] = censo_escolar_entries()

GROUPS_CENSO_ESCOLAR: dict[str, GroupInfo] = {
    "censo_escolar": {
        "name": "Censo Escolar (Educação Básica)",
        "entries": _censo_entries,
    },
}

GROUP_ALIASES_CENSO_ESCOLAR: dict[str, str] = {
    "censo": "censo_escolar",
}
