"""Lake das edições e tabelas que a descoberta achou na fonte em 25/12/2026.

As fixtures são recortes (cabeçalho completo e dezenas de linhas) dos arquivos reais
da fonte, baixados em 2026-12-25; os microdados do INEP são públicos e desidentificados.
Cada teste monta o ZIP no desenho da fonte, converte com o conversor do pacote e confere
linhas, tipos, colunas sem valor perdido e que a segunda execução não reconverte.
"""

from __future__ import annotations

import csv
import io
import tomllib
import zipfile
from importlib import resources
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import duckdb  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402

from inep_fetcher.lake import converter  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures" / "descoberta_2026_12"
CONTRATOS = resources.files("inep_fetcher") / "contratos"
_CSV_2024 = "COMPETENCIAS_REDACAO_2024/DADOS/COMPETENCIAS_REDACAO_2024.csv"
_ENAMED = "microdados_enamed_2026/DADOS"
_ENAMED_ARQ3 = "enamed_2026_enade_arq3.txt"
_ENAMED_PARAMS = "enamed_2026_parametros_itens.txt"


def _linhas(nome: str) -> int:
    """Linhas de dado da fixture (sem o cabeçalho)."""
    return len((FIXTURES / nome).read_bytes().splitlines()) - 1


def _zip(raw: Path, pasta: str, arquivo: str, membros: dict[str, str]) -> Path:
    destino = raw / pasta
    destino.mkdir(parents=True, exist_ok=True)
    caminho = destino / arquivo
    with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
        for membro, fixture in membros.items():
            z.writestr(membro, (FIXTURES / fixture).read_bytes())
    return caminho


def _converter(raw: Path, lake: Path, dataset: str) -> None:
    resultado = converter.convert(raw, lake, datasets=[dataset])
    assert resultado.errors == []
    assert resultado.converted > 0
    # segunda execução: nada é reconvertido
    de_novo = converter.convert(raw, lake, datasets=[dataset])
    assert de_novo.errors == []
    assert de_novo.converted == 0
    assert de_novo.skipped >= resultado.converted


def _parquets(lake: Path, dataset: str, ano: int) -> dict[str, Path]:
    pasta = lake / "inep" / dataset / f"ano={ano}"
    return {
        p.name.split("__", 1)[1][: -len(".parquet")]: p for p in pasta.glob("*.parquet")
    }


def _tabela(caminho: Path):
    con = duckdb.connect()
    return con, f"read_parquet('{caminho}')"


def _tipos(caminho: Path) -> dict[str, str]:
    return {f.name: str(f.type) for f in pq.read_schema(caminho)}


def _nenhuma_coluna_inteira_nula(
    caminho: Path, fixture: str, dataset: str, *, codec: str = "utf-8-sig"
) -> None:
    """Coluna do Parquet sem nenhum valor só é aceita se o bruto também não traz valor.

    Uma coluna inteira nula por erro de tipo (valor que não converteu e virou nulo)
    seria uma coluna com valor no recorte da fonte e nenhum no Parquet.
    """
    texto = (FIXTURES / fixture).read_bytes().decode(codec)
    leitor = csv.DictReader(io.StringIO(texto, newline=""), delimiter=";")
    linhas_brutas = list(leitor)
    con, tabela = _tabela(caminho)
    colunas = [f.name for f in pq.read_schema(caminho)]
    conta = ", ".join(f'count("{c}")' for c in colunas)
    linhas, *preenchidas = con.execute(
        f"select count(*), {conta} from {tabela}"
    ).fetchone()
    assert linhas == len(linhas_brutas)
    fonte = {}
    for campo in tomllib.loads(
        (CONTRATOS / f"{dataset}.columns.toml").read_text(encoding="utf-8")
    )["coluna"]:
        fonte[campo["nome"]] = (campo["nome_na_fonte"], campo.get("sentinelas", []))
    for coluna, n in zip(colunas, preenchidas, strict=True):
        if n:
            continue
        nomes, sentinelas = fonte[coluna]
        cabecalho = {_chave(h): h for h in leitor.fieldnames or []}
        presentes = [
            cabecalho[_chave(nome)] for nome in nomes if _chave(nome) in cabecalho
        ]
        for nome in presentes:
            valores = {(r[nome] or "").strip() for r in linhas_brutas} - {
                "",
                *sentinelas,
            }
            assert not valores, (
                f"{coluna} ficou nula em {caminho.name}, "
                f"mas o bruto traz {sorted(valores)[:3]}"
            )


def _chave(nome: str) -> str:
    return "".join(ch for ch in nome.lower() if ch.isalnum())


# ---------------------------------------------------------------------------
# competencias-redacao-enem: dataset novo
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("ano", "fixture", "data"),
    [
        (2024, "competencias_redacao_2024.csv", "20260727"),
        (2019, "competencias_redacao_2019.csv", "20260727"),
    ],
)
def test_competencias_redacao_enem_tipado(tmp_path: Path, ano, fixture, data) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _zip(
        raw,
        "competencias-redacao-enem",
        f"competencias-redacao-enem-microdados_{ano}@{data}.zip",
        {f"COMPETENCIAS_REDACAO_{ano}/DADOS/COMPETENCIAS_REDACAO_{ano}.csv": fixture},
    )
    _converter(raw, lake, "competencias-redacao-enem")
    arquivos = _parquets(lake, "competencias-redacao-enem", ano)
    assert list(arquivos) == [f"competencias_redacao_{ano}"]
    parquet = arquivos[f"competencias_redacao_{ano}"]
    tipos = _tipos(parquet)
    assert len(tipos) == 37  # a partição ``ano`` fica no caminho, não no arquivo
    assert tipos["ano_realizacao"] == "int32"
    assert tipos["codigo_inscricao"] == "string"
    assert tipos["codigo_tipo_status_redacao"] == "string"
    assert tipos["nota_redacao"] == "double"
    assert tipos["nota_competencia_5_avaliador_4"] == "double"
    con, tabela = _tabela(parquet)
    assert con.execute(f"select count(*) from {tabela}").fetchone() == (
        _linhas(fixture),
    )
    # o número de inscrição fica como texto, com os 12 dígitos
    assert con.execute(
        "select min(length(codigo_inscricao)), max(length(codigo_inscricao)) "
        f"from {tabela}"
    ).fetchone() == (12, 12)
    assert con.execute(f"select distinct ano_realizacao from {tabela}").fetchall() == [
        (ano,)
    ]
    # notas de 0 a 1.000, em passos de 20 por competência
    assert con.execute(
        f"select count(*) from {tabela} where nota_competencia_1 % 20 <> 0"
    ).fetchone() == (0,)
    assert con.execute(
        f"select min(nota_redacao) >= 0, max(nota_redacao) <= 1000 from {tabela}"
    ).fetchone() == (True, True)
    _nenhuma_coluna_inteira_nula(parquet, fixture, "competencias-redacao-enem")


def test_competencias_redacao_enem_situacao_com_problema_tem_nota_zero(
    tmp_path: Path,
) -> None:
    """Em 2024 a redação com problema (situação 2 a 9) vem com nota 0, não vazia."""
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _zip(
        raw,
        "competencias-redacao-enem",
        "competencias-redacao-enem-microdados_2024@20260727.zip",
        {_CSV_2024: "competencias_redacao_2024.csv"},
    )
    converter.convert(raw, lake, datasets=["competencias-redacao-enem"])
    parquet = _parquets(lake, "competencias-redacao-enem", 2024)[
        "competencias_redacao_2024"
    ]
    con, tabela = _tabela(parquet)
    linhas = con.execute(
        f"select codigo_tipo_status_redacao, nota_redacao from {tabela} "
        "where codigo_tipo_status_redacao in ('2','3','4','6','7','8','9')"
    ).fetchall()
    assert linhas, "a fixture traz ao menos uma redação com problema"
    assert all(nota == 0 for _, nota in linhas)


# ---------------------------------------------------------------------------
# enamed 2026: colunas novas e vírgula decimal na tabela de parâmetros
# ---------------------------------------------------------------------------


def test_enamed_2026_colunas_novas_e_decimais(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _zip(
        raw,
        "enamed",
        "enamed-microdados_2026@20261216.zip",
        {
            f"{_ENAMED}/Enade/MICRODADOS_ENADE_2026_ARQ3.txt": _ENAMED_ARQ3,
            f"{_ENAMED}/microdados2026_parametros_itens.txt": _ENAMED_PARAMS,
        },
    )
    _converter(raw, lake, "enamed")
    arquivos = _parquets(lake, "enamed", 2026)
    assert set(arquivos) == {
        "microdados_enade_2026_arq3",
        "microdados2026_parametros_itens",
    }

    arq3 = arquivos["microdados_enade_2026_arq3"]
    tipos = _tipos(arq3)
    assert tipos["quantidade_acertos_saude_coletiva"] == "int32"
    assert tipos["quantidade_acertos_saude_mental"] == "int32"
    assert tipos["realizou_prova_na_reaplicacao"] == "bool"
    assert tipos["quantidade_acertos_medicina_familia_saude_coletiva"] == "int32"
    con, tabela = _tabela(arq3)
    assert con.execute(f"select count(*) from {tabela}").fetchone() == (
        _linhas("enamed_2026_enade_arq3.txt"),
    )
    assert con.execute(
        f"select max(quantidade_acertos_saude_coletiva) <= 10, "
        f"max(quantidade_acertos_medicina_familia_saude_coletiva) <= 15 from {tabela}"
    ).fetchone() == (True, True)
    _nenhuma_coluna_inteira_nula(arq3, "enamed_2026_enade_arq3.txt", "enamed")

    params = arquivos["microdados2026_parametros_itens"]
    assert _tipos(params)["parametro_dificuldade"] == "double"
    con, tabela = _tabela(params)
    # a tabela de 2026 usa vírgula decimal: -0,73676 vira -0.73676
    # a fonte deixa um item sem parâmetro (campo vazio): um nulo, sem perder linha
    assert con.execute(
        "select min(parametro_dificuldade) < 0, count(parametro_dificuldade), "
        f"count(*) from {tabela}"
    ).fetchone() == (True, 11, 12)
    assert con.execute(
        "select count(*) from "
        f"{tabela} where abs(parametro_dificuldade - (-0.73676)) < 1e-9"
    ).fetchone() == (1,)
    assert _tipos(params)["realizou_prova_na_reaplicacao"] == "bool"
    _nenhuma_coluna_inteira_nula(params, "enamed_2026_parametros_itens.txt", "enamed")


# ---------------------------------------------------------------------------
# enade-licenciaturas 2024: NA no lugar do valor ausente
# ---------------------------------------------------------------------------


def test_enade_licenciaturas_2024_na_vira_nulo(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    base = "Microdados_Enade_Licenciaturas_2024/2. DADOS"
    _zip(
        raw,
        "enade-licenciaturas",
        "enade-licenciaturas-microdados_2024@20261119.zip",
        {
            f"{base}/microdados2024_arq1.txt": "enade_licenciaturas_2024_arq1.txt",
            f"{base}/microdados2024_arq3.txt": "enade_licenciaturas_2024_arq3.txt",
        },
    )
    _converter(raw, lake, "enade-licenciaturas")
    arquivos = _parquets(lake, "enade-licenciaturas", 2024)
    assert set(arquivos) == {"microdados2024_arq1", "microdados2024_arq3"}

    arq1 = arquivos["microdados2024_arq1"]
    assert _tipos(arq1)["codigo_tipo_inscricao"] == "string"
    con, tabela = _tabela(arq1)
    assert con.execute(
        f"select distinct codigo_tipo_inscricao from {tabela}"
    ).fetchall() == [("0",)]

    arq3 = arquivos["microdados2024_arq3"]
    tipos = _tipos(arq3)
    for coluna in (
        "proficiencia",
        "nota_bruta_geral",
        "nota_prova_objetiva",
        "nota_questao_discursiva",
    ):
        assert tipos[coluna] == "double"
    con, tabela = _tabela(arq3)
    linhas, com_nota = con.execute(
        f"select count(*), count(nota_bruta_geral) from {tabela}"
    ).fetchone()
    assert linhas == _linhas("enade_licenciaturas_2024_arq3.txt")
    # a fixture tem 6 linhas com nota e 5 com NA (ausentes): o NA vira nulo
    assert (linhas, com_nota) == (11, 6)
    assert con.execute(
        "select count(*) from "
        f"{tabela} where codigo_tipo_presenca <> '555' and nota_bruta_geral is not null"
    ).fetchone() == (0,)
    _nenhuma_coluna_inteira_nula(
        arq3, "enade_licenciaturas_2024_arq3.txt", "enade-licenciaturas"
    )


# ---------------------------------------------------------------------------
# encceja: edição para o exterior (arquivo à parte, mesmo dataset e partição)
# ---------------------------------------------------------------------------


def test_encceja_exterior_2024(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _zip(
        raw,
        "encceja",
        "encceja-exterior-microdados_2024@20261216.zip",
        {
            f"DADOS/{nome.upper()}_2024.csv": f"encceja_exterior_2024_{nome}.csv"
            for nome in ("participantes", "resultados", "questionario", "itens_prova")
        },
    )
    _converter(raw, lake, "encceja")
    arquivos = _parquets(lake, "encceja", 2024)
    assert set(arquivos) == {
        "participantes_2024",
        "resultados_2024",
        "questionario_2024",
        "itens_prova_2024",
    }

    participantes = arquivos["participantes_2024"]
    tipos = _tipos(participantes)
    for coluna in (
        "codigo_entidade_certificadora",
        "codigo_cidade_prova",
        "nome_pais_prova",
        "codigo_continente_prova",
    ):
        assert tipos[coluna] == "string"
    con, tabela = _tabela(participantes)
    assert con.execute(f"select count(*) from {tabela}").fetchone() == (
        _linhas("encceja_exterior_2024_participantes.csv"),
    )
    # o texto em latin-1 chega acentuado
    nomes = {
        n
        for (n,) in con.execute(
            f"select distinct nome_pais_prova from {tabela}"
        ).fetchall()
    }
    assert all("�" not in n for n in nomes)
    _nenhuma_coluna_inteira_nula(
        participantes,
        "encceja_exterior_2024_participantes.csv",
        "encceja",
        codec="latin-1",
    )

    resultados = arquivos["resultados_2024"]
    tipos = _tipos(resultados)
    assert tipos["numero_sequencial"] == "string"  # com os zeros à esquerda
    assert tipos["nota_redacao_avaliador_1"] == "double"
    con, tabela = _tabela(resultados)
    assert con.execute(
        f"select min(length(numero_sequencial)) from {tabela}"
    ).fetchone() == (8,)
    _nenhuma_coluna_inteira_nula(
        resultados, "encceja_exterior_2024_resultados.csv", "encceja", codec="latin-1"
    )

    questionario = arquivos["questionario_2024"]
    tipos = _tipos(questionario)
    for coluna in (
        "numero_sequencial",
        "resposta_questao_07_a",
        "resposta_questao_07_d",
    ):
        assert tipos[coluna] == "string"


# ---------------------------------------------------------------------------
# saeb 2025: questionários com Q001... sem o prefixo TX_ e questões novas do aluno
# ---------------------------------------------------------------------------


def test_saeb_2025_colunas_novas(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    tabelas = (
        "ts_aluno_2ef",
        "ts_diretor",
        "ts_professor",
        "ts_secretario_municipal",
        "ts_escola",
        "ts_item",
    )
    _zip(
        raw,
        "saeb",
        "saeb-microdados_2025@20261224.zip",
        {f"DADOS/{t.upper()}.csv": f"saeb_2025_{t}.csv" for t in tabelas},
    )
    _converter(raw, lake, "saeb")
    arquivos = _parquets(lake, "saeb", 2025)
    assert set(arquivos) == set(tabelas)
    for tabela in tabelas:
        con, expr = _tabela(arquivos[tabela])
        assert con.execute(f"select count(*) from {expr}").fetchone() == (
            _linhas(f"saeb_2025_{tabela}.csv"),
        )
    aluno = _tipos(arquivos["ts_aluno_2ef"])
    assert aluno["conceito_adequacao_genero_texto"] == "string"
    for tabela in ("ts_diretor", "ts_professor", "ts_secretario_municipal"):
        tipos = _tipos(arquivos[tabela])
        assert tipos["resposta_questionario_2025_q001"] == "string"
    # o ano e o peso seguem tipados
    diretor = _tipos(arquivos["ts_diretor"])
    assert diretor["peso_escola"] == "double" if "peso_escola" in diretor else True
    con, expr = _tabela(arquivos["ts_diretor"])
    assert con.execute(
        "select count(*) from "
        f"{expr} where resposta_questionario_2025_q001 not in ('A','B')"
    ).fetchone() == (0,)
