"""Contratos de colunas: os empacotados e os das colunas decimais.

Parte de :mod:`inep_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import json
import re
import unicodedata
from importlib import resources
from typing import Any

import polars as pl
from quantilica.analytics import DataContract, Field
from quantilica.analytics.lake_comum import load_packaged_contract

from inep_fetcher.enem_epocas import PerguntaProvisoria

#: Colunas decimais de cada dataset, fixas para todas as edições e arquivos (nome no
#: lake). O tipo é decidido pelo nome, nunca pelo conteúdo de um arquivo: com uma
#: decisão por arquivo, a mesma coluna sairia ``DOUBLE`` numa edição e texto noutra
#: (uma edição com decimal de ponto, ou sem nenhum valor decimal), e as partições
#: do dataset deixariam de ter o mesmo esquema. Os TXT do Enade das Licenciaturas e
#: da PND trazem decimais com vírgula (``-2,46117``); o ``talis`` 2024, com vírgula
#: (``304,64572547``) e o de 2018, com ponto (``299.26258``). O ``enade`` tem ponto
#: de 2010 a 2023 e vírgula em 2025 (``10,287``).
#:
#: ``talis``: os pesos (``*wgt*``, dos 100 pesos de replicação) e as escalas e razões
#: derivadas, ``t3``/``t4`` e a sigla da escala (``t4stratio``, ``t3coop``), mais
#: ``stratio``, ``taratio`` e ``tpratio`` sem prefixo (2018). Fora ficam as variáveis
#: derivadas de código (``t4tagegr``, ``t3placma``), os itens de questionário e a
#: ``version``, que é código de arquivo.
_TALIS_ESCALAS = (
    "adle|advdrt|autch|blfdrt|chfat|clain|clasm|clibul|clsdis|cogac|coles|comsel|coop"
    "|disc|divp|drtiia|drtwci|effpd|emps|exch|exinf|fulfil|gromst|instle|jobsa|jobsat"
    "|joytch|jsenv|jsenvt|jspro|jsprot|mopu|mosu|oppart|pacad|pacadt|pble|pcom|pdbar"
    "|pdbr|pdeli|pdgenp|pdiv|pdivb|pdivbf|pdped|pdsubmp|perut|pjobsa|pjobsat|pjsenv"
    "|pjsenvt|pjspro|pjsprot|placsn|pleadp|pleads|poppart|porgin|ptlead|pwels|pwload"
    "|relead|satat|secls|sedrt|seeng|sefe|seins|self|semul|sesdev|sesen|socut|stake"
    "|stbeh|stratio|stud|stuhar|taratio|team|tlead|tpra|tpratio|ttaratio|ttlratio"
    "|ttnratio|valp|wels|wload|wloadt"
)


_NOTAS = re.compile(r"proficiencia|nt_obj|nt_dis|nt_ger")


#: ``enade``: as notas ``nt_*`` (geral, formação geral e componente específico, com as
#: partes objetiva e discursiva, as dimensões ``_d1``..``_d3`` e as da língua e das
#: ciências, ``_pt``/``_ct``). Fora ficam as contagens (``nu_item_*``, ``qt_acertos``,
#: ``nu_idade``), que são inteiros, e os códigos e vetores de resposta.
_NOTAS_ENADE = re.compile(r"nt_(?:ger|fg|ce|obj|dis)(?:_[a-z0-9]+)*")


COLUNAS_DECIMAIS: dict[str, re.Pattern[str]] = {
    "enade": _NOTAS_ENADE,
    "pnd": _NOTAS,
    "enade-licenciaturas": _NOTAS,
    "talis": re.compile(rf".*wgt.*|t[34](?:{_TALIS_ESCALAS})|stratio|taratio|tpratio"),
}


#: Versão do contrato dos datasets de ``COLUNAS_DECIMAIS``: sobe quando a lista muda
#: (a 1 era a decisão por arquivo, a 2 é a lista fixa por nome).
#: Todo Parquet desses datasets (CSV e planilha) a grava no rodapé, com ou sem coluna
#: decimal, e o pulo (``origin_complete``, ``is_current``) a confere.
CONTRATO_VERSAO = 2


CONTRACTS_PACKAGE = "inep_fetcher"


CONTRACTS_DIR = "contratos"


CONTRACT_SUFFIX = ".columns.toml"


def _contract_resource(dataset_id: str) -> Any:
    return (
        resources.files(CONTRACTS_PACKAGE)
        / CONTRACTS_DIR
        / f"{dataset_id}{CONTRACT_SUFFIX}"
    )


def tem_contrato(dataset_id: str) -> bool:
    """Whether ``dataset_id`` has a packaged typed column contract."""
    return _contract_resource(dataset_id).is_file()


def contrato(dataset_id: str) -> DataContract:
    """Return the packaged column contract of ``dataset_id`` (cached).

    The contract is ``contratos/<dataset_id>.columns.toml`` inside the package,
    read through :mod:`importlib.resources` so it also works from a wheel.

    Raises:
        FileNotFoundError: The dataset has no packaged contract.
        ContratoInvalido: The contract breaks the rules of a typed contract.
    """
    return load_packaged_contract(
        CONTRACTS_PACKAGE, dataset_id, directory=CONTRACTS_DIR, suffix=CONTRACT_SUFFIX
    )


def _column_name(raw: str) -> str:
    """Nome da coluna no lake, como o escritor o normaliza (``Nº Ano`` -> ``n_ano``)."""
    text = unicodedata.normalize("NFKD", raw).encode("ascii", "ignore").decode()
    return re.sub(r"[^0-9a-zA-Z]+", "_", text).strip("_").lower() or "col"


def _column_names(raws: list[str]) -> list[str]:
    """Nomes normalizados e únicos (``col``, ``col_2``, ...), como no escritor."""
    seen: dict[str, int] = {}
    out = []
    for raw in raws:
        base = _column_name(raw)
        seen[base] = seen.get(base, 0) + 1
        out.append(base if seen[base] == 1 else f"{base}_{seen[base]}")
    return out


def _contract(dataset_id: str, columns: list[str] | None = None) -> DataContract | None:
    """Contrato do dataset: as colunas decimais entre ``columns`` e a versão fixa.

    ``None`` se o dataset não tem lista de colunas decimais. Sem ``columns`` (ou sem
    nenhuma coluna da lista no arquivo) o contrato é vazio: só carrega a versão, que
    o rodapé de todo Parquet do dataset registra e o pulo confere. Um valor que não é
    número, numa coluna da lista, vira nulo (``TRY_CAST``; o ponto e a vírgula valem
    como separador decimal) e nunca muda o tipo da coluna.
    """
    if tem_contrato(dataset_id):
        return contrato(dataset_id)
    pattern = COLUNAS_DECIMAIS.get(dataset_id)
    if pattern is None:
        return None
    fields = [
        Field(name, pl.Float64, required=False)
        for name in columns or ()
        if pattern.fullmatch(name)
    ]
    return DataContract(
        dataset_id=f"inep.{dataset_id}", fields=fields, version=CONTRATO_VERSAO
    )


def _contrato_com_provisorias(
    dataset_id: str, provisorias: list[PerguntaProvisoria]
) -> DataContract:
    """O contrato empacotado com as perguntas provisórias de uma edição nova.

    As colunas são geradas na hora, só para este arquivo: o contrato empacotado só
    declara o que o dicionário já confirmou, e ``colunas_extras`` vale para o dataset
    inteiro (afrouxá-lo deixaria passar qualquer coluna não declarada).
    """
    texto = _contract_resource(dataset_id).read_text(encoding="utf-8").rstrip("\n")
    blocos = "".join(
        "\n\n[[coluna]]\n"
        f"nome = {json.dumps(p.coluna)}\n"
        f"nome_na_fonte = [{json.dumps(p.nome_na_fonte, ensure_ascii=False)}]\n"
        'tipo = "string"\n'
        f"descricao = {json.dumps(p.descricao, ensure_ascii=False)}"
        for p in provisorias
    )
    return DataContract.from_toml(texto + blocos + "\n")
