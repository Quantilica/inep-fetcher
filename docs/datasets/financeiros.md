---
dataset:
  id: financeiros
  fonte: inep
  titulo: Indicadores — Financeiros educacionais (investimento público por estudante)
  resumo: Estimativas do investimento público direto em educação por estudante, em valores nominais e reais, por nível de ensino.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; atualizado a cada divulgação do Inep
  cobertura:
    inicio: '2000'
    fim: '2021'
  unidade: um ano, com o investimento público direto por estudante em cada nível de ensino
  granularidade:
    espacial: Brasil
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 63
  unidades_de_medida:
    ano: ano
    duracao_teorica_anos_todos_niveis: anos
    duracao_teorica_anos_educacao_basica: anos
    duracao_teorica_anos_educacao_infantil: anos
    duracao_teorica_anos_fundamental_anos_iniciais: anos
    duracao_teorica_anos_fundamental_anos_finais: anos
    duracao_teorica_anos_ensino_medio: anos
    duracao_teorica_anos_educacao_superior: anos
    percentual_despesa_todos_niveis_total: R$ (ou % nas planilhas de proporção)
    percentual_despesa_todos_niveis_correntes_total: R$ (ou % nas planilhas de proporção)
    percentual_despesa_educacao_basica_total: R$ (ou % nas planilhas de proporção)
    percentual_despesa_educacao_basica_correntes_total: R$ (ou % nas planilhas de proporção)
    percentual_despesa_educacao_superior_total: R$ (ou % nas planilhas de proporção)
    percentual_despesa_educacao_superior_correntes_total: R$ (ou % nas planilhas de proporção)
    percentual_investimento_total_todos_niveis: '%'
    percentual_investimento_total_educacao_basica: '%'
    percentual_investimento_total_educacao_infantil: '%'
    percentual_investimento_total_fundamental_anos_iniciais: '%'
    percentual_investimento_total_fundamental_anos_finais: '%'
    percentual_investimento_total_ensino_medio: '%'
    percentual_investimento_total_educacao_superior: '%'
    investimento_cumulativo_estudante_todos_niveis: R$
    investimento_cumulativo_estudante_educacao_basica: R$
    investimento_cumulativo_estudante_educacao_infantil: R$
    indicador_fundamental_anos_iniciais: R$
    indicador_fundamental_anos_finais: R$
    investimento_cumulativo_estudante_ensino_medio: R$
    investimento_cumulativo_estudante_educacao_superior: R$
    investimento_direto_estudante_todos_niveis: R$
    investimento_direto_estudante_educacao_basica: R$
    investimento_direto_estudante_educacao_infantil: R$
    ? Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Fundamental - De 1ª a 4ª Séries ou Anos Iniciais
    : R$
    ? Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Fundamental - De 5ª a 8ª Séries ou Anos Finais
    : R$
    investimento_direto_estudante_ensino_medio: R$
    investimento_direto_estudante_educacao_superior: R$
    investimento_direto_estudante_todos_niveis: R$
    investimento_direto_estudante_educacao_basica: R$
    investimento_direto_estudante_educacao_infantil: R$
    investimento_direto_estudante_fundamental_anos_iniciais: R$
    investimento_direto_estudante_fundamental_anos_finais: R$
    investimento_direto_estudante_ensino_medio: R$
    investimento_direto_estudante_educacao_superior: R$
    indicador_todos_niveis: R$
    indicador_educacao_basica: R$
    indicador_educacao_infantil: R$
    indicador_ensino_medio: R$
    indicador_educacao_superior: R$
    percentual_despesa_todos_niveis_correntes_pessoal_encargos: R$
    percentual_despesa_todos_niveis_correntes_outras: R$
    percentual_despesa_todos_niveis_capital: R$
    percentual_despesa_educacao_basica_correntes_pessoal_encargos: R$
    percentual_despesa_educacao_basica_correntes_outras: R$
    percentual_despesa_educacao_basica_capital: R$
    percentual_despesa_educacao_superior_correntes_pessoal_encargos: R$
    percentual_despesa_educacao_superior_correntes_outras: R$
    percentual_despesa_educacao_superior_capital: R$
    variacao_investimento_direto_todos_niveis: R$
    variacao_investimento_estudante_todos_niveis: R$
    variacao_investimento_direto_educacao_basica: R$
    variacao_investimento_estudante_educacao_basica: R$
    variacao_investimento_direto_educacao_infantil: R$
    variacao_investimento_estudante_educacao_infantil: R$
    variacao_investimento_direto_fundamental_anos_iniciais: R$
    variacao_investimento_estudante_fundamental_anos_iniciais: R$
    variacao_investimento_direto_fundamental_anos_finais: R$
    variacao_investimento_estudante_fundamental_anos_finais: R$
    variacao_investimento_direto_ensino_medio: R$
    variacao_investimento_estudante_ensino_medio: R$
    variacao_investimento_direto_educacao_superior: R$
    variacao_investimento_estudante_educacao_superior: R$
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Financeiros educacionais (investimento público por estudante)

## Resumo

Indicadores financeiros educacionais do Inep: estimativa do investimento público direto em educação por estudante (anual e cumulativo ao longo da duração teórica), em valores nominais e em valores reais atualizados pelo IPCA, por nível de ensino, e proporção do investimento público total.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/financeiros` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; atualizado a cada divulgação do Inep |
| Cobertura | 2000 a 2021 |
| Unidade (uma linha) | um ano, com o investimento público direto por estudante em cada nível de ensino |
| Granularidade | espacial: Brasil; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 63 |
| Unidades de medida | `ano`: ano; `duracao_teorica_anos_todos_niveis`: anos; `duracao_teorica_anos_educacao_basica`: anos; `duracao_teorica_anos_educacao_infantil`: anos; `duracao_teorica_anos_fundamental_anos_iniciais`: anos; `duracao_teorica_anos_fundamental_anos_finais`: anos; `duracao_teorica_anos_ensino_medio`: anos; `duracao_teorica_anos_educacao_superior`: anos; `percentual_despesa_todos_niveis_total`: R$ (ou % nas planilhas de proporção); `percentual_despesa_todos_niveis_correntes_total`: R$ (ou % nas planilhas de proporção); `percentual_despesa_educacao_basica_total`: R$ (ou % nas planilhas de proporção); `percentual_despesa_educacao_basica_correntes_total`: R$ (ou % nas planilhas de proporção); `percentual_despesa_educacao_superior_total`: R$ (ou % nas planilhas de proporção); `percentual_despesa_educacao_superior_correntes_total`: R$ (ou % nas planilhas de proporção); `percentual_investimento_total_todos_niveis`: %; `percentual_investimento_total_educacao_basica`: %; `percentual_investimento_total_educacao_infantil`: %; `percentual_investimento_total_fundamental_anos_iniciais`: %; `percentual_investimento_total_fundamental_anos_finais`: %; `percentual_investimento_total_ensino_medio`: %; `percentual_investimento_total_educacao_superior`: %; `investimento_cumulativo_estudante_todos_niveis`: R$; `investimento_cumulativo_estudante_educacao_basica`: R$; `investimento_cumulativo_estudante_educacao_infantil`: R$; `indicador_fundamental_anos_iniciais`: R$; `indicador_fundamental_anos_finais`: R$; `investimento_cumulativo_estudante_ensino_medio`: R$; `investimento_cumulativo_estudante_educacao_superior`: R$; `investimento_direto_estudante_todos_niveis`: R$; `investimento_direto_estudante_educacao_basica`: R$; `investimento_direto_estudante_educacao_infantil`: R$; `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Fundamental - De 1ª a 4ª Séries ou Anos Iniciais`: R$; `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Fundamental - De 5ª a 8ª Séries ou Anos Finais`: R$; `investimento_direto_estudante_ensino_medio`: R$; `investimento_direto_estudante_educacao_superior`: R$; `investimento_direto_estudante_fundamental_anos_iniciais`: R$; `investimento_direto_estudante_fundamental_anos_finais`: R$; `indicador_todos_niveis`: R$; `indicador_educacao_basica`: R$; `indicador_educacao_infantil`: R$; `indicador_ensino_medio`: R$; `indicador_educacao_superior`: R$; `percentual_despesa_todos_niveis_correntes_pessoal_encargos`: R$; `percentual_despesa_todos_niveis_correntes_outras`: R$; `percentual_despesa_todos_niveis_capital`: R$; `percentual_despesa_educacao_basica_correntes_pessoal_encargos`: R$; `percentual_despesa_educacao_basica_correntes_outras`: R$; `percentual_despesa_educacao_basica_capital`: R$; `percentual_despesa_educacao_superior_correntes_pessoal_encargos`: R$; `percentual_despesa_educacao_superior_correntes_outras`: R$; `percentual_despesa_educacao_superior_capital`: R$; `variacao_investimento_direto_todos_niveis`: R$; `variacao_investimento_estudante_todos_niveis`: R$; `variacao_investimento_direto_educacao_basica`: R$; `variacao_investimento_estudante_educacao_basica`: R$; `variacao_investimento_direto_educacao_infantil`: R$; `variacao_investimento_estudante_educacao_infantil`: R$; `variacao_investimento_direto_fundamental_anos_iniciais`: R$; `variacao_investimento_estudante_fundamental_anos_iniciais`: R$; `variacao_investimento_direto_fundamental_anos_finais`: R$; `variacao_investimento_estudante_fundamental_anos_finais`: R$; `variacao_investimento_direto_ensino_medio`: R$; `variacao_investimento_estudante_ensino_medio`: R$; `variacao_investimento_direto_educacao_superior`: R$; `variacao_investimento_estudante_educacao_superior`: R$ |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 10 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/investimentos_publicos_em_educacao/indicadores_financeiros_educacionais/Investimento_estudante_valor_nominal.zip`.
- No bruto, cada arquivo se chama `indicadores/financeiros/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Dez planilhas (uma por tabela da fonte): investimento por estudante em valor nominal, em valor real e cumulativo ao longo da duração teórica dos estudos (valores atualizados para 2021 pelo IPCA); investimento em proporção do PIB (direto, total e per capita); investimento total por nível; proporção por natureza de despesa e por nível de ensino; e variação do investimento.
- Colunas por nível de ensino: todos os níveis, educação básica, educação infantil, ensino fundamental (anos iniciais e finais), ensino médio e educação superior.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | 10 arquivos, de 8 a 16 colunas |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência da estimativa (2000 a 2021). | — | — |
| `duracao_teorica_anos_todos_niveis` | `Duração Teórica do Ensino (anos) - Todos os Níveis de Ensino` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: todos os níveis de ensino. | anos | — |
| `duracao_teorica_anos_educacao_basica` | `Duração Teórica do Ensino (anos) - Níveis de Ensino - Educação Básica` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: educação básica. | anos | — |
| `duracao_teorica_anos_educacao_infantil` | `Duração Teórica do Ensino (anos) - Níveis de Ensino - Educação Infantil` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: educação infantil. | anos | — |
| `duracao_teorica_anos_fundamental_anos_iniciais` | `Duração Teórica do Ensino (anos) - Níveis de Ensino - Ensino Fundamental - De 1ª a 4ª Séries ou Anos Iniciais` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: ensino fundamental, anos iniciais (1ª a 4ª série ou 1º ao 5º ano). | anos | — |
| `duracao_teorica_anos_fundamental_anos_finais` | `Duração Teórica do Ensino (anos) - Níveis de Ensino - Ensino Fundamental - De 5ª a 8ª Séries ou Anos Finais` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: ensino fundamental, anos finais (5ª a 8ª série ou 6º ao 9º ano). | anos | — |
| `duracao_teorica_anos_ensino_medio` | `Duração Teórica do Ensino (anos) - Níveis de Ensino - Ensino Médio` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: ensino médio. | anos | — |
| `duracao_teorica_anos_educacao_superior` | `Duração Teórica do Ensino (anos) - Níveis de Ensino - Educação Superior` | inteiro | Duração teórica dos estudos, em anos, usada no cálculo do investimento cumulativo por estudante: educação superior. | anos | — |
| `investimento_cumulativo_estudante_todos_niveis` | `Investimento Público Direto Cumulativo por Estudante R$1,00 - Todos os Níveis de Ensino` | número | Estimativa do investimento público direto em educação por estudante, cumulativo ao longo da duração teórica dos estudos, em reais de 2021 atualizados pelo IPCA: todos os níveis de ensino. | R$ | — |
| `investimento_cumulativo_estudante_educacao_basica` | `Investimento Público Direto Cumulativo por Estudante R$1,00 - Níveis de Ensino - Educação Básica` | número | Estimativa do investimento público direto em educação por estudante, cumulativo ao longo da duração teórica dos estudos, em reais de 2021 atualizados pelo IPCA: educação básica. | R$ | — |
| `investimento_cumulativo_estudante_educacao_infantil` | `Investimento Público Direto Cumulativo por Estudante R$1,00 - Níveis de Ensino - Educação Infantil` | número | Estimativa do investimento público direto em educação por estudante, cumulativo ao longo da duração teórica dos estudos, em reais de 2021 atualizados pelo IPCA: educação infantil. | R$ | — |
| `indicador_fundamental_anos_iniciais` | `Níveis de Ensino - Ensino Fundamental - De 1ª a 4ª Séries ou Anos Iniciais` | número | Valor do indicador da tabela de origem para ensino fundamental, anos iniciais (1ª a 4ª série ou 1º ao 5º ano); o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`); nos anos iniciais e finais do fundamental, o arquivo `investimento_estudante_duracao_teorica` usa a mesma coluna para o investimento direto cumulativo por estudante, em reais. | — | — |
| `indicador_fundamental_anos_finais` | `Níveis de Ensino - Ensino Fundamental - De 5ª a 8ª Séries ou Anos Finais` | número | Valor do indicador da tabela de origem para ensino fundamental, anos finais (5ª a 8ª série ou 6º ao 9º ano); o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`); nos anos iniciais e finais do fundamental, o arquivo `investimento_estudante_duracao_teorica` usa a mesma coluna para o investimento direto cumulativo por estudante, em reais. | — | — |
| `investimento_cumulativo_estudante_ensino_medio` | `Investimento Público Direto Cumulativo por Estudante R$1,00 - Níveis de Ensino - Ensino Médio` | número | Estimativa do investimento público direto em educação por estudante, cumulativo ao longo da duração teórica dos estudos, em reais de 2021 atualizados pelo IPCA: ensino médio. | R$ | — |
| `investimento_cumulativo_estudante_educacao_superior` | `Investimento Público Direto Cumulativo por Estudante R$1,00 - Níveis de Ensino - Educação Superior` | número | Estimativa do investimento público direto em educação por estudante, cumulativo ao longo da duração teórica dos estudos, em reais de 2021 atualizados pelo IPCA: educação superior. | R$ | — |
| `investimento_direto_estudante_todos_niveis` | `Investimento Público Direto por Estudante (R$1,00) - Todos os Níveis de Ensino` / `Investimento Público Direto por Estudante R$1,00 - Todos os Níveis de Ensino` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para todos os níveis de ensino. A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `investimento_direto_estudante_educacao_basica` | `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Educação Básica` / `Investimento Público Direto por Estudante R$1,00 - Níveis de Ensino - Educação Básica` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para educação básica. A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `investimento_direto_estudante_educacao_infantil` | `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Educação Infantil` / `Investimento Público Direto por Estudante R$1,00 - Níveis de Ensino - Educação Infantil` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para educação infantil. A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `investimento_direto_estudante_fundamental_anos_iniciais` | `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Fundamental - De 1ª a 4ª Séries ou Anos Iniciais` / `Investimento Público Direto por Estudante R$1,00 - Níveis de Ensino - Ensino Fundamental - Anos Iniciais` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para ensino fundamental, anos iniciais (1ª a 4ª série ou 1º ao 5º ano). A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `investimento_direto_estudante_fundamental_anos_finais` | `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Fundamental - De 5ª a 8ª Séries ou Anos Finais` / `Investimento Público Direto por Estudante R$1,00 - Níveis de Ensino - Ensino Fundamental - Anos Finais` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para ensino fundamental, anos finais (5ª a 8ª série ou 6º ao 9º ano). A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `investimento_direto_estudante_ensino_medio` | `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Ensino Médio` / `Investimento Público Direto por Estudante R$1,00 - Níveis de Ensino - Ensino Médio` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para ensino médio. A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `investimento_direto_estudante_educacao_superior` | `Investimento Público Direto por Estudante (R$1,00) - Níveis de Ensino - Educação Superior` / `Investimento Público Direto por Estudante R$1,00 - Níveis de Ensino - Educação Superior` | número | Estimativa do investimento público direto em educação por estudante no ano, em reais, para educação superior. A coluna reúne duas tabelas da fonte, em valores nominais e em valores reais atualizados para 2021 pelo IPCA; a tabela de origem é a do arquivo do lake (`investimento_estudante_valor_nominal` ou `investimento_estudante_valor_real`). | R$ | — |
| `indicador_todos_niveis` | `Todos os Níveis de Ensino` | número | Valor do indicador da tabela de origem para todos os níveis de ensino; o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`). | — | — |
| `indicador_educacao_basica` | `Níveis de Ensino - Educação Básica` | número | Valor do indicador da tabela de origem para educação básica; o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`). | — | — |
| `indicador_educacao_infantil` | `Níveis de Ensino - Educação Infantil` | número | Valor do indicador da tabela de origem para educação infantil; o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`). | — | — |
| `indicador_ensino_medio` | `Níveis de Ensino - Ensino Médio` | número | Valor do indicador da tabela de origem para ensino médio; o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`). | — | — |
| `indicador_educacao_superior` | `Níveis de Ensino - Educação Superior` | número | Valor do indicador da tabela de origem para educação superior; o indicador depende do arquivo do lake: percentual do investimento público direto em relação ao PIB (`investimento_pib_direto`), percentual do investimento público total em relação ao PIB (`investimento_pib_total`), percentual do investimento direto por estudante em relação ao PIB per capita (`investimento_pib_per_capita`) ou percentual do investimento total em relação ao gasto público social (`investimento_total_gps_nivel`). | — | — |
| `percentual_despesa_todos_niveis_total` | `Todos os Níveis de Ensino - Total` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «todos os níveis de ensino»: total. | % | — |
| `percentual_despesa_todos_niveis_correntes_total` | `Todos os Níveis de Ensino - Despesas Correntes - Total` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «todos os níveis de ensino»: despesas correntes (total). | % | — |
| `percentual_despesa_todos_niveis_correntes_pessoal_encargos` | `Todos os Níveis de Ensino - Despesas Correntes - Pessoal Ativo e Encargos Sociais` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «todos os níveis de ensino»: despesas correntes com pessoal ativo e encargos sociais. | % | — |
| `percentual_despesa_todos_niveis_correntes_outras` | `Todos os Níveis de Ensino - Despesas Correntes - Outras Despesas Correntes` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «todos os níveis de ensino»: outras despesas correntes. | % | — |
| `percentual_despesa_todos_niveis_capital` | `Todos os Níveis de Ensino - Despesas de Capital` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «todos os níveis de ensino»: despesas de capital. | % | — |
| `percentual_despesa_educacao_basica_total` | `Educação Básica - Total` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação básica»: total. | % | — |
| `percentual_despesa_educacao_basica_correntes_total` | `Educação Básica - Despesas Correntes - Total` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação básica»: despesas correntes (total). | % | — |
| `percentual_despesa_educacao_basica_correntes_pessoal_encargos` | `Educação Básica - Despesas Correntes - Pessoal Ativo e Encargos Sociais` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação básica»: despesas correntes com pessoal ativo e encargos sociais. | % | — |
| `percentual_despesa_educacao_basica_correntes_outras` | `Educação Básica - Despesas Correntes - Outras Despesas Correntes` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação básica»: outras despesas correntes. | % | — |
| `percentual_despesa_educacao_basica_capital` | `Educação Básica - Despesas de Capital` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação básica»: despesas de capital. | % | — |
| `percentual_despesa_educacao_superior_total` | `Educação Superior - Total` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação superior»: total. | % | — |
| `percentual_despesa_educacao_superior_correntes_total` | `Educação Superior - Despesas Correntes - Total` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação superior»: despesas correntes (total). | % | — |
| `percentual_despesa_educacao_superior_correntes_pessoal_encargos` | `Educação Superior - Despesas Correntes - Pessoal Ativo e Encargos Sociais` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação superior»: despesas correntes com pessoal ativo e encargos sociais. | % | — |
| `percentual_despesa_educacao_superior_correntes_outras` | `Educação Superior - Despesas Correntes - Outras Despesas Correntes` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação superior»: outras despesas correntes. | % | — |
| `percentual_despesa_educacao_superior_capital` | `Educação Superior - Despesas de Capital` | número | Proporção do investimento público direto em educação, por natureza de despesa, em % do total do grupo «educação superior»: despesas de capital. | % | — |
| `percentual_investimento_total_todos_niveis` | `Proporção do Investimento Público Total (%) - Todos os Níveis de Ensino` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: todos os níveis de ensino. | % | — |
| `percentual_investimento_total_educacao_basica` | `Proporção do Investimento Público Total (%) - Níveis de Ensino - Educação Básica` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: educação básica. | % | — |
| `percentual_investimento_total_educacao_infantil` | `Proporção do Investimento Público Total (%) - Níveis de Ensino - Educação Infantil` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: educação infantil. | % | — |
| `percentual_investimento_total_fundamental_anos_iniciais` | `Proporção do Investimento Público Total (%) - Níveis de Ensino - Ensino Fundamental - De 1ª a 4ª Séries ou Anos Iniciais` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: ensino fundamental, anos iniciais (1ª a 4ª série ou 1º ao 5º ano). | % | — |
| `percentual_investimento_total_fundamental_anos_finais` | `Proporção do Investimento Público Total (%) - Níveis de Ensino - Ensino Fundamental - De 5ª a 8ª Séries ou Anos Finais` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: ensino fundamental, anos finais (5ª a 8ª série ou 6º ao 9º ano). | % | — |
| `percentual_investimento_total_ensino_medio` | `Proporção do Investimento Público Total (%) - Níveis de Ensino - Ensino Médio` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: ensino médio. | % | — |
| `percentual_investimento_total_educacao_superior` | `Proporção do Investimento Público Total (%) - Níveis de Ensino - Educação Superior` | número | Proporção do investimento público total em educação que cabe a este nível de ensino, em % do total: educação superior. | % | — |
| `variacao_investimento_direto_todos_niveis` | `Todos os Níveis de Ensino - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: todos os níveis de ensino. | % | — |
| `variacao_investimento_estudante_todos_niveis` | `Todos os Níveis de Ensino - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: todos os níveis de ensino. | % | — |
| `variacao_investimento_direto_educacao_basica` | `Educação Básica - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: educação básica. | % | — |
| `variacao_investimento_estudante_educacao_basica` | `Educação Básica - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: educação básica. | % | — |
| `variacao_investimento_direto_educacao_infantil` | `Educação Infantil - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: educação infantil. | % | — |
| `variacao_investimento_estudante_educacao_infantil` | `Educação Infantil - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: educação infantil. | % | — |
| `variacao_investimento_direto_fundamental_anos_iniciais` | `Ensino Fundamental - De 1ª a 4ª séries ou anos iniciais - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: ensino fundamental, anos iniciais (1ª a 4ª série ou 1º ao 5º ano). | % | — |
| `variacao_investimento_estudante_fundamental_anos_iniciais` | `Ensino Fundamental - De 1ª a 4ª séries ou anos iniciais - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: ensino fundamental, anos iniciais (1ª a 4ª série ou 1º ao 5º ano). | % | — |
| `variacao_investimento_direto_fundamental_anos_finais` | `Ensino Fundamental - De 5ª a 8ª séries ou anos iniciais - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: ensino fundamental, anos finais (5ª a 8ª série ou 6º ao 9º ano). | % | — |
| `variacao_investimento_estudante_fundamental_anos_finais` | `Ensino Fundamental - De 5ª a 8ª séries ou anos iniciais - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: ensino fundamental, anos finais (5ª a 8ª série ou 6º ao 9º ano). | % | — |
| `variacao_investimento_direto_ensino_medio` | `Ensino Médio - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: ensino médio. | % | — |
| `variacao_investimento_estudante_ensino_medio` | `Ensino Médio - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: ensino médio. | % | — |
| `variacao_investimento_direto_educacao_superior` | `Educação Superior - ∆% Investimento Direto` | número | Variação percentual anual do investimento público direto em educação: educação superior. | % | — |
| `variacao_investimento_estudante_educacao_superior` | `Educação Superior - ∆% Investimento por Estudante` | número | Variação percentual anual do investimento público direto em educação por estudante: educação superior. | % | — |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/financeiros`, sem partição
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente (por exemplo, `Investimento Público Direto por Estudante (R$1,00)` e `R$1,00`, e o rótulo «De 1ª a 4ª séries ou anos iniciais» ou «Anos Iniciais»). Na planilha de variação, o rótulo «De 5ª a 8ª séries ou anos iniciais» é erro da fonte e vale para os anos finais; o contrato o trata como anos finais.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas compartilhadas entre tabelas.** O contrato casa o cabeçalho pelo texto, e algumas tabelas da fonte repetem o mesmo cabeçalho para medidas diferentes: as quatro tabelas de percentual (investimento direto e total em relação ao PIB, investimento por estudante em relação ao PIB per capita e investimento total em relação ao gasto público social) trazem só o nível de ensino no cabeçalho e alimentam as mesmas sete colunas `indicador_*`; as tabelas de valor nominal e de valor real do investimento por estudante alimentam as mesmas sete colunas `investimento_direto_estudante_*`. O arquivo do lake (`investimento_pib_direto`, `investimento_pib_total`, `investimento_pib_per_capita`, `investimento_total_gps_nivel`, `investimento_estudante_valor_nominal`, `investimento_estudante_valor_real`) diz qual é a medida, e nunca se empilham esses arquivos sem guardar o nome do arquivo de origem. As colunas `indicador_fundamental_anos_iniciais` e `indicador_fundamental_anos_finais` também aparecem no arquivo de duração teórica, com o investimento direto cumulativo por estudante em reais.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `investimento_estudante_duracao_teorica.parquet` da edição mais recente do lake (sem partição de ano):

```python
import duckdb

duckdb.sql("""
    SELECT duracao_teorica_anos_todos_niveis, duracao_teorica_anos_educacao_basica
    FROM read_parquet('lake/inep/financeiros/indicadores-financeiros-educacionais-investimento-estudante-duracao-teorica__investimento_estudante_duracao_teorica.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
