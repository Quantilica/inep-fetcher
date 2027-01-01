"""A fachada ``inep_fetcher.lake`` e os módulos que ela reúne, para os testes."""

from __future__ import annotations

import importlib
from typing import Any

import pytest

NOMES = (
    "lake",
    "lake_bruto",
    "lake_contratos",
    "lake_csv",
    "lake_largura_fixa",
    "lake_membros",
    "lake_nomes",
    "lake_planilhas",
    "lake_rodape",
    "lake_selecao",
)


def remendar(monkeypatch: pytest.MonkeyPatch, nome: str, valor: Any) -> None:
    """Troca ``nome`` em todo módulo do lake que o tem.

    Cada módulo enxerga os próprios globais: trocar só na fachada não muda o que o
    código dos outros chama.
    """
    modulos = [importlib.import_module(f"inep_fetcher.{m}") for m in NOMES]
    donos = [m for m in modulos if nome in vars(m)]
    assert donos, nome
    for modulo in donos:
        monkeypatch.setattr(modulo, nome, valor)
