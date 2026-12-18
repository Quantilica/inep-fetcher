---
dataset:
  id: taxas-distorcao-idade-serie
  fonte: inep
  titulo: Indicadores — Taxas de distorção idade-série
  resumo: Taxa de distorção idade-série por série e etapa, por recorte geográfico, localização e dependência administrativa.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2006'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola; localização e dependência) numa edição, com a taxa de distorção por série e etapa
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 28
  unidades_de_medida:
    taxa_distorcao_idade_serie_fundamental_total: '%'
    taxa_distorcao_idade_serie_fundamental_anos_iniciais: '%'
    taxa_distorcao_idade_serie_fundamental_anos_finais: '%'
    taxa_distorcao_idade_serie_fundamental_ano_1: '%'
    taxa_distorcao_idade_serie_fundamental_ano_2: '%'
    taxa_distorcao_idade_serie_fundamental_ano_3: '%'
    taxa_distorcao_idade_serie_fundamental_ano_4: '%'
    taxa_distorcao_idade_serie_fundamental_ano_5: '%'
    taxa_distorcao_idade_serie_fundamental_ano_6: '%'
    taxa_distorcao_idade_serie_fundamental_ano_7: '%'
    taxa_distorcao_idade_serie_fundamental_ano_8: '%'
    taxa_distorcao_idade_serie_fundamental_ano_9: '%'
    taxa_distorcao_idade_serie_medio_total: '%'
    taxa_distorcao_idade_serie_medio_serie_1: '%'
    taxa_distorcao_idade_serie_medio_serie_2: '%'
    taxa_distorcao_idade_serie_medio_serie_3: '%'
    taxa_distorcao_idade_serie_medio_serie_4: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Taxas de distorção idade-série

## Resumo

Indicador do Inep com a taxa de distorção idade-série, calculada a partir do Censo da Educação Básica, por série e etapa de ensino. As planilhas trazem a taxa por recorte geográfico, localização e dependência administrativa.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/taxas-distorcao-idade-serie` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2006 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola; localização e dependência) numa edição, com a taxa de distorção por série e etapa |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 28 |
| Unidades de medida | `taxa_distorcao_idade_serie_fundamental_total`: %; `taxa_distorcao_idade_serie_fundamental_anos_iniciais`: %; `taxa_distorcao_idade_serie_fundamental_anos_finais`: %; `taxa_distorcao_idade_serie_fundamental_ano_1`: %; `taxa_distorcao_idade_serie_fundamental_ano_2`: %; `taxa_distorcao_idade_serie_fundamental_ano_3`: %; `taxa_distorcao_idade_serie_fundamental_ano_4`: %; `taxa_distorcao_idade_serie_fundamental_ano_5`: %; `taxa_distorcao_idade_serie_fundamental_ano_6`: %; `taxa_distorcao_idade_serie_fundamental_ano_7`: %; `taxa_distorcao_idade_serie_fundamental_ano_8`: %; `taxa_distorcao_idade_serie_fundamental_ano_9`: %; `taxa_distorcao_idade_serie_medio_total`: %; `taxa_distorcao_idade_serie_medio_serie_1`: %; `taxa_distorcao_idade_serie_medio_serie_2`: %; `taxa_distorcao_idade_serie_medio_serie_3`: %; `taxa_distorcao_idade_serie_medio_serie_4`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 59 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/TDI_2025_BRASIL_REGIOES_UFS.zip`.
- No bruto, cada arquivo se chama `indicadores/taxas-distorcao-idade-serie/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Taxa de Distorção Idade-Série".
- A fonte não traz a definição da taxa nas planilhas; ela está na nota técnica do Inep. Em resumo, a taxa de distorção idade-série é o percentual de alunos com idade superior à recomendada para a série ou o ano em que estão matriculados (dois anos ou mais de atraso).
- Cada coluna de taxa é um recorte de etapa e série (`taxa_distorcao_idade_serie_fundamental_ano_3`, `taxa_distorcao_idade_serie_medio_serie_1`...); as linhas são recortes geográficos, de localização e de rede.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2006 | `tdi06_br_reg` (20); `tdi06_uf` (21) |
| 2007 | `tdi_brasil` (19); `tdi_regio` (20); `tdi_ufs` (21) |
| 2008 | `tdi_brasil` (19); `tdi_regies` (20); `tdi_ufs` (21) |
| 2009 | `dados_tdi_brasil` (19); `dados_tdi_regies` (20); `dados_tdi_uf` (21) |
| 2010 | `dados_tdi_brasil` (20); `dados_tdi_regies` (20); `dados_tdi_uf` (21) |
| 2011 | `tdi_brasil` (20); `tdi_regioes` (20); `tdi_ufs` (21) |
| 2012 | `tdi_brasil` (20); `tdi_regioes` (20); `tdi_ufs` (21) |
| 2013 | `tdi_brasil` (20); `tdi_regies` (20); `tdi_uf` (21) |
| 2014 | `tdi_brasil` (20); `tdi_regies` (20); `tdi_uf` (21) |
| 2015 | `tdi_brasil` (20); `tdi_regioes` (20); `tdi_ufs` (22) |
| 2016 | `tdi_brasil` (20); `tdi_regioes` (20); `tdi_ufs` (21) |
| 2017 | `tdi_brasil_regioes_ufs` (20) |
| 2018 | `tdi_brasil_regioes_ufs` (20) |
| 2019 | `tdi_brasil_regioes_ufs` (20) |
| 2020 | `tdi_brasil_regioes_ufs` (20) |
| 2021 | `tdi_brasil_regioes_ufs` (20) |
| 2022 | `tdi_brasil_regioes_ufs` (20) |
| 2023 | `tdi_brasil_regioes_ufs` (20) |
| 2024 | `tdi_brasil_regioes_ufs` (20) |
| 2025 | `tdi_brasil_regioes_ufs` (20); `tdi_escolas` (25); `tdi_municipios` (23) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano do Censo da Educação Básica a que se refere a taxa; é igual à partição `ano` do lake. | — | — |
| `unidade_geografica` | `Brasil e Regiões` / `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil ou grande região, pelo nome (planilha de Brasil e regiões de 2006). | — | 2006 a 2025 |
| `dependencia_administrativa` | `Dep. Adm.` / `Rede` / `Dependência Administrativa` | texto | Dependência administrativa das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha. | — | 2006 a 2025 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_total` | `Taxa de Distorção Idade-Série - Ensino Fundamental - Total Fundamental` / `Taxa de Distorção Idade-Série no Ensino Fundamental - Total Fundamental` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - Total Fundamental` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - Fundamental` / `Ensino Fundamental de 8 e 9 anos - Total` / `Ensino Fundamental - Total` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «total da etapa»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_anos_iniciais` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 1ª a 4ª Série - 1º ao 5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 1ª a 4ª Série/1º ao 5º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 1ª a 4ª Série/1º ao 5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1ª a 4ª Série - 1º ao 5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1ª a 4ª Série/1º ao 5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1º ao 5º Ano` / `Ensino Fundamental de 8 e 9 anos - Anos Iniciais` / `Ensino Fundamental - Anos Iniciais` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_anos_finais` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 5ª a 8ª Série - 6º ao 9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 5ª a 8ª Série/6º ao 9º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 5ª a 8ª Série/6º ao 9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 5ª a 8ª Série - 6º ao 9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 5ª a 8ª Série/6º ao 9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 6º ao 9º Ano` / `Ensino Fundamental de 8 e 9 anos - Anos Finais` / `Ensino Fundamental - Anos Finais` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_1` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 1º ANO` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 1º ANO` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1º ANO` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1º Ano Ensino Fundamental` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1º Ano` / `Ensino Fundamental de 8 e 9 anos - 1º Ano` / `Ensino Fundamental - 1º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «1º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_2` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 1ª Série/ - 2º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 1ª Série/2º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 1ª Série/2º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1ª Série/ - 2º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 1ª Série/2º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 2º Ano` / `Ensino Fundamental de 8 e 9 anos - 2º Ano` / `Ensino Fundamental - 2º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «2º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_3` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 2ª Série/ - 3º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 2ª Série/3º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 2ª Série/3º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 2ª Série/ - 3º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 2ª Série/3º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 3º Ano` / `Ensino Fundamental de 8 e 9 anos - 3º Ano` / `Ensino Fundamental - 3º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «3º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_4` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 3ª Série/ - 4º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 3ª Série/4º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 3ª Série/4º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 3ª Série/ - 4º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 3ª Série/4º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 4º Ano` / `Ensino Fundamental de 8 e 9 anos - 4º Ano` / `Ensino Fundamental - 4º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «4º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_5` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 4ª Série/ - 5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 4ª Série/5º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 4ª Série/5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 4ª Série/ - 5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 4ª Série/5º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 5º Ano` / `Ensino Fundamental de 8 e 9 anos - 5º Ano` / `Ensino Fundamental - 5º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «5º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_6` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 5ª Série/ - 6º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 5ª Série/6º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 5ª Série/6º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 5ª Série/ - 6º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 5ª Série/6º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 6º Ano` / `Ensino Fundamental de 8 e 9 anos - 6º Ano` / `Ensino Fundamental - 6º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «6º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_7` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 6ª Série/ - 7º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 6ª Série/7º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 6ª Série/7º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 6ª Série/ - 7º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 6ª Série/7º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 7º Ano` / `Ensino Fundamental de 8 e 9 anos - 7º Ano` / `Ensino Fundamental - 7º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «7º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_8` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 7ª Série/ - 8º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 7ª Série/8º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 7ª Série/8º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 7ª Série/ - 8º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 7ª Série/8º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 8º Ano` / `Ensino Fundamental de 8 e 9 anos - 8º Ano` / `Ensino Fundamental - 8º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «8º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_fundamental_ano_9` | `Taxa de Distorção Idade-Série - Ensino Fundamental - 8ª Série/ - 9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental - 8ª Série/9º Ano` / `Taxa de Distorção Idade-Série no Ensino Fundamental - 8ª Série/9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 8ª Série/ - 9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 8ª Série/9º Ano` / `Taxa de Distorção Idade-Série - Ensino Fundamental de 8 e 9 anos - 9º Ano` / `Ensino Fundamental de 8 e 9 anos - 9º Ano` / `Ensino Fundamental - 9º Ano` | número | Taxa de distorção idade-série na etapa «Ensino Fundamental», recorte «9º ano»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_medio_total` | `Taxa de Distorção Idade-Série - Ensino Médio - Total Médio` / `Ensino Médio - Total` | número | Taxa de distorção idade-série na etapa «Ensino Médio», recorte «total da etapa»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_medio_serie_1` | `Taxa de Distorção Idade-Série - Ensino Médio - 1ª Série` / `Taxa de Distorção Idade-Série - Ensino Médio - 1ª Série Médio` / `Ensino Médio - 1ª Série` | número | Taxa de distorção idade-série na etapa «Ensino Médio», recorte «1ª série»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_medio_serie_2` | `Taxa de Distorção Idade-Série - Ensino Médio - 2ª Série` / `Taxa de Distorção Idade-Série - Ensino Médio - 2ª Série Médio` / `Ensino Médio - 2ª Série` | número | Taxa de distorção idade-série na etapa «Ensino Médio», recorte «2ª série»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_medio_serie_3` | `Taxa de Distorção Idade-Série - Ensino Médio - 3ª Série` / `Taxa de Distorção Idade-Série - Ensino Médio - 3ª Série Médio` / `Ensino Médio - 3ª Série` | número | Taxa de distorção idade-série na etapa «Ensino Médio», recorte «3ª série»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `taxa_distorcao_idade_serie_medio_serie_4` | `Taxa de Distorção Idade-Série - Ensino Médio - 4ª Série` / `Taxa de Distorção Idade-Série - Ensino Médio - 4ª Série Médio` / `Ensino Médio - 4ª Série` | número | Taxa de distorção idade-série na etapa «Ensino Médio», recorte «4ª série»: percentual de alunos do recorte com idade superior à recomendada para a série ou ano em que estão matriculados (distorção idade-série). | % | 2006 a 2025 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2006 a 2025 |
| `sigla_uf` | `UF` / `Sigla da UF` | texto | Sigla da unidade da federação. | — | 2006 a 2025 |
| `codigo_municipio_ibge` | `Código Município` / `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2006 a 2025 |
| `nome_municipio` | `Município` / `Nome do Município` | texto | Nome do município, como a planilha publica (em maiúsculas sem acento em parte das edições). | — | 2006 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Nome da escola, como a planilha publica. | — | 2007 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Código INEP da escola (8 dígitos). | — | 2007 a 2025 |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2010 a 2016 |
| `codigo_uf` | `Código da UF` | texto | Código IBGE (2 dígitos) da unidade da federação, nas planilhas de Brasil, regiões e UFs de 2015. | — | 2015 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/taxas-distorcao-idade-serie`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Séries, anos e etapas com rótulos diferentes.** Até 2010 a planilha rotula os anos do ensino fundamental como «1ª série/2º ano», «2ª série/3º ano» e assim por diante, e as etapas como «1ª a 4ª série/1º ao 5º ano» e «5ª a 8ª série/6º ao 9º ano»; de 2011 a 2014 aparecem «1º ao 5º Ano» e «6º ao 9º Ano»; de 2015 em diante, «Anos Iniciais» e «Anos Finais». O contrato junta cada par de rótulos que descreve o mesmo recorte numa só coluna (`taxa_distorcao_idade_serie_fundamental_ano_2` recebe «1ª série/2º ano» e «2º Ano»; `taxa_distorcao_idade_serie_fundamental_anos_iniciais` recebe os três rótulos do 1º ao 5º ano), e «Total Fundamental», «Fundamental» e «Total» viram o total da etapa. Os recortes que a fonte não calcula numa edição ficam nulos.
- **Colunas geográficas de eras diferentes.** «Brasil e Regiões» (2006), «Abrangência» (até 2016) e «Unidade Geográfica» (a partir de 2017) são rótulos do recorte geográfico; `unidade_geografica` reúne «Brasil e Regiões» e «Unidade Geográfica», e `abrangencia` guarda a coluna de mesmo nome. «Rede», «Dep. Adm.» e «Dependência Administrativa» alimentam `dependencia_administrativa`, e «UF» e «Sigla da UF», `sigla_uf`.
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `tdi_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, taxa_distorcao_idade_serie_fundamental_total
    FROM read_parquet('lake/inep/taxas-distorcao-idade-serie/ano=2025/taxas-distorcao-idade-serie-tdi-2025-brasil-regioes-ufs__tdi_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
