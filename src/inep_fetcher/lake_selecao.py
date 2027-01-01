"""Quais brutos converter: versão vigente, gêmeos de formato e partição.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import datetime as dt
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from quantilica.core.lake import file_key, select_current

from inep_fetcher.lake_bruto import (
    _LOOSE_SUFFIXES,
    _MEMBER_PRIORITY,
    _TABULAR_SUFFIXES,
    _UNREAD_SUFFIXES,
)
from inep_fetcher.lake_nomes import (
    DATASETS_SEM_ANO,
    _catalog_index,
    _slug,
    resolve_year,
)


def _twin_key(path: Path) -> tuple[Path, str]:
    """Pasta e identidade da publicação de um arquivo solto, para achar os gêmeos.

    Gêmeos são cópias da mesma publicação em formatos diferentes. No catálogo, a
    identidade é o prefixo da URL sem a extensão: ``X.csv`` e ``X.xls`` ficam com
    ids diferentes (``X`` e ``X-2``) e o mesmo prefixo. Fora do catálogo, vale o
    nome-base sem extensão nem ``@data`` (``a.xlsx`` e ``a.ods``).
    """
    base = file_key(path.with_suffix("").name)
    stem = _catalog_index()[1].get(_slug(base))
    return path.parent, stem or base.lower()


@dataclass
class _Selection:
    """O que o conversor faz com cada arquivo bruto vigente."""

    files: list[Path] = field(default_factory=list)  #: a converter
    twins: list[Path] = field(default_factory=list)  #: cópia em formato pior
    winners: dict[Path, Path] = field(default_factory=dict)  #: gêmeo -> o que fica
    current: set[str] = field(default_factory=set)  #: nome de todo bruto vigente
    superseded: list[Path] = field(default_factory=list)  #: versão mais antiga
    unread: list[Path] = field(default_factory=list)  #: formato que não se lê


def _select(input_dir: Path) -> _Selection:
    """Separa o bruto sob ``input_dir`` em converter, gêmeos, antigos e ilegíveis.

    Vale uma só versão de cada arquivo (``select_current``). Entre os arquivos
    soltos que são cópias da mesma publicação (:func:`_twin_key`) fica o de melhor
    formato (xlsx, xls, csv), **mesmo que o outro seja mais novo**: a planilha tem a
    precisão cheia e o CSV do INEP chega a ter um milhão de linhas vazias. Os
    outros ficam sem Parquet de propósito, e a auditoria é avisada por
    :meth:`LakeConverter.inventory`; ``convert`` emite um aviso quando o perdedor
    tem carimbo mais novo que o vencedor, para uma republicação não passar em
    silêncio. Arquivos compactados
    não têm gêmeos (cada um tem os Parquets dos seus membros). Formato de dado que
    o conversor não lê, sem cópia que se leia, vai para ``unread``.
    """
    candidates = sorted(
        p
        for p in input_dir.rglob("*")
        if p.is_file() and p.suffix.lower() in _LOOSE_SUFFIXES | _UNREAD_SUFFIXES
    )
    current = set(
        select_current(p.relative_to(input_dir).as_posix() for p in candidates)
    )
    selection = _Selection()
    vigentes: list[Path] = []
    for path in candidates:
        if path.relative_to(input_dir).as_posix() in current:
            vigentes.append(path)
            selection.current.add(path.name)
        else:
            selection.superseded.append(path)

    best: dict[tuple[Path, str], Path] = {}
    for f in vigentes:
        if f.suffix.lower() in _TABULAR_SUFFIXES:
            key = _twin_key(f)
            cur = best.get(key)
            if cur is None or (
                _MEMBER_PRIORITY[f.suffix.lower()]
                < _MEMBER_PRIORITY[cur.suffix.lower()]
            ):
                best[key] = f
    for f in vigentes:
        suffix = f.suffix.lower()
        if suffix in _UNREAD_SUFFIXES:
            if _twin_key(f) in best:
                selection.twins.append(f)
                selection.winners[f] = best[_twin_key(f)]
            else:
                selection.unread.append(f)
        elif suffix in _TABULAR_SUFFIXES and best[_twin_key(f)] != f:
            selection.twins.append(f)
            selection.winners[f] = best[_twin_key(f)]
        else:
            selection.files.append(f)
    return selection


_STAMP = re.compile(r"@(\d{8})(?:T(\d{6}))?$")


def _stamp(path: Path) -> str:
    """O carimbo ``@AAAAMMDD[THHMMSS]`` do nome do arquivo, ou vazio."""
    match = _STAMP.search(path.with_suffix("").name)
    return f"{match[1]}{match[2] or '000000'}" if match else ""


def _stamp_time(path: Path) -> dt.datetime:
    """O carimbo do nome do arquivo como data e hora UTC (meia-noite sem hora)."""
    stamp = _stamp(path)
    if not stamp:
        return dt.datetime.min.replace(tzinfo=dt.UTC)
    return dt.datetime.strptime(stamp, "%Y%m%d%H%M%S").replace(tzinfo=dt.UTC)


def _partition_values(path: Path, dataset_id: str) -> dict[str, Any] | None:
    """Os valores de partição do arquivo, ou ``None`` se o ano não se acha."""
    if dataset_id in DATASETS_SEM_ANO:
        return {}
    year = resolve_year(path)
    return None if year is None else {"ano": year}
