"""INEP Indicadores Educacionais catalog.

18 indicadores derivados (não microdados brutos), publicados em
gov.br/inep/.../dados-abertos/indicadores-educacionais. Cada indicador tem uma
aba por ano (ou por período, para os indicadores de educação superior) que só
carrega via fragmento AJAX (``data-url`` da aba) — os links reais NÃO aparecem
na página estática. As URLs foram obtidas ao vivo buscando cada fragmento
individualmente (2026-07-24) e são literais: a nomenclatura muda de era dentro de
quase todo indicador (ex.: prefixos em maiúsculas tipo AFD/TDI/ICG a partir de
~2022 vs. nomes descritivos em português em anos anteriores), então não há
fórmula/range() confiável — mesmo padrão de irregularidade já visto em SAEB/ENADE,
mas em escala maior (18 indicadores x até 20 anos cada).

``year`` é sempre ``None`` nesses dados: o nome de arquivo público já embute o
período (que por sua vez varia entre ano único, ex. "2025", e intervalo, ex.
"2010-2024", dependendo do indicador) — usar um ``base_id`` derivado do nome
real do arquivo evita ambiguidade e mantém cada entrada única por construção.

As entradas ficam em ``catalog_indicadores.tsv``, no pacote: uma linha por edição,
com as colunas de :data:`_COLUNAS`, na ordem do catálogo. Os campos iguais em
todas (``source``, ``year``, ``semester``, ``month``) são preenchidos aqui. Para
catalogar uma edição, acrescente a linha junto das outras do grupo.
"""

from importlib import resources

from ._catalog_base import DatasetEntry, GroupInfo

_SOURCE = "inep-indicadores-educacionais"
_ARQUIVO = "catalog_indicadores.tsv"
_COLUNAS = ("group", "id", "base_id", "name", "url", "ext")

INDICADORES_GROUP_KEYS: list[str] = [
    "adequacao_formacao_docente",
    "complexidade_gestao_escola",
    "esforco_docente",
    "indicadores_fluxo_educacao_superior",
    "indicadores_qualidade_educacao_superior",
    "indicadores_trajetoria_educacao_superior",
    "indicadores_financeiros_educacionais",
    "media_alunos_por_turma",
    "media_horas_aula_diaria",
    "nivel_socioeconomico",
    "docentes_curso_superior",
    "docentes_pos_graduacao",
    "regularidade_corpo_docente",
    "remuneracao_docentes",
    "taxas_distorcao_idade_serie",
    "taxas_nao_resposta",
    "taxas_rendimento_escolar",
    "taxas_transicao",
]


def _ler_entradas(texto: str) -> dict[str, list[DatasetEntry]]:
    """Entradas por grupo, na ordem do arquivo de dados.

    Raises:
        ValueError: cabeçalho diferente de :data:`_COLUNAS`; linha com número de
            campos errado, campo vazio ou com espaço nas pontas; grupo
            desconhecido; ``id`` repetido; URL que não é ``https`` ou não termina
            em ``.<ext>``; grupo sem nenhuma entrada.
    """
    cabecalho, *linhas = texto.splitlines() or [""]
    if tuple(cabecalho.split("\t")) != _COLUNAS:
        raise ValueError(f"{_ARQUIVO}: cabeçalho inesperado: {cabecalho!r}")
    grupos: dict[str, list[DatasetEntry]] = {g: [] for g in INDICADORES_GROUP_KEYS}
    vistos: set[str] = set()
    for numero, linha in enumerate(linhas, start=2):
        campos = linha.split("\t")
        onde = f"{_ARQUIVO}, linha {numero}"
        if len(campos) != len(_COLUNAS) or any(not c or c != c.strip() for c in campos):
            raise ValueError(f"{onde}: esperados {len(_COLUNAS)} campos preenchidos")
        group, id_, base_id, name, url, ext = campos
        if group not in grupos:
            raise ValueError(f"{onde}: grupo desconhecido: {group!r}")
        if id_ in vistos:
            raise ValueError(f"{onde}: id repetido: {id_!r}")
        if not (url.startswith("https://") and url.endswith(f".{ext}")):
            raise ValueError(f"{onde}: URL não é https ou não termina em .{ext}")
        vistos.add(id_)
        grupos[group].append(
            DatasetEntry(
                id=id_,
                base_id=base_id,
                name=name,
                url=url,
                ext=ext,
                group=group,
                source=_SOURCE,
                year=None,
                semester=None,
                month=None,
            )
        )
    vazios = [g for g, entradas in grupos.items() if not entradas]
    if vazios:
        raise ValueError(f"{_ARQUIVO}: grupos sem entrada: {', '.join(vazios)}")
    return grupos


_ENTRIES = _ler_entradas(
    (resources.files(__package__) / _ARQUIVO).read_text(encoding="utf-8")
)

_ADEQUACAO_FORMACAO_DOCENTE_ENTRIES = _ENTRIES["adequacao_formacao_docente"]
_COMPLEXIDADE_GESTAO_ESCOLA_ENTRIES = _ENTRIES["complexidade_gestao_escola"]
_ESFORCO_DOCENTE_ENTRIES = _ENTRIES["esforco_docente"]
_INDICADORES_FLUXO_EDUCACAO_SUPERIOR_ENTRIES = _ENTRIES[
    "indicadores_fluxo_educacao_superior"
]
_INDICADORES_QUALIDADE_EDUCACAO_SUPERIOR_ENTRIES = _ENTRIES[
    "indicadores_qualidade_educacao_superior"
]
_INDICADORES_TRAJETORIA_EDUCACAO_SUPERIOR_ENTRIES = _ENTRIES[
    "indicadores_trajetoria_educacao_superior"
]
_INDICADORES_FINANCEIROS_EDUCACIONAIS_ENTRIES = _ENTRIES[
    "indicadores_financeiros_educacionais"
]
_MEDIA_ALUNOS_POR_TURMA_ENTRIES = _ENTRIES["media_alunos_por_turma"]
_MEDIA_HORAS_AULA_DIARIA_ENTRIES = _ENTRIES["media_horas_aula_diaria"]
_NIVEL_SOCIOECONOMICO_ENTRIES = _ENTRIES["nivel_socioeconomico"]
_DOCENTES_CURSO_SUPERIOR_ENTRIES = _ENTRIES["docentes_curso_superior"]
_DOCENTES_POS_GRADUACAO_ENTRIES = _ENTRIES["docentes_pos_graduacao"]
_REGULARIDADE_CORPO_DOCENTE_ENTRIES = _ENTRIES["regularidade_corpo_docente"]
_REMUNERACAO_DOCENTES_ENTRIES = _ENTRIES["remuneracao_docentes"]
_TAXAS_DISTORCAO_IDADE_SERIE_ENTRIES = _ENTRIES["taxas_distorcao_idade_serie"]
_TAXAS_NAO_RESPOSTA_ENTRIES = _ENTRIES["taxas_nao_resposta"]
_TAXAS_RENDIMENTO_ESCOLAR_ENTRIES = _ENTRIES["taxas_rendimento_escolar"]
_TAXAS_TRANSICAO_ENTRIES = _ENTRIES["taxas_transicao"]

GROUPS_INDICADORES: dict[str, GroupInfo] = {
    "adequacao_formacao_docente": {
        "name": "Adequação da Formação Docente",
        "entries": _ADEQUACAO_FORMACAO_DOCENTE_ENTRIES,
    },
    "complexidade_gestao_escola": {
        "name": "Complexidade de Gestão da Escola",
        "entries": _COMPLEXIDADE_GESTAO_ESCOLA_ENTRIES,
    },
    "esforco_docente": {"name": "Esforço Docente", "entries": _ESFORCO_DOCENTE_ENTRIES},
    "indicadores_fluxo_educacao_superior": {
        "name": "Indicadores de Fluxo da Educação Superior",
        "entries": _INDICADORES_FLUXO_EDUCACAO_SUPERIOR_ENTRIES,
    },
    "indicadores_qualidade_educacao_superior": {
        "name": "Indicadores de Qualidade da Educação Superior",
        "entries": _INDICADORES_QUALIDADE_EDUCACAO_SUPERIOR_ENTRIES,
    },
    "indicadores_trajetoria_educacao_superior": {
        "name": "Indicadores de Trajetória da Educação Superior",
        "entries": _INDICADORES_TRAJETORIA_EDUCACAO_SUPERIOR_ENTRIES,
    },
    "indicadores_financeiros_educacionais": {
        "name": "Indicadores Financeiros Educacionais",
        "entries": _INDICADORES_FINANCEIROS_EDUCACIONAIS_ENTRIES,
    },
    "media_alunos_por_turma": {
        "name": "Média de Alunos por Turma",
        "entries": _MEDIA_ALUNOS_POR_TURMA_ENTRIES,
    },
    "media_horas_aula_diaria": {
        "name": "Média de Horas Aula Diária",
        "entries": _MEDIA_HORAS_AULA_DIARIA_ENTRIES,
    },
    "nivel_socioeconomico": {
        "name": "Nível Socioeconômico (Inse)",
        "entries": _NIVEL_SOCIOECONOMICO_ENTRIES,
    },
    "docentes_curso_superior": {
        "name": "Percentual de Docentes com Curso Superior",
        "entries": _DOCENTES_CURSO_SUPERIOR_ENTRIES,
    },
    "docentes_pos_graduacao": {
        "name": "Percentual de Docentes com Pós-Graduação Stricto Sensu",
        "entries": _DOCENTES_POS_GRADUACAO_ENTRIES,
    },
    "regularidade_corpo_docente": {
        "name": "Regularidade do Corpo Docente",
        "entries": _REGULARIDADE_CORPO_DOCENTE_ENTRIES,
    },
    "remuneracao_docentes": {
        "name": "Remuneração Média dos Docentes",
        "entries": _REMUNERACAO_DOCENTES_ENTRIES,
    },
    "taxas_distorcao_idade_serie": {
        "name": "Taxas de Distorção Idade-Série",
        "entries": _TAXAS_DISTORCAO_IDADE_SERIE_ENTRIES,
    },
    "taxas_nao_resposta": {
        "name": "Taxas de Não Resposta",
        "entries": _TAXAS_NAO_RESPOSTA_ENTRIES,
    },
    "taxas_rendimento_escolar": {
        "name": "Taxas de Rendimento Escolar",
        "entries": _TAXAS_RENDIMENTO_ESCOLAR_ENTRIES,
    },
    "taxas_transicao": {
        "name": "Taxas de Transição",
        "entries": _TAXAS_TRANSICAO_ENTRIES,
    },
}

GROUP_ALIASES_INDICADORES: dict[str, str] = {
    "docentes-superior": "docentes_curso_superior",
    "docentes-pos": "docentes_pos_graduacao",
    "inse": "nivel_socioeconomico",
    "tdi": "taxas_distorcao_idade_serie",
    "remuneracao": "remuneracao_docentes",
}
