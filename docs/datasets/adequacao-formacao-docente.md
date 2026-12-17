---
dataset:
  id: adequacao-formacao-docente
  fonte: inep
  titulo: Indicadores — Adequação da formação docente
  resumo: Percentual de docentes por grupo do indicador de adequação da formação do docente, por etapa e disciplina, em Brasil, regiões, UFs, municípios e escolas.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2013'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola; localização e dependência) numa edição do indicador, com o percentual de docentes por etapa e grupo
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 46
  unidades_de_medida:
    ano: ano ou código
    codigo_municipio_ibge: ano ou código
    codigo_escola: ano ou código
    percentual_docentes_grupo_1_educacao_infantil: '%'
    percentual_docentes_grupo_2_educacao_infantil: '%'
    percentual_docentes_grupo_3_educacao_infantil: '%'
    percentual_docentes_grupo_4_educacao_infantil: '%'
    percentual_docentes_grupo_5_educacao_infantil: '%'
    percentual_docentes_grupo_1_ensino_fundamental_total: '%'
    percentual_docentes_grupo_2_ensino_fundamental_total: '%'
    percentual_docentes_grupo_3_ensino_fundamental_total: '%'
    percentual_docentes_grupo_4_ensino_fundamental_total: '%'
    percentual_docentes_grupo_5_ensino_fundamental_total: '%'
    percentual_docentes_grupo_1_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_grupo_2_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_grupo_3_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_grupo_4_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_grupo_5_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_grupo_1_ensino_fundamental_anos_finais: '%'
    percentual_docentes_grupo_2_ensino_fundamental_anos_finais: '%'
    percentual_docentes_grupo_3_ensino_fundamental_anos_finais: '%'
    percentual_docentes_grupo_4_ensino_fundamental_anos_finais: '%'
    percentual_docentes_grupo_5_ensino_fundamental_anos_finais: '%'
    percentual_docentes_grupo_1_ensino_medio: '%'
    percentual_docentes_grupo_2_ensino_medio: '%'
    percentual_docentes_grupo_3_ensino_medio: '%'
    percentual_docentes_grupo_4_ensino_medio: '%'
    percentual_docentes_grupo_5_ensino_medio: '%'
    percentual_docentes_grupo_1_eja_fundamental: '%'
    percentual_docentes_grupo_2_eja_fundamental: '%'
    percentual_docentes_grupo_3_eja_fundamental: '%'
    percentual_docentes_grupo_4_eja_fundamental: '%'
    percentual_docentes_grupo_5_eja_fundamental: '%'
    percentual_docentes_grupo_1_eja_medio: '%'
    percentual_docentes_grupo_2_eja_medio: '%'
    percentual_docentes_grupo_3_eja_medio: '%'
    percentual_docentes_grupo_4_eja_medio: '%'
    percentual_docentes_grupo_5_eja_medio: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Adequação da formação docente

## Resumo

O Indicador de Adequação da Formação Docente (AFD) do Inep classifica os docentes de cada turma e disciplina em grupos segundo a adequação de sua formação à disciplina que lecionam. As planilhas trazem o percentual de docentes por grupo do indicador, por etapa de ensino, localização e dependência administrativa.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/adequacao-formacao-docente` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2013 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola; localização e dependência) numa edição do indicador, com o percentual de docentes por etapa e grupo |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 46 |
| Unidades de medida | `ano`: ano ou código; `codigo_municipio_ibge`: ano ou código; `codigo_escola`: ano ou código; `percentual_docentes_grupo_1_educacao_infantil`: %; `percentual_docentes_grupo_2_educacao_infantil`: %; `percentual_docentes_grupo_3_educacao_infantil`: %; `percentual_docentes_grupo_4_educacao_infantil`: %; `percentual_docentes_grupo_5_educacao_infantil`: %; `percentual_docentes_grupo_1_ensino_fundamental_total`: %; `percentual_docentes_grupo_2_ensino_fundamental_total`: %; `percentual_docentes_grupo_3_ensino_fundamental_total`: %; `percentual_docentes_grupo_4_ensino_fundamental_total`: %; `percentual_docentes_grupo_5_ensino_fundamental_total`: %; `percentual_docentes_grupo_1_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_grupo_2_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_grupo_3_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_grupo_4_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_grupo_5_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_grupo_1_ensino_fundamental_anos_finais`: %; `percentual_docentes_grupo_2_ensino_fundamental_anos_finais`: %; `percentual_docentes_grupo_3_ensino_fundamental_anos_finais`: %; `percentual_docentes_grupo_4_ensino_fundamental_anos_finais`: %; `percentual_docentes_grupo_5_ensino_fundamental_anos_finais`: %; `percentual_docentes_grupo_1_ensino_medio`: %; `percentual_docentes_grupo_2_ensino_medio`: %; `percentual_docentes_grupo_3_ensino_medio`: %; `percentual_docentes_grupo_4_ensino_medio`: %; `percentual_docentes_grupo_5_ensino_medio`: %; `percentual_docentes_grupo_1_eja_fundamental`: %; `percentual_docentes_grupo_2_eja_fundamental`: %; `percentual_docentes_grupo_3_eja_fundamental`: %; `percentual_docentes_grupo_4_eja_fundamental`: %; `percentual_docentes_grupo_5_eja_fundamental`: %; `percentual_docentes_grupo_1_eja_medio`: %; `percentual_docentes_grupo_2_eja_medio`: %; `percentual_docentes_grupo_3_eja_medio`: %; `percentual_docentes_grupo_4_eja_medio`: %; `percentual_docentes_grupo_5_eja_medio`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 39 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/AFD_2025_BRASIL_REGIOES_UF.zip`.
- No bruto, cada arquivo se chama `indicadores/adequacao-formacao-docente/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- O título das planilhas é "Percentual de docentes por grupo do indicador de adequação da formação do docente", por recorte e ano.
- Nota da fonte: o docente é contabilizado em cada turma e disciplina que leciona; entram os professores responsáveis pela regência de classe e os de regência de módulo ou disciplina de turma de educação a distância. A definição dos grupos está na nota técnica do Inep (não reproduzida na planilha).
- Colunas: etapas de ensino (por exemplo Educação Infantil, Ensino Fundamental) por grupo do indicador (Grupo 1, Grupo 2...).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2013 | `afd_brasil` (38); `afd_regioes` (38); `afd_ufs` (39) |
| 2014 | `afd_brasil` (38); `afd_regioes` (38); `afd_ufs` (39) |
| 2015 | `afd_brasil` (38); `afd_regioes` (38); `afd_ufs` (39) |
| 2016 | `afd_brasil` (38); `afd_regioes` (38); `afd_ufs` (39) |
| 2017 | `afd_brasil_regioes_ufs` (38) |
| 2018 | `afd_brasil_regioes_ufs` (38) |
| 2019 | `afd_brasil_regioes_ufs` (38) |
| 2020 | `afd_brasil_regioes_ufs` (38) |
| 2021 | `afd_brasil_regioes_ufs` (38) |
| 2022 | `afd_brasil_regioes_ufs` (38) |
| 2023 | `afd_brasil_regioes_ufs` (38) |
| 2024 | `afd_brasil_regioes_ufs` (38) |
| 2025 | `afd_brasil_regioes_ufs` (38); `afd_escolas` (43); `afd_municipios` (41) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Básica); é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2013 a 2016 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2013 a 2025 |
| `dependencia_administrativa` | `Dependência Administrativa` | texto | Dependência administrativa das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha. | — | 2013 a 2025 |
| `percentual_docentes_grupo_1_educacao_infantil` | `Educação Infantil - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «Educação Infantil»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_educacao_infantil` | `Educação Infantil - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «Educação Infantil»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_educacao_infantil` | `Educação Infantil - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «Educação Infantil»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_educacao_infantil` | `Educação Infantil - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «Educação Infantil»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_educacao_infantil` | `Educação Infantil - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «Educação Infantil»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_1_ensino_fundamental_total` | `Ensino Fundamental - Total - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Total»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_ensino_fundamental_total` | `Ensino Fundamental - Total - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Total»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_ensino_fundamental_total` | `Ensino Fundamental - Total - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Total»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_ensino_fundamental_total` | `Ensino Fundamental - Total - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Total»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_ensino_fundamental_total` | `Ensino Fundamental - Total - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Total»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_1_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Iniciais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Iniciais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Iniciais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Iniciais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Iniciais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_1_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Finais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Finais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Finais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Finais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «Ensino Fundamental - Anos Finais»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_1_ensino_medio` | `Ensino Médio - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «Ensino Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_ensino_medio` | `Ensino Médio - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «Ensino Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_ensino_medio` | `Ensino Médio - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «Ensino Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_ensino_medio` | `Ensino Médio - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «Ensino Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_ensino_medio` | `Ensino Médio - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «Ensino Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_1_eja_fundamental` | `EJA - Fundamental - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «EJA - Fundamental»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_eja_fundamental` | `EJA - Fundamental - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «EJA - Fundamental»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_eja_fundamental` | `EJA - Fundamental - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «EJA - Fundamental»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_eja_fundamental` | `EJA - Fundamental - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «EJA - Fundamental»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_eja_fundamental` | `EJA - Fundamental - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «EJA - Fundamental»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_1_eja_medio` | `EJA - Médio - Grupo 1` | número | Percentual de docentes do recorte no grupo 1 do indicador de adequação da formação docente, na etapa «EJA - Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_2_eja_medio` | `EJA - Médio - Grupo 2` | número | Percentual de docentes do recorte no grupo 2 do indicador de adequação da formação docente, na etapa «EJA - Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_3_eja_medio` | `EJA - Médio - Grupo 3` | número | Percentual de docentes do recorte no grupo 3 do indicador de adequação da formação docente, na etapa «EJA - Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_4_eja_medio` | `EJA - Médio - Grupo 4` | número | Percentual de docentes do recorte no grupo 4 do indicador de adequação da formação docente, na etapa «EJA - Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `percentual_docentes_grupo_5_eja_medio` | `EJA - Médio - Grupo 5` | número | Percentual de docentes do recorte no grupo 5 do indicador de adequação da formação docente, na etapa «EJA - Médio»; o grupo 1 reúne a formação mais adequada à disciplina que o docente leciona e o grupo 5 a menos adequada (definição dos grupos na nota técnica do Inep). | % | 2013 a 2025 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2013 a 2025 |
| `nome_uf` | `Unidade da Federação` | texto | Nome da unidade da federação da linha. | — | 2013 a 2016 |
| `sigla_uf` | `UF` / `Sigla` | texto | Sigla da unidade da federação. | — | 2013 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2013 a 2025 |
| `nome_municipio` | `Nome do Município` | texto | Nome do município, como a planilha publica. | — | 2013 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Código INEP da escola (8 dígitos). | — | 2013 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Nome da escola, como a planilha publica. | — | 2013 a 2025 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região ou UF, pelo nome (arquivos de Brasil, regiões e UFs a partir de 2017). | — | 2017 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/adequacao-formacao-docente`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `afd_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, percentual_docentes_grupo_1_educacao_infantil
    FROM read_parquet('lake/inep/adequacao-formacao-docente/ano=2025/adequacao-formacao-docente-afd-2025-brasil-regioes-uf__afd_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
- Notas técnicas dos indicadores educacionais, na página dos indicadores.
