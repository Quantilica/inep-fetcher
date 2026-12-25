# inep-fetcher

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square) ![Python](https://img.shields.io/badge/python-3.12+-blue.svg?style=flat-square)

Utilitário de linha de comando para baixar dados públicos do [INEP](https://www.gov.br/inep/) (Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira).
Descobre datasets a partir de um catálogo declarativo e faz o download organizado por grupo, com manifestos de proveniência via `quantilica-core`.

For full documentation, please visit [https://docs.quantilica.com](https://docs.quantilica.com).

## Instalação

```bash
# Via CLI unificada (recomendado)
quantilica install inep

# Com suporte à conversão para o lake Hive em Parquet (extra analysis)
quantilica install inep --extra analysis
```

Ou como biblioteca com [uv](https://github.com/astral-sh/uv):

```bash
uv add inep-fetcher --index https://index.quantilica.com/simple/

# Com o extra analysis (DuckDB, Polars e quantilica-analytics)
uv add 'inep-fetcher[analysis]' --index https://index.quantilica.com/simple/
```

**Requisitos:** Python 3.12+

## Uso

Os comandos abaixo podem ser executados via CLI unificada (`quantilica inep <comando>`) ou pelo binário standalone `inep-fetcher <comando>` (o binário standalone requer `quantilica-cli` instalado no mesmo ambiente, pois depende de `typer` e `rich`).

### Listar os datasets disponíveis

```bash
quantilica inep list
# ou via binário standalone (com quantilica-cli instalado):
inep-fetcher list
```

### Verificar atualizações (`check`)

Compara os arquivos locais com a fonte sem baixar e gera um plano de sincronização (opcionalmente salvo em JSON com `--out` para uso com `sync --from-plan`):

```bash
quantilica inep check enem -o ./dados/inep --out plano.json
```

### Descobrir edições novas (`discover`)

Compara o que as páginas do INEP no gov.br oferecem hoje com o catálogo e relata o que é novo (arquivo, edição, aba de indicador), sem baixar nada e sem alterar o catálogo. Sai 2 se a fonte não puder ser lida (nunca "sem novidades" por falha):

```bash
quantilica inep discover
quantilica inep discover --json --fail-on-change
quantilica inep discover --todas-as-abas   # lê o conteúdo de todas as abas de indicador (~250 requisições)
```

Nas páginas de indicadores, o conteúdo de cada aba só carrega por fragmento AJAX: o comando lê o fragmento das abas novas e das três mais recentes de cada indicador e relata `new_tab_files` (arquivo que o catálogo não conhece dentro de uma aba) e `alias_tabs` (aba nova que só repete arquivos que o catálogo já tem; informativo). Os arquivos de competências da redação do Enem ficam na página do Enem e pertencem ao grupo `competencias_redacao_enem`. O que o catálogo deixa de fora de propósito (hoje, o `.zip` do TALIS 2018, que a página lista e dá 404, e o `.rar` do catálogo, que a página já não lista) aparece em todo relatório; o job semanal o reconhece com chave em `reconhecidos.txt`.

### Sincronizar (baixar) datasets (`sync`)

Por padrão, `sync` salva os arquivos em `/data/inep` (altere com `-o`/`--output`) e executa até 4 downloads em paralelo (`--workers`, padrão `4`):

```bash
# Baixar todos os grupos — atenção: histórico completo passa de 20GB
quantilica inep sync

# Baixar grupos específicos
quantilica inep sync enem censo_escolar -o ./dados/inep

# Baixar todos os 18 grupos de indicadores educacionais de uma vez
quantilica inep sync indicadores_educacionais

# Listar os arquivos que seriam baixados, sem baixar
quantilica inep sync --dry-run

# Baixar apenas os itens pendentes de um plano gerado por check
quantilica inep sync --from-plan plano.json -o ./dados/inep
```

### Converter para o lake Hive em Parquet (`convert` e `pipeline`)

Com o extra `analysis` instalado (`quantilica install inep --extra analysis`), é possível extrair os arquivos compactados (ZIP, RAR e 7z) e converter CSVs, TXT de largura fixa (SAEB) e planilhas (XLSX/XLS) para Parquet particionado no lake Hive (`QUANTILICA_LAKE_DIR` por padrão):

```bash
# Converter arquivos já baixados (padrão de entrada: /data/inep)
quantilica inep convert -i ./dados/inep --lake ./lake

# Filtrar dataset(s) específico(s) ou forçar reconversão
quantilica inep convert -i ./dados/inep --lake ./lake --dataset enem --force

# Executar download e conversão em sequência
quantilica inep pipeline enem -o ./dados/inep --lake ./lake
```

**Microdados brutos** (17 grupos):

| Grupo | Descrição | Cobertura |
|---|---|---|
| `enem` | ENEM | 1998-presente, anual |
| `competencias_redacao_enem` | ENEM: notas da redação por competência e por avaliador (arquivos à parte; apelido `redacao`) | 2019-2024, anual |
| `censo_escolar` | Censo Escolar (Educação Básica) | 1995-presente, anual |
| `censo_educacao_superior` | Censo da Educação Superior | 1995-2024, anual |
| `saeb` | SAEB | 1995-2025, bienal |
| `enade` | ENADE (bacharelados e CST em 2025) | 2004-2023 e 2025, anual (sem 2020 e 2024) |
| `ana` | Avaliação Nacional da Alfabetização | 2014, 2016 |
| `encceja` | Encceja (nacional e, desde 2024, exterior em arquivo à parte) | 2013-2025, com lacunas |
| `censo_magisterio` | Censo dos Profissionais do Magistério | 2003 |
| `enade_licenciaturas` | ENADE das Licenciaturas | 2024-2025 |
| `enamed` | Enamed (Formação Médica) | 2025-2026 |
| `pnd` | Prova Nacional Docente | 2025 |
| `pnera` | Pesquisa Nacional de Educação na Reforma Agrária | 2004 |
| `pesquisa_discriminacao` | Pesquisa de Ações Discriminatórias no Âmbito Escolar | 2008 |
| `idd` | Indicador de Diferença entre Desempenho Observado e Esperado | 2014-2019, 2021-2023 |
| `enem_por_escola` | ENEM por Escola | 2005-2015 (agregado em 1 arquivo) |
| `talis` | TALIS (pesquisa internacional de docência) | 2018 (`.rar`), 2024 |

**Microdados em arquivos separados (ENADE, ENADE das Licenciaturas, Enamed).**
Nessas avaliações (`enade` 2010-2023 e 2025, `enade_licenciaturas` 2024 e 2025 e `enamed` 2025 e 2026)
o Inep divide os microdados em vários arquivos temáticos (`arq1`, `arq2`, ...) e,
por exigência da LGPD, ordena cada um por variáveis diferentes de propósito: a
primeira linha de um arquivo não é a mesma pessoa da primeira linha de outro. **Não
concatene os arquivos lado a lado nem os junte por posição de linha**: isso casaria
pessoas diferentes e fabricaria registros que não existem. O manual do Inep só
admite agrupar por curso (`co_curso`, mais `nu_ano`): agregue cada arquivo por
curso antes de juntar. O conversor grava cada arquivo como veio, um Parquet por
arquivo, sem juntar nada; a descrição de cada dataset está em `docs/datasets/`.

**Indicadores Educacionais** (18 grupos, macro-alias `indicadores_educacionais`
expande para todos de uma vez — dados derivados/agregados, não microdados
brutos, publicados por ano/período em brasil-regiões-UF, município e escola):

| Grupo | Descrição |
|---|---|
| `adequacao_formacao_docente` | Adequação da Formação Docente |
| `complexidade_gestao_escola` | Complexidade de Gestão da Escola |
| `esforco_docente` | Esforço Docente |
| `indicadores_fluxo_educacao_superior` | Indicadores de Fluxo da Educação Superior |
| `indicadores_qualidade_educacao_superior` | Indicadores de Qualidade da Educação Superior |
| `indicadores_trajetoria_educacao_superior` | Indicadores de Trajetória da Educação Superior |
| `indicadores_financeiros_educacionais` | Indicadores Financeiros Educacionais |
| `media_alunos_por_turma` | Média de Alunos por Turma |
| `media_horas_aula_diaria` | Média de Horas Aula Diária |
| `nivel_socioeconomico` | Nível Socioeconômico (Inse) |
| `docentes_curso_superior` | Percentual de Docentes com Curso Superior |
| `docentes_pos_graduacao` | Percentual de Docentes com Pós-Graduação Stricto Sensu |
| `regularidade_corpo_docente` | Regularidade do Corpo Docente |
| `remuneracao_docentes` | Remuneração Média dos Docentes |
| `taxas_distorcao_idade_serie` | Taxas de Distorção Idade-Série |
| `taxas_nao_resposta` | Taxas de Não Resposta |
| `taxas_rendimento_escolar` | Taxas de Rendimento Escolar |
| `taxas_transicao` | Taxas de Transição |

### Contrato de colunas do lake

O Parquet que `convert` grava é tipado: cada dataset tem um contrato de colunas em
`src/inep_fetcher/contratos/<dataset>.columns.toml` (lido por
`inep_fetcher.lake.contrato(dataset)`), que dá o nome descritivo de cada coluna, os nomes
que a fonte usa em cada edição (`nome_na_fonte`), o tipo, a descrição e a unidade. As
regras principais:

- **Nomes em português, sem os prefixos do Inep.** `CO_ENTIDADE` vira `codigo_escola`,
  `NO_MUNICIPIO` vira `nome_municipio`, `SG_UF` vira `sigla_uf`, `QT_MAT_BAS` vira
  `quantidade_matriculas_educacao_basica`, `NU_NOTA_*` viram `nota_*`, e a coluna `NU_ANO*`
  que é o ano da edição é a partição `ano`. As colunas `IN_*` de domínio 0/1 viram lógicos
  com nome de predicado.
- **Códigos são texto.** Identificadores e códigos (escola, município, curso, `TP_*`) ficam
  como texto, com os zeros à esquerda; contagens são `int32`; notas, proficiências e
  percentuais são `double`.
- **Uma coluna por conceito.** Quando a fonte muda o nome de uma coluna entre as edições,
  todos os nomes vão no `nome_na_fonte` da mesma coluna.
- **A fonte é conferida.** Uma coluna que o contrato não declara, ou um valor que não
  converte além da tolerância do contrato, derruba a conversão do arquivo, com a coluna e
  alguns valores de exemplo na mensagem.

A tabela *Variáveis* de cada página em `docs/datasets/` é gerada do contrato, com a coluna
*Na fonte* ligando o nome novo ao antigo.

### Nota sobre TLS

`download.inep.gov.br` não envia a cadeia de certificado completa no
handshake TLS (falta a CA intermediária `RNP ICPEdu GR46 OV TLS CA 2025`,
um problema conhecido do lado do servidor). **Este pacote não empacota essa
CA**: com o store padrão, o download falha com `CERTIFICATE_VERIFY_FAILED`.

A saída suportada é apontar `QUANTILICA_CA_BUNDLE` para um bundle PEM que
contenha as raízes confiáveis (por exemplo, as do `certifi`) **mais** a
intermediária; o bundle substitui o store padrão, então precisa incluir as
duas coisas. Uma forma de montá-lo é concatenar o `cacert.pem` do
`certifi` com o PEM da intermediária, publicada pela RNP. Desligar a verificação (`QUANTILICA_SSL_VERIFY=0`) funciona, mas é decisão
explícita do operador e não é recomendada.

### Integração com `quantilica-cli`

Se o `quantilica-cli` estiver instalado no mesmo ambiente, o `inep-fetcher` é
detectado automaticamente como plugin (`quantilica inep ...`), e o binário
standalone `inep-fetcher` também passa a funcionar:

```bash
quantilica inep list
```

## API Python

```python
from inep_fetcher.catalog import list_datasets

for entry in list_datasets(group="enem"):
    print(entry["id"], entry["url"])
```

O catálogo dos microdados é estático: edição nova entra editando o módulo do
grupo. Para os grupos anuais (`enem`, `censo_escolar`, `censo_educacao_superior`),
`list_datasets` emite um WARNING por execução quando a edição do ano anterior já
deveria estar publicada (mês de corte em `EDICAO_ANUAL_MES_DE_CORTE`) e não está no
catálogo; `edicoes_possivelmente_novas()` devolve a mesma lista.

## Desenvolvimento

```bash
git clone https://github.com/Quantilica/inep-fetcher.git
cd inep-fetcher
uv sync --group dev
uv run ruff check src/ tests/
uv run pytest
```

## Licença

MIT — veja [LICENSE](LICENSE).
