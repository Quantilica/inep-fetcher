---
dataset:
  id: taxas-transicao
  fonte: inep
  titulo: Indicadores — Taxas de transição
  resumo: Taxas de promoção, repetência, evasão e migração para a EJA entre dois anos letivos consecutivos, por série e recorte geográfico.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; cada arquivo cobre a transição entre dois anos letivos
  cobertura:
    inicio: '2007'
    fim: '2021'
  unidade: um recorte (Brasil, região ou UF; localização e dependência) numa transição entre dois anos, com a taxa por série e etapa
  granularidade:
    espacial: Brasil, grande região e UF
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 72
  unidades_de_medida:
    taxa_promocao_fundamental_total: '%'
    taxa_promocao_fundamental_anos_iniciais: '%'
    taxa_promocao_fundamental_anos_finais: '%'
    taxa_promocao_fundamental_ano_1: '%'
    taxa_promocao_fundamental_ano_2: '%'
    taxa_promocao_fundamental_ano_3: '%'
    taxa_promocao_fundamental_ano_4: '%'
    taxa_promocao_fundamental_ano_5: '%'
    taxa_promocao_fundamental_ano_6: '%'
    taxa_promocao_fundamental_ano_7: '%'
    taxa_promocao_fundamental_ano_8: '%'
    taxa_promocao_fundamental_ano_9: '%'
    taxa_promocao_medio_total: '%'
    taxa_promocao_medio_serie_1: '%'
    taxa_promocao_medio_serie_2: '%'
    taxa_promocao_medio_serie_3: '%'
    taxa_repetencia_fundamental_total: '%'
    taxa_repetencia_fundamental_anos_iniciais: '%'
    taxa_repetencia_fundamental_anos_finais: '%'
    taxa_repetencia_fundamental_ano_1: '%'
    taxa_repetencia_fundamental_ano_2: '%'
    taxa_repetencia_fundamental_ano_3: '%'
    taxa_repetencia_fundamental_ano_4: '%'
    taxa_repetencia_fundamental_ano_5: '%'
    taxa_repetencia_fundamental_ano_6: '%'
    taxa_repetencia_fundamental_ano_7: '%'
    taxa_repetencia_fundamental_ano_8: '%'
    taxa_repetencia_fundamental_ano_9: '%'
    taxa_repetencia_medio_total: '%'
    taxa_repetencia_medio_serie_1: '%'
    taxa_repetencia_medio_serie_2: '%'
    taxa_repetencia_medio_serie_3: '%'
    taxa_evasao_fundamental_total: '%'
    taxa_evasao_fundamental_anos_iniciais: '%'
    taxa_evasao_fundamental_anos_finais: '%'
    taxa_evasao_fundamental_ano_1: '%'
    taxa_evasao_fundamental_ano_2: '%'
    taxa_evasao_fundamental_ano_3: '%'
    taxa_evasao_fundamental_ano_4: '%'
    taxa_evasao_fundamental_ano_5: '%'
    taxa_evasao_fundamental_ano_6: '%'
    taxa_evasao_fundamental_ano_7: '%'
    taxa_evasao_fundamental_ano_8: '%'
    taxa_evasao_fundamental_ano_9: '%'
    taxa_evasao_medio_total: '%'
    taxa_evasao_medio_serie_1: '%'
    taxa_evasao_medio_serie_2: '%'
    taxa_evasao_medio_serie_3: '%'
    taxa_migracao_eja_fundamental_total: '%'
    taxa_migracao_eja_fundamental_anos_iniciais: '%'
    taxa_migracao_eja_fundamental_anos_finais: '%'
    taxa_migracao_eja_fundamental_ano_1: '%'
    taxa_migracao_eja_fundamental_ano_2: '%'
    taxa_migracao_eja_fundamental_ano_3: '%'
    taxa_migracao_eja_fundamental_ano_4: '%'
    taxa_migracao_eja_fundamental_ano_5: '%'
    taxa_migracao_eja_fundamental_ano_6: '%'
    taxa_migracao_eja_fundamental_ano_7: '%'
    taxa_migracao_eja_fundamental_ano_8: '%'
    taxa_migracao_eja_fundamental_ano_9: '%'
    taxa_migracao_eja_medio_total: '%'
    taxa_migracao_eja_medio_serie_1: '%'
    taxa_migracao_eja_medio_serie_2: '%'
    taxa_migracao_eja_medio_serie_3: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Taxas de transição

## Resumo

Indicador do Inep de fluxo escolar: as taxas de transição entre dois anos consecutivos, calculadas a partir do Censo da Educação Básica, por série e etapa. Cada arquivo cobre um par de anos (por exemplo 2021/2022), e o lake guarda o primeiro ano na partição `ano`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/taxas-transicao` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; cada arquivo cobre a transição entre dois anos letivos |
| Cobertura | 2007 a 2021 |
| Unidade (uma linha) | um recorte (Brasil, região ou UF; localização e dependência) numa transição entre dois anos, com a taxa por série e etapa |
| Granularidade | espacial: Brasil, grande região e UF; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 72 |
| Unidades de medida | `taxa_promocao_fundamental_total`: %; `taxa_promocao_fundamental_anos_iniciais`: %; `taxa_promocao_fundamental_anos_finais`: %; `taxa_promocao_fundamental_ano_1`: %; `taxa_promocao_fundamental_ano_2`: %; `taxa_promocao_fundamental_ano_3`: %; `taxa_promocao_fundamental_ano_4`: %; `taxa_promocao_fundamental_ano_5`: %; `taxa_promocao_fundamental_ano_6`: %; `taxa_promocao_fundamental_ano_7`: %; `taxa_promocao_fundamental_ano_8`: %; `taxa_promocao_fundamental_ano_9`: %; `taxa_promocao_medio_total`: %; `taxa_promocao_medio_serie_1`: %; `taxa_promocao_medio_serie_2`: %; `taxa_promocao_medio_serie_3`: %; `taxa_repetencia_fundamental_total`: %; `taxa_repetencia_fundamental_anos_iniciais`: %; `taxa_repetencia_fundamental_anos_finais`: %; `taxa_repetencia_fundamental_ano_1`: %; `taxa_repetencia_fundamental_ano_2`: %; `taxa_repetencia_fundamental_ano_3`: %; `taxa_repetencia_fundamental_ano_4`: %; `taxa_repetencia_fundamental_ano_5`: %; `taxa_repetencia_fundamental_ano_6`: %; `taxa_repetencia_fundamental_ano_7`: %; `taxa_repetencia_fundamental_ano_8`: %; `taxa_repetencia_fundamental_ano_9`: %; `taxa_repetencia_medio_total`: %; `taxa_repetencia_medio_serie_1`: %; `taxa_repetencia_medio_serie_2`: %; `taxa_repetencia_medio_serie_3`: %; `taxa_evasao_fundamental_total`: %; `taxa_evasao_fundamental_anos_iniciais`: %; `taxa_evasao_fundamental_anos_finais`: %; `taxa_evasao_fundamental_ano_1`: %; `taxa_evasao_fundamental_ano_2`: %; `taxa_evasao_fundamental_ano_3`: %; `taxa_evasao_fundamental_ano_4`: %; `taxa_evasao_fundamental_ano_5`: %; `taxa_evasao_fundamental_ano_6`: %; `taxa_evasao_fundamental_ano_7`: %; `taxa_evasao_fundamental_ano_8`: %; `taxa_evasao_fundamental_ano_9`: %; `taxa_evasao_medio_total`: %; `taxa_evasao_medio_serie_1`: %; `taxa_evasao_medio_serie_2`: %; `taxa_evasao_medio_serie_3`: %; `taxa_migracao_eja_fundamental_total`: %; `taxa_migracao_eja_fundamental_anos_iniciais`: %; `taxa_migracao_eja_fundamental_anos_finais`: %; `taxa_migracao_eja_fundamental_ano_1`: %; `taxa_migracao_eja_fundamental_ano_2`: %; `taxa_migracao_eja_fundamental_ano_3`: %; `taxa_migracao_eja_fundamental_ano_4`: %; `taxa_migracao_eja_fundamental_ano_5`: %; `taxa_migracao_eja_fundamental_ano_6`: %; `taxa_migracao_eja_fundamental_ano_7`: %; `taxa_migracao_eja_fundamental_ano_8`: %; `taxa_migracao_eja_fundamental_ano_9`: %; `taxa_migracao_eja_medio_total`: %; `taxa_migracao_eja_medio_serie_1`: %; `taxa_migracao_eja_medio_serie_2`: %; `taxa_migracao_eja_medio_serie_3`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 30 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/taxa_transicao/tx_transicao_brasil_regioes_ufs_2021_2022.zip`.
- No bruto, cada arquivo se chama `indicadores/taxas-transicao/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Fluxo Escolar - Taxas de Transição, Brasil, Regiões Geográficas e Unidades da Federação", com o par de anos.
- Nota da fonte: a taxa de promoção é a proporção de alunos matriculados na série k no primeiro ano que se matriculam em série superior a k no ano seguinte (a nota completa, com as demais taxas, está na planilha).
- Cada arquivo cobre um par de anos; a coluna `periodo_transicao` traz o par como texto («2007/2008»), e a partição `ano` guarda o primeiro ano.
- As quatro taxas de cada recorte (promoção, repetência, evasão e migração para a EJA) somam 100%; cada coluna é um recorte de etapa e série (`taxa_promocao_fundamental_ano_3`, `taxa_evasao_medio_serie_1`...).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2007 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2008 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2009 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2010 | `taxa_de_transicao_brasil_regioes_ufs_e` (68) |
| 2011 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2012 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2013 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2014 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2015 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2016 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2017 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2018 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2019 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2020 | `tx_transicao_brasil_regioes_ufs` (68) |
| 2021 | `tx_transicao_brasil_regioes_ufs` (68); `tx_transicao_municipios` (71) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `periodo_transicao` | `Ano` | texto | Par de anos consecutivos que a transição cobre, no formato «2007/2008» (ano de origem e ano seguinte). O lake guarda o primeiro ano na partição `ano`. | — | 2007 a 2021 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região ou UF, pelo nome (arquivos de Brasil, regiões e UFs a partir de 2017). | — | 2007 a 2021 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2007 a 2021 |
| `dependencia_administrativa` | `Dependência Administrativa` | texto | Dependência administrativa das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha. | — | 2007 a 2021 |
| `taxa_promocao_fundamental_total` | `Taxa de Promoção - Ensino Fundamental - Total` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_anos_iniciais` | `Taxa de Promoção - Ensino Fundamental - Anos Iniciais` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_anos_finais` | `Taxa de Promoção - Ensino Fundamental - Anos Finais` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_1` | `Taxa de Promoção - Ensino Fundamental - 1º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «1º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_2` | `Taxa de Promoção - Ensino Fundamental - 2º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «2º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_3` | `Taxa de Promoção - Ensino Fundamental - 3º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «3º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_4` | `Taxa de Promoção - Ensino Fundamental - 4º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «4º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_5` | `Taxa de Promoção - Ensino Fundamental - 5º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «5º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_6` | `Taxa de Promoção - Ensino Fundamental - 6º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «6º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_7` | `Taxa de Promoção - Ensino Fundamental - 7º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «7º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_8` | `Taxa de Promoção - Ensino Fundamental - 8º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «8º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_fundamental_ano_9` | `Taxa de Promoção - Ensino Fundamental - 9º Ano` | número | Taxa de promoção na etapa «Ensino Fundamental», recorte «9º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_medio_total` | `Taxa de Promoção - Ensino Médio - Total` | número | Taxa de promoção na etapa «Ensino Médio», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_medio_serie_1` | `Taxa de Promoção - Ensino Médio - 1ª série` | número | Taxa de promoção na etapa «Ensino Médio», recorte «1ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_medio_serie_2` | `Taxa de Promoção - Ensino Médio - 2ª série` | número | Taxa de promoção na etapa «Ensino Médio», recorte «2ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_promocao_medio_serie_3` | `Taxa de Promoção - Ensino Médio - 3ª série` | número | Taxa de promoção na etapa «Ensino Médio», recorte «3ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam em série ou ano superior (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_total` | `Taxa de Repetência - Ensino Fundamental - Total` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_anos_iniciais` | `Taxa de Repetência - Ensino Fundamental - Anos Iniciais` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_anos_finais` | `Taxa de Repetência - Ensino Fundamental - Anos Finais` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_1` | `Taxa de Repetência - Ensino Fundamental - 1º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «1º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_2` | `Taxa de Repetência - Ensino Fundamental - 2º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «2º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_3` | `Taxa de Repetência - Ensino Fundamental - 3º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «3º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_4` | `Taxa de Repetência - Ensino Fundamental - 4º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «4º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_5` | `Taxa de Repetência - Ensino Fundamental - 5º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «5º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_6` | `Taxa de Repetência - Ensino Fundamental - 6º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «6º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_7` | `Taxa de Repetência - Ensino Fundamental - 7º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «7º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_8` | `Taxa de Repetência - Ensino Fundamental - 8º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «8º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_fundamental_ano_9` | `Taxa de Repetência - Ensino Fundamental - 9º Ano` | número | Taxa de repetência na etapa «Ensino Fundamental», recorte «9º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_medio_total` | `Taxa de Repetência - Ensino Médio - Total` | número | Taxa de repetência na etapa «Ensino Médio», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_medio_serie_1` | `Taxa de Repetência - Ensino Médio - 1ª série` | número | Taxa de repetência na etapa «Ensino Médio», recorte «1ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_medio_serie_2` | `Taxa de Repetência - Ensino Médio - 2ª série` | número | Taxa de repetência na etapa «Ensino Médio», recorte «2ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_repetencia_medio_serie_3` | `Taxa de Repetência - Ensino Médio - 3ª série` | número | Taxa de repetência na etapa «Ensino Médio», recorte «3ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na mesma série ou ano (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_total` | `Taxa de Evasão - Ensino Fundamental - Total` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_anos_iniciais` | `Taxa de Evasão - Ensino Fundamental - Anos Iniciais` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_anos_finais` | `Taxa de Evasão - Ensino Fundamental - Anos Finais` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_1` | `Taxa de Evasão - Ensino Fundamental - 1º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «1º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_2` | `Taxa de Evasão - Ensino Fundamental - 2º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «2º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_3` | `Taxa de Evasão - Ensino Fundamental - 3º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «3º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_4` | `Taxa de Evasão - Ensino Fundamental - 4º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «4º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_5` | `Taxa de Evasão - Ensino Fundamental - 5º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «5º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_6` | `Taxa de Evasão - Ensino Fundamental - 6º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «6º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_7` | `Taxa de Evasão - Ensino Fundamental - 7º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «7º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_8` | `Taxa de Evasão - Ensino Fundamental - 8º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «8º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_fundamental_ano_9` | `Taxa de Evasão - Ensino Fundamental - 9º Ano` | número | Taxa de evasão na etapa «Ensino Fundamental», recorte «9º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_medio_total` | `Taxa de Evasão - Ensino Médio - Total` | número | Taxa de evasão na etapa «Ensino Médio», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_medio_serie_1` | `Taxa de Evasão - Ensino Médio - 1ª série` | número | Taxa de evasão na etapa «Ensino Médio», recorte «1ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_medio_serie_2` | `Taxa de Evasão - Ensino Médio - 2ª série` | número | Taxa de evasão na etapa «Ensino Médio», recorte «2ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_evasao_medio_serie_3` | `Taxa de Evasão - Ensino Médio - 3ª série` | número | Taxa de evasão na etapa «Ensino Médio», recorte «3ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que não se matriculam no ano seguinte (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_total` | `Migração para EJA - Ensino Fundamental - Total` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_anos_iniciais` | `Migração para EJA - Ensino Fundamental - Anos Iniciais` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_anos_finais` | `Migração para EJA - Ensino Fundamental - Anos Finais` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_1` | `Migração para EJA - Ensino Fundamental - 1º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «1º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_2` | `Migração para EJA - Ensino Fundamental - 2º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «2º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_3` | `Migração para EJA - Ensino Fundamental - 3º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «3º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_4` | `Migração para EJA - Ensino Fundamental - 4º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «4º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_5` | `Migração para EJA - Ensino Fundamental - 5º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «5º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_6` | `Migração para EJA - Ensino Fundamental - 6º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «6º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_7` | `Migração para EJA - Ensino Fundamental - 7º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «7º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_8` | `Migração para EJA - Ensino Fundamental - 8º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «8º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_fundamental_ano_9` | `Migração para EJA - Ensino Fundamental - 9º Ano` | número | Taxa de migração para a EJA na etapa «Ensino Fundamental», recorte «9º ano»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_medio_total` | `Migração para EJA - Ensino Médio - Total` | número | Taxa de migração para a EJA na etapa «Ensino Médio», recorte «total da etapa»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_medio_serie_1` | `Migração para EJA - Ensino Médio - 1ª série` | número | Taxa de migração para a EJA na etapa «Ensino Médio», recorte «1ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_medio_serie_2` | `Migração para EJA - Ensino Médio - 2ª série` | número | Taxa de migração para a EJA na etapa «Ensino Médio», recorte «2ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `taxa_migracao_eja_medio_serie_3` | `Migração para EJA - Ensino Médio - 3ª série` | número | Taxa de migração para a EJA na etapa «Ensino Médio», recorte «3ª série»: percentual de alunos matriculados no recorte no primeiro ano do par que, no ano seguinte, se matriculam na educação de jovens e adultos (promoção, repetência, evasão e migração para a EJA somam 100%). | % | 2007 a 2021 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2007 a 2021 |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação. | — | 2007 a 2021 |
| `codigo_municipio_ibge` | `Código do município` | texto | Código IBGE (7 dígitos) do município. | — | 2007 a 2021 |
| `nome_municipio` | `Nome do município` | texto | Nome do município, como a planilha publica. | — | 2007 a 2021 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/taxas-transicao`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `tx_transicao_brasil_regioes_ufs_2021_2022.parquet` da edição mais recente do lake (ano 2021):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, taxa_promocao_fundamental_total
    FROM read_parquet('lake/inep/taxas-transicao/ano=2021/taxas-transicao-tx-transicao-brasil-regioes-ufs-2021-2022__tx_transicao_brasil_regioes_ufs_2021_2022.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
