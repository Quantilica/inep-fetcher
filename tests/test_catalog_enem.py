"""Catálogo do ENEM: limite pelo ano corrente e edições ainda não publicadas."""

from __future__ import annotations

import datetime as dt
import logging
import types
from pathlib import Path

import httpx2
import pytest
from quantilica.core.http import HttpClient

from inep_fetcher import catalog, catalog_enem
from inep_fetcher.catalog import edicoes_possivelmente_novas
from inep_fetcher.catalog_enem import enem_entries, ultimo_ano_esperado
from inep_fetcher.plugin import fetcher


def _pendentes(hoje: dt.date) -> list[int]:
    return [e["year"] for e in enem_entries(hoje) if e.get("pending_publication")]


def _anos(hoje: dt.date) -> list[int]:
    return [e["year"] for e in enem_entries(hoje)]


def test_catalogo_vai_ate_o_ano_corrente() -> None:
    assert _anos(dt.date(2026, 11, 30)) == list(range(1998, 2027))
    assert _anos(dt.date(2027, 1, 1)) == list(range(1998, 2028))
    assert _anos(dt.date(2025, 3, 10)) == list(range(1998, 2026))


def test_ano_esperado_segue_o_mes_de_corte() -> None:
    assert ultimo_ano_esperado(dt.date(2026, 5, 31)) == 2024
    assert ultimo_ano_esperado(dt.date(2026, 6, 1)) == 2025
    assert ultimo_ano_esperado(dt.date(2026, 11, 30)) == 2025
    assert ultimo_ano_esperado(dt.date(2027, 1, 1)) == 2025


def test_so_o_que_a_fonte_ainda_nao_deveria_ter_e_pendente() -> None:
    # Nov/2026: 2025 é esperado (publicado); só o ano corrente é pendente.
    assert _pendentes(dt.date(2026, 11, 30)) == [2026]
    # Jan/2027: nem 2026 nem 2027 são esperados.
    assert _pendentes(dt.date(2027, 1, 1)) == [2026, 2027]
    # Junho/2027: 2026 passa a ser esperado, e 404 nele volta a ser erro.
    assert _pendentes(dt.date(2027, 6, 1)) == [2027]


def test_entradas_pendentes_so_trazem_a_marca_quando_pendentes() -> None:
    entradas = enem_entries(dt.date(2026, 11, 30))
    sem_marca = [e for e in entradas if "pending_publication" not in e]
    assert [e["year"] for e in sem_marca] == list(range(1998, 2026))
    ultima = entradas[-1]
    assert ultima["year"] == 2026
    assert ultima["pending_publication"] is True
    assert (
        ultima["url"]
        == "https://download.inep.gov.br/microdados/microdados_enem_2026.zip"
    )
    assert ultima["id"] == "enem-microdados-2026"


def test_relogio_padrao_vem_de_date_today(monkeypatch: pytest.MonkeyPatch) -> None:
    """Sem argumento, ``enem_entries`` usa o relógio (o módulo o chama ao importar)."""

    class _Hoje(dt.date):
        @classmethod
        def today(cls) -> _Hoje:
            return cls(2028, 2, 1)

    monkeypatch.setattr(catalog_enem, "dt", types.SimpleNamespace(date=_Hoje))
    entradas = enem_entries()
    assert [e["year"] for e in entradas][0] == 1998
    assert [e["year"] for e in entradas][-1] == 2028
    assert [e["year"] for e in entradas if e.get("pending_publication")] == [2027, 2028]


def test_aviso_de_edicao_nova_nao_dispara_para_o_enem_gerado_pelo_ano() -> None:
    """O ENEM gerado pelo relógio nunca fica atrás do calendário do aviso."""
    assert all(g != "enem" for g, _, _ in edicoes_possivelmente_novas())
    assert catalog.EDICAO_ANUAL_MES_DE_CORTE["enem"] == catalog_enem.ENEM_MES_DE_CORTE


def _cliente_404(chamadas: list[str]) -> HttpClient:
    def handler(request: httpx2.Request) -> httpx2.Response:
        chamadas.append(f"{request.method} {request.url}")
        return httpx2.Response(404, content=b"Not Found")

    return HttpClient(attempts=1, transport=httpx2.MockTransport(handler))


def _sync(entradas: list[dict], destino: Path) -> tuple[int, int, list]:
    return fetcher.download_datasets(entradas, destino)


def test_404_do_ano_pendente_e_ignorado_no_sync(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    chamadas: list[str] = []
    monkeypatch.setattr(fetcher, "client", _cliente_404(chamadas))
    pendente = dict(enem_entries(dt.date(2026, 11, 30))[-1])
    with caplog.at_level(logging.INFO):
        baixados, total, erros = _sync([pendente], tmp_path)
    assert chamadas, "a fonte foi consultada"
    assert "ainda não publicado" in caplog.text
    assert (baixados, total, erros) == (1, 1, [])
    assert not [p for p in tmp_path.rglob("*") if p.is_file()]


def test_404_do_ano_esperado_continua_erro(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, caplog: pytest.LogCaptureFixture
) -> None:
    chamadas: list[str] = []
    monkeypatch.setattr(fetcher, "client", _cliente_404(chamadas))
    publicado = dict(enem_entries(dt.date(2026, 11, 30))[-2])
    assert publicado["year"] == 2025 and "pending_publication" not in publicado
    with caplog.at_level(logging.INFO):
        baixados, total, erros = _sync([publicado], tmp_path)
    assert "ainda não publicado" not in caplog.text
    assert baixados == 0 and total == 1
    assert [e[0] for e in erros] == ["enem-microdados-2025"]
