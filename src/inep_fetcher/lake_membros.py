"""Membros de um arquivo compactado: quais entram e com que nome e chave.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

from quantilica.core.lake import composite_file_key, file_key

from inep_fetcher.lake_bruto import _MEMBER_PRIORITY, _PLANILHA_SUFFIXES
from inep_fetcher.lake_nomes import _ascii_lower


def _dedup_same_stem(members: list[Path]) -> list[Path]:
    """Um só membro por pasta e nome-base (``a.xlsx`` e ``a.xls`` são o mesmo dado).

    O ``file_key`` usa só o stem; dois membros de mesmo stem na mesma pasta
    cairiam no mesmo arquivo do lake. Fica o de melhor formato (xlsx, xls, csv,
    txt). Membros de mesmo stem em pastas diferentes não são tocados.
    """
    best: dict[tuple[Path, str], Path] = {}
    for m in members:
        key = (m.parent, m.stem.lower())
        cur = best.get(key)
        if (
            cur is None
            or _MEMBER_PRIORITY[m.suffix.lower()] < _MEMBER_PRIORITY[cur.suffix.lower()]
        ):
            best[key] = m
    keep = set(best.values())
    return [m for m in members if m in keep]


#: pasta das planilhas de resultados do SAEB (``PLANILHAS DE RESULTADOS/``,
#: ``RESULTADOS/``), pelo começo do nome sem acento nem caixa
_PASTA_RESULTADOS = ("planilhas", "resultados")


def _resultados_saeb(
    dataset_id: str, members: list[Path], root: Path, already: list[Path]
) -> list[Path]:
    """Planilhas de resultados do SAEB, fora de ``DADOS/``, que também são dado.

    Só o ``saeb``: nos demais datasets uma pasta ``PLANILHAS/`` guarda anexos (itens
    do ENCCEJA 2014, por exemplo) e a regra de ``DADOS/`` segue valendo. São as
    planilhas (``.xlsx``/``.xls``) em pasta cujo nome começa por ``planilhas`` ou
    ``resultados``; a documentação já saiu de ``members`` (:data:`_DOC_PATTERNS`).
    """
    if dataset_id != "saeb":
        return []
    return [
        m
        for m in members
        if m not in already
        and m.suffix.lower() in _PLANILHA_SUFFIXES
        and any(
            _ascii_lower(p).startswith(_PASTA_RESULTADOS)
            for p in m.relative_to(root).parts[:-1]
        )
    ]


_ANO_NO_FIM = re.compile(r"[\s_-]+((?:19|20)\d{2})$")


def _workbook_names(
    dataset_id: str, members: list[Path], year: int | None
) -> dict[Path, str]:
    """Nome de cada membro no Parquet: o da planilha, ``stem``, na maioria.

    No ``saeb`` o ano que sobra no fim do nome da planilha e difere do da edição é
    do arquivo, não do dado: o ZIP do SAEB 2013 traz ``TS_BRASIL_2015.xlsx`` com os
    resultados da ANEB 2013. O ano sai do nome (``ts_brasil``), para a chave não
    afirmar a edição errada, a menos que dois membros passem a ter o mesmo nome.
    """
    names = {m: m.stem for m in members}
    if dataset_id != "saeb" or year is None:
        return names
    cleaned = {}
    for m in members:
        found = _ANO_NO_FIM.search(m.stem)
        if m.suffix.lower() in _PLANILHA_SUFFIXES and found and int(found[1]) != year:
            cleaned[m] = m.stem[: found.start()]
    merged = {**names, **cleaned}
    if len(set(merged.values())) < len(merged):
        return names
    return merged


def _unique_member_names(members: list[Path], root: Path) -> dict[Path, str]:
    """Nome de cada TXT para o ``file_key``: o stem, ou o caminho se repetir.

    Dois TXT de mesmo nome em pastas diferentes não podem cair no mesmo
    arquivo do lake; nesse caso o nome inclui as pastas (``alunos_x``).
    """
    stems = [m.stem.lower() for m in members]
    names: dict[Path, str] = {}
    for m, stem in zip(members, stems, strict=True):
        if stems.count(stem) > 1:
            parts = list(m.relative_to(root).with_suffix("").parts)
            lower = [p.lower() for p in parts]
            if "dados" in lower:
                parts = parts[lower.index("dados") + 1 :]
            names[m] = "_".join(parts)
        else:
            names[m] = m.stem
    return names


#: Tamanho máximo do trecho do membro (aba, arquivo dentro do ZIP) na chave do
#: Parquet. Acima disso o trecho é cortado e ganha um hash de 8 caracteres: o
#: caminho relativo ao lake chegava a 169 caracteres, perto do MAX_PATH do Windows.
_MEMBER_SLUG_CAP = 60


def _member_key(origin: Path | str, member: str | None = None) -> str:
    """``composite_file_key`` com o trecho do membro limitado a 60 caracteres.

    Só muda a chave cujo trecho passa do limite: ``<base>__<60 primeiros>_<hash>``,
    com o hash de 8 caracteres do trecho inteiro (dois membros de mesmo começo
    seguem distintos). As chaves curtas ficam como sempre foram.
    """
    key = composite_file_key(origin, member)
    if not member:
        return key
    prefix = f"{file_key(origin)}__"
    if not key.startswith(prefix):
        return key
    slug = key[len(prefix) :]
    if len(slug) <= _MEMBER_SLUG_CAP:
        return key
    digest = hashlib.sha1(slug.encode()).hexdigest()[:8]
    return f"{prefix}{slug[:_MEMBER_SLUG_CAP].rstrip('_')}_{digest}"


def _output_keys(outputs: Any) -> set[str]:
    """Chaves de arquivo de uma declaração de saídas (``ano=2013/X__a`` -> ``X__a``)."""
    return {str(o).rsplit("/", 1)[-1] for o in outputs or ()}
