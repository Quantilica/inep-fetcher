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

This module is the facade: it holds :class:`LakeConverter` and re-exports what
lives in the ``lake_*`` modules, split by subject. Replacing a name here does not
change what those modules see; replace it where it is used.
"""

from __future__ import annotations

import codecs  # noqa: F401
import csv  # noqa: F401
import datetime as dt
import hashlib  # noqa: F401
import json  # noqa: F401
import logging
import os  # noqa: F401
import re  # noqa: F401
import shutil  # noqa: F401
import unicodedata  # noqa: F401
import zipfile
from contextlib import ExitStack
from dataclasses import dataclass, field  # noqa: F401
from functools import cache  # noqa: F401
from importlib import resources  # noqa: F401
from pathlib import Path
from typing import Any

try:
    import duckdb
    import polars as pl
    import pyarrow as pa  # noqa: F401
    import pyarrow.parquet as pq  # noqa: F401
    from quantilica.analytics import DataContract, Field  # noqa: F401
    from quantilica.analytics.lake import (  # noqa: F401
        META_FILE_KEY,
        META_MEMBERS,
        ConvertResult,
        LakeError,
        LakeWriter,
        output_id,
    )
    from quantilica.analytics.lake_comum import load_packaged_contract, one_line  # noqa: F401
    from quantilica.core.lake import (  # noqa: F401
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

from inep_fetcher import __version__  # noqa: F401
from inep_fetcher._archive import extract_archive, scratch_dir
from inep_fetcher.csv_clean import clean_csv, detect_separator  # noqa: F401
from inep_fetcher.enem_epocas import (  # noqa: F401
    EdicaoDesconhecida,
    PerguntaProvisoria,
    perguntas_provisorias,
    traduzir_cabecalho,
)
from inep_fetcher.lake_bruto import (  # noqa: F401
    _ARCHIVE_SUFFIXES,
    _CHECKSUM_LINE,
    _CHECKSUM_MAX_BYTES,
    _CHECKSUM_SUFFIXES,
    _ENCODING_CHUNK,
    _LOOSE_SUFFIXES,
    _MEMBER_PRIORITY,
    _PLANILHA_SUFFIXES,
    _SEPARATORS,
    _TABULAR_SUFFIXES,
    _UNREAD_SUFFIXES,
    _detect_separator,
    _first_line_separator,
    _has_bom,
    _is_checksum_file,
    _is_lock_or_checksum,
    _require_separator,
    _text_encoding,
    _without_bom,
)
from inep_fetcher.lake_contratos import (  # noqa: F401
    _NOTAS,
    _NOTAS_ENADE,
    _TALIS_ESCALAS,
    COLUNAS_DECIMAIS,
    CONTRACT_SUFFIX,
    CONTRACTS_DIR,
    CONTRACTS_PACKAGE,
    CONTRATO_VERSAO,
    _column_name,
    _column_names,
    _contract,
    _contract_resource,
    _contrato_com_provisorias,
    contrato,
    tem_contrato,
)
from inep_fetcher.lake_csv import (  # noqa: F401
    _AUSENTES,
    DecimalLayoutError,
    _audit_decimals,
    _cabecalho_do_enem,
    _header_names,
    _python_codec,
    _require_decimal_numbers,
    _warn_decimals,
    _write_csv,
)
from inep_fetcher.lake_largura_fixa import (  # noqa: F401
    _check_layout_fix,
    _convert_fixed_width,
    _fixed_width_frame,
)
from inep_fetcher.lake_membros import (  # noqa: F401
    _ANO_NO_FIM,
    _MEMBER_SLUG_CAP,
    _PASTA_RESULTADOS,
    _dedup_same_stem,
    _member_key,
    _output_keys,
    _resultados_saeb,
    _unique_member_names,
    _workbook_names,
)
from inep_fetcher.lake_nomes import (  # noqa: F401
    _CATALOG_LABEL,
    _DATE_AFTER,
    _DATE_BEFORE,
    _DOC_PATTERNS,
    _YEAR,
    ALL_DATASETS,
    DATASETS_SEM_ANO,
    INDICADORES_GROUPS,
    MICRODATA_GROUPS,
    SOURCE_ID,
    _ascii_lower,
    _catalog_index,
    _is_date_part,
    _slug,
    _year_of_name,
    resolve_dataset,
    resolve_year,
)
from inep_fetcher.lake_planilhas import (  # noqa: F401
    _CABECALHOS_POR_ABA,
    _cabecalhos_da_aba,
    _workbook_sheets,
    _write_workbook,
)
from inep_fetcher.lake_rodape import (  # noqa: F401
    _CONVERSAO,
    CONVERSAO_REVISAO,
    _conversao_revisao,
    _converter_tag,
    _Footer,
    _Sweeper,
)
from inep_fetcher.lake_selecao import (  # noqa: F401
    _STAMP,
    _partition_values,
    _select,
    _Selection,
    _stamp,
    _stamp_time,
    _twin_key,
)
from inep_fetcher.planilha import data_sheets, read_planilha  # noqa: F401
from inep_fetcher.sas_layout import (  # noqa: F401
    LAYOUT_FIXES,
    SasLayout,
    parse_sas_input,
    peek_infile,
)

logger = logging.getLogger(__name__)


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
