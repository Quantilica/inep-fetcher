"""SAEB 1995-2005 end to end: fixed-width TXT + SAS layout -> lake Parquet."""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

import polars as pl
import pyarrow.parquet as pq
import pytest
from quantilica.analytics.lake import check_dataset

from inep_fetcher.lake import LakeConverter

FIXTURES = Path(__file__).parent / "fixtures" / "saeb"


def _zip(path: Path, members: dict[str, bytes]) -> None:
    with zipfile.ZipFile(path, "w") as z:
        for name, data in members.items():
            z.writestr(name, data)


def _fx(name: str) -> bytes:
    return (FIXTURES / name).read_bytes()


def _lines(name: str) -> list[bytes]:
    return _fx(name).replace(b"\r\n", b"\n").split(b"\n")[:-1]


def _convert(tmp_path: Path):
    lake = tmp_path / "lake"
    result = LakeConverter().convert(tmp_path / "raw", lake)
    return result, lake / "inep" / "saeb"


def _read(root: Path, key: str) -> pl.DataFrame:
    (path,) = list(root.rglob(f"{key}.parquet"))
    return pl.read_parquet(path)


@pytest.fixture
def raw(tmp_path: Path) -> Path:
    d = tmp_path / "raw" / "saeb"
    d.mkdir(parents=True)
    return d


def test_zip_1995_format(tmp_path: Path, raw: Path) -> None:
    _zip(
        raw / "saeb-microdados_1995@20240101.zip",
        {
            "INPUTS_SAS_SPSS/DIRETOR/INPUT_SAS_DIRETOR_95.sas": _fx(
                "INPUT_SAS_DIRETOR_95.sas"
            ),
            "DADOS/DIRETOR/DIRETOR_95.TXT": _fx("DIRETOR_95.TXT"),
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    assert result.converted == 1
    df = _read(root, "saeb-microdados_1995__diretor_95")
    assert df.height == 5
    assert "ano" not in df.columns  # vai na partição ano=1995 do lake
    assert (root / "ano=1995").is_dir()
    assert df.schema["serie"] == pl.Int64
    assert df.schema["d_001"] == pl.Int64
    assert df["serie"].to_list() == [8, 3, 4, 8, 3]
    assert df["peso_ec"].to_list()[0] == 828
    assert df["uf"].to_list() == [11] * 5
    # campo em branco no TXT vira nulo, não zero
    assert df.null_count().sum_horizontal().item() > 0
    assert not check_dataset(root)
    # reconversão é idempotente
    again, _ = _convert(tmp_path)
    assert again.converted == 0 and again.skipped == 1


def test_zip_1999_format_with_inner_zip(tmp_path: Path, raw: Path) -> None:
    inner = io.BytesIO()
    with zipfile.ZipFile(inner, "w") as z:
        z.writestr("ALUNOS/MATEMATICA_04SERIE.TXT", _fx("MATEMATICA_04SERIE_99.TXT"))
    _zip(
        raw / "saeb-microdados_1999@20240101.zip",
        {
            "INPUTS_SAS_SPSS/ALUNOS/INPUT_SAS_MATEMATICA_04SERIE.SAS": _fx(
                "INPUT_SAS_MATEMATICA_04SERIE.SAS"
            ),
            # lock file do Office, sem INFILE: ignorado
            "INPUTS_SAS_SPSS/ALUNOS/~$PUT_SAS_QUIMICA_03ANO.SAS": b"\x05Dk",
            "DADOS/ALUNOS.zip": inner.getvalue(),
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_1999__matematica_04serie")
    assert df.height == 5
    # decimais com ponto explícito (8.4): vale o ponto do campo
    assert df.schema["peso_ac"] == pl.Float64
    assert df["peso_ac"].to_list()[0] == pytest.approx(
        float(_lines("MATEMATICA_04SERIE_99.TXT")[0][58:66].strip())
    )
    assert any(dt == pl.String for dt in df.schema.values())  # $char13.
    assert not check_dataset(root)


def test_zip_2005_imput_and_dir_names(tmp_path: Path, raw: Path) -> None:
    _zip(
        raw / "saeb-microdados_2005@20240101.zip",
        {
            "INPUTS_SAS_SPSS/ALUNOS/IMPUT_SAS_MATEMATICA_03ANO.sas": _fx(
                "IMPUT_SAS_MATEMATICA_03ANO.sas"
            ),
            "DADOS/ALUNOS/MATEMATICA_03ANO.TXT": _fx("MATEMATICA_03ANO_05.TXT"),
            "DICIONARIO/DICIONARIO.TXT": b"x",
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_2005__matematica_03ano")
    assert df.height == 5
    assert df["mascara"].null_count() == 0


def test_errors_do_not_stop_other_members(tmp_path: Path, raw: Path) -> None:
    _zip(
        raw / "saeb-microdados_2005@20240101.zip",
        {
            "INPUTS_SAS_SPSS/ALUNOS/IMPUT_SAS_MATEMATICA_03ANO.sas": _fx(
                "IMPUT_SAS_MATEMATICA_03ANO.sas"
            ),
            # layout inválido (campos sobrepostos) e seu TXT
            "INPUTS_SAS_SPSS/ALUNOS/INPUT_SAS_BIOLOGIA_03ANO.SAS": (
                b"INFILE 'D:\\BIOLOGIA_03ANO.TXT' LRECL=9;\r\nINPUT\r\n"
                b"@1 A 8.\r\n@5 B 4.;\r\n"
            ),
            "DADOS/ALUNOS/BIOLOGIA_03ANO.TXT": b"abc\r\n",
            # layout sem TXT
            "INPUTS_SAS_SPSS/ESCOLA/INPUT_SAS_ESCOLA_05.sas": _fx(
                "INPUT_SAS_ESCOLA_05.sas"
            ),
            "DADOS/ALUNOS/MATEMATICA_03ANO.TXT": _fx("MATEMATICA_03ANO_05.TXT"),
            # TXT sem layout
            "DADOS/ALUNOS/SOBRA.TXT": b"1234\r\n",
        },
    )
    result, root = _convert(tmp_path)
    assert result.converted == 1
    assert len(result.errors) == 3
    joined = "\n".join(result.errors)
    assert "se sobrepõem" in joined
    assert "SOBRA.TXT: sem layout SAS" in joined
    assert "escola_05.txt não encontrado" in joined
    assert "BIOLOGIA_03ANO.TXT: sem layout" not in joined  # só o erro do script
    assert _read(root, "saeb-microdados_2005__matematica_03ano").height == 5


def test_same_txt_name_in_two_folders_gets_distinct_keys(
    tmp_path: Path, raw: Path
) -> None:
    script = b"INFILE 'D:\\X.TXT' LRECL=8;\r\nINPUT\r\n@1 A 4.\r\n@5 B $Char4.;\r\n"
    _zip(
        raw / "saeb-microdados_2003@20240101.zip",
        {
            "INPUTS_SAS_SPSS/A/INPUT_X.sas": script,
            "DADOS/A/X.TXT": b"  12abc\r\n",
            "DADOS/B/X.TXT": b"  34 de\r\n",
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    assert result.converted == 2
    got = sorted(p.name for p in root.rglob("*.parquet"))
    assert got == [
        "saeb-microdados_2003__a_x.parquet",
        "saeb-microdados_2003__b_x.parquet",
    ]


def test_implicit_and_explicit_decimals_and_text(tmp_path: Path, raw: Path) -> None:
    script = (
        b"DATA T;\r\nINFILE 'D:\\T.TXT'\r\nLRECL=31 MISSOVER;\r\nINPUT\r\n"
        b"@1\tN\t4.\t/*n*/\r\n"
        b"@5\tIMPL\t8.2\t/*implicito*/\r\n"
        b"@13\tEXPL\t8.2\t/*explicito*/\r\n"
        b"@21\tTXT\t$Char8.\t/*texto*/\r\n"
        b"@29\tEND\t3.;\r\n"
    )

    def row(n: str, impl: str, expl: str, txt: str, end: str) -> str:
        return n.rjust(4) + impl.rjust(8) + expl.rjust(8) + txt.ljust(8) + end.rjust(3)

    data = "\r\n".join(
        [
            row("1", "12345", "1.5000", "caf\xe9", "7"),
            row("2", "", ".", "", ""),
            row("3", "-5", "-2.25", "abc", "."),
            "",
            row("5", "99999", "0.1", "x", ""),
        ]
    )
    data = (data + "\r\n").encode("latin-1")
    _zip(
        raw / "saeb-microdados_2001@20240101.zip",
        {"INPUTS_SAS_SPSS/T/INPUT_T.sas": script, "DADOS/T/T.TXT": data},
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_2001__t")
    assert df.height == 5  # linha em branco vira linha toda nula, como no SAS
    assert df["n"].to_list() == [1, 2, 3, None, 5]
    # sem ponto: divide por 10^d; com ponto: vale o ponto; vazio ou ".": nulo
    assert df["impl"].to_list() == [
        pytest.approx(123.45),
        None,
        pytest.approx(-0.05),
        None,
        pytest.approx(999.99),
    ]
    assert df["expl"].to_list() == [
        pytest.approx(1.5),
        None,
        pytest.approx(-2.25),
        None,
        pytest.approx(0.1),
    ]
    assert df["txt"].to_list() == ["café", None, "abc", None, "x"]
    assert df["end"].to_list() == [7, None, None, None, None]


def test_field_after_the_end_of_the_records_is_a_null_column(
    tmp_path: Path, raw: Path
) -> None:
    """SAEB 1999, 3ª série: o script declara ``GAB_Bl1..3`` em ``@238`` com
    ``LRECL=238`` e as linhas do TXT têm 237 caracteres: os gabaritos não existem no
    arquivo. Como o SAS com ``MISSOVER``, as colunas saem nulas (a fonte não traz o
    dado; não é falha do leitor) e a conversão não dá erro."""
    script = (
        b"DATA T;\r\nINFILE 'D:\\T.TXT'\r\nLRECL=10 MISSOVER;\r\nINPUT\r\n"
        b"@1\tN\t4.\t/*n*/\r\n"
        b"@5\tRESP\t$Char6.\t/*respostas*/\r\n"
        b"@11\tGAB_Bl1\t$Char13.\t/*gabarito*/\r\n"
        b"@24\tGAB_Bl2\t$Char13.;\r\n"
    )
    data = b"   1ABCDEA\r\n   2BCDEAB\r\n"
    _zip(
        raw / "saeb-microdados_1999@20240101.zip",
        {"INPUTS_SAS_SPSS/T/INPUT_T.sas": script, "DADOS/T/T.TXT": data},
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_1999__t")
    assert df["resp"].to_list() == ["ABCDEA", "BCDEAB"]
    assert df.columns[-2:] == ["gab_bl1", "gab_bl2"]
    assert df["gab_bl1"].to_list() == [None, None]
    assert df["gab_bl2"].to_list() == [None, None]
    assert df.schema["gab_bl1"] == pl.String


def test_fixed_width_with_contract_dataset_skips_on_second_run(
    tmp_path: Path, raw: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Num dataset com contrato (``COLUNAS_DECIMAIS``) o caminho de largura fixa
    também grava a versão do contrato; sem isso o pulo, que a confere, nunca valeria."""
    import re

    from inep_fetcher import lake

    monkeypatch.setitem(lake.COLUNAS_DECIMAIS, "saeb", re.compile("nenhuma"))
    _zip(
        raw / "saeb-microdados_1995@20240101.zip",
        {
            "INPUTS_SAS_SPSS/DIRETOR/INPUT_SAS_DIRETOR_95.sas": _fx(
                "INPUT_SAS_DIRETOR_95.sas"
            ),
            "DADOS/DIRETOR/DIRETOR_95.TXT": _fx("DIRETOR_95.TXT"),
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == [] and result.converted == 1
    (path,) = list(root.rglob("saeb-microdados_1995__diretor_95.parquet"))
    meta = pq.read_metadata(path).metadata
    assert meta[b"quantilica.contract.version"] == str(lake.CONTRATO_VERSAO).encode()
    again, _ = _convert(tmp_path)
    assert (again.converted, again.skipped, again.errors) == (0, 1, [])


def test_zip_2007_csv_is_unchanged(tmp_path: Path, raw: Path) -> None:
    _zip(
        raw / "saeb-microdados_2021@20240101.zip",
        {
            "DADOS/TS_ALUNO.csv": b"id_aluno;proficiencia\n1;250,5\n2;300\n",
            "INPUTS_SAS_SPSS/leia.TXT": b"x",
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_2021__ts_aluno")
    assert df.height == 2
    assert df.columns == ["id_aluno", "proficiencia"]


def test_txt_without_separator_on_csv_path_is_an_error(
    tmp_path: Path, raw: Path
) -> None:
    _zip(
        raw / "saeb-microdados_2009@20240101.zip",
        {
            "DADOS/SEM_LAYOUT.TXT": b"    1995       8     110\r\n    1995       3\r\n",
            "DADOS/OK.csv": b"a;b\n1;2\n",
        },
    )
    loose = tmp_path / "raw" / "enem"
    loose.mkdir()
    (loose / "enem_2023@20240101.csv").write_text("so_uma_coluna\n1\n2\n")
    result, root = _convert(tmp_path)
    assert result.converted == 1  # OK.csv
    assert any("SEM_LAYOUT.TXT: separador" in e for e in result.errors)
    assert any("enem_2023@20240101.csv: separador" in e for e in result.errors)
    assert not list(root.rglob("*sem_layout*"))


def test_csv_com_barra_vertical(tmp_path: Path, raw: Path) -> None:
    """SAEB 2021+ (educação infantil, secretário municipal) separa com "|"."""
    _zip(
        raw / "saeb-microdados-infantil_2023@20260722.zip",
        {
            "microdados/DADOS/TS_SECRETARIO_MUNICIPAL_2023.csv": (
                b"NU_ANO_SAEB|CO_UF|CO_MUNICIPIO|TX_Q001\n"
                b"2023|11|1100015|A\n2023|11|1100023|B\n"
            ),
        },
    )
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados-infantil_2023__ts_secretario_municipal_2023")
    assert df.height == 2
    assert df.columns == ["nu_ano_saeb", "co_uf", "co_municipio", "tx_q001"]


def test_fields_past_end_of_lines_are_null_with_warning(
    tmp_path: Path, raw: Path, caplog: pytest.LogCaptureFixture
) -> None:
    _zip(
        raw / "saeb-microdados_1999@20240101.zip",
        {
            "INPUTS_SAS_SPSS/ALUNOS/INPUT_SAS_BIOLOGIA_03ANO.SAS": _fx(
                "INPUT_SAS_BIOLOGIA_03ANO_99.SAS"
            ),
            "DADOS/ALUNOS/BIOLOGIA_03ANO.TXT": _fx("BIOLOGIA_03ANO_99.TXT"),
        },
    )
    with caplog.at_level("WARNING", logger="inep_fetcher.lake"):
        result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_1999__biologia_03ano")
    assert df.height == 5
    for name in ("gab_bl1", "gab_bl2", "gab_bl3"):
        assert df[name].null_count() == 5
        assert df.schema[name] == pl.String
    # o campo imediatamente anterior (dentro da linha) segue preenchido
    assert df["resp_total"].null_count() == 0
    warned = [r.getMessage() for r in caplog.records if "coluna nula" in r.getMessage()]
    assert len(warned) == 3 and "gab_bl1" in warned[0]
    assert check_dataset(root) == []


def _escola_zip(raw: Path, txt: bytes) -> None:
    _zip(
        raw / "saeb-microdados_1999@20240101.zip",
        {
            "INPUTS_SAS_SPSS/ESCOLAS/INPUT_SAS_ESCOLA_99.sas": _fx(
                "INPUT_SAS_ESCOLA_99.sas"
            ),
            "DADOS/ESCOLAS.zip": _inner_zip({"ESCOLAS/escolas_99.txt": txt}),
        },
    )


def _inner_zip(members: dict[str, bytes]) -> bytes:
    buf = io.BytesIO()
    _zip_to(buf, members)
    return buf.getvalue()


def _zip_to(target: io.BytesIO, members: dict[str, bytes]) -> None:
    with zipfile.ZipFile(target, "w") as z:
        for name, data in members.items():
            z.writestr(name, data)


def test_escola_99_layout_fix_validated_by_data(tmp_path: Path, raw: Path) -> None:
    _escola_zip(raw, _fx("escolas_99.txt"))
    result, root = _convert(tmp_path)
    assert result.errors == []
    df = _read(root, "saeb-microdados_1999__escolas_99")
    assert df.height == 5
    assert df["estrato"].to_list()[:3] == [1000003, 1000004, 1000006]
    assert df["upa"].to_list()[:3] == [11000058, 11000090, 11000155]
    assert df["peso_ec"].to_list()[:3] == pytest.approx([0.9670, 1.9341, 1.9341])
    assert df["dep_adm"].to_list()[:3] == [3, 3, 3]
    assert df["local"].to_list() == [1] * 5
    assert check_dataset(root) == []


def test_escola_99_layout_fix_rejected_when_data_disagree(
    tmp_path: Path, raw: Path
) -> None:
    # mesmos dados com o PESO_EC sem ponto decimal: o deslocamento não se confirma
    bad = _fx("escolas_99.txt").replace(b".", b"0")
    _escola_zip(raw, bad)
    result, root = _convert(tmp_path)
    assert result.converted == 0
    assert len(result.errors) == 1
    assert "correção de layout não validada" in result.errors[0]
    assert not list(root.rglob("*.parquet"))


def _zip_1995(raw: Path) -> None:
    _zip(
        raw / "saeb-microdados_1995@20240101.zip",
        {
            "INPUTS_SAS_SPSS/DIRETOR/INPUT_SAS_DIRETOR_95.sas": _fx(
                "INPUT_SAS_DIRETOR_95.sas"
            ),
            "DADOS/DIRETOR/DIRETOR_95.TXT": _fx("DIRETOR_95.TXT"),
        },
    )


@pytest.mark.parametrize("force", [False, True])
def test_fixed_width_output_is_never_swept(
    tmp_path: Path, raw: Path, caplog: pytest.LogCaptureFixture, force: bool
) -> None:
    """A poda usa as chaves que o escritor de largura fixa gravou.

    Regressão da 0.12.0: a poda lia as saídas declaradas no rodapé, que ``force``
    (e qualquer declaração não reconhecida) esvazia, e apagava o Parquet recém-gravado.
    """
    _zip_1995(raw)
    lake = tmp_path / "lake"
    for _ in range(2):  # primeira conversão e regravação
        with caplog.at_level("INFO", logger="inep_fetcher.lake"):
            result = LakeConverter().convert(tmp_path / "raw", lake, force=force)
        assert result.errors == []
    assert "saída antiga" not in caplog.text
    root = lake / "inep" / "saeb"
    assert len(list(root.rglob("saeb-microdados_1995__diretor_95.parquet"))) == 1
    assert not check_dataset(root)


def test_fixed_width_sweep_still_removes_old_outputs(tmp_path: Path, raw: Path) -> None:
    """Saída de versão anterior do ZIP, que a atual não gera, segue sendo podada."""
    _zip_1995(raw)
    _, root = _convert(tmp_path)
    (kept,) = list(root.rglob("saeb-microdados_1995__diretor_95.parquet"))
    old = kept.with_name("saeb-microdados_1995__antigo.parquet")
    meta = dict(pq.read_metadata(kept).metadata)
    meta[b"quantilica.file_key"] = b"saeb-microdados_1995__antigo"
    pq.write_table(pq.read_table(kept).replace_schema_metadata(meta), old)
    LakeConverter().convert(tmp_path / "raw", tmp_path / "lake", force=True)
    assert kept.exists()
    assert not old.exists()
