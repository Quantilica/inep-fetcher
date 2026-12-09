"""Prova Nacional Docente (PND) catalog.

Primeira edição da Prova Nacional Docente realizada em 2025,
publicada em maio de 2026 como programa novo de avaliação de docentes.

A fonte publica o arquivo como ``.rar`` (``microdados_pnd_2025.rar``, 200 em
2026-12-09); o nome com extensão ``.zip`` dá 404. Como o IDD 2022 e o ENADE 2022,
é RAR de verdade, então ``ext="rar"``.
"""

from ._catalog_base import DatasetEntry, GroupInfo

_SOURCE = "inep-microdados"

GROUPS_PND: dict[str, GroupInfo] = {
    "pnd": {
        "name": "Prova Nacional Docente",
        "entries": [
            DatasetEntry(
                id="pnd-microdados-2025",
                base_id="pnd-microdados",
                name="PND 2025",
                url="https://download.inep.gov.br/microdados/microdados_pnd_2025.rar",
                ext="rar",
                group="pnd",
                source=_SOURCE,
                year=2025,
                semester=None,
                month=None,
            ),
        ],
    },
}

GROUP_ALIASES_PND: dict[str, str] = {"docente": "pnd"}
