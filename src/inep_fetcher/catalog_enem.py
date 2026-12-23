"""ENEM (Exame Nacional do Ensino Médio) catalog.

Microdados anuais do ENEM, publicados em download.inep.gov.br. Padrão de
URL confirmado sem exceções para todo o intervalo 1998-2025.

O catálogo vai até o ano corrente, gerado na importação do módulo. A edição do
ano N sai no primeiro semestre de N+1, então o ano corrente nunca está publicado
e, até o mês de corte (``ENEM_MES_DE_CORTE``), o anterior também pode não estar.
As edições além da esperada pelo calendário levam ``pending_publication``: um
404 nelas é "ainda não publicado" e não derruba a coleta. Para a edição esperada
e as anteriores, 404 continua sendo erro.
"""

import datetime as dt

from ._catalog_base import DatasetEntry, GroupInfo
from ._catalog_base import ultimo_ano_esperado as _ultimo_ano_esperado

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/microdados"

PRIMEIRO_ANO = 1998
ENEM_MES_DE_CORTE = 6
"""Mês a partir do qual a edição do ano anterior já deveria estar publicada
(estimativa do calendário usual do INEP, sem consulta à fonte)."""


def ultimo_ano_esperado(hoje: dt.date) -> int:
    """Último ano cuja edição já deveria estar publicada em ``hoje``."""
    return _ultimo_ano_esperado(hoje, ENEM_MES_DE_CORTE)


def _enem_entry(year: int, *, pending_publication: bool = False) -> DatasetEntry:
    entry = DatasetEntry(
        id=f"enem-microdados-{year}",
        base_id="enem-microdados",
        name=f"ENEM Microdados — {year}",
        url=f"{_BASE}/microdados_enem_{year}.zip",
        ext="zip",
        group="enem",
        source=_SOURCE,
        year=year,
        semester=None,
        month=None,
    )
    if pending_publication:
        entry["pending_publication"] = True
    return entry


def enem_entries(hoje: dt.date | None = None) -> list[DatasetEntry]:
    """Edições de 1998 até o ano de ``hoje`` (padrão: data corrente)."""
    hoje = hoje or dt.date.today()
    esperado = ultimo_ano_esperado(hoje)
    return [
        _enem_entry(year, pending_publication=year > esperado)
        for year in range(PRIMEIRO_ANO, hoje.year + 1)
    ]


_enem_entries: list[DatasetEntry] = enem_entries()

GROUPS_ENEM: dict[str, GroupInfo] = {
    "enem": {"name": "ENEM (Exame Nacional do Ensino Médio)", "entries": _enem_entries},
}

GROUP_ALIASES_ENEM: dict[str, str] = {}
