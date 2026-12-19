"""Cabeçalhos que só diferem na pontuação no mesmo arquivo e formatos novos do motor.

Amostras sintéticas: ``Q6_7`` e ``Q67`` (Enem 2001 e 2002), ``Q1_1`` e ``Q11``
(``ESCOLA_05.TXT`` do Saeb 2005), horas ``HHMM``/``HH`` e instante SAS de ano de dois
dígitos (Saeb), fração de planilha (qualidade da educação superior).
"""

from __future__ import annotations

import datetime as dt
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

import polars as pl  # noqa: E402

from inep_fetcher.lake import contrato, converter  # noqa: E402


def _converter(raiz: Path, dataset_id: str):
    result = converter.convert(raiz / "raw", raiz / "lake", datasets=[dataset_id])
    return result, raiz / "lake" / "inep" / dataset_id


def _ler(pasta: Path) -> pl.DataFrame:
    (arquivo,) = list(pasta.rglob("*.parquet"))
    return pl.read_parquet(arquivo)


def _csv(
    raiz: Path, dataset_id: str, ano: int, cabecalho: list[str], *linhas: list[str]
) -> None:
    pasta = raiz / "raw" / dataset_id
    pasta.mkdir(parents=True, exist_ok=True)
    texto = ";".join(cabecalho) + "\n" + "".join(";".join(v) + "\n" for v in linhas)
    (pasta / f"{dataset_id}-microdados_{ano}.csv").write_text(texto, encoding="utf-8")


def _zip_saeb(raiz: Path, ano: int, pasta: str, txt: str, sas: str, dados: str) -> None:
    destino = raiz / "raw" / "saeb"
    destino.mkdir(parents=True, exist_ok=True)
    nome = txt.rsplit(".", 1)[0]
    with zipfile.ZipFile(destino / f"saeb-microdados_{ano}@20240101.zip", "w") as z:
        z.writestr(f"DADOS/{pasta}/{txt}", dados.encode("latin-1"))
        z.writestr(
            f"INPUTS_SAS_SPSS/{pasta}/INPUT_SAS_{nome}.sas", sas.encode("latin-1")
        )


# --- Enem: Q6_7 e Q67 no mesmo arquivo --------------------------------------------


ENEM_2001 = ["NU_INSCRICAO", "Q6_6", "Q66", "Q6_7", "Q67", "Q6_8", "Q68", "Q16_1"]
ENEM_2001 += ["Q17_1"]


def test_enem_cabecalhos_que_so_diferem_na_pontuacao_vao_para_colunas_distintas(
    tmp_path: Path,
) -> None:
    _csv(
        tmp_path,
        "enem",
        2002,
        ENEM_2001,
        ["1", "A", "G", "B", "C", "A", "D", "E", "A"],
        ["2", "B", "H", "A", "F", "B", "E", "F", "B"],
    )
    result, pasta = _converter(tmp_path, "enem")
    assert result.errors == []
    df = _ler(pasta)
    assert df["resposta_questao_2001_2002_6_7"].to_list() == ["B", "A"]
    assert df["resposta_questao_ate_2010_067"].to_list() == ["C", "F"]
    assert df["resposta_questao_2001_2002_6_6"].to_list() == ["A", "B"]
    assert df["resposta_questao_ate_2010_066"].to_list() == ["G", "H"]
    assert df["resposta_questao_2001_2002_6_8"].to_list() == ["A", "B"]
    assert df["resposta_questao_ate_2010_068"].to_list() == ["D", "E"]
    # Q16_1 (posses da casa) e Q17_1 (casa própria) não se misturam com Q161 e Q171
    assert df["resposta_questao_2001_2002_16_1"].to_list() == ["E", "F"]
    assert df["resposta_questao_2001_2002_17_1"].to_list() == ["A", "B"]
    assert df["resposta_questao_ate_2010_161"].null_count() == 2
    assert df["resposta_questao_ate_2010_171"].null_count() == 2


def test_enem_cada_cabecalho_sozinho_cai_na_sua_coluna(tmp_path: Path) -> None:
    antigo = tmp_path / "antigo"
    _csv(antigo, "enem", 2000, ["NU_INSCRICAO", "Q67", "Q161"], ["1", "C", "A"])
    novo = tmp_path / "novo"
    _csv(novo, "enem", 2001, ["NU_INSCRICAO", "Q6_7", "Q16_1"], ["1", "B", "E"])
    r1, p1 = _converter(antigo, "enem")
    r2, p2 = _converter(novo, "enem")
    assert r1.errors == [] and r2.errors == []
    d1, d2 = _ler(p1), _ler(p2)
    assert d1["resposta_questao_ate_2010_067"].to_list() == ["C"]
    assert d1["resposta_questao_ate_2010_161"].to_list() == ["A"]
    assert d2["resposta_questao_2001_2002_6_7"].to_list() == ["B"]
    assert d2["resposta_questao_2001_2002_16_1"].to_list() == ["E"]


def test_enem_contrato_declara_os_22_pares_separados() -> None:
    campos = {f.name: f for f in contrato("enem").fields}
    pares = (
        [(f"6_{i}", f"06{i}") for i in range(1, 9)]
        + [(f"16_{i}", f"16{i}") for i in range(1, 10)]
        + [(f"17_{i}", f"17{i}") for i in range(1, 6)]
    )
    assert len(pares) == 22
    for sublinhado, plano in pares:
        a = campos[f"resposta_questao_2001_2002_{sublinhado}"]
        b = campos[f"resposta_questao_ate_2010_{plano}"]
        assert len(a.nome_na_fonte) == 1 and len(b.nome_na_fonte) == 1
        assert a.nome_na_fonte[0].replace("_", "") == b.nome_na_fonte[0]
        assert a.nome_na_fonte[0] != b.nome_na_fonte[0]
        assert a.description != b.description


#: perguntas de 2001 e 2002 que chegam sob o mesmo cabeçalho com enunciado (e códigos)
#: diferentes: coluna -> (trecho do enunciado de 2001, trecho do enunciado de 2002)
ENEM_2001_2002_MUDAM = {
    "Q48_1": (
        "viu ao menos uma vez algum aluno usando drogas",
        "liberdade de expressar",
    ),
    "Q59_1": ("Participa de um Grêmio estudantil", "valoriza em 1º lugar"),
    "Q60_1": ("política nacional", "valoriza em 1º lugar"),
    "Q60_2": ("política dos outros países", "valoriza em 2º lugar"),
    "Q61_1": (
        "A = Amizade; B = Sinceridade; C = Liberdade",
        "A = Trabalho / profissão",
    ),
    "Q62_1": ("valoriza em 1º lugar", "O que mais preocupa o candidato em 1º lugar"),
    "Q63_1": ("I = A Aids", "A = O meio ambiente; B = A Aids"),
    "Q65_1": ("Escala de importância", "primeira mais importante contribuição"),
    "Q71_1": ("vai prestar vestibular", "freqüentando um curso profissionalizante"),
    "Q73_1": ("freqüentando um curso profissionalizante", "fez mais falta"),
}


@pytest.mark.parametrize("cabecalho", sorted(ENEM_2001_2002_MUDAM))
def test_enem_pergunta_que_muda_entre_2001_e_2002_traz_as_duas_edicoes(
    cabecalho: str,
) -> None:
    campos = {f.name: f for f in contrato("enem").fields}
    campo = campos[f"resposta_questao_2001_2002_{cabecalho[1:]}"]
    assert campo.nome_na_fonte == (cabecalho,)
    em_2001, em_2002 = campo.description.split("Em 2002: ")
    assert "Em 2001: " in em_2001
    trecho_2001, trecho_2002 = ENEM_2001_2002_MUDAM[cabecalho]
    assert trecho_2001 in em_2001
    assert trecho_2002 in em_2002
    # a descrição de uma edição não traz o enunciado da outra
    assert trecho_2002 not in em_2001
    assert trecho_2001 not in em_2002


def test_enem_as_27_colunas_que_mudam_entre_2001_e_2002_trazem_as_duas_edicoes() -> (
    None
):
    campos = {f.name: f for f in contrato("enem").fields}
    mudam = (
        [f"48_{i}" for i in range(1, 5)]
        + [f"{n}_{i}" for n in (59, 60, 61, 62, 63) for i in (1, 2)]
        + [f"65_{i}" for i in (1, 2, 3)]
        + [f"71_{i}" for i in range(1, 5)]
        + [f"73_{i}" for i in range(1, 7)]
    )
    assert len(mudam) == 27
    for sufixo in mudam:
        descricao = campos[f"resposta_questao_2001_2002_{sufixo}"].description
        assert "Em 2001: " in descricao and "Em 2002: " in descricao, sufixo


def test_enem_q69_q70_e_q72_trazem_as_edicoes_de_2001_e_2002() -> None:
    campos = {f.name: f for f in contrato("enem").fields}
    q69 = campos["resposta_questao_ate_2010_069"].description
    assert "Que profissão escolheu seguir" in q69 and "edição de 2001" in q69
    assert "aulas de revisão" in q69
    q70 = campos["resposta_questao_ate_2010_070"].description
    assert "Continuou os estudos" in q70 and "edição de 2002" in q70
    q72 = campos["resposta_questao_ate_2010_072"].description
    assert "Continuou os estudos" in q72 and "edição de 2001" in q72
    assert "Anos que levou para concluir o ensino fundamental" in q72


def test_enem_perguntas_2001_e_2002_de_mesmo_cabecalho_ficam_na_mesma_coluna(
    tmp_path: Path,
) -> None:
    """As duas edições chegam na mesma coluna (o contrato casa pelo cabeçalho)."""
    _csv(tmp_path / "a", "enem", 2001, ["NU_INSCRICAO", "Q60_1"], ["1", "C"])
    _csv(tmp_path / "b", "enem", 2002, ["NU_INSCRICAO", "Q60_1"], ["2", "F"])
    (_, pasta_a), (_, pasta_b) = (
        _converter(tmp_path / "a", "enem"),
        _converter(tmp_path / "b", "enem"),
    )
    assert _ler(pasta_a)["resposta_questao_2001_2002_60_1"].to_list() == ["C"]
    assert _ler(pasta_b)["resposta_questao_2001_2002_60_1"].to_list() == ["F"]


# --- Saeb: ESCOLA_05.TXT com Q1_1 e Q11 ---------------------------------------------


SAS_ESCOLA_05 = """DATA ESCOLA;
INFILE 'D:\\DADOS\\ESCOLA\\ESCOLA_05.TXT'
LRECL=6 MISSOVER;
INPUT
@1 Q1_1 $Char1. /*Estado de conservação do TELHADO*/
@2 Q1_6 $Char1. /*Estado de conservação dos BANHEIROS*/
@3 Q11 $Char1. /*Os alunos levam livros para casa?*/
@4 Q16 $Char1. /*Como você avalia as dependências externas?*/
@5 Q14_1 $Char1. /*Conservação dos LIVROS DE ESTUDO*/
@6 Q2_1 $Char1. /*As salas de aula são iluminadas?*/
;
"""


def test_saeb_escola_2005_com_q1_1_e_q11_converte(tmp_path: Path) -> None:
    _zip_saeb(
        tmp_path, 2005, "ESCOLA", "ESCOLA_05.TXT", SAS_ESCOLA_05, "ABCDEF\nBCDEFA\n"
    )
    result, pasta = _converter(tmp_path, "saeb")
    assert result.errors == []
    df = _ler(pasta)
    assert df["resposta_questionario_2005_escola_q1_1"].to_list() == ["A", "B"]
    assert df["resposta_questionario_2005_escola_q1_6"].to_list() == ["B", "C"]
    assert df["resposta_questionario_2005_q11"].to_list() == ["C", "D"]
    assert df["resposta_questionario_2005_q16"].to_list() == ["D", "E"]
    assert df["resposta_questionario_2005_escola_q2_1"].to_list() == ["F", "A"]


def test_saeb_pares_da_escola_2005_tem_colunas_distintas() -> None:
    campos = {f.name: f for f in contrato("saeb").fields}
    sublinhado = [
        n for n in campos if n.startswith("resposta_questionario_2005_escola_q")
    ]
    assert len(sublinhado) == 49
    for nome in sublinhado:
        item = nome.rsplit("_q", 1)[1].replace("_", "")
        plano = "resposta_questionario_2005_q" + item
        assert plano in campos, nome
        assert (
            campos[nome].nome_na_fonte[0].replace("_", "")
            == (campos[plano].nome_na_fonte[0])
        )


# --- Saeb: horas HHMM e HH ------------------------------------------------------------


SAS_TURMA_03 = """DATA TURMA;
INFILE 'D:\\DADOS\\TURMAS\\TURMA_03.TXT'
LRECL=8 MISSOVER;
INPUT
@1 HO_INICIO $Char4. /*Horario de inicio*/
@5 HO_FINAL $Char4. /*Horario de termino*/
;
"""


def test_saeb_horarios_hhmm_e_hh(tmp_path: Path) -> None:
    dados = "07301200\n14  18  \n        \n22301830\n"
    _zip_saeb(tmp_path, 2003, "TURMAS", "TURMA_03.TXT", SAS_TURMA_03, dados)
    result, pasta = _converter(tmp_path, "saeb")
    assert result.errors == [], result.errors
    df = _ler(pasta)
    assert df.schema["hora_inicio_funcionamento_turma"] == pl.Time
    assert df["hora_inicio_funcionamento_turma"].to_list() == [
        dt.time(7, 30),
        dt.time(14, 0),
        None,
        dt.time(22, 30),
    ]
    assert df["hora_fim_funcionamento_turma"].to_list() == [
        dt.time(12, 0),
        dt.time(18, 0),
        None,
        dt.time(18, 30),
    ]


def test_saeb_hora_invalida_derruba_o_arquivo_com_a_coluna(tmp_path: Path) -> None:
    dados = "07301200\n2560    \n"
    _zip_saeb(tmp_path, 2003, "TURMAS", "TURMA_03.TXT", SAS_TURMA_03, dados)
    result, _ = _converter(tmp_path, "saeb")
    assert result.converted == 0
    assert "hora_inicio_funcionamento_turma" in result.errors[0]


def test_saeb_hora_de_termino_tolera_falhas_ate_o_limite_da_coluna(
    tmp_path: Path,
) -> None:
    linhas = ["0730" + "1200"] * 998 + ["0730" + "**  ", "0730" + "30  "]
    _zip_saeb(
        tmp_path, 2003, "TURMAS", "TURMA_03.TXT", SAS_TURMA_03, "\n".join(linhas) + "\n"
    )
    result, pasta = _converter(tmp_path, "saeb")
    assert result.errors == [], result.errors
    df = _ler(pasta)
    assert df["hora_fim_funcionamento_turma"].null_count() == 2


# --- Saeb: instante SAS com ano de dois dígitos -------------------------------------


def test_saeb_instante_sas_de_dois_digitos(tmp_path: Path) -> None:
    _csv(
        tmp_path,
        "saeb",
        2021,
        ["DT_PREENCHIMENTO_P", "DT_PREENCHIMENTO_D"],
        ["16NOV21:09:17:16", "10DEC21:23:59:59"],
        ["", "01JAN22:00:00:00"],
    )
    result, pasta = _converter(tmp_path, "saeb")
    assert result.errors == [], result.errors
    df = _ler(pasta)
    assert df.schema["data_hora_preenchimento_questionario_professor"] == pl.Datetime(
        "us"
    )
    assert df["data_hora_preenchimento_questionario_professor"].to_list() == [
        dt.datetime(2021, 11, 16, 9, 17, 16),
        None,
    ]
    assert df["data_hora_preenchimento_questionario_diretor"].to_list() == [
        dt.datetime(2021, 12, 10, 23, 59, 59),
        dt.datetime(2022, 1, 1, 0, 0, 0),
    ]


def test_saeb_contrato_do_instante_declara_o_pivo() -> None:
    campos = {f.name: f for f in contrato("saeb").fields}
    for nome in (
        "data_hora_preenchimento_questionario_professor",
        "data_hora_preenchimento_questionario_diretor",
    ):
        assert campos[nome].tipo == "timestamp"
        assert campos[nome].formato == "sas2"
        assert campos[nome].pivo_ano == 50


# --- Qualidade da educação superior: fração da planilha ----------------------------


def test_qualidade_proporcoes_de_2007_e_2008_sao_numero(tmp_path: Path) -> None:
    campos = {f.name: f for f in contrato("qualidade-educacao-superior").fields}
    plano = campos["proporcao_avaliam_bem_plano_ensino"]
    equip = campos["proporcao_avaliam_infraestrutura_adequada"]
    assert plano.tipo == equip.tipo == "float64"
    assert "% avaliam bem o plano de ensino (resp. A)" in plano.nome_na_fonte
    assert "% equipamentos disponíveis são suficientes (resp. A/B)" in (
        equip.nome_na_fonte
    )
    assert "percentual_avaliam_bem_plano_ensino_texto" not in campos
    assert "percentual_equipamentos_suficientes_texto" not in campos
    _csv(
        tmp_path,
        "qualidade-educacao-superior",
        2008,
        [
            "% avaliam bem o plano de ensino (resp. A)",
            "% equipamentos disponíveis são suficientes (resp. A/B)",
        ],
        ["0,5454", "0,8181"],
    )
    result, pasta = _converter(tmp_path, "qualidade-educacao-superior")
    assert result.errors == [], result.errors
    df = _ler(pasta)
    assert df["proporcao_avaliam_bem_plano_ensino"].to_list() == pytest.approx([0.5454])
    assert df["proporcao_avaliam_infraestrutura_adequada"].to_list() == pytest.approx(
        [0.8181]
    )
