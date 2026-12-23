"""Catálogos anuais sem ano final fixo: Censo Escolar e Censo da Educação Superior.

Congelam o relógio em janeiro de 2027 (e em 2028) e provam que o catálogo cobre o
ano novo sem editar código, tratando a edição ainda não publicada como pendente.
"""

from __future__ import annotations

import ast
import datetime as dt
import types
from pathlib import Path

import pytest

from inep_fetcher import (
    catalog,
    catalog_censo,
    catalog_censo_superior,
    catalog_enem,
)
from inep_fetcher.catalog_censo import censo_escolar_entries
from inep_fetcher.catalog_censo_superior import censo_superior_entries

SRC = Path(catalog.__file__).parent


def _anos(entradas: list[dict]) -> list[int]:
    return [e["year"] for e in entradas]


def _pendentes(entradas: list[dict]) -> list[int]:
    return [e["year"] for e in entradas if e.get("pending_publication")]


@pytest.mark.parametrize(
    ("funcao", "primeiro"),
    [(censo_escolar_entries, 1995), (censo_superior_entries, 1995)],
)
def test_catalogo_vai_ate_o_ano_corrente(funcao, primeiro) -> None:
    assert _anos(funcao(dt.date(2026, 12, 23))) == list(range(primeiro, 2027))
    assert _anos(funcao(dt.date(2027, 1, 15))) == list(range(primeiro, 2028))
    assert _anos(funcao(dt.date(2028, 2, 1))) == list(range(primeiro, 2029))


def test_censo_escolar_pendencia_segue_o_mes_de_corte() -> None:
    # Jan/2027: nem 2026 nem 2027 saíram (o de 2025 saiu em 2026).
    assert _pendentes(censo_escolar_entries(dt.date(2027, 1, 15))) == [2026, 2027]
    # Junho/2027: a edição 2026 passa a ser esperada, e o 404 nela volta a ser erro.
    assert _pendentes(censo_escolar_entries(dt.date(2027, 6, 1))) == [2027]
    assert _pendentes(censo_escolar_entries(dt.date(2028, 2, 1))) == [2027, 2028]


def test_censo_superior_pendencia_segue_o_mes_de_corte() -> None:
    # Dez/2026: a edição 2025 saiu em 26/11/2026; 2026 ainda não.
    assert _pendentes(censo_superior_entries(dt.date(2026, 12, 23))) == [2026]
    # Jan/2027 a nov/2027: a edição 2026 só é esperada em dezembro.
    assert _pendentes(censo_superior_entries(dt.date(2027, 1, 15))) == [2026, 2027]
    assert _pendentes(censo_superior_entries(dt.date(2027, 11, 30))) == [2026, 2027]
    assert _pendentes(censo_superior_entries(dt.date(2027, 12, 1))) == [2027]


def test_edicao_nova_do_censo_escolar_usa_o_padrao_regular() -> None:
    por_ano = {e["year"]: e for e in censo_escolar_entries(dt.date(2027, 1, 15))}
    assert por_ano[2025]["url"].endswith("/microdados_censo_escolar_2025_.zip")
    assert por_ano[2026]["url"].endswith(
        "/dados_abertos/microdados_censo_escolar_2026.zip"
    )
    assert por_ano[2027]["id"] == "censo-escolar-microdados-2027"
    assert por_ano[2027]["group"] == "censo_escolar"


def test_edicao_nova_do_censo_superior_usa_o_nome_sem_da() -> None:
    por_ano = {e["year"]: e for e in censo_superior_entries(dt.date(2027, 1, 15))}
    assert por_ano[2024]["url"].endswith(
        "microdados_censo_da_educacao_superior_2024.zip"
    )
    for ano in (2025, 2026, 2027):
        assert por_ano[ano]["url"].endswith(
            f"/microdados/microdados_censo_educacao_superior_{ano}.zip"
        )
    assert por_ano[2027]["id"] == "censo-educacao-superior-microdados-2027"


@pytest.mark.parametrize(
    ("modulo", "nome", "ultimo"),
    [
        (catalog_censo, "censo_escolar_entries", 2028),
        (catalog_censo_superior, "censo_superior_entries", 2028),
    ],
)
def test_relogio_padrao_vem_de_date_today(
    monkeypatch: pytest.MonkeyPatch, modulo, nome, ultimo
) -> None:
    """Sem argumento, a função usa o relógio (o módulo a chama ao importar)."""

    class _Hoje(dt.date):
        @classmethod
        def today(cls) -> _Hoje:
            return cls(2028, 2, 1)

    monkeypatch.setattr(modulo, "dt", types.SimpleNamespace(date=_Hoje))
    assert _anos(getattr(modulo, nome)())[-1] == ultimo


def test_censos_gerados_pelo_ano_nao_disparam_o_aviso_de_edicao_nova(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    for hoje in (dt.date(2027, 1, 15), dt.date(2027, 12, 31), dt.date(2028, 7, 1)):
        monkeypatch.setattr(
            catalog,
            "GROUPS",
            {
                "enem": {"name": "", "entries": catalog_enem.enem_entries(hoje)},
                "censo_escolar": {"name": "", "entries": censo_escolar_entries(hoje)},
                "censo_educacao_superior": {
                    "name": "",
                    "entries": censo_superior_entries(hoje),
                },
            },
        )
        assert catalog.edicoes_possivelmente_novas(hoje) == []
    assert catalog.EDICAO_ANUAL_MES_DE_CORTE["censo_escolar"] == 6
    assert catalog.EDICAO_ANUAL_MES_DE_CORTE["censo_educacao_superior"] == 12
    assert catalog.EDICAO_ANUAL_MES_DE_CORTE["enem"] == catalog_enem.ENEM_MES_DE_CORTE


# --- guarda: nenhum literal de ano final nos módulos do catálogo --------------------

ANO_RECENTE = 2025
"""Do primeiro ano que a fonte ainda estende em diante, um limite literal é um ano
final fixo. Séries encerradas antes disso (IDD 2021-2023, ENADE) e anos de início
(``range(1995, ...)``, ``_PRIMEIRO_ANO_SEM_DA``) não disparam."""

_NOMES_DE_ANO_FINAL = ("ULTIMO", "LAST", "FIM", "END", "MAX")


def _valor_literal(no: ast.expr) -> int | None:
    if isinstance(no, ast.Constant) and isinstance(no.value, int):
        return no.value
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.USub):
        interno = _valor_literal(no.operand)
        return None if interno is None else -interno
    if isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add | ast.Sub):
        esq, dir_ = _valor_literal(no.left), _valor_literal(no.right)
        if esq is not None and dir_ is not None:
            return esq + dir_ if isinstance(no.op, ast.Add) else esq - dir_
    return None


def _anos_finais_literais(arvore: ast.AST) -> list[tuple[int, int]]:
    """(linha, ano) de cada ``range`` com ano final literal e de cada ``ULTIMO_*``."""
    achados: list[tuple[int, int]] = []
    for no in ast.walk(arvore):
        if (
            isinstance(no, ast.Call)
            and isinstance(no.func, ast.Name)
            and no.func.id == "range"
            and len(no.args) >= 2
        ):
            passo = _valor_literal(no.args[2]) if len(no.args) > 2 else 1
            fim = (
                _valor_literal(no.args[0])
                if passo is not None and passo < 0
                else _valor_literal(no.args[1])
            )
            if fim is not None:
                ultimo = fim if passo is not None and passo < 0 else fim - 1
                if ultimo >= ANO_RECENTE:
                    achados.append((no.lineno, ultimo))
        elif isinstance(no, ast.Assign | ast.AnnAssign):
            alvos = no.targets if isinstance(no, ast.Assign) else [no.target]
            valor = _valor_literal(no.value) if no.value is not None else None
            for alvo in alvos:
                if (
                    isinstance(alvo, ast.Name)
                    and valor is not None
                    and valor >= ANO_RECENTE
                    and any(parte in alvo.id for parte in _NOMES_DE_ANO_FINAL)
                    and "MIN" not in alvo.id
                ):
                    achados.append((no.lineno, valor))
    return achados


def test_guarda_pega_ano_final_literal() -> None:
    ruim = ast.parse(
        "a = range(1995, 2026)\nULTIMO_ANO = 2025\nb = range(2025, 2016, -1)"
    )
    assert [ano for _, ano in _anos_finais_literais(ruim)] == [2025, 2025, 2025]
    bom = ast.parse(
        "a = range(1995, hoje.year + 1)\nb = range(2021, 2024)\n"
        "_PRIMEIRO_ANO_SEM_DA = 2025\nc = range(2025, hoje.year + 1)"
    )
    assert _anos_finais_literais(bom) == []


def test_nenhum_ano_final_literal_nos_catalogos() -> None:
    problemas = {
        f"{arquivo.name}:{linha}": ano
        for arquivo in sorted(SRC.glob("catalog*.py"))
        for linha, ano in _anos_finais_literais(ast.parse(arquivo.read_text("utf-8")))
    }
    assert problemas == {}, (
        "ano final literal em catalog*.py: derive do relógio (ver catalog_enem) "
        f"ou da fonte: {problemas}"
    )
