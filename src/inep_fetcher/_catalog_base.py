"""Shared types and helper constructors for INEP dataset catalogs."""

import datetime as dt
from typing import NotRequired, TypedDict


class DatasetEntry(TypedDict):
    id: str
    base_id: str
    name: str
    url: str
    ext: str  # "zip" | "rar" — .rar: ENADE 2022 e PND 2025
    group: str
    source: str
    year: int | None
    semester: int | None  # N/A for INEP — always None
    month: int | None  # N/A for INEP — always None
    # Edição que o catálogo gera antes de a fonte publicá-la: 404 não é erro
    # (o ``sync`` a conta como pulada; ver ``FetcherApp``, quantilica-cli >= 0.30).
    pending_publication: NotRequired[bool]


class GroupInfo(TypedDict):
    name: str
    entries: list[DatasetEntry]


def _static(
    group: str,
    source: str,
    id_: str,
    name: str,
    url: str,
    ext: str,
    year: int | None = None,
) -> DatasetEntry:
    return DatasetEntry(
        id=id_,
        base_id=id_,
        name=name,
        url=url,
        ext=ext,
        group=group,
        source=source,
        year=year,
        semester=None,
        month=None,
    )


def ultimo_ano_esperado(hoje: dt.date, mes_de_corte: int) -> int:
    """Último ano cuja edição anual já deveria estar publicada em ``hoje``.

    A edição do ano N sai depois do fim de N: a partir do mês de corte de N+1 ela
    é esperada; antes dele, a esperada é a de N-1. Estimativa do calendário usual
    do INEP, não dado da fonte.
    """
    return hoje.year - 1 if hoje.month >= mes_de_corte else hoje.year - 2
