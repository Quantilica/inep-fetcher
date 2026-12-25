"""Competências da redação do ENEM catalog.

Notas por competência da redação (e situação da redação), uma linha por
participante do ENEM, de 2019 a 2024. A fonte as publica na página do ENEM, em
arquivos à parte dos microdados (``competencias_redacao_enem_<ano>.zip``), com
padrão de nome uniforme. Cada edição é um dataset à parte do ``enem`` no lake
(``competencias-redacao-enem``), com as colunas próprias da redação.
"""

from ._catalog_base import DatasetEntry, GroupInfo

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/microdados"

COMPETENCIAS_REDACAO_ENEM_YEARS = (2019, 2020, 2021, 2022, 2023, 2024)


def _entry(year: int) -> DatasetEntry:
    return DatasetEntry(
        id=f"competencias-redacao-enem-microdados-{year}",
        base_id="competencias-redacao-enem-microdados",
        name=f"Competências da Redação do ENEM — {year}",
        url=f"{_BASE}/competencias_redacao_enem_{year}.zip",
        ext="zip",
        group="competencias_redacao_enem",
        source=_SOURCE,
        year=year,
        semester=None,
        month=None,
    )


GROUPS_COMPETENCIAS_REDACAO_ENEM: dict[str, GroupInfo] = {
    "competencias_redacao_enem": {
        "name": "Competências da Redação do ENEM",
        "entries": [_entry(y) for y in COMPETENCIAS_REDACAO_ENEM_YEARS],
    },
}

GROUP_ALIASES_COMPETENCIAS_REDACAO_ENEM: dict[str, str] = {
    "redacao": "competencias_redacao_enem",
}
