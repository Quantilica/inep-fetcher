"""ENEM em Deflate64: download simulado, validação do core e conversão (ponta a ponta).

Caso real (nov/2026): o ZIP dos microdados do ENEM 2025 tem 20 membros sem
compressão e ``RESULTADOS_2025.csv`` em Deflate64 (método 9), que o ``zipfile``
do Python não lê. O ``check_payload`` do ``quantilica-core`` levantava
``NotImplementedError`` e o download de 1 GB era descartado a cada rodada.

Este teste percorre o caminho completo com um ZIP pequeno no mesmo formato:
download (transporte HTTP simulado) -> validação do core (7-Zip testa o arquivo
inteiro) -> extração pelo 7-Zip -> Parquet. Exige ``quantilica-core`` com a
correção do ``check_payload`` para Deflate64 (>= 0.28.1); com o 0.28.0 o
download falha. Sem 7-Zip é pulado (``INEP_REQUIRE_7Z=1`` transforma o skip em
falha, como no CI).
"""

from __future__ import annotations

import os
import subprocess
import zipfile
from pathlib import Path

import httpx2
import polars as pl
import pytest
from quantilica.core.http import HttpClient

from inep_fetcher import _archive
from inep_fetcher.catalog import list_datasets
from inep_fetcher.lake import LakeConverter
from inep_fetcher.plugin import fetcher

_SEVENZIP = _archive.find_sevenzip()
_REQUIRE_7Z = bool(os.environ.get("INEP_REQUIRE_7Z"))

pytestmark = pytest.mark.skipif(
    _SEVENZIP is None and not _REQUIRE_7Z, reason="7-Zip ausente"
)

LINHAS = 20000
LAST_MODIFIED = "Tue, 15 Sep 2026 12:00:00 GMT"


def _zip_enem(tmp_path: Path) -> Path:
    """ZIP no formato do ENEM: dado grande em Deflate64, o resto sem compressão."""
    src = tmp_path / "src"
    (src / "DADOS").mkdir(parents=True)
    (src / "LEIA-ME").mkdir()
    (src / "DADOS" / "RESULTADOS_2025.csv").write_text(
        "NU_INSCRICAO;NU_NOTA\n" + "".join(f"{i};{i % 1000}\n" for i in range(LINHAS))
    )
    (src / "DADOS" / "ITENS_PROVA_2025.csv").write_text(
        "CO_ITEM;SG_AREA\n1;CN\n2;CH\n3;LC\n"
    )
    (src / "LEIA-ME" / "Leia-me.txt").write_text("Microdados do ENEM 2025.\n")
    out = tmp_path / "microdados_enem_2025.zip"
    exe = _SEVENZIP or "7z"
    subprocess.run(
        [
            exe,
            "a",
            "-tzip",
            "-mm=Deflate64",
            "-bd",
            str(out),
            "DADOS/RESULTADOS_2025.csv",
        ],
        check=True,
        capture_output=True,
        cwd=src,
    )
    subprocess.run(
        [
            exe,
            "a",
            "-tzip",
            "-mx0",
            "-bd",
            str(out),
            "DADOS/ITENS_PROVA_2025.csv",
            "LEIA-ME/Leia-me.txt",
        ],
        check=True,
        capture_output=True,
        cwd=src,
    )
    with zipfile.ZipFile(out) as zf:
        metodos = {i.filename: i.compress_type for i in zf.infolist()}
    assert metodos["DADOS/RESULTADOS_2025.csv"] == 9
    assert {m for n, m in metodos.items() if n != "DADOS/RESULTADOS_2025.csv"} == {0}
    return out


def test_enem_deflate64_download_validacao_e_conversao(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    corpo = _zip_enem(tmp_path).read_bytes()
    pedidos: list[tuple[str, str]] = []

    def handler(request: httpx2.Request) -> httpx2.Response:
        pedidos.append((request.method, str(request.url)))
        cabecalhos = {
            "Content-Type": "application/zip",
            "Content-Length": str(len(corpo)),
            "Last-Modified": LAST_MODIFIED,
        }
        if request.method == "HEAD":
            return httpx2.Response(200, headers=cabecalhos)
        return httpx2.Response(200, headers=cabecalhos, content=corpo)

    monkeypatch.setattr(
        fetcher,
        "client",
        HttpClient(attempts=1, transport=httpx2.MockTransport(handler)),
    )
    entry = next(dict(e) for e in list_datasets("enem") if e["year"] == 2025)
    bruto = tmp_path / "raw"

    # 1. download: o ``check_payload`` do core aceita o ZIP em Deflate64
    destino = fetcher.download_entry(entry, bruto)
    assert destino.name == "enem-microdados_2025@20260915.zip"
    assert destino.read_bytes() == corpo
    assert ("GET", entry["url"]) in pedidos
    assert not [p for p in bruto.rglob(".*") if p.is_file()]  # sem preparo órfão

    # 2. conversão: extração pelo 7-Zip e um Parquet por arquivo de dados
    lake = tmp_path / "lake"
    res = LakeConverter().convert(bruto, lake)
    assert not res.errors, res.errors
    assert res.converted == 2
    parquets = {p.name: p for p in (lake / "inep" / "enem").rglob("*.parquet")}
    assert set(parquets) == {
        "enem-microdados_2025__resultados_2025.parquet",
        "enem-microdados_2025__itens_prova_2025.parquet",
    }
    assert pl.read_parquet(
        parquets["enem-microdados_2025__resultados_2025.parquet"]
    ).shape == (LINHAS, 2)
