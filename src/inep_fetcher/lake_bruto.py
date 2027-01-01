"""Exame do arquivo bruto: formato, separador, codificação e checksum.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import codecs
import logging
import re
import shutil
from pathlib import Path

from quantilica.analytics.lake import LakeError

# O nome do logger é o da fachada: quem filtra ``inep_fetcher.lake`` vê tudo.
logger = logging.getLogger("inep_fetcher.lake")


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
