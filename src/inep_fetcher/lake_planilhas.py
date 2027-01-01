"""Gravação das abas de dado de uma planilha.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

import polars as pl
from quantilica.analytics.lake import ConvertResult, LakeWriter, output_id
from quantilica.core.lake import file_key

from inep_fetcher.lake_contratos import _column_name, _contract
from inep_fetcher.lake_membros import _member_key
from inep_fetcher.lake_rodape import _converter_tag
from inep_fetcher.planilha import data_sheets, read_planilha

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
