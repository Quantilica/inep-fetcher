---
dataset:
  id: media-alunos-por-turma
  fonte: inep
  titulo: Indicadores — Média de alunos por turma
  resumo: Média de alunos por turma por etapa e modalidade de ensino, por recorte geográfico, localização e rede.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2007'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com a média de alunos por turma por etapa
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 34
  unidades_de_medida:
    ano: ano ou código
    codigo_municipio_ibge: ano ou código
    codigo_escola: ano ou código
    media_alunos_turma_infantil_total: alunos por turma
    media_alunos_turma_infantil_creche: alunos por turma
    media_alunos_turma_infantil_pre_escola: alunos por turma
    media_alunos_turma_fundamental_total: alunos por turma
    media_alunos_turma_fundamental_anos_iniciais: alunos por turma
    media_alunos_turma_fundamental_anos_finais: alunos por turma
    media_alunos_turma_fundamental_ano_1: alunos por turma
    media_alunos_turma_fundamental_ano_2: alunos por turma
    media_alunos_turma_fundamental_ano_3: alunos por turma
    media_alunos_turma_fundamental_ano_4: alunos por turma
    media_alunos_turma_fundamental_ano_5: alunos por turma
    media_alunos_turma_fundamental_ano_6: alunos por turma
    media_alunos_turma_fundamental_ano_7: alunos por turma
    media_alunos_turma_fundamental_ano_8: alunos por turma
    media_alunos_turma_fundamental_ano_9: alunos por turma
    media_alunos_turma_fundamental_turmas_unificadas: alunos por turma
    media_alunos_turma_medio_total: alunos por turma
    media_alunos_turma_medio_serie_1: alunos por turma
    media_alunos_turma_medio_serie_2: alunos por turma
    media_alunos_turma_medio_serie_3: alunos por turma
    media_alunos_turma_medio_serie_4: alunos por turma
    media_alunos_turma_medio_nao_seriado: alunos por turma
    media_alunos_turma_infantil_total: alunos por turma
    media_alunos_turma_fundamental_total: alunos por turma
    media_alunos_turma_fundamental_anos_iniciais: alunos por turma
    media_alunos_turma_fundamental_anos_finais: alunos por turma
    media_alunos_turma_fundamental_ano_1: alunos por turma
    media_alunos_turma_fundamental_ano_2: alunos por turma
    media_alunos_turma_fundamental_ano_3: alunos por turma
    media_alunos_turma_fundamental_ano_4: alunos por turma
    media_alunos_turma_fundamental_ano_5: alunos por turma
    media_alunos_turma_fundamental_ano_6: alunos por turma
    media_alunos_turma_fundamental_ano_7: alunos por turma
    media_alunos_turma_fundamental_ano_8: alunos por turma
    media_alunos_turma_fundamental_ano_9: alunos por turma
    media_alunos_turma_fundamental_total: alunos por turma
    media_alunos_turma_fundamental_anos_iniciais: alunos por turma
    media_alunos_turma_fundamental_anos_finais: alunos por turma
    media_alunos_turma_fundamental_ano_1: alunos por turma
    media_alunos_turma_fundamental_ano_2: alunos por turma
    media_alunos_turma_fundamental_ano_3: alunos por turma
    media_alunos_turma_fundamental_ano_4: alunos por turma
    media_alunos_turma_fundamental_ano_5: alunos por turma
    media_alunos_turma_fundamental_ano_6: alunos por turma
    media_alunos_turma_fundamental_ano_7: alunos por turma
    media_alunos_turma_fundamental_ano_8: alunos por turma
    media_alunos_turma_fundamental_ano_9: alunos por turma
    media_alunos_turma_fundamental_turmas_unificadas: alunos por turma
    media_alunos_turma_medio_total: alunos por turma
    media_alunos_turma_medio_nao_seriado: alunos por turma
    media_alunos_turma_fundamental_total: alunos por turma
    media_alunos_turma_fundamental_anos_iniciais: alunos por turma
    media_alunos_turma_fundamental_anos_finais: alunos por turma
    media_alunos_turma_fundamental_ano_1: alunos por turma
    media_alunos_turma_fundamental_ano_2: alunos por turma
    media_alunos_turma_fundamental_ano_3: alunos por turma
    media_alunos_turma_fundamental_ano_4: alunos por turma
    media_alunos_turma_fundamental_ano_5: alunos por turma
    media_alunos_turma_fundamental_ano_6: alunos por turma
    media_alunos_turma_fundamental_ano_7: alunos por turma
    media_alunos_turma_fundamental_ano_8: alunos por turma
    media_alunos_turma_fundamental_ano_9: alunos por turma
    media_alunos_turma_medio_total: alunos por turma
    media_alunos_turma_medio_serie_1: alunos por turma
    media_alunos_turma_medio_serie_2: alunos por turma
    media_alunos_turma_medio_serie_3: alunos por turma
    media_alunos_turma_medio_serie_4: alunos por turma
    media_alunos_turma_medio_nao_seriado: alunos por turma
    media_alunos_turma_fundamental_total: alunos por turma
    media_alunos_turma_fundamental_anos_iniciais: alunos por turma
    media_alunos_turma_fundamental_anos_finais: alunos por turma
    media_alunos_turma_fundamental_ano_1: alunos por turma
    media_alunos_turma_fundamental_ano_2: alunos por turma
    media_alunos_turma_fundamental_ano_3: alunos por turma
    media_alunos_turma_fundamental_ano_4: alunos por turma
    media_alunos_turma_fundamental_ano_5: alunos por turma
    media_alunos_turma_fundamental_ano_6: alunos por turma
    media_alunos_turma_fundamental_ano_7: alunos por turma
    media_alunos_turma_fundamental_ano_8: alunos por turma
    media_alunos_turma_fundamental_ano_9: alunos por turma
    media_alunos_turma_medio_nao_seriado: alunos por turma
    media_alunos_turma_medio_nao_seriado: alunos por turma
    ? Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Turmas Multietapa, Multi ou Correção de Fluxo
    : alunos por turma
    media_alunos_turma_fundamental_total: alunos por turma
    media_alunos_turma_fundamental_anos_iniciais: alunos por turma
    media_alunos_turma_fundamental_anos_finais: alunos por turma
    media_alunos_turma_fundamental_ano_1: alunos por turma
    media_alunos_turma_fundamental_ano_2: alunos por turma
    media_alunos_turma_fundamental_ano_3: alunos por turma
    media_alunos_turma_fundamental_ano_4: alunos por turma
    media_alunos_turma_fundamental_ano_5: alunos por turma
    media_alunos_turma_fundamental_ano_6: alunos por turma
    media_alunos_turma_fundamental_ano_7: alunos por turma
    media_alunos_turma_fundamental_ano_8: alunos por turma
    media_alunos_turma_fundamental_ano_9: alunos por turma
    media_alunos_turma_fundamental_turmas_multietapa_correcao_fluxo: alunos por turma
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Média de alunos por turma

## Resumo

Indicador do Inep com a média de alunos por turma, calculada a partir do Censo da Educação Básica, por etapa e modalidade. As planilhas trazem a média por recorte geográfico, localização e rede.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/media-alunos-por-turma` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2007 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com a média de alunos por turma por etapa |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 34 |
| Unidades de medida | `ano`: ano ou código; `codigo_municipio_ibge`: ano ou código; `codigo_escola`: ano ou código; `media_alunos_turma_infantil_total`: alunos por turma; `media_alunos_turma_infantil_creche`: alunos por turma; `media_alunos_turma_infantil_pre_escola`: alunos por turma; `media_alunos_turma_fundamental_total`: alunos por turma; `media_alunos_turma_fundamental_anos_iniciais`: alunos por turma; `media_alunos_turma_fundamental_anos_finais`: alunos por turma; `media_alunos_turma_fundamental_ano_1`: alunos por turma; `media_alunos_turma_fundamental_ano_2`: alunos por turma; `media_alunos_turma_fundamental_ano_3`: alunos por turma; `media_alunos_turma_fundamental_ano_4`: alunos por turma; `media_alunos_turma_fundamental_ano_5`: alunos por turma; `media_alunos_turma_fundamental_ano_6`: alunos por turma; `media_alunos_turma_fundamental_ano_7`: alunos por turma; `media_alunos_turma_fundamental_ano_8`: alunos por turma; `media_alunos_turma_fundamental_ano_9`: alunos por turma; `media_alunos_turma_fundamental_turmas_unificadas`: alunos por turma; `media_alunos_turma_medio_total`: alunos por turma; `media_alunos_turma_medio_serie_1`: alunos por turma; `media_alunos_turma_medio_serie_2`: alunos por turma; `media_alunos_turma_medio_serie_3`: alunos por turma; `media_alunos_turma_medio_serie_4`: alunos por turma; `media_alunos_turma_medio_nao_seriado`: alunos por turma; `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Turmas Multietapa, Multi ou Correção de Fluxo`: alunos por turma; `media_alunos_turma_fundamental_turmas_multietapa_correcao_fluxo`: alunos por turma |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 57 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/ATU_2025_BRASIL_REGIOES_UFS.zip`.
- No bruto, cada arquivo se chama `indicadores/media-alunos-por-turma/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Média de Alunos por Turma".
- Nota da fonte: o indicador é calculado também para turmas unificadas, multietapa, multi ou de correção de fluxo.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2007 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regioes` (25); `media_alunos_turma_ufs` (26) |
| 2008 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regioes` (25); `media_alunos_turma_ufs` (26) |
| 2009 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regioes` (25); `media_alunos_turma_ufs` (26) |
| 2010 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regioes` (25); `media_alunos_turma_ufs` (26) |
| 2011 | `alunos_turma_brasil` (25); `alunos_turma_regioes` (25); `alunos_turma_ufs` (26) |
| 2012 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regioes` (25); `media_alunos_turma_ufs` (26) |
| 2013 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regies` (25); `media_alunos_turma_ufs` (26) |
| 2014 | `media_alunos_turma_brasil` (25); `media_alunos_turma_regies` (25); `media_alunos_turma_ufs` (26) |
| 2015 | `atu_brasil` (25); `atu_regioes` (25); `atu_uf` (26) |
| 2016 | `atu_brasil` (25); `atu_regioes` (25); `atu_ufs` (26) |
| 2017 | `atu_brasil_regioes_ufs` (25) |
| 2018 | `atu_brasil_regioes_ufs` (25) |
| 2019 | `atu_brasil_regioes_ufs` (25) |
| 2020 | `atu_brasil_regioes_ufs` (25) |
| 2021 | `atu_brasil_regioes_ufs` (25) |
| 2022 | `atu_brasil_regioes_ufs` (25) |
| 2023 | `atu_brasil_regioes_ufs` (25) |
| 2024 | `atu_brasil_regioes_ufs` (25) |
| 2025 | `atu_brasil_regioes_ufs` (25); `atu_escolas` (29); `atu_municipios` (27) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Básica); é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2007 a 2016 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2007 a 2025 |
| `dependencia_administrativa` | `Rede` / `Dependência Administrativa` | texto | Dependência administrativa (rede) das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha (cabeçalho «Rede» nos arquivos de Brasil, regiões e UFs até 2015). | — | 2007 a 2025 |
| `media_alunos_turma_infantil_total` | `Média de Alunos por Turma / Etapas de Ensino - Educação Infantil - total` / `Média de Alunos por Turma / Etapas de Ensino - Educação Infantil - Total` | número | Média de alunos por turma na etapa «Educação Infantil», recorte «total da etapa», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_infantil_creche` | `Média de Alunos por Turma / Etapas de Ensino - Educação Infantil - Creche` | número | Média de alunos por turma na etapa «Educação Infantil», recorte «creche», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_infantil_pre_escola` | `Média de Alunos por Turma / Etapas de Ensino - Educação Infantil - Pré-Escola` | número | Média de alunos por turma na etapa «Educação Infantil», recorte «pré-escola», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_total` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - Total` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - Total` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - Total` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Total` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Total` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - Total` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «total da etapa», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_anos_iniciais` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - Anos Iniciais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - Anos Iniciais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - Anos Iniciais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Anos Iniciais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Anos Iniciais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - Anos Iniciais` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «anos iniciais», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_anos_finais` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - Anos Finais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - Anos Finais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - Anos Finais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Anos Finais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Anos Finais` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - Anos Finais` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «anos finais», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_1` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 1º Ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 1º Ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 1º Ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 1º Ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 1º Ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 1º Ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «1º ano», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_2` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 1ª série/ 2° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 2° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 2° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 2° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 2° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 2° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «2º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «1ª série/2º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_3` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 2ª série/ 3° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 3° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 3° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 3° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 3° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 3° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «3º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «2ª série/3º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_4` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 3ª série/ 4° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 4° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 4° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 4° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 4° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 4° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «4º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «3ª série/4º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_5` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 4ª série/ 5° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 5° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 5° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 5° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 5° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 5° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «5º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «4ª série/5º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_6` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 5ª série/ 6° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 6° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 6° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 6° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 6° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 6° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «6º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «5ª série/6º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_7` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 6ª série/ 7° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 7° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 7° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 7° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 7° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 7° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «7º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «6ª série/7º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_8` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 7ª série/ 8° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 8° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 8° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 8° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 8° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 8° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «8º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «7ª série/8º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_ano_9` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries - 8ª série/ 9° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Séries/Anos - 9° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Séries/Anos - 9° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - 9° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - 9° ano` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - 9° ano` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «9º ano», no recorte geográfico da linha. Até 2010 a planilha rotula o mesmo ano como «8ª série/9º ano». | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_fundamental_turmas_unificadas` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Turmas Unificadas 1` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Turmas Unificadas 1` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Turmas Unificadas` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Turmas Unificadas` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «turmas unificadas», no recorte geográfico da linha. Turmas unificadas são as que reúnem alunos de mais de uma série ou ano. | alunos por turma | 2007 a 2016 |
| `media_alunos_turma_medio_total` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - Total Médio` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - Total` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Total` | número | Média de alunos por turma na etapa «Ensino Médio», recorte «total da etapa», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_medio_serie_1` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - 1ª série` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - 1ª série` | número | Média de alunos por turma na etapa «Ensino Médio», recorte «1ª série», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_medio_serie_2` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - 2ª série` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - 2ª série` | número | Média de alunos por turma na etapa «Ensino Médio», recorte «2ª série», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_medio_serie_3` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - 3ª série` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - 3ª série` | número | Média de alunos por turma na etapa «Ensino Médio», recorte «3ª série», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_medio_serie_4` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - 4ª série` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - 4ª série` | número | Média de alunos por turma na etapa «Ensino Médio», recorte «4ª série», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `media_alunos_turma_medio_nao_seriado` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - Médio Não-Seriado` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Séries - Não-Seriado` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Não - Seriado` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Não- Seriado` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Médio - Não-Seriado` | número | Média de alunos por turma na etapa «Ensino Médio», recorte «não seriado», no recorte geográfico da linha. | alunos por turma | 2007 a 2025 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2007 a 2025 |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação. | — | 2007 a 2025 |
| `nome_municipio` | `Município` / `Nome Município` / `Nome do Município` | texto | Nome do município, como a planilha publica (cabeçalho «Município», em maiúsculas sem acento, até 2015). | — | 2007 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2007 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Código INEP da escola (8 dígitos). | — | 2007 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Nome da escola, como a planilha publica. | — | 2007 a 2025 |
| `nome_uf` | `Unidade da Federação` | texto | Nome da unidade da federação da linha. | — | 2016 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região ou UF, pelo nome (arquivos de Brasil, regiões e UFs a partir de 2017). | — | 2017 a 2025 |
| `media_alunos_turma_fundamental_turmas_multietapa_correcao_fluxo` | `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental de 8 e 9 anos - Turmas Multietapa, Multi ou Correção de Fluxo` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental 8 e 9 anos - Turmas Multietapa, Multi ou Correção de Fluxo` / `Média de Alunos por Turma / Etapas de Ensino - Ensino Fundamental - Turmas Multietapa, Multi ou Correção de Fluxo` | número | Média de alunos por turma na etapa «Ensino Fundamental», recorte «turmas multietapa, multi ou de correção de fluxo», no recorte geográfico da linha. | alunos por turma | 2017 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/media-alunos-por-turma`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Séries, anos e etapas com rótulos diferentes.** Até 2010 a planilha rotula os anos do ensino fundamental como «1ª série/2º ano», «2ª série/3º ano» e assim por diante; o contrato junta esses cabeçalhos com o ano correspondente (`media_alunos_turma_fundamental_ano_2`...). Os rótulos «Ensino Fundamental 8 e 9 anos», «Ensino Fundamental de 8 e 9 anos» e «Ensino Fundamental» (a partir de 2021) viram as mesmas colunas, e o ensino médio sem o rótulo «Séries» também. As médias de turmas unificadas e de turmas multietapa, multi ou de correção de fluxo ficam em colunas próprias.
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `atu_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, media_alunos_turma_infantil_total
    FROM read_parquet('lake/inep/media-alunos-por-turma/ano=2025/media-alunos-por-turma-atu-2025-brasil-regioes-ufs__atu_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
