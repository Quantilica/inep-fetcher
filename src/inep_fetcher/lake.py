"""Convert raw INEP microdata and educational indicators into the Hive lake.

Datasets in the Lake:
- Microdata: ``enem``, ``competencias-redacao-enem``, ``censo-escolar``,
  ``censo-educacao-superior``, ``saeb``, ``enade``, ``ana``, ``encceja``,
  ``censo-magisterio``, ``enade-licenciaturas``, ``enamed``, ``pnd``, ``pnera``,
  ``pesquisa-discriminacao``, ``idd``, ``enem-por-escola``, ``talis``.
- Indicadores Educacionais: 18 groups (``adequacao-formacao-docente``,
  ``complexidade-gestao-escola``, ``esforco-docente``, ``fluxo-educacao-superior``,
  ``qualidade-educacao-superior``, ``trajetoria-educacao-superior``,
  ``financeiros``, ``media-alunos-por-turma``, ``media-horas-aula-diaria``,
  ``nivel-socioeconomico``, ``docentes-curso-superior``, ``docentes-pos-graduacao``,
  ``regularidade-corpo-docente``, ``remuneracao-docentes``,
  ``taxas-distorcao-idade-serie``, ``taxas-nao-resposta``,
  ``taxas-rendimento-escolar``, ``taxas-transicao``).

The Parquet is typed (``quantilica.schema_version`` 2) wherever the dataset has a
packaged column contract (``contratos/<dataset_id>.columns.toml``, read by
:func:`contrato`): the contract names the lake columns, matches them to the header
of every edition (``nome_na_fonte``) and says how each value is parsed. A column of
the source that the contract does not declare, or a value that does not parse beyond
the contract's tolerance, fails the file with the engine's full message.
"""

from __future__ import annotations

import codecs
import csv
import datetime as dt
import hashlib
import json
import logging
import os
import re
import shutil
import unicodedata
import zipfile
from contextlib import ExitStack
from dataclasses import dataclass, field
from functools import cache
from importlib import resources
from pathlib import Path
from typing import Any

try:
    import duckdb
    import polars as pl
    import pyarrow as pa
    import pyarrow.parquet as pq
    from quantilica.analytics import DataContract, Field
    from quantilica.analytics.lake import (
        META_FILE_KEY,
        META_MEMBERS,
        ConvertResult,
        LakeError,
        LakeWriter,
        output_id,
    )
    from quantilica.analytics.lake_comum import load_packaged_contract, one_line
    from quantilica.core.lake import (
        SCHEMA_VERSION,
        DatasetDescriptor,
        Planned,
        composite_file_key,
        dataset_lock,
        file_key,
        partition_dir,
        partition_types_for,
        select_current,
    )
except ImportError as exc:
    raise ImportError(
        "inep_fetcher.lake requer o extra 'analysis': "
        "uv add 'inep-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from inep_fetcher import __version__
from inep_fetcher._archive import extract_archive, scratch_dir
from inep_fetcher.csv_clean import clean_csv, detect_separator
from inep_fetcher.enem_epocas import (
    EdicaoDesconhecida,
    PerguntaProvisoria,
    perguntas_provisorias,
    traduzir_cabecalho,
)
from inep_fetcher.planilha import data_sheets, read_planilha
from inep_fetcher.sas_layout import (
    LAYOUT_FIXES,
    SasLayout,
    parse_sas_input,
    peek_infile,
)

logger = logging.getLogger(__name__)

SOURCE_ID = "inep"

MICRODATA_GROUPS = [
    "enem",
    "competencias-redacao-enem",
    "censo-escolar",
    "censo-educacao-superior",
    "saeb",
    "enade",
    "ana",
    "encceja",
    "censo-magisterio",
    "enade-licenciaturas",
    "enamed",
    "pnd",
    "pnera",
    "pesquisa-discriminacao",
    "idd",
    "enem-por-escola",
    "talis",
]

INDICADORES_GROUPS = [
    "adequacao-formacao-docente",
    "complexidade-gestao-escola",
    "esforco-docente",
    "fluxo-educacao-superior",
    "qualidade-educacao-superior",
    "trajetoria-educacao-superior",
    "financeiros",
    "media-alunos-por-turma",
    "media-horas-aula-diaria",
    "nivel-socioeconomico",
    "docentes-curso-superior",
    "docentes-pos-graduacao",
    "regularidade-corpo-docente",
    "remuneracao-docentes",
    "taxas-distorcao-idade-serie",
    "taxas-nao-resposta",
    "taxas-rendimento-escolar",
    "taxas-transicao",
]

ALL_DATASETS = sorted(MICRODATA_GROUPS + INDICADORES_GROUPS)

_DOC_PATTERNS = (
    "dicionario",
    "leia_me",
    "leia-me",
    "leiame",
    "anexo",
    "manual",
    "documentacao",
)

# Ano de referência no nome: quatro dígitos (1900-2099) que não fazem parte de
# outro número. Pode vir colado em letras (``cpc2013``, ``enade2016``,
# ``edicao2018``), mas não de dígitos (``@20240820``, ``04122017``).
_YEAR = re.compile(r"(?<!\d)(?P<ano>(?:19|20)\d{2})(?!\d)")
# Dia e mês (1 a 2 dígitos cada) logo antes ou logo depois do ano: ``23-05-2011``,
# ``2014-03-14``. O ano de uma data de publicação não é o ano de referência.
_DATE_BEFORE = re.compile(r"(?<!\d)(\d{1,2})[-_.](\d{1,2})[-_.]$")
_DATE_AFTER = re.compile(r"^[-_.](\d{1,2})[-_.](\d{1,2})(?!\d)")
# Rótulo de período do catálogo (``Qualidade ... — 2013 (cpc2013_...)``): o ano
# que o INEP dá à edição, para o nome que não o traz (``conceito_enade_licenciaturas``).
_CATALOG_LABEL = re.compile(r"—\s*(?P<ano>(?:19|20)\d{2})\b")

#: Datasets que não se dividem por ano: um arquivo estático ou agregado de vários
#: anos. Os demais são particionados por ``ano=``, e arquivo sem ano identificável
#: neles é erro (``ConvertResult.errors``), nunca uma partição de outra
#: profundidade. Um dataset novo sem ano no nome entra aqui de propósito.
DATASETS_SEM_ANO = frozenset({"enem-por-escola", "financeiros"})

#: Arquivos soltos que o conversor lê, e os de dado que ele não lê (erro explícito
#: em vez de sumir da cobertura).
_PLANILHA_SUFFIXES = {".xlsx", ".xls"}
_ARCHIVE_SUFFIXES = {".zip", ".7z", ".rar"}
_TABULAR_SUFFIXES = {".csv"} | _PLANILHA_SUFFIXES
_LOOSE_SUFFIXES = _TABULAR_SUFFIXES | _ARCHIVE_SUFFIXES
_UNREAD_SUFFIXES = {
    ".ods",
    ".xlsm",
    ".xlsb",
    ".tsv",
    ".dbf",
    ".sav",
    ".dta",
    ".parquet",
    ".tar",
    ".gz",
    ".tgz",
    ".bz2",
    ".xz",
}


def resolve_dataset(path: Path) -> str | None:
    """Infer dataset id from parent directory or filename."""
    parent = path.parent.name.lower().replace("_", "-")
    if parent in ALL_DATASETS:
        return parent
    grandparent = path.parent.parent.name.lower().replace("_", "-")
    if grandparent in ALL_DATASETS:
        return grandparent
    # Pelo prefixo do nome: vale o mais longo (``enade-licenciaturas`` antes de
    # ``enade``) e o prefixo não pode ser seguido de letra (``ana`` não casa
    # ``analise``; ``enem2023`` casa ``enem``).
    norm_name = path.name.lower().replace("_", "-")
    for ds in sorted(ALL_DATASETS, key=len, reverse=True):
        if norm_name.startswith(ds) and (
            len(norm_name) == len(ds) or not norm_name[len(ds)].isalpha()
        ):
            return ds
    return None


def _is_date_part(a: str, b: str) -> bool:
    """Par ``dd``/``mm`` (em qualquer ordem) de uma data: 1-31 e 1-12."""
    first, second = int(a), int(b)
    return 1 <= first <= 31 and 1 <= second <= 31 and min(first, second) <= 12


def _year_of_name(name: str) -> int | None:
    """Ano de referência no nome do arquivo, ou ``None`` se o nome não tem.

    Vale o primeiro ano que não seja parte de uma data de publicação
    (``23-05-2011``, ``2014-03-14``); só com datas, o primeiro delas. Num
    intervalo (``2010-2024``, ``2007-2008``) vale o primeiro: é o ano de início, o
    mesmo de sempre.
    """
    # Tudo de ``@`` em diante é carimbo de versão (``@20240820``, ``@2024-v2``):
    # nunca é o ano de referência.
    stem = file_key(name).split("@", 1)[0]
    first: int | None = None
    for match in _YEAR.finditer(stem):
        year = int(match["ano"])
        before = _DATE_BEFORE.search(stem[: match.start()])
        after = _DATE_AFTER.match(stem[match.end() :])
        is_date = any(m and _is_date_part(m[1], m[2]) for m in (before, after))
        if not is_date:
            return year
        if first is None:
            first = year
    return first


def _slug(text: str) -> str:
    """Minúsculas sem acento, com cada trecho fora de ``a-z0-9`` virando ``-``.

    ``Indicador_INSE_por_Escola`` e ``indicador-inse-por-escola`` dão o mesmo.
    """
    return re.sub(r"[^a-z0-9]+", "-", _ascii_lower(text)).strip("-")


@cache
def _catalog_index() -> tuple[dict[str, int], dict[str, str]]:
    """Do catálogo, por nome-base do arquivo: ``(ano de referência, prefixo da URL)``.

    A chave é o ``base_id`` da edição (:func:`_slug`), que é o nome do arquivo bruto
    sem extensão nem ``@data``. Só entram as edições sem ``year`` (os indicadores);
    as demais levam o ano no nome. O ano é o rótulo de período do nome da edição
    (``— 2013 (...)``), o primeiro de um intervalo; a edição sem rótulo de ano não
    entra no primeiro dicionário. O prefixo da URL (sem a extensão) é o mesmo para
    as cópias de uma publicação em formatos diferentes (``X.csv`` e ``X.xls``, que
    o catálogo guarda como ``X`` e ``X-2``).
    """
    from inep_fetcher.catalog import GROUPS

    years: dict[str, int] = {}
    stems: dict[str, str] = {}
    for info in GROUPS.values():
        for entry in info["entries"]:
            if entry["year"] is not None:
                continue
            key = _slug(entry["base_id"])
            stems[key] = entry["url"].rsplit(".", 1)[0].lower()
            label = _CATALOG_LABEL.search(entry["name"])
            if label:
                years[key] = int(label["ano"])
    return years, stems


def resolve_year(path: Path) -> int | None:
    """Ano de referência de um arquivo bruto, ou ``None`` se não há como saber.

    Em ordem: o ano no nome do arquivo (:func:`_year_of_name`); a pasta de quatro
    dígitos que o contém; o rótulo de período da edição no catálogo (achada pelo
    nome-base do arquivo, sem diferença de caixa nem de separador), para o nome que
    não traz o ano (``conceito-enade-licenciaturas``,
    ``nivel-socioeconomico-indicador-inse-por-escola``).
    """
    year = _year_of_name(path.name)
    if year is not None:
        return year
    if path.parent.name.isdigit() and len(path.parent.name) == 4:
        return int(path.parent.name)
    return _catalog_index()[0].get(_slug(file_key(path.name)))


def _ascii_lower(text: str) -> str:
    """Minúsculas sem acento ("DICIONÁRIO" -> "dicionario")."""
    nfkd = unicodedata.normalize("NFKD", text)
    return nfkd.encode("ascii", "ignore").decode("ascii").lower()


# Ordem de preferência no empate. O SAEB 2021+ (educação infantil, diretor e
# secretário municipal) usa "|".
_SEPARATORS = (";", ",", "|", "\t")


def _first_line_separator(path: Path) -> str | None:
    """Separador mais frequente na primeira linha, ou None se não houver nenhum."""
    with open(path, "rb") as f:
        line = f.readline().decode("latin-1", errors="ignore")
    counts = [(line.count(s), -i, s) for i, s in enumerate(_SEPARATORS)]
    best = max(counts)
    return best[2] if best[0] else None


def _detect_separator(path: Path) -> str:
    """Sniff CSV delimiter from the first line (defaulting to semicolon)."""
    try:
        return _first_line_separator(path) or ";"
    except Exception as exc:  # noqa: BLE001 - sniffing é heurístico, nunca aborta
        logger.debug("%s: sniffing de separador falhou (%s); usando ';'", path, exc)
        return ";"


def _require_separator(path: Path) -> None:
    """Falha se a primeira linha não tem separador conhecido (não é CSV delimitado).

    Sem isso o DuckDB lê um TXT de largura fixa como tabela de uma coluna só e
    o lake recebe um Parquet sem sentido, sem nenhum erro.
    """
    if _first_line_separator(path) is None:
        raise LakeError(
            f"{path.name}: separador de colunas não detectado "
            "(não é CSV delimitado; largura fixa precisa de layout)"
        )


#: Tamanho do bloco com que o texto é conferido (a verificação lê o arquivo todo).
_ENCODING_CHUNK = 4 * 1024 * 1024


def _text_encoding(path: Path) -> str:
    """Codificação de um CSV/TXT do INEP: ``utf-8`` ou ``latin-1``.

    O padrão da casa é latin-1 (o ENEM, os censos, o SAEB); alguns arquivos vêm em
    UTF-8, com BOM ou sem (os TXT do Enamed, os CSV do Censo da Educação Superior
    2025, o ``TS_ITEM`` do ANA), e lidos como latin-1 viram ``Ã§`` no dado e ``ï»¿``
    colado ao nome da primeira coluna (``NU_ANO`` virava ``inu_ano``). Vale UTF-8 se
    o arquivo inteiro é UTF-8 válido e tem o BOM ou ao menos um byte fora do ASCII.
    Só ASCII devolve ``latin-1``, o que não muda nada na saída. Um byte inválido em
    UTF-8 devolve ``latin-1`` na hora, sem ler o resto (com aviso, se o arquivo tem
    BOM: o chamador lê então uma cópia sem o BOM).
    """
    decoder = codecs.getincrementaldecoder("utf-8")()
    non_ascii = False
    bom = False
    try:
        with open(path, "rb") as fh:
            first = True
            while chunk := fh.read(_ENCODING_CHUNK):
                if first:
                    bom = chunk.startswith(codecs.BOM_UTF8)
                    first = False
                non_ascii = non_ascii or not chunk.isascii()
                decoder.decode(chunk)
        decoder.decode(b"", final=True)  # sequência cortada no fim do arquivo
    except UnicodeDecodeError as exc:
        if bom:
            logger.warning(
                "%s: começa com BOM de UTF-8 mas tem bytes que não são UTF-8 "
                "válido (%s); lido como latin-1, sem o BOM",
                path.name,
                exc.reason,
            )
        return "latin-1"
    return "utf-8" if bom or non_ascii else "latin-1"


#: Linha de arquivo de checksum: hash hex de MD5 (32), SHA-1 (40), SHA-256 (64) ou
#: SHA-512 (128) dígitos, espaço(s), ``*`` opcional do modo binário e o nome do
#: arquivo, que termina em extensão (formato do ``md5sum``/``sha256sum``).
_CHECKSUM_LINE = re.compile(
    r"^(?P<hash>[0-9a-fA-F]{128}|[0-9a-fA-F]{64}|[0-9a-fA-F]{40}|[0-9a-fA-F]{32})"
    r"\s+\*?\S.*\.\w{2,5}$"
)
_CHECKSUM_SUFFIXES = {".md5", ".sha1", ".sha256", ".sha512"}
#: Um checksum tem poucas linhas; acima disso o arquivo não é checksum.
_CHECKSUM_MAX_BYTES = 64 * 1024


def _is_checksum_file(path: Path) -> bool:
    """Arquivo de checksum (``<hash> *nome`` por linha) que acompanha o dado.

    Pela extensão (``.md5``, ``.sha1``, ``.sha256``, ``.sha512``) ou, para
    ``.txt``/``.csv``, pelo conteúdo: arquivo pequeno em que toda linha não
    vazia casa o formato do ``md5sum`` e que tem ao menos uma letra ``a-f`` nos
    hashes (um TXT de largura fixa só de dígitos não é checksum). O INEP põe
    ``tx_rend_escolas_2023.txt`` ao lado do ``.xlsx`` e do ``.ods``.
    """
    if path.suffix.lower() in _CHECKSUM_SUFFIXES:
        return True
    if path.suffix.lower() not in {".txt", ".csv"}:
        return False
    try:
        if path.stat().st_size > _CHECKSUM_MAX_BYTES:
            return False
        text = path.read_bytes().decode("latin-1")
    except OSError:
        return False
    hashes: list[str] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        m = _CHECKSUM_LINE.match(line)
        if m is None:
            return False
        hashes.append(m["hash"])
    return bool(hashes) and any(c in "abcdefABCDEF" for h in hashes for c in h)


def _is_lock_or_checksum(path: Path) -> bool:
    """Lock file do Office (``~$X``) ou checksum (``md5_X``, ``X.md5``, conteúdo)."""
    return (
        path.name.startswith("~$")
        or path.name.lower().startswith("md5_")
        or _is_checksum_file(path)
    )


_MEMBER_PRIORITY = {".xlsx": 0, ".xls": 1, ".csv": 2, ".txt": 3}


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


def _fixed_width_frame(
    txt: Path, layout: SasLayout, workdir: Path, *, as_text: bool = False
) -> pl.LazyFrame:
    """TXT de largura fixa (latin-1) como LazyFrame com uma coluna por campo.

    Com ``as_text`` (dataset com contrato de colunas), o campo numérico sem casas
    decimais sai como texto, sem espaços e com o ``.`` do SAS (ausente) como nulo: o
    contrato decide se é código (zeros à esquerda preservados) ou inteiro. O campo com
    casas decimais continua ``Float64``.

    O arquivo é regravado em UTF-8 por blocos (o Polars só lê latin-1 pelo
    modo com perda), depois lido como uma coluna de linhas inteiras e fatiado
    por campo; o ``sink_parquet`` da escrita processa em fluxo. Texto: sem
    espaços nas pontas, vazio vira nulo. Número: ``TRY_CAST`` (o que não for
    número, como o "." do SAS, vira nulo); com decimais ``w.d`` e sem ponto no
    campo, o valor é dividido por 10^d, como o informato do SAS.
    """
    utf8 = workdir / f"{abs(hash(txt))}.utf8"
    longest = 0
    with (
        open(txt, encoding="latin-1", newline="") as src,
        open(utf8, "w", encoding="utf-8", newline="") as dst,
    ):
        for line in src:
            longest = max(longest, len(line.rstrip("\r\n")))
            dst.write(line)
    lines = pl.scan_csv(
        utf8,
        has_header=False,
        separator="\x1f",
        quote_char=None,
        new_columns=["linha"],
        schema={"linha": pl.String},
    )
    exprs = []
    for f in layout.fields:
        if f.start > longest:
            # Além do fim das linhas: com MISSOVER o SAS lê como ausente.
            logger.warning(
                "%s: campo %s (posição %d) começa depois do fim das linhas "
                "(%d colunas); coluna nula",
                txt.name,
                f.name,
                f.start,
                longest,
            )
            dtype = (
                pl.String
                if not f.numeric or (as_text and f.decimals == 0)
                else (pl.Int64 if f.decimals == 0 else pl.Float64)
            )
            exprs.append(pl.lit(None, dtype=dtype).alias(f.name))
            continue
        raw = pl.col("linha").str.slice(f.start - 1, f.width).str.strip_chars()
        if not f.numeric:
            expr = pl.when(raw.str.len_chars() > 0).then(raw)
        elif f.decimals == 0 and as_text:
            expr = pl.when((raw.str.len_chars() > 0) & (raw != ".")).then(raw)
        elif f.decimals == 0:
            expr = raw.cast(pl.Int64, strict=False)
        else:
            num = raw.cast(pl.Float64, strict=False)
            expr = (
                pl.when(raw.str.contains(".", literal=True))
                .then(num)
                .otherwise(num / 10**f.decimals)
            )
        exprs.append(expr.alias(f.name))
    return lines.select(exprs)


def _check_layout_fix(txt: Path, layout: SasLayout) -> None:
    """Confere nas 200 primeiras linhas a correção de layout aplicada ao script.

    Raises:
        ValueError: os dados não confirmam o deslocamento.
    """
    fix = layout.fix
    if fix is None:
        return
    lines: list[str] = []
    with open(txt, encoding="latin-1", newline="") as f:
        for line in f:
            if line.strip():
                lines.append(line.rstrip("\r\n"))
            if len(lines) >= 200:
                break
    if not lines:
        raise ValueError("correção de layout não validada: arquivo sem dados")
    by_name = {f.name: f for f in layout.fields}
    for name in fix.dotted:
        f = by_name[name]
        if not all("." in line[f.start - 1 : f.end] for line in lines):
            raise ValueError(
                f"correção de layout não validada: {name} sem ponto decimal"
            )
    for name, (low, high) in fix.ranges.items():
        f = by_name[name]
        for line in lines:
            raw = line[f.start - 1 : f.end].strip()
            if not raw.isdigit() or not low <= int(raw) <= high:
                raise ValueError(
                    f"correção de layout não validada: {name}={raw!r} "
                    f"fora de {low}-{high}"
                )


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


def _convert_fixed_width(
    path: Path,
    root: Path,
    year: int | None,
    writer: LakeWriter,
    part_vals: dict[str, Any],
    result: ConvertResult,
    dataset_id: str,
) -> set[str] | None:
    """SAEB 1995-2005: TXT de largura fixa em ``DADOS/`` + scripts SAS de layout.

    ``root`` é a pasta onde o ZIP foi extraído. Devolve ``None`` quando o ZIP
    não tem esse formato (o chamador segue pelo caminho de CSV); do contrário,
    as chaves de arquivo que este conversor declarou para o ZIP, que o chamador
    usa na poda. Não se relê a declaração dos rodapés: com ``force`` (ou uma
    declaração não reconhecida) ela vem vazia e a poda apagaria o que acabou de
    ser gravado. Os ZIPs
    dentro de ``DADOS/`` (1999) são extraídos um nível. Cada TXT é pareado ao
    layout pelo nome do ``INFILE``; TXT sem layout, layout sem TXT e script
    inválido entram em ``result.errors`` sem derrubar os demais.
    """
    scripts = sorted(
        m
        for m in root.rglob("*")
        if m.is_file() and m.suffix.lower() == ".sas" and not m.name.startswith("~$")
    )
    if not scripts:
        return None

    def in_dados(m: Path) -> bool:
        return "dados" in {p.lower() for p in m.relative_to(root).parts[:-1]}

    for inner in sorted(root.rglob("*")):
        if inner.is_file() and inner.suffix.lower() == ".zip" and in_dados(inner):
            extract_archive(inner, inner.parent / inner.stem)
    txts = sorted(
        m
        for m in root.rglob("*")
        if m.is_file()
        and m.suffix.lower() == ".txt"
        and in_dados(m)
        and not _is_lock_or_checksum(m)
        and not any(
            doc in _ascii_lower(m.relative_to(root).as_posix()) for doc in _DOC_PATTERNS
        )
    )
    if not txts:
        return None

    # Primeiro se decide, sem gravar, o que cada TXT e cada script dá (a ordem dos
    # erros é a de sempre); depois se grava. Assim as saídas do ZIP são conhecidas
    # antes da primeira gravação e cada Parquet as declara (``origin_outputs``).
    # Os TXT sem layout, de layout divergente ou que falham ficam na lista e nunca
    # são gravados, e um erro sem TXT (script inválido, dado ausente) entra com um
    # id que nunca é gravado: a declaração fica incompleta e o ZIP é reaberto a
    # cada build, onde o erro volta a ser contado.
    plan: list[
        tuple[str, Any, Any]
    ] = []  # ("erro", mensagem, id) | ("grava", txt, layout)
    sentinels: list[str] = []

    def erro(message: str, ref: str | None = None) -> None:
        plan.append(("erro", message, None))
        if ref is not None:
            sentinels.append(f"{output_id(part_vals, _member_key(path, ref))}#erro")

    layouts: dict[str, list[tuple[Path, SasLayout]]] = {}
    broken: set[str] = set()
    for script in scripts:
        text = script.read_text(encoding="latin-1")
        fix = LAYOUT_FIXES.get((year, peek_infile(text) or "")) if year else None
        try:
            layout = parse_sas_input(text, fix)
        except ValueError as exc:
            erro(f"{path.name}: {script.name}: {exc}", script.name)
            name = peek_infile(text)
            if name:
                broken.add(name)
            continue
        layouts.setdefault(layout.infile, []).append((script, layout))

    names = _unique_member_names(txts, root)
    matched: set[str] = set()
    for txt in txts:
        name = txt.name.lower()
        cands = layouts.get(name, [])
        if not cands:
            if name not in broken:
                erro(f"{path.name}: {txt.name}: sem layout SAS")
            continue
        matched.add(name)
        if any(c[1].fields != cands[0][1].fields for c in cands):
            erro(
                f"{path.name}: {txt.name}: layouts SAS divergentes "
                f"({', '.join(c[0].name for c in cands)})"
            )
            continue
        plan.append(("grava", txt, cands[0][1]))
    for name, cands in sorted(layouts.items()):
        if name not in matched:
            script = cands[0][0].name
            erro(
                f"{path.name}: {script}: arquivo de dados {name} não encontrado",
                script,
            )

    outputs = [
        output_id(part_vals, _member_key(path, names[txt])) for txt in txts
    ] + sentinels
    for kind, first, second in plan:
        if kind == "erro":
            result.errors.append(first)
            continue
        txt, layout = first, second
        try:
            _check_layout_fix(txt, layout)
            with scratch_dir() as work:
                written = writer.write_polars(
                    _fixed_width_frame(
                        txt, layout, Path(work), as_text=tem_contrato(dataset_id)
                    ),
                    path,
                    partitions=part_vals,
                    file_key_name=_member_key(path, names[txt]),
                    converter=_converter_tag(),
                    origin_outputs=outputs,
                    contract=_contract(dataset_id),
                )
        except Exception as exc:
            result.errors.append(f"{path.name}: {txt.name}: {one_line(exc)}")
            continue
        if written.status == "skipped":
            result.skipped += 1
        else:
            result.converted += 1
    return _output_keys(outputs)


#: Colunas decimais de cada dataset, fixas para todas as edições e arquivos (nome no
#: lake). O tipo é decidido pelo nome, nunca pelo conteúdo de um arquivo: com uma
#: decisão por arquivo, a mesma coluna sairia ``DOUBLE`` numa edição e texto noutra
#: (uma edição com decimal de ponto, ou sem nenhum valor decimal), e as partições
#: do dataset deixariam de ter o mesmo esquema. Os TXT do Enade das Licenciaturas e
#: da PND trazem decimais com vírgula (``-2,46117``); o ``talis`` 2024, com vírgula
#: (``304,64572547``) e o de 2018, com ponto (``299.26258``). O ``enade`` tem ponto
#: de 2010 a 2023 e vírgula em 2025 (``10,287``).
#:
#: ``talis``: os pesos (``*wgt*``, dos 100 pesos de replicação) e as escalas e razões
#: derivadas, ``t3``/``t4`` e a sigla da escala (``t4stratio``, ``t3coop``), mais
#: ``stratio``, ``taratio`` e ``tpratio`` sem prefixo (2018). Fora ficam as variáveis
#: derivadas de código (``t4tagegr``, ``t3placma``), os itens de questionário e a
#: ``version``, que é código de arquivo.
_TALIS_ESCALAS = (
    "adle|advdrt|autch|blfdrt|chfat|clain|clasm|clibul|clsdis|cogac|coles|comsel|coop"
    "|disc|divp|drtiia|drtwci|effpd|emps|exch|exinf|fulfil|gromst|instle|jobsa|jobsat"
    "|joytch|jsenv|jsenvt|jspro|jsprot|mopu|mosu|oppart|pacad|pacadt|pble|pcom|pdbar"
    "|pdbr|pdeli|pdgenp|pdiv|pdivb|pdivbf|pdped|pdsubmp|perut|pjobsa|pjobsat|pjsenv"
    "|pjsenvt|pjspro|pjsprot|placsn|pleadp|pleads|poppart|porgin|ptlead|pwels|pwload"
    "|relead|satat|secls|sedrt|seeng|sefe|seins|self|semul|sesdev|sesen|socut|stake"
    "|stbeh|stratio|stud|stuhar|taratio|team|tlead|tpra|tpratio|ttaratio|ttlratio"
    "|ttnratio|valp|wels|wload|wloadt"
)
_NOTAS = re.compile(r"proficiencia|nt_obj|nt_dis|nt_ger")
#: ``enade``: as notas ``nt_*`` (geral, formação geral e componente específico, com as
#: partes objetiva e discursiva, as dimensões ``_d1``..``_d3`` e as da língua e das
#: ciências, ``_pt``/``_ct``). Fora ficam as contagens (``nu_item_*``, ``qt_acertos``,
#: ``nu_idade``), que são inteiros, e os códigos e vetores de resposta.
_NOTAS_ENADE = re.compile(r"nt_(?:ger|fg|ce|obj|dis)(?:_[a-z0-9]+)*")
COLUNAS_DECIMAIS: dict[str, re.Pattern[str]] = {
    "enade": _NOTAS_ENADE,
    "pnd": _NOTAS,
    "enade-licenciaturas": _NOTAS,
    "talis": re.compile(rf".*wgt.*|t[34](?:{_TALIS_ESCALAS})|stratio|taratio|tpratio"),
}

#: Versão do contrato dos datasets de ``COLUNAS_DECIMAIS``: sobe quando a lista muda
#: (a 1 era a decisão por arquivo, a 2 é a lista fixa por nome).
#: Todo Parquet desses datasets (CSV e planilha) a grava no rodapé, com ou sem coluna
#: decimal, e o pulo (``origin_complete``, ``is_current``) a confere.
CONTRATO_VERSAO = 2


CONTRACTS_PACKAGE = "inep_fetcher"
CONTRACTS_DIR = "contratos"
CONTRACT_SUFFIX = ".columns.toml"


def _contract_resource(dataset_id: str) -> Any:
    return (
        resources.files(CONTRACTS_PACKAGE)
        / CONTRACTS_DIR
        / f"{dataset_id}{CONTRACT_SUFFIX}"
    )


def tem_contrato(dataset_id: str) -> bool:
    """Whether ``dataset_id`` has a packaged typed column contract."""
    return _contract_resource(dataset_id).is_file()


def contrato(dataset_id: str) -> DataContract:
    """Return the packaged column contract of ``dataset_id`` (cached).

    The contract is ``contratos/<dataset_id>.columns.toml`` inside the package,
    read through :mod:`importlib.resources` so it also works from a wheel.

    Raises:
        FileNotFoundError: The dataset has no packaged contract.
        ContratoInvalido: The contract breaks the rules of a typed contract.
    """
    return load_packaged_contract(
        CONTRACTS_PACKAGE, dataset_id, directory=CONTRACTS_DIR, suffix=CONTRACT_SUFFIX
    )


def _column_name(raw: str) -> str:
    """Nome da coluna no lake, como o escritor o normaliza (``Nº Ano`` -> ``n_ano``)."""
    text = unicodedata.normalize("NFKD", raw).encode("ascii", "ignore").decode()
    return re.sub(r"[^0-9a-zA-Z]+", "_", text).strip("_").lower() or "col"


def _column_names(raws: list[str]) -> list[str]:
    """Nomes normalizados e únicos (``col``, ``col_2``, ...), como no escritor."""
    seen: dict[str, int] = {}
    out = []
    for raw in raws:
        base = _column_name(raw)
        seen[base] = seen.get(base, 0) + 1
        out.append(base if seen[base] == 1 else f"{base}_{seen[base]}")
    return out


def _header_names(path: Path, separator: str, encoding: str) -> list[str]:
    """Nomes das colunas na primeira linha de ``path`` (sem ler o resto do arquivo)."""
    with open(path, encoding=_python_codec(encoding), newline="") as fh:
        line = fh.readline()
    rows = list(csv.reader([line], delimiter=separator))
    return rows[0] if rows else []


def _python_codec(encoding: str) -> str:
    """``utf-8-sig`` para ``utf-8`` (descarta o BOM), o próprio nome nos demais."""
    return "utf-8-sig" if encoding == "utf-8" else encoding


def _contract(dataset_id: str, columns: list[str] | None = None) -> DataContract | None:
    """Contrato do dataset: as colunas decimais entre ``columns`` e a versão fixa.

    ``None`` se o dataset não tem lista de colunas decimais. Sem ``columns`` (ou sem
    nenhuma coluna da lista no arquivo) o contrato é vazio: só carrega a versão, que
    o rodapé de todo Parquet do dataset registra e o pulo confere. Um valor que não é
    número, numa coluna da lista, vira nulo (``TRY_CAST``; o ponto e a vírgula valem
    como separador decimal) e nunca muda o tipo da coluna.
    """
    if tem_contrato(dataset_id):
        return contrato(dataset_id)
    pattern = COLUNAS_DECIMAIS.get(dataset_id)
    if pattern is None:
        return None
    fields = [
        Field(name, pl.Float64, required=False)
        for name in columns or ()
        if pattern.fullmatch(name)
    ]
    return DataContract(
        dataset_id=f"inep.{dataset_id}", fields=fields, version=CONTRATO_VERSAO
    )


class DecimalLayoutError(ValueError):
    """Coluna da lista decimal sem nenhum valor numérico no arquivo (só texto)."""


#: Marcadores de ausência da fonte numa coluna decimal: viram nulo sem aviso.
_AUSENTES = ("NA", ".")


def _audit_decimals(
    path: Path,
    separator: str,
    encoding: str,
    raws: list[str],
    columns: list[str],
    listed: list[str],
) -> dict[str, tuple[int, int]] | None:
    """``{coluna: (valores numéricos, valores que não são número)}`` das colunas
    decimais de ``path``, sem contar a ausência (campo vazio, ``NA``, ``.``, espaço).

    Uma passada do DuckDB sobre só as colunas da lista, com o mesmo cast do escritor
    (``TRY_CAST`` com a vírgula trocada por ponto). ``None`` se o DuckDB não consegue
    ler o arquivo (bytes C1 do cp1252, por exemplo): a conversão segue e o aviso
    cai para a contagem total do escritor.
    """
    wanted = {name: raw for raw, name in zip(raws, columns, strict=True)}
    read = (
        f"read_csv('{str(path).replace(chr(39), chr(39) * 2)}', "
        f"delim='{separator}', header=true, all_varchar=true, "
        f"encoding='{encoding}', null_padding=true, strict_mode=false, comment='')"
    )
    absent = ", ".join(f"'{v}'" for v in ("", *_AUSENTES))
    aggregates = []
    for name in listed:
        col = '"' + wanted[name].replace('"', '""') + '"'
        cast = f"try_cast(replace(trim({col}), ',', '.') AS DOUBLE)"
        aggregates.append(
            f"count(*) FILTER (WHERE {cast} IS NOT NULL), "
            f"count(*) FILTER (WHERE {col} IS NOT NULL AND trim({col}) NOT IN "
            f"({absent}) AND {cast} IS NULL)"
        )
    conn = duckdb.connect()
    try:
        for variable, setting in (
            ("QUANTILICA_DUCKDB_MEMORY", "memory_limit"),
            ("QUANTILICA_DUCKDB_THREADS", "threads"),
        ):
            value = os.environ.get(variable, "").strip()
            if re.fullmatch(r"[0-9.]+ ?[A-Za-z]*", value):
                conn.execute(f"SET {setting} = '{value}'")
        row = conn.execute(f"SELECT {', '.join(aggregates)} FROM {read}").fetchall()[0]
    except duckdb.Error as exc:
        logger.info("%s: contagem das colunas decimais não feita: %s", path.name, exc)
        return None
    finally:
        conn.close()
    return {name: (row[2 * i], row[2 * i + 1]) for i, name in enumerate(listed)}


def _require_decimal_numbers(audit: dict[str, tuple[int, int]]) -> None:
    """Coluna da lista sem nenhum número e com texto é erro do arquivo.

    Checado antes de gravar: anulá-la em silêncio perderia o dado, e mantê-la texto
    deixaria a coluna com tipos diferentes entre as partições. O erro
    (:class:`DecimalLayoutError`) aparece no resultado da conversão e o arquivo é
    refeito a cada build, até alguém olhar. Coluna só de ausência segue ``DOUBLE``.
    """
    for name, (numeric, bad) in audit.items():
        if bad and not numeric:
            raise DecimalLayoutError(
                f"coluna decimal {name!r} só tem texto ({bad} valores, nenhum "
                "número): o layout do arquivo mudou? (nada foi gravado)"
            )


def _warn_decimals(
    label: str,
    audit: dict[str, tuple[int, int]] | None,
    cast_nulls: dict[str, int],
) -> None:
    """Avisa, por arquivo, dos valores que não são número e viraram nulo.

    ``audit`` (sem a ausência: campo vazio, ``NA``, ``.``, espaço) é a contagem
    exata. Sem ela (``None``), o aviso usa o total do escritor, que inclui a ausência.
    """
    if audit is not None:
        lost = {name: bad for name, (_, bad) in audit.items() if bad}
        note = ""
    else:
        lost = {name: n for name, n in cast_nulls.items() if n}
        note = " (inclui NA, '.' e espaço)"
    if lost:
        logger.warning(
            "%s: valores que não são número viraram nulo nas colunas decimais%s: %s",
            label,
            note,
            ", ".join(f"{name}={n}" for name, n in sorted(lost.items())),
        )


def _has_bom(path: Path) -> bool:
    with open(path, "rb") as fh:
        return fh.read(3) == codecs.BOM_UTF8


def _without_bom(src: Path, work: Path) -> Path:
    """Cópia de ``src`` sem o BOM, para ler como latin-1 o que não é UTF-8 válido."""
    out = Path(work) / f"sem-bom-{src.name}"
    with open(src, "rb") as fin, open(out, "wb") as fout:
        fin.seek(3)
        shutil.copyfileobj(fin, fout, 1 << 24)
    return out


def _contrato_com_provisorias(
    dataset_id: str, provisorias: list[PerguntaProvisoria]
) -> DataContract:
    """O contrato empacotado com as perguntas provisórias de uma edição nova.

    As colunas são geradas na hora, só para este arquivo: o contrato empacotado só
    declara o que o dicionário já confirmou, e ``colunas_extras`` vale para o dataset
    inteiro (afrouxá-lo deixaria passar qualquer coluna não declarada).
    """
    texto = _contract_resource(dataset_id).read_text(encoding="utf-8").rstrip("\n")
    blocos = "".join(
        "\n\n[[coluna]]\n"
        f"nome = {json.dumps(p.coluna)}\n"
        f"nome_na_fonte = [{json.dumps(p.nome_na_fonte, ensure_ascii=False)}]\n"
        'tipo = "string"\n'
        f"descricao = {json.dumps(p.descricao, ensure_ascii=False)}"
        for p in provisorias
    )
    return DataContract.from_toml(texto + blocos + "\n")


def _cabecalho_do_enem(
    dataset_id: str,
    part_vals: dict[str, Any],
    path: Path,
    separator: str,
    encoding: str,
    skip: int,
    arquivo: str,
) -> dict[str, Any]:
    """Opções de leitura que trocam o cabeçalho das perguntas do Enem pela época.

    O mesmo ``Qn`` é outra pergunta em cada questionário
    (:mod:`inep_fetcher.enem_epocas`). O arquivo é lido sem cabeçalho, com os nomes
    da época (``Q1 (época 1998)``), pulando a linha de cabeçalho; o contrato casa esses
    nomes. Sem pergunta para trocar (outros datasets, arquivos de itens), devolve ``{}``
    e a leitura segue com o cabeçalho do arquivo. Numa edição acima da última conhecida
    as perguntas saem como texto com o ano no nome, e o contrato desta leitura ganha
    essas colunas (``contract``); o log avisa.

    Raises:
        LakeError: A edição traz perguntas e não tem época definida.
    """
    ano = part_vals.get("ano")
    if dataset_id != "enem" or ano is None:
        return {}
    original = _header_names(path, separator, encoding)
    try:
        traduzido = traduzir_cabecalho(int(ano), original, arquivo)
        provisorias = perguntas_provisorias(int(ano), original, arquivo)
    except EdicaoDesconhecida as exc:
        raise LakeError(str(exc)) from exc
    if traduzido == original:
        return {}
    opcoes: dict[str, Any] = {
        "header": False,
        "names": tuple(traduzido),
        "skip": skip + 1,
    }
    if provisorias:
        logger.warning(
            "Enem %s, %s: edição acima da última que as épocas conhecem; as %d "
            "perguntas saem como texto em %s (sem época, sem se misturar com nenhuma "
            "outra). Mesmo que os cabeçalhos sejam os da época aberta, o questionário "
            "não está conferido com o dicionário: declare a época (docs/datasets/"
            "enem.md, seção Edição nova) para trocar os nomes.",
            ano,
            arquivo,
            len(provisorias),
            provisorias[0].coluna.rsplit("_", 1)[0] + "_NNN",
        )
        opcoes["contract"] = _contrato_com_provisorias(dataset_id, provisorias)
    return opcoes


def _write_csv(
    writer: LakeWriter,
    src: Path,
    dataset_id: str,
    part_vals: dict[str, Any],
    *,
    file_key_name: str | None = None,
    src_origin: Path | None = None,
    origin_outputs: list[str] | None = None,
) -> Any:
    """CSV delimitado para o lake, com a codificação e o separador detectados.

    Nos indicadores (planilhas exportadas para CSV), o título acima do
    cabeçalho é pulado (``skip``) e as colunas finais sem nome e sem valor
    saem (o CSV é reescrito); os microdados seguem direto para o DuckDB.
    """
    indicator = dataset_id in INDICADORES_GROUPS
    encoding = _text_encoding(src)
    with scratch_dir() as work:
        source = src
        if encoding != "utf-8" and _has_bom(src):
            # BOM num arquivo que não é UTF-8 válido: lê como latin-1 sem o BOM
            source = _without_bom(src, Path(work))
        sep = _detect_separator(source)
        if indicator:
            # o título pode não ter o separador do dado: confere na linha do cabeçalho
            sep = detect_separator(source, _SEPARATORS, sep, encoding=encoding)
        fallback_sep = "," if sep == ";" else ";"

        def attempt(use_sep: str) -> Any:
            read_from, skip, origin = source, 0, src_origin
            if source is not src:
                origin = src_origin or src
            plan = (
                clean_csv(source, use_sep, work, encoding=encoding)
                if indicator
                else None
            )
            if plan is not None:
                skip = plan.skip
                if plan.path is not None:
                    read_from = plan.path
                    origin = src_origin or src
            kwargs: dict[str, Any] = {
                "partitions": part_vals,
                "separator": use_sep,
                "encoding": encoding,
                "converter": _converter_tag(),
            }
            typed = tem_contrato(dataset_id)
            raws = (
                _header_names(read_from, use_sep, encoding)
                if dataset_id in COLUNAS_DECIMAIS and not typed
                else None
            )
            columns = _column_names(raws) if raws is not None else None
            contract = _contract(dataset_id, columns)
            if contract is not None:
                kwargs["contract"] = contract
            if not indicator:
                # Aspas explícitas: o detector do DuckDB só vê as primeiras linhas e,
                # se nelas nenhum campo tem aspas, parte depois um campo como "S;N".
                kwargs["quote"] = '"'
                kwargs["escape"] = '"'
            if skip:
                kwargs["skip"] = skip
            kwargs.update(
                _cabecalho_do_enem(
                    dataset_id, part_vals, read_from, use_sep, encoding, skip, src.name
                )
            )
            if file_key_name is not None:
                kwargs["file_key_name"] = file_key_name
            if origin is not None:
                kwargs["src_origin"] = origin
            if origin_outputs is not None:
                kwargs["origin_outputs"] = origin_outputs
            listed = [f.name for f in contract.fields] if contract and not typed else []
            audit = None
            if listed and not writer.is_current(
                read_from,
                partitions=part_vals,
                file_key_name=file_key_name,
                src_origin=origin,
                contract=contract,
                origin_outputs=origin_outputs,
            ):
                assert raws is not None and columns is not None
                audit = _audit_decimals(
                    read_from, use_sep, encoding, raws, columns, listed
                )
                if audit is not None:
                    _require_decimal_numbers(audit)
            written = writer.write_duckdb(read_from, **kwargs)
            if listed and written.status != "skipped":
                _warn_decimals(src.name, audit, written.cast_nulls)
            return written

        try:
            return attempt(sep)
        except (LakeError, duckdb.Error) as first:
            # reserva com o outro separador: a limpeza é refeita com ele. Se a
            # reserva também falha, vale o erro do separador detectado (com contrato
            # tipado, é o que diz a coluna que não casou ou não converteu).
            try:
                return attempt(fallback_sep)
            except (LakeError, duckdb.Error):
                raise first from None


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


#: Revisão da conversão: sobe só quando a saída do conversor muda (esquema, nomes de
#: coluna, arquivos que entram ou saem do lake). É gravada no rodapé de cada Parquet
#: (``quantilica.converter``, ``inep-fetcher <versão> conversao=<revisão>``) e, num
#: arquivo compactado ou planilha, um Parquet com revisão menor (ou sem ela) manda
#: reabrir e regravar o arquivo, varrendo o que a regra atual já não gera. Versão
#: nova do pacote que não muda a saída **não** mexe aqui, e não reabre nada.
#: Revisões: 1 (0.12.0) grava a revisão e varre as saídas órfãs; 2 lê UTF-8 como UTF-8
#: (``ana``, ``enamed``, ``censo-educacao-superior`` 2025) e tipa como ``DOUBLE`` as
#: colunas decimais com vírgula de ``talis``, ``enade-licenciaturas`` e ``pnd``;
#: 3 grava o Parquet tipado por contrato de colunas (nomes descritivos e tipos fixos).
CONVERSAO_REVISAO = 3
_CONVERSAO = re.compile(r"\bconversao=(\d+)")


def _converter_tag() -> str:
    """O ``quantilica.converter`` gravado: versão do pacote e revisão da conversão."""
    return f"inep-fetcher {__version__} conversao={CONVERSAO_REVISAO}"


def _conversao_revisao(tag: str | None) -> int | None:
    """Revisão da conversão num ``quantilica.converter`` (``None``: sem revisão)."""
    found = _CONVERSAO.search(tag or "")
    return int(found[1]) if found else None


@dataclass(frozen=True)
class _Footer:
    """O que o rodapé de um Parquet diz da origem dele."""

    path: Path
    cited: str | None  #: nome do bruto de onde veio
    key: str | None  #: chave do arquivo no lake
    converted_at: str | None
    grouped: bool  #: arquivo agrupado (``quantilica.members``)
    #: ``quantilica.converter`` (``inep-fetcher 0.12.0 conversao=1``)
    converter: str | None = None


class _Sweeper:
    """Limpa as saídas antigas de uma origem, lendo só rodapés.

    Uma versão nova do bruto pode ter mais ou menos abas (ou membros) que a
    anterior, ou outro formato (``X@2019.xlsx`` gravou ``X__a``/``X__b`` e
    ``X@2024.csv`` grava ``X``). A gravação só substitui as chaves que ela mesma
    escreve; o resto da mesma origem ficaria ao lado dos novos.

    Os rodapés de cada partição são lidos uma vez por rodada (a lista não é lida
    de novo a cada arquivo, nem os Parquets que a própria rodada grava importam:
    são de origem vigente). Sem candidato a apagar, nada é travado.
    """

    def __init__(self, current: set[str]) -> None:
        #: nomes de todos os brutos vigentes: nunca são "versão antiga" de ninguém
        self.current = current
        self._cache: dict[Path, list[_Footer]] = {}

    def footers(self, directory: Path) -> list[_Footer]:
        """Rodapés dos Parquets de ``directory`` (só os dessa pasta)."""
        if directory not in self._cache:
            found: list[_Footer] = []
            if directory.is_dir():
                for path in sorted(directory.glob("*.parquet")):
                    try:
                        raw = pq.read_metadata(path).metadata or {}
                    except (OSError, pa.ArrowException):
                        continue
                    meta = {k.decode(): v.decode() for k, v in raw.items()}
                    found.append(
                        _Footer(
                            path,
                            meta.get("quantilica.origin_file"),
                            meta.get(META_FILE_KEY),
                            meta.get("quantilica.converted_at"),
                            META_MEMBERS in meta,
                            meta.get("quantilica.converter"),
                        )
                    )
            self._cache[directory] = found
        return self._cache[directory]

    def stale(self, directory: Path, origin: Path, keys: set[str]) -> list[_Footer]:
        """Parquets da partição que ``origin`` já não gera.

        São os de um arquivo só cujo rodapé cita uma origem de mesmo nome-base
        (sem ``@data`` nem extensão) e cuja chave não está em ``keys``, **exceto**
        os de outro bruto vigente (``X@d.csv`` ao lado de ``X@d.zip``, ou de
        ``X@d.xlsx``: o nome-base é o mesmo, a origem não): esses não são versão
        antiga de ninguém e apagá-los faria cada arquivo desfazer o do outro.
        """
        base = file_key(origin.name)
        return [
            f
            for f in self.footers(directory)
            if not f.grouped
            and f.cited
            and f.key
            and f.key not in keys
            and file_key(f.cited) == base
            and (f.cited == origin.name or f.cited not in self.current)
        ]

    def written_by_older(self, directory: Path, origin: Path) -> bool:
        """Se algum Parquet de ``origin`` na partição veio de uma revisão mais velha.

        Vale a revisão da conversão (:data:`CONVERSAO_REVISAO`) do rodapé
        (``quantilica.converter``) contra a de agora; rodapé sem revisão (gravado
        antes de ela existir) conta como mais velho. Versão nova do pacote com a
        mesma revisão não conta, e rodapé de revisão mais nova também não. Só
        entram os Parquets que :meth:`stale` também enxerga (um arquivo só, com
        ``quantilica.file_key``): sem chave, a regravação não o substituiria e o
        arquivo seria reaberto a cada build.
        """
        for footer in self.footers(directory):
            if footer.cited != origin.name or not footer.key or footer.grouped:
                continue
            written = _conversao_revisao(footer.converter)
            if written is None or written < CONVERSAO_REVISAO:
                return True
        return False

    def sweep(
        self, dataset_dir: Path, part_vals: dict[str, Any], origin: Path, keys: set[str]
    ) -> int:
        """Apaga as saídas antigas de ``origin`` na partição; devolve quantas.

        Sob a trava do dataset. ``OSError`` ao apagar um arquivo vira aviso e
        segue (a rodada seguinte tenta de novo: o pulo também varre). Cada
        remoção vai para o log.
        """
        directory = partition_dir(dataset_dir, part_vals)
        old = self.stale(directory, origin, keys)
        if not old:
            return 0
        removed = 0
        with dataset_lock(dataset_dir):
            for footer in old:
                try:
                    footer.path.unlink()
                except OSError as exc:
                    logger.warning(
                        "%s: não consegui apagar a saída antiga: %s", footer.path, exc
                    )
                    continue
                removed += 1
                self._cache[directory].remove(footer)
                logger.info(
                    "%s: saída antiga de %s apagada (a versão atual de %s não a gera)",
                    footer.path.name,
                    footer.cited,
                    origin.name,
                )
        return removed


def _output_keys(outputs: Any) -> set[str]:
    """Chaves de arquivo de uma declaração de saídas (``ano=2013/X__a`` -> ``X__a``)."""
    return {str(o).rsplit("/", 1)[-1] for o in outputs or ()}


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


# Cabeçalhos que abas de tipos diferentes do mesmo dataset escrevem igual com outro
# significado. O contrato casa o cabeçalho, não a aba; por isso o cabeçalho da aba é
# trocado aqui, antes do casamento. Por dataset, uma lista de regras: o padrão do
# nome da aba e, por nome normalizado de coluna, o cabeçalho que a substitui.
#
# ``qualidade-educacao-superior``, nas tabelas do IGC:
# - as abas de programas da Capes trazem ``Nota Mestrado`` e ``Nota Doutorado`` (a
#   nota Capes do programa, de 1 a 7), e a tabela do CPC de 2011 traz os mesmos dois
#   cabeçalhos para as notas padronizadas dos docentes mestres e doutores do curso;
# - nas abas de cursos (ou unidades) com CPC, ``Ano`` (``nu_ano`` em 2016) é o ano do
#   CPC de cada curso (a tabela de 2010 traz 2008, 2009 e 2010), o mesmo conceito de
#   ``Ano da Edição`` das tabelas de 2018 a 2023; nas demais abas ``Ano`` é o ano da
#   tabela, e ``ano_indicador`` fica só com ele.
_CABECALHOS_POR_ABA: dict[str, tuple[tuple[re.Pattern[str], dict[str, str]], ...]] = {
    "qualidade-educacao-superior": (
        (
            re.compile(r"capes", re.IGNORECASE),
            {
                "nota_mestrado": "Nota Capes Mestrado",
                "nota_doutorado": "Nota Capes Doutorado",
            },
        ),
        (
            re.compile(r"^\s*(cursos|unidades) com cpc", re.IGNORECASE),
            {"ano": "Ano da Edição", "nu_ano": "Ano da Edição"},
        ),
    ),
}


def _cabecalhos_da_aba(df: pl.DataFrame, dataset_id: str, sheet: str) -> pl.DataFrame:
    """Renomeia os cabeçalhos ambíguos da aba (:data:`_CABECALHOS_POR_ABA`)."""
    for padrao, trocas in _CABECALHOS_POR_ABA.get(dataset_id, ()):
        if not padrao.search(sheet):
            continue
        novos = {
            c: trocas[_column_name(c)] for c in df.columns if _column_name(c) in trocas
        }
        if novos:
            df = df.rename(novos)
    return df


def _workbook_sheets(workbook: Path, prefix: str = "") -> list[tuple[str, int]]:
    """Abas de dado de uma planilha: ``(membro do Parquet, posição da aba)``.

    O membro é o que ``composite_file_key`` junta ao nome do arquivo bruto. Com uma
    só aba de dado ele é o ``prefix`` de sempre (vazio na planilha solta, o nome da
    planilha no ZIP): a planilha de uma aba, ou a de dado mais legenda e controle de
    atualizações, não muda de nome. Com mais de uma, cada aba tem o seu (``aba`` na
    planilha solta, ``<planilha>__<aba>`` no ZIP). Abas de mesmo nome depois de
    normalizado (``Programas CAPES`` e ``Programas_CAPES``) ganham ``_2``, ``_3``.
    """
    sheets = data_sheets(workbook)
    if len(sheets) == 1:
        return [(prefix, sheets[0][0])]
    seen: set[str] = set()
    out: list[tuple[str, int]] = []
    for index, sheet in sheets:
        label, n = (f"{prefix}__{sheet}" if prefix else sheet), 1
        while _member_key("x", label) in seen:
            n += 1
            label = f"{prefix}__{sheet}_{n}" if prefix else f"{sheet}_{n}"
        seen.add(_member_key("x", label))
        out.append((label, index))
    return out


def _write_workbook(
    writer: LakeWriter,
    workbook: Path,
    dataset_id: str,
    part_vals: dict[str, Any],
    result: ConvertResult,
    *,
    origin: Path,
    prefix: str = "",
    outputs: list[tuple[str, int]] | None = None,
    all_outputs: list[str] | None = None,
) -> list[str]:
    """Grava no lake cada aba de dado de ``workbook`` (de ``origin``, o bruto).

    Devolve as chaves de arquivo gravadas.

    Sem ``outputs`` o arquivo é solto e as abas são as da própria planilha: uma só
    aba grava ``<chave do arquivo>.parquet`` e várias gravam um Parquet por aba,
    todos declarando a lista completa de saídas. Com ``outputs`` (planilha dentro
    de ZIP) as abas e a lista já vêm decididas.
    """
    sheets = outputs if outputs is not None else _workbook_sheets(workbook, prefix)
    declared = all_outputs
    if declared is None and len(sheets) > 1:
        declared = [
            output_id(part_vals, _member_key(origin, label)) for label, _ in sheets
        ]
    solo = outputs is None and len(sheets) == 1
    keys: list[str] = []
    names = dict(data_sheets(workbook)) if dataset_id in _CABECALHOS_POR_ABA else {}
    for label, index in sheets:
        keys.append(file_key(origin) if solo else _member_key(origin, label))
        kwargs = {"sheet_id": index + 1} if index else {}
        written = writer.write_polars(
            _cabecalhos_da_aba(
                read_planilha(workbook, dataset_id, **kwargs),
                dataset_id,
                names.get(index, ""),
            ),
            origin,
            partitions=part_vals,
            file_key_name=None if solo else _member_key(origin, label),
            converter=_converter_tag(),
            origin_outputs=declared,
            contract=_contract(dataset_id),
        )
        if written.status == "skipped":
            result.skipped += 1
        else:
            result.converted += 1
    return keys


class LakeConverter:
    """Converter registered under the ``quantilica.lake`` entry point."""

    source_id = SOURCE_ID

    def datasets(self) -> list[str]:
        """Dataset ids this converter writes to the lake."""
        return list(ALL_DATASETS)

    def inventory(self, input_dir: Path) -> list[Planned]:
        """Arquivos brutos que de propósito ficam sem Parquet: os gêmeos de formato.

        ``X.csv`` e ``X-2.xls`` são a mesma publicação (o catálogo dá ids diferentes
        e a auditoria não os pareia pelo nome); o conversor grava a de melhor
        formato e declara aqui a outra como ``gemeo``. Os demais arquivos não
        entram: valem as regras de sempre da auditoria.
        """
        selection = _select(Path(input_dir))
        return [
            Planned(path=f, dataset=resolve_dataset(f), skip_reason="gemeo")
            for f in selection.twins
        ]

    @staticmethod
    def _report_twins(
        selection: _Selection, lake_dir: Path, allowed: set[str], sweeper: _Sweeper
    ) -> None:
        """Avisa de republicação do gêmeo que perde; senão, uma linha de resumo.

        O melhor formato vence mesmo que o outro seja mais novo, e na maioria dos
        pares reais o CSV é o mais novo desde sempre. Avisar a cada rodada seria
        ruído: só é novidade o gêmeo cujo carimbo é **posterior à última conversão**
        do vencedor (``quantilica.converted_at`` do rodapé do Parquet dele), ou seja,
        republicado depois de o lake ter lido o vencedor. Os demais, e os que ainda
        não têm Parquet (primeira conversão), entram numa linha de resumo.
        """
        newer = 0
        known = 0
        total = 0
        for loser, winner in selection.winners.items():
            ds = resolve_dataset(loser)
            if not ds or ds not in allowed:
                continue
            total += 1
            if _stamp(loser) <= _stamp(winner):
                continue
            newer += 1
            win_ds = resolve_dataset(winner)
            part = _partition_values(winner, win_ds) if win_ds else None
            converted = []
            if win_ds and part is not None:
                directory = partition_dir(lake_dir / SOURCE_ID / win_ds, part)
                try:
                    footers = sweeper.footers(directory)
                except OSError:
                    footers = []  # o erro volta, por arquivo, na conversão
                converted = [
                    f.converted_at
                    for f in footers
                    if f.cited == winner.name and f.converted_at
                ]
            if converted and _stamp_time(loser) > dt.datetime.fromisoformat(
                max(converted)
            ):
                logger.warning(
                    "%s foi publicado depois da última conversão de %s (o formato "
                    "melhor, que fica no lake); confira se o conteúdo mudou",
                    loser.name,
                    winner.name,
                )
            else:
                known += 1
        if total:
            logger.info(
                "%d cópia(s) em formato pior ficam sem Parquet de propósito (%d com "
                "carimbo mais novo que o do vencedor, sem republicação desde a última "
                "conversão ou ainda sem conversão)",
                total,
                known,
            )

    def convert(
        self,
        input_dir: Path,
        lake_dir: Path,
        *,
        datasets: list[str] | None = None,
        force: bool = False,
    ) -> ConvertResult:
        """Convert raw INEP files into ``lake_dir``.

        Args:
            input_dir: Root directory containing raw files.
            lake_dir: Root of the lake.
            datasets: Optional list of dataset ids to convert; None converts all.
            force: Reconvert even if sha256 already matches in the lake.

        Returns:
            ConvertResult: Files converted, skipped, and error messages.
        """
        input_dir = Path(input_dir)
        lake_dir = Path(lake_dir)
        result = ConvertResult()
        if not input_dir.is_dir():
            result.errors.append(f"diretório '{input_dir}' não existe")
            return result

        allowed = set(datasets) if datasets else set(ALL_DATASETS)
        unknown = allowed - set(ALL_DATASETS)
        if unknown:
            for u in sorted(unknown):
                result.errors.append(f"dataset desconhecido: {u}")
            return result

        selection = _select(input_dir)
        for f in selection.superseded + selection.twins:
            ds = resolve_dataset(f)
            if ds and ds in allowed:
                result.skipped += 1
        sweeper = _Sweeper(selection.current)
        self._report_twins(selection, lake_dir, allowed, sweeper)
        # Formato de dado que o conversor não lê: erro com o nome do arquivo, não
        # um arquivo que some e só reaparece como "sem Parquet" na auditoria.
        for f in selection.unread:
            ds = resolve_dataset(f)
            if ds and ds in allowed:
                result.errors.append(
                    f"{f.name}: formato {f.suffix.lower()} não suportado pelo conversor"
                )
        files = selection.files

        writers: dict[str, LakeWriter] = {}

        # Um dataset por vez: os arquivos de um dataset passam por uma só conexão
        # DuckDB por escritor (``LakeWriter.session()``), fechada quando o dataset
        # muda. A ordenação é estável: dentro do dataset vale a ordem de caminho.
        files.sort(key=lambda p: (resolve_dataset(p) or "", resolve_year(p) is None))
        sessao_dataset: str | None = None
        sessoes_abertas: set[str] = set()
        with ExitStack() as sessao:
            for path in files:
                dataset_id = resolve_dataset(path)
                if not dataset_id or dataset_id not in allowed:
                    continue

                # Um dataset tem uma só profundidade de partição: ``ano=`` para todos
                # os arquivos (menos os de DATASETS_SEM_ANO, para nenhum). Arquivo
                # cujo ano não se acha não vai para outra profundidade: é erro.
                if dataset_id in DATASETS_SEM_ANO:
                    year = None
                else:
                    year = resolve_year(path)
                    if year is None:
                        result.errors.append(
                            f"{path.name}: ano não identificado no nome nem no "
                            f"catálogo; o dataset {dataset_id} é particionado por "
                            "ano (ajuste resolve_year ou DATASETS_SEM_ANO)"
                        )
                        continue
                part_keys: list[str] = [] if year is None else ["ano"]
                part_vals: dict[str, Any] = {} if year is None else {"ano": year}

                writer_key = f"{dataset_id}:" + ",".join(part_keys)
                if writer_key not in writers:
                    writers[writer_key] = LakeWriter(
                        lake_dir / SOURCE_ID / dataset_id,
                        DatasetDescriptor(
                            source_id=SOURCE_ID,
                            dataset_id=dataset_id,
                            alias=dataset_id.replace("-", "_"),
                            partition_keys=part_keys,
                            partition_types=partition_types_for(part_keys),
                            schema_version=(
                                SCHEMA_VERSION if tem_contrato(dataset_id) else None
                            ),
                        ),
                        force=force,
                    )
                writer = writers[writer_key]
                if sessao_dataset != dataset_id:
                    sessao.close()
                    sessoes_abertas.clear()
                    sessao_dataset = dataset_id
                if writer_key not in sessoes_abertas:
                    sessao.enter_context(writer.session())
                    sessoes_abertas.add(writer_key)

                suffix = path.suffix.lower()
                errors_before = len(result.errors)
                # O pulo confia na lista de saídas que os Parquets declaram, e a de
                # um conversor mais velho pode citar saída que o atual já não gera
                # (``md5_*.txt``): o órfão ficaria para sempre. Arquivo compactado ou
                # planilha gravados por outra revisão da conversão (ou sem ela) são
                # reabertos e regravados (``force`` só neste arquivo, ver abaixo);
                # versão nova do pacote com a mesma revisão não reabre.

                def sweep(
                    keys: set[str],
                    writer: LakeWriter = writer,
                    path: Path = path,
                    part_vals: dict[str, Any] = part_vals,
                ) -> None:
                    sweeper.sweep(writer.dataset_dir, part_vals, path, keys)

                try:
                    # ``OSError`` ao ler os rodapés do lake é erro deste arquivo.
                    writer.force = force or (
                        suffix not in {".csv"}
                        and sweeper.written_by_older(
                            partition_dir(writer.dataset_dir, part_vals), path
                        )
                    )
                    # Decisão de pular antes de qualquer acesso ao bruto (o bruto pode
                    # estar em disco de rede lento): só o sidecar e os rodapés do lake.
                    # CSV e planilha soltos têm a partição no nome e a chave é a do
                    # arquivo; o compactado só conhece seus membros depois de aberto,
                    # então cada Parquet declara a lista de saídas do arquivo
                    # (origin_outputs) e o pulo exige que todas existam: conversão
                    # interrompida, membro que falha ou sem layout deixam a declaração
                    # incompleta e o arquivo é reaberto, repetindo o erro.
                    # a versão do contrato que o rodapé dos Parquets do dataset registra
                    contract = _contract(dataset_id)
                    contract_version = contract.version if contract else None
                    if suffix in _TABULAR_SUFFIXES:
                        if writer.is_current(
                            path, partitions=part_vals, contract=contract
                        ):
                            result.skipped += 1
                            sweep({file_key(path.name)})
                            continue
                        if suffix in _PLANILHA_SUFFIXES and writer.origin_complete(
                            path, contract_version=contract_version
                        ):
                            # planilha de várias abas: um Parquet por aba
                            declared = (
                                writer.origin_outputs(
                                    path, contract_version=contract_version
                                )
                                or ()
                            )
                            result.skipped += len(declared) or 1
                            sweep(_output_keys(declared))
                            continue
                    elif writer.origin_complete(
                        path, contract_version=contract_version
                    ):
                        declared = (
                            writer.origin_outputs(
                                path, contract_version=contract_version
                            )
                            or ()
                        )
                        result.skipped += len(declared) or 1
                        sweep(_output_keys(declared))
                        continue

                    if suffix == ".csv":
                        _require_separator(path)
                        written = _write_csv(writer, path, dataset_id, part_vals)
                        if written.status == "skipped":
                            result.skipped += 1
                        else:
                            result.converted += 1
                        if len(result.errors) == errors_before:
                            sweep({file_key(path.name)})

                    elif suffix in _PLANILHA_SUFFIXES:
                        written_keys = _write_workbook(
                            writer,
                            path,
                            dataset_id,
                            part_vals,
                            result,
                            origin=path,
                        )
                        if len(result.errors) == errors_before:
                            sweep(set(written_keys))

                    elif suffix in _ARCHIVE_SUFFIXES:
                        with scratch_dir() as tmp:
                            extracted_files = extract_archive(path, tmp)
                            written_keys = _convert_fixed_width(
                                path, tmp, year, writer, part_vals, result, dataset_id
                            )
                            if written_keys is not None:
                                if len(result.errors) == errors_before:
                                    sweep(written_keys)
                                continue
                            # "~$X.xlsx": lock file do Office esquecido no ZIP;
                            # "md5_X.txt", "X.md5" e TXT só de linhas "<hash> *nome":
                            # checksum que o INEP põe ao lado do dado (sem Parquet,
                            # sem erro). ".ods" fica de fora: é cópia do ".xlsx".
                            all_members = _dedup_same_stem(
                                sorted(
                                    m
                                    for m in tmp.rglob("*")
                                    if m.is_file()
                                    and m.suffix.lower()
                                    in {".csv", ".txt", ".xlsx", ".xls"}
                                    and not _is_lock_or_checksum(m)
                                )
                            )
                            # Filter out documentation and dictionary subpaths
                            data_members = [
                                m
                                for m in all_members
                                if not any(
                                    doc in _ascii_lower(m.as_posix())
                                    for doc in _DOC_PATTERNS
                                )
                            ]
                            # Com pasta DADOS/ (ENEM, SAEB, censos), o dado é só o
                            # que está nela: provas em texto (DOSVOX) e outros
                            # anexos ficam de fora.
                            em_dados = [
                                m
                                for m in data_members
                                if "dados"
                                in {p.lower() for p in m.relative_to(tmp).parts[:-1]}
                            ]
                            if em_dados:
                                # SAEB: as planilhas de resultados (médias por
                                # Brasil, região, UF e município) vêm em pasta
                                # própria, ao lado de ``DADOS/``.
                                data_members = em_dados + _resultados_saeb(
                                    dataset_id, data_members, tmp, em_dados
                                )
                            if not data_members and all_members:
                                data_members = all_members
                            elif not data_members and len(extracted_files) == 1:
                                data_members = [extracted_files[0]]

                            if not data_members:
                                result.errors.append(
                                    f"{path.name}: nenhum arquivo de dados encontrado"
                                )
                                continue

                            # Todas as saídas do arquivo, antes da primeira gravação; o
                            # membro que falha entra na lista e nunca é gravado, o que
                            # mantém o arquivo "incompleto" e o erro a cada build. Uma
                            # planilha de várias abas de dado dá uma saída por aba.
                            jobs: list[tuple[Path, list[tuple[str, int]] | None]] = []
                            names = _workbook_names(dataset_id, data_members, year)
                            for member in data_members:
                                if member.suffix.lower() in _PLANILHA_SUFFIXES:
                                    sheets = _workbook_sheets(member, names[member])
                                    jobs.append((member, sheets))
                                else:
                                    jobs.append((member, None))
                            keys = [
                                _member_key(path, label)
                                for member, sheets in jobs
                                for label in (
                                    [x for x, _ in sheets] if sheets else [member.stem]
                                )
                            ]
                            outputs = [output_id(part_vals, key) for key in keys]
                            for member, sheets in jobs:
                                key = _member_key(path, member.stem)
                                if sheets is not None:
                                    _write_workbook(
                                        writer,
                                        member,
                                        dataset_id,
                                        part_vals,
                                        result,
                                        origin=path,
                                        prefix=names[member],
                                        outputs=sheets,
                                        all_outputs=outputs,
                                    )
                                    continue
                                try:
                                    _require_separator(member)
                                except LakeError as exc:
                                    result.errors.append(f"{path.name}: {exc}")
                                    continue
                                try:
                                    written = _write_csv(
                                        writer,
                                        member,
                                        dataset_id,
                                        part_vals,
                                        file_key_name=key,
                                        src_origin=path,
                                        origin_outputs=outputs,
                                    )
                                except DecimalLayoutError as exc:
                                    # só este membro fica sem Parquet; o ZIP segue
                                    result.errors.append(
                                        f"{path.name}: {member.name}: {exc}"
                                    )
                                    continue

                                if written.status == "skipped":
                                    result.skipped += 1
                                else:
                                    result.converted += 1

                            # Versão nova do ZIP com outros membros ou abas: o que
                            # a anterior gravou e esta não grava sai da partição
                            # (só se tudo foi gravado, sem erro neste arquivo).
                            if len(result.errors) == errors_before:
                                sweep(set(keys))

                except (
                    LakeError,
                    OSError,
                    zipfile.BadZipFile,
                    duckdb.Error,
                    pl.exceptions.PolarsError,
                    Exception,
                ) as exc:
                    result.errors.append(f"{path.name}: {one_line(exc)}")
                    continue
                finally:
                    writer.force = force

        return result


converter = LakeConverter()
