"""Integridade do arquivo de dados dos indicadores (``catalog_indicadores.tsv``)."""

from __future__ import annotations

from importlib import resources

import pytest

from inep_fetcher import catalog_indicadores as ci

_LINHAS = (
    (resources.files("inep_fetcher") / "catalog_indicadores.tsv")
    .read_text(encoding="utf-8")
    .splitlines()
)


def _texto(linhas: list[str]) -> str:
    return "\n".join(linhas) + "\n"


def _com_campo(coluna: str, valor: str) -> str:
    """O arquivo real com um campo da primeira entrada trocado."""
    campos = _LINHAS[1].split("\t")
    campos[ci._COLUNAS.index(coluna)] = valor
    return _texto([_LINHAS[0], "\t".join(campos), *_LINHAS[2:]])


def test_cada_linha_do_arquivo_e_uma_entrada_na_mesma_ordem() -> None:
    entradas = [e for g in ci.GROUPS_INDICADORES.values() for e in g["entries"]]
    assert [tuple(e[c] for c in ci._COLUNAS) for e in entradas] == [
        tuple(linha.split("\t")) for linha in _LINHAS[1:]
    ]
    assert list(ci.GROUPS_INDICADORES) == ci.INDICADORES_GROUP_KEYS
    assert len({e["id"] for e in entradas}) == len(entradas)
    assert list(entradas[0]) == [
        "id",
        "base_id",
        "name",
        "url",
        "ext",
        "group",
        "source",
        "year",
        "semester",
        "month",
    ]
    for entrada in entradas:
        assert entrada["source"] == "inep-indicadores-educacionais"
        assert (entrada["year"], entrada["semester"], entrada["month"]) == (
            None,
            None,
            None,
        )


def test_listas_privadas_sao_as_listas_dos_grupos() -> None:
    for grupo, info in ci.GROUPS_INDICADORES.items():
        assert getattr(ci, f"_{grupo.upper()}_ENTRIES") is info["entries"]


@pytest.mark.parametrize(
    ("texto", "erro"),
    [
        ("", "cabeçalho"),
        (_texto(["group\tid", *_LINHAS[1:]]), "cabeçalho"),
        (_texto([*_LINHAS, "a\tb"]), "campos"),
        (_texto([*_LINHAS, ""]), "campos"),
        (_com_campo("name", ""), "campos"),
        (_com_campo("url", "https://x/a.zip "), "campos"),
        (_com_campo("group", "outro_grupo"), "grupo desconhecido"),
        (_texto([*_LINHAS, _LINHAS[1]]), "id repetido"),
        (_com_campo("url", "http://x/a.zip"), "URL"),
        (_com_campo("ext", "rar"), "URL"),
        (
            _texto([x for x in _LINHAS if not x.startswith("taxas_transicao\t")]),
            "sem entrada: taxas_transicao",
        ),
    ],
)
def test_arquivo_invalido_falha(texto: str, erro: str) -> None:
    with pytest.raises(ValueError, match=erro):
        ci._ler_entradas(texto)
