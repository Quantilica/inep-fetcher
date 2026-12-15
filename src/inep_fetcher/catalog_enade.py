"""ENADE (Exame Nacional de Desempenho dos Estudantes) catalog.

Nomenclatura irregular confirmada via curl: sufixo _LGPD aparece e some
entre edições (2004-2009 e 2012-2019 o têm; 2010, 2011, 2021 e 2023 não), 2020
não existe (ENADE não aplicado — pandemia), e 2022 é o único ENADE em .rar.
As edições de 2004 a 2009 só existem com o sufixo ``_LGPD``: o nome sem ele
(``microdados_enade_2004.zip``) responde 404, o que levou, em 2026-10-12, a
tomá-las por removidas.
O Enade de 2025 foi dividido pela fonte: bacharelados e CST estão em
``microdados_enade_bacharelado_CST_2025.zip`` (aqui) e as licenciaturas em
``microdados_enade_licenciaturas_2025.zip`` (grupo ``enade_licenciaturas``).
"""

from ._catalog_base import DatasetEntry, GroupInfo

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/microdados"


def _entry(year: int, url: str, ext: str = "zip") -> DatasetEntry:
    return DatasetEntry(
        id=f"enade-microdados-{year}",
        base_id="enade-microdados",
        name=f"ENADE Microdados — {year}",
        url=url,
        ext=ext,
        group="enade",
        source=_SOURCE,
        year=year,
        semester=None,
        month=None,
    )


_enade_entries: list[DatasetEntry] = [
    *[_entry(y, f"{_BASE}/microdados_enade_{y}_LGPD.zip") for y in range(2004, 2010)],
    *[_entry(y, f"{_BASE}/microdados_enade_{y}.zip") for y in range(2010, 2012)],
    *[_entry(y, f"{_BASE}/microdados_enade_{y}_LGPD.zip") for y in range(2012, 2020)],
    # 2020: não existe (ENADE não foi aplicado)
    _entry(2021, f"{_BASE}/microdados_enade_2021.zip"),
    _entry(2022, f"{_BASE}/microdados_enade_2022_LGPD.rar", ext="rar"),
    _entry(2023, f"{_BASE}/microdados_enade_2023.zip"),
    # 2024: a fonte não publica microdados
    # 2025: ciclo de bacharelados e cursos superiores de tecnologia (CST); o
    # nome do arquivo traz "bacharelado_CST" antes do ano. As licenciaturas de
    # 2025 têm grupo próprio (catalog_enade_licenciaturas.py).
    _entry(2025, f"{_BASE}/microdados_enade_bacharelado_CST_2025.zip"),
]

GROUPS_ENADE: dict[str, GroupInfo] = {
    "enade": {
        "name": "ENADE (Exame Nacional de Desempenho dos Estudantes)",
        "entries": _enade_entries,
    },
}

GROUP_ALIASES_ENADE: dict[str, str] = {}
