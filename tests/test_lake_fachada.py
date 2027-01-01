"""``inep_fetcher.lake`` continua sendo a porta de entrada do conversor."""

from __future__ import annotations

import ast
import importlib
from pathlib import Path

import pytest

pytest.importorskip("polars")

from inep_fetcher import lake  # noqa: E402

from .lake_modulos import NOMES  # noqa: E402

_PASTA = Path(lake.__file__).parent

#: o que o módulo único definia; quem importa de ``inep_fetcher.lake`` conta com eles
_DEFINIDOS = """
    ALL_DATASETS COLUNAS_DECIMAIS CONTRACTS_DIR CONTRACTS_PACKAGE CONTRACT_SUFFIX
    CONTRATO_VERSAO CONVERSAO_REVISAO DATASETS_SEM_ANO DecimalLayoutError
    INDICADORES_GROUPS LakeConverter MICRODATA_GROUPS SOURCE_ID _ANO_NO_FIM
    _ARCHIVE_SUFFIXES _AUSENTES _CABECALHOS_POR_ABA _CATALOG_LABEL _CHECKSUM_LINE
    _CHECKSUM_MAX_BYTES _CHECKSUM_SUFFIXES _CONVERSAO _DATE_AFTER _DATE_BEFORE
    _DOC_PATTERNS _ENCODING_CHUNK _Footer _LOOSE_SUFFIXES _MEMBER_PRIORITY
    _MEMBER_SLUG_CAP _NOTAS _NOTAS_ENADE _PASTA_RESULTADOS _PLANILHA_SUFFIXES
    _SEPARATORS _STAMP _Selection _Sweeper _TABULAR_SUFFIXES _TALIS_ESCALAS
    _UNREAD_SUFFIXES _YEAR _ascii_lower _audit_decimals _cabecalho_do_enem
    _cabecalhos_da_aba _catalog_index _check_layout_fix _column_name _column_names
    _contract _contract_resource _contrato_com_provisorias _conversao_revisao
    _convert_fixed_width _converter_tag _dedup_same_stem _detect_separator
    _first_line_separator _fixed_width_frame _has_bom _header_names _is_checksum_file
    _is_date_part _is_lock_or_checksum _member_key _output_keys _partition_values
    _python_codec _require_decimal_numbers _require_separator _resultados_saeb
    _select _slug _stamp _stamp_time _text_encoding _twin_key _unique_member_names
    _warn_decimals _without_bom _workbook_names _workbook_sheets _write_csv
    _write_workbook _year_of_name contrato converter logger resolve_dataset
    resolve_year tem_contrato
""".split()


def test_fachada_tem_todos_os_nomes_do_modulo_unico() -> None:
    assert [n for n in _DEFINIDOS if not hasattr(lake, n)] == []


def test_fachada_reexporta_o_mesmo_objeto_que_os_modulos_usam() -> None:
    for nome in NOMES[1:]:
        modulo = importlib.import_module(f"inep_fetcher.{nome}")
        for definido, objeto in vars(modulo).items():
            if definido in _DEFINIDOS and definido != "logger":
                assert getattr(lake, definido) is objeto, (nome, definido)


def test_modulos_do_lake_estao_todos_na_lista_e_abaixo_de_mil_linhas() -> None:
    arquivos = sorted(_PASTA.glob("lake*.py"))
    assert sorted(a.stem for a in arquivos) == sorted(NOMES)
    for arquivo in arquivos:
        assert len(arquivo.read_text(encoding="utf-8").splitlines()) < 1000, arquivo


def test_um_so_logger_e_o_nome_publico_das_classes() -> None:
    for nome in NOMES:
        modulo = importlib.import_module(f"inep_fetcher.{nome}")
        if "logger" in vars(modulo):
            assert modulo.logger.name == "inep_fetcher.lake", nome
    assert lake.LakeConverter.__module__ == "inep_fetcher.lake"
    assert lake.converter.__class__ is lake.LakeConverter


def test_modulos_nao_importam_a_fachada() -> None:
    for nome in NOMES[1:]:
        arvore = ast.parse((_PASTA / f"{nome}.py").read_text(encoding="utf-8"))
        for no in ast.walk(arvore):
            if isinstance(no, ast.ImportFrom):
                assert no.module != "inep_fetcher.lake", nome
