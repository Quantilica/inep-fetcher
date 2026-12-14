"""Indicador de Diferença entre os Desempenhos Observado e Esperado (IDD) catalog.

Indicador que compara o desempenho observado dos alunos em avaliações nacionais
com o desempenho esperado para sua série, com edições de 2014 a 2019 (arquivos
``.7z``) e de 2021 a 2023 (arquivos ``.zip``; o de 2022 é, na verdade, um RAR5).
Não há edição de 2020. Os nomes sem o sufixo de formato certo
(``microdados_IDD_2014.zip``) respondem 404.
"""

from ._catalog_base import DatasetEntry, GroupInfo

_SOURCE = "inep-microdados"
_BASE = "https://download.inep.gov.br/microdados"


def _entry(year: int, ext: str) -> DatasetEntry:
    return DatasetEntry(
        id=f"idd-microdados-{year}",
        base_id="idd-microdados",
        name=f"IDD {year}",
        url=f"{_BASE}/microdados_IDD_{year}.{ext}",
        ext=ext,
        group="idd",
        source=_SOURCE,
        year=year,
        semester=None,
        month=None,
    )


GROUPS_IDD: dict[str, GroupInfo] = {
    "idd": {
        "name": "Indicador de Diferença entre os Desempenhos Observado e Esperado",
        "entries": [
            *[_entry(y, "7z") for y in range(2014, 2020)],
            *[_entry(y, "zip") for y in range(2021, 2024)],
        ],
    },
}

GROUP_ALIASES_IDD: dict[str, str] = {}
