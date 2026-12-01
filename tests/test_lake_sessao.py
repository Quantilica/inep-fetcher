"""O build abre uma conexão DuckDB por dataset, não uma por arquivo."""

from __future__ import annotations

import zipfile
from pathlib import Path

import duckdb
import pytest

from inep_fetcher.lake import LakeConverter


def test_uma_conexao_por_dataset(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw = tmp_path / "raw"
    enem = raw / "enem"
    enem.mkdir(parents=True)
    for ano in (2021, 2022, 2023):
        (enem / f"enem_{ano}@20240101.csv").write_text(
            f"nu_inscricao;nu_ano\n1;{ano}\n2;{ano}\n", encoding="latin-1"
        )
    censo = raw / "censo-escolar"
    censo.mkdir()
    with zipfile.ZipFile(censo / "censo_escolar_2022@20230201.zip", "w") as zf:
        zf.writestr("DADOS/micro_a_2022.csv", "co_entidade;no\n1;A\n2;B\n")
        zf.writestr("DADOS/micro_b_2022.csv", "co_entidade;no\n3;C\n4;D\n")
    lake = tmp_path / "lake"

    conexoes: list[int] = []
    real = duckdb.connect

    def espiao(*args, **kwargs):
        conexoes.append(1)
        return real(*args, **kwargs)

    monkeypatch.setattr(duckdb, "connect", espiao)

    res = LakeConverter().convert(raw, lake)

    assert res.errors == []
    assert res.converted == 5  # 3 CSVs avulsos + 2 membros do ZIP
    # Sem sessão seriam 5 (uma por gravação); com ela, uma por dataset.
    assert len(conexoes) == 2
