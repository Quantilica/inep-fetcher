"""Gravação de CSV/TXT delimitado, com a conferência das colunas decimais.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import csv
import logging
import os
import re
from pathlib import Path
from typing import Any

import duckdb
from quantilica.analytics.lake import LakeError, LakeWriter

from inep_fetcher._archive import scratch_dir
from inep_fetcher.csv_clean import clean_csv, detect_separator
from inep_fetcher.enem_epocas import (
    EdicaoDesconhecida,
    perguntas_provisorias,
    traduzir_cabecalho,
)
from inep_fetcher.lake_bruto import (
    _SEPARATORS,
    _detect_separator,
    _has_bom,
    _text_encoding,
    _without_bom,
)
from inep_fetcher.lake_contratos import (
    COLUNAS_DECIMAIS,
    _column_names,
    _contract,
    _contrato_com_provisorias,
    tem_contrato,
)
from inep_fetcher.lake_nomes import INDICADORES_GROUPS
from inep_fetcher.lake_rodape import _converter_tag

# O nome do logger é o da fachada: quem filtra ``inep_fetcher.lake`` vê tudo.
logger = logging.getLogger("inep_fetcher.lake")


def _header_names(path: Path, separator: str, encoding: str) -> list[str]:
    """Nomes das colunas na primeira linha de ``path`` (sem ler o resto do arquivo)."""
    with open(path, encoding=_python_codec(encoding), newline="") as fh:
        line = fh.readline()
    rows = list(csv.reader([line], delimiter=separator))
    return rows[0] if rows else []


def _python_codec(encoding: str) -> str:
    """``utf-8-sig`` para ``utf-8`` (descarta o BOM), o próprio nome nos demais."""
    return "utf-8-sig" if encoding == "utf-8" else encoding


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
