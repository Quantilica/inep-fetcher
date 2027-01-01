"""Codificação do texto (UTF-8, com ou sem BOM, e latin-1) e coluna ``ANO``.

O conteúdo é sintético e mínimo; os nomes de arquivo e de coluna vêm do bruto real.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

import polars as pl
import pyarrow.parquet as pq
import pytest

from inep_fetcher.lake import LakeConverter, _text_encoding

from .lake_modulos import remendar


def _zip(path: Path, members: dict[str, bytes]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        for name, data in members.items():
            z.writestr(name, data)
    return path


def _convert(tmp_path: Path, dataset: str):
    result = LakeConverter().convert(
        tmp_path / "raw", tmp_path / "lake", datasets=[dataset]
    )
    return result, tmp_path / "lake" / "inep" / dataset


def _read(root: Path, key: str) -> pl.DataFrame:
    (path,) = list(root.rglob(f"*{key}.parquet"))
    return pl.read_parquet(path, hive_partitioning=False)


def _footer(root: Path, key: str) -> dict[str, str]:
    (path,) = list(root.rglob(f"*{key}.parquet"))
    meta = pq.read_metadata(path).metadata
    return {k.decode(): v.decode() for k, v in meta.items()}


# ------------------------------------------------------------------ codificação


@pytest.mark.parametrize(
    ("data", "esperado"),
    [
        (b"a;b\n1;2\n", "latin-1"),  # só ASCII: tanto faz, fica o padrão da casa
        (b"", "latin-1"),
        (b"\xef\xbb\xbfNU_ANO;CO\n2025;1\n", "utf-8"),  # BOM
        (b"\xef\xbb\xbfNU_ANO;CO\n2025;1\n\xe9\n", "latin-1"),  # BOM, mas byte inválido
        ("a;b\nProdução;1\n".encode(), "utf-8"),
        ("a;b\nProdução;1\n".encode("latin-1"), "latin-1"),
        (b"a;b\n\x80\x81;1\n", "latin-1"),  # bytes C1 não são UTF-8 válido
        ("a;b\nacao;café".encode()[:-1], "latin-1"),  # UTF-8 cortado no fim
    ],
)
def test_text_encoding(tmp_path: Path, data: bytes, esperado: str) -> None:
    path = tmp_path / "x.csv"
    path.write_bytes(data)
    assert _text_encoding(path) == esperado


def test_text_encoding_com_caractere_cortado_entre_blocos(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Um caractere de dois bytes na fronteira de dois blocos não invalida o UTF-8."""
    remendar(monkeypatch, "_ENCODING_CHUNK", 5)
    path = tmp_path / "x.csv"
    path.write_bytes("abcdéfghçij".encode())  # "é" ocupa os bytes 5 e 6
    assert _text_encoding(path) == "utf-8"
    path.write_bytes("abcdéfghçij".encode("latin-1"))
    assert _text_encoding(path) == "latin-1"
    path.write_bytes(b"abcdefgh" + b"\xc3")  # cortado no fim do arquivo
    assert _text_encoding(path) == "latin-1"


def test_enamed_com_bom_nao_cola_o_bom_no_nome_da_primeira_coluna(
    tmp_path: Path,
) -> None:
    """``NU_ANO`` com BOM virava ``inu_ano`` (os 3 bytes lidos como latin-1)."""
    txt = "NU_ANO;CO_CURSO;QE_I03\r\n2025;13424;.\r\n2025;14000;A\r\n".encode(
        "utf-8-sig"
    )
    _zip(
        tmp_path / "raw" / "enamed" / "enamed-microdados_2025@20260514.zip",
        {"microdados_enamed_2025/DADOS/Enade/microdados_enade_2025_arq9.txt": txt},
    )
    result, root = _convert(tmp_path, "enamed")
    assert result.errors == []
    df = _read(root, "microdados_enade_2025_arq9")
    assert df.columns == ["nu_ano", "co_curso", "qe_i03"]
    assert df["nu_ano"].to_list() == ["2025", "2025"]
    assert df["co_curso"].to_list() == ["13424", "14000"]


def test_bom_com_cabecalho_entre_aspas(tmp_path: Path) -> None:
    """O BOM antes da aspa do cabeçalho (``"NU_ANO"``) também não vira coluna."""
    csv = '"NU_ANO_CENSO";"NO_CURSO"\r\n2025;"Educação"\r\n'.encode("utf-8-sig")
    _zip(
        tmp_path / "raw" / "censo-educacao-superior" / "x-microdados_2025@20261126.zip",
        {"dados/ces2025_microdados_tabela_curso.csv": csv},
    )
    result, root = _convert(tmp_path, "censo-educacao-superior")
    assert result.errors == []
    df = _read(root, "ces2025_microdados_tabela_curso")
    assert df.columns == ["nu_ano_censo", "no_curso"]
    assert df["no_curso"].to_list() == ["Educação"]


def test_ana_utf8_e_latin1_no_mesmo_zip(tmp_path: Path) -> None:
    """``TS_ITEM`` do ANA é UTF-8 (lido como latin-1 dava ``ProduÃ§Ã£o``); os outros
    CSV do mesmo ZIP seguem latin-1."""
    item = "ID_EXAME_ANA;TIPO_ITEM\n2014;Produção Textual\n".encode()
    escola = "ID_EXAME_ANA,NO_ESCOLA\n2014,Educação\n".encode("latin-1")
    _zip(
        tmp_path / "raw" / "ana" / "ana-microdados_2014@20230707.zip",
        {"DADOS/TS_ITEM.csv": item, "DADOS/TS_ESCOLA.csv": escola},
    )
    result, root = _convert(tmp_path, "ana")
    assert result.errors == []
    assert _read(root, "ts_item")["tipo_item"].to_list() == ["Produção Textual"]
    assert _read(root, "ts_escola")["no_escola"].to_list() == ["Educação"]
