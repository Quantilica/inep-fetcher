"""Campo entre aspas com o separador dentro, fora da amostra do detector do DuckDB.

O censo escolar de 2009 grava ``"S;N"`` em ``NU_ENDERECO`` (escola 17003261, Riachinho,
TO), na linha 24 mil: o detector do DuckDB só vê as primeiras linhas, não enxerga as
aspas e parte o campo, o que desloca as colunas da linha. O conversor passa as aspas
(``quote`` e ``escape``) explicitamente.
"""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import polars as pl  # noqa: E402

from inep_fetcher.lake import converter  # noqa: E402

CABECALHO = ["NU_ANO_CENSO", "CO_ENTIDADE", "NO_BAIRRO", "NU_ENDERECO", "CO_CEP"]
#: bem acima da amostra do detector (20480 linhas)
LINHAS_COMUNS = 25_000


def _converter_censo(raiz: Path, linhas: list[list[str]]) -> pl.DataFrame:
    pasta = raiz / "raw" / "censo-escolar"
    pasta.mkdir(parents=True)
    corpo = "".join(";".join(v) + "\n" for v in linhas)
    (pasta / "censo-escolar-microdados_2009.csv").write_text(
        ";".join(CABECALHO) + "\n" + corpo, encoding="utf-8"
    )
    result = converter.convert(raiz / "raw", raiz / "lake", datasets=["censo-escolar"])
    assert result.errors == []
    (arquivo,) = list((raiz / "lake").rglob("*.parquet"))
    return pl.read_parquet(arquivo)


def _comuns() -> list[list[str]]:
    return [
        ["2009", str(10_000_000 + i), "CENTRO", str(i), "77893000"]
        for i in range(LINHAS_COMUNS)
    ]


def test_campo_entre_aspas_com_separador_fora_da_amostra_nao_e_partido(
    tmp_path: Path,
) -> None:
    linhas = _comuns() + [["2009", "17003261", "CENTRO", '"S;N"', "77893000"]]
    df = _converter_censo(tmp_path, linhas)
    escola = df.filter(pl.col("codigo_escola") == "17003261")
    assert escola.height == 1
    assert escola["numero_endereco"].to_list() == ["S;N"]
    assert escola["nome_bairro"].to_list() == ["CENTRO"]
    assert escola["cep"].to_list() == ["77893000"]
    assert df.height == LINHAS_COMUNS + 1


def test_aspas_duplicadas_dentro_do_campo_valem_uma_aspa(tmp_path: Path) -> None:
    linhas = _comuns() + [["2009", "17003262", "CENTRO", '"RUA 5"" A;B"', "77893000"]]
    df = _converter_censo(tmp_path, linhas)
    escola = df.filter(pl.col("codigo_escola") == "17003262")
    assert escola["numero_endereco"].to_list() == ['RUA 5" A;B']
    assert escola["cep"].to_list() == ["77893000"]
