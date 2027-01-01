"""Fixtures comuns.

Os testes do mecanismo do conversor (arquivos compactados, pulo, revisão, sessão,
codificação, planilhas) usam arquivos sintéticos com colunas inventadas. Os datasets
reais têm contrato de colunas com ``colunas_extras = "erro"``, que recusaria essas
colunas; por isso, fora dos testes do contrato (``CONTRATO``, abaixo), o
conversor roda pelo caminho dos datasets sem contrato, que continua existindo para
um dataset novo ainda sem contrato empacotado.
"""

from __future__ import annotations

import pytest

from .lake_modulos import remendar

CONTRATO = {
    "test_lake_tipado",
    "test_lake_cabecalhos_e_formatos",
    "test_lake_enem_epocas",
    "test_lake_aspas",
    "test_lake_edicoes_novas",
    "test_lake_contratos_reconversao",
    "test_kit",
}


@pytest.fixture(autouse=True)
def _sem_contrato_nos_testes_do_mecanismo(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    if request.module.__name__.rsplit(".", 1)[-1] in CONTRATO:
        return
    try:
        from inep_fetcher import lake  # noqa: F401
    except ImportError:  # extra analysis ausente
        return
    remendar(monkeypatch, "tem_contrato", lambda dataset_id: False)
