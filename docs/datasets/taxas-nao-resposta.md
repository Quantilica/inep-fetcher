---
dataset:
  id: taxas-nao-resposta
  fonte: inep
  titulo: Indicadores — Taxas de não resposta
  resumo: Taxa de não resposta do Censo da Educação Básica por etapa, por recorte geográfico, localização e rede.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2011'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com a taxa de não resposta por etapa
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
    taxa_nao_resposta_fundamental_total: '%'
    taxa_nao_resposta_fundamental_anos_iniciais: '%'
    taxa_nao_resposta_fundamental_anos_finais: '%'
    taxa_nao_resposta_fundamental_ano_1: '%'
    taxa_nao_resposta_fundamental_ano_2: '%'
    taxa_nao_resposta_fundamental_ano_3: '%'
    taxa_nao_resposta_fundamental_ano_4: '%'
    taxa_nao_resposta_fundamental_ano_5: '%'
    taxa_nao_resposta_fundamental_ano_6: '%'
    taxa_nao_resposta_fundamental_ano_7: '%'
    taxa_nao_resposta_fundamental_ano_8: '%'
    taxa_nao_resposta_fundamental_ano_9: '%'
    taxa_nao_resposta_medio_total: '%'
    taxa_nao_resposta_medio_serie_1: '%'
    taxa_nao_resposta_medio_serie_2: '%'
    taxa_nao_resposta_medio_serie_3: '%'
    taxa_nao_resposta_medio_serie_4: '%'
    taxa_nao_resposta_medio_nao_seriado: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Taxas de não resposta

## Resumo

Indicador do Inep com a taxa de não resposta (TNR) do Censo da Educação Básica por etapa de ensino. As planilhas trazem a taxa por recorte geográfico, localização e rede.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/taxas-nao-resposta` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2011 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com a taxa de não resposta por etapa |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 28 |
| Unidades de medida | `taxa_nao_resposta_fundamental_total`: %; `taxa_nao_resposta_fundamental_anos_iniciais`: %; `taxa_nao_resposta_fundamental_anos_finais`: %; `taxa_nao_resposta_fundamental_ano_1`: %; `taxa_nao_resposta_fundamental_ano_2`: %; `taxa_nao_resposta_fundamental_ano_3`: %; `taxa_nao_resposta_fundamental_ano_4`: %; `taxa_nao_resposta_fundamental_ano_5`: %; `taxa_nao_resposta_fundamental_ano_6`: %; `taxa_nao_resposta_fundamental_ano_7`: %; `taxa_nao_resposta_fundamental_ano_8`: %; `taxa_nao_resposta_fundamental_ano_9`: %; `taxa_nao_resposta_medio_total`: %; `taxa_nao_resposta_medio_serie_1`: %; `taxa_nao_resposta_medio_serie_2`: %; `taxa_nao_resposta_medio_serie_3`: %; `taxa_nao_resposta_medio_serie_4`: %; `taxa_nao_resposta_medio_nao_seriado`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 45 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/tnr_brasil_regioes_ufs_2025.zip`.
- No bruto, cada arquivo se chama `indicadores/taxas-nao-resposta/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Taxa de Não-Resposta (TNR)".
- Fonte declarada nas planilhas: Censo da Educação Básica/Inep (DEED).
- Definição da fonte: percentual de alunos sem informação de rendimento ou movimento escolar, segundo a localização e a dependência administrativa, nos níveis de Ensino Fundamental e Médio. A nota das planilhas explica que a taxa indica a porcentagem de matrículas que não tiveram o rendimento ou o movimento computados na situação do aluno por falta de informação ou por inconsistências.
- Cada coluna de taxa é um recorte de etapa e série (`taxa_nao_resposta_fundamental_ano_3`, `taxa_nao_resposta_medio_serie_1`...); as linhas são recortes geográficos, de localização e de rede.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2011 | `tx_nao_resposta_brasil` (21); `tx_nao_resposta_regioes` (21); `tx_nao_resposta_uf` (21) |
| 2012 | `taxa_no_resposta_brasil` (21); `taxa_no_resposta_regies` (21); `taxa_no_resposta_uf` (21) |
| 2013 | `taxa_no_resposta_brasil` (21); `taxa_no_resposta_regies` (21); `taxa_no_resposta_uf` (21) |
| 2014 | `taxa_no_resposta_brasil` (21); `taxa_no_resposta_regies` (21); `taxa_no_resposta_uf` (21) |
| 2015 | `tnr_brasil` (21); `tnr_regioes` (21); `tnr_ufs` (21) |
| 2016 | `tnr_brasil` (21); `tnr_regioes` (21); `tnr_ufs` (22) |
| 2017 | `tnr_brasil_regioes_ufs` (21) |
| 2018 | `tnr_brasil_regioes_ufs` (21) |
| 2019 | `tnr_brasil_regioes_ufs` (21) |
| 2020 | `tnr_brasil_regioes_ufs` (21) |
| 2021 | `tnr_brasil_regioes_ufs` (21) |
| 2022 | `tnr_brasil_regioes_ufs` (21) |
| 2023 | `tnr_brasil_regioes_ufs` (21) |
| 2024 | `tnr_brasil_regioes_ufs` (21) |
| 2025 | `tnr_brasil_regioes_ufs` (21); `tnr_escolas` (25); `tnr_municipios` (23) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano do Censo da Educação Básica a que se refere a taxa; é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2011 a 2016 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2011 a 2025 |
| `dependencia_administrativa` | `Rede` / `Dependência Administrativa` | texto | Dependência administrativa (rede) das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha (cabeçalho «Rede» nos arquivos de Brasil, regiões e UFs até 2015). | — | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_total` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - Total Ens. Fundamental` / `Ensino Fundamental de 8 e 9 anos - Total` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «total da etapa»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_anos_iniciais` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - Anos Iniciais (1º ao 5º Ano)` / `Ensino Fundamental de 8 e 9 anos - Anos Iniciais` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_anos_finais` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - Anos Finais (6º ao 9º Ano)` / `Ensino Fundamental de 8 e 9 anos - Anos Finais` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_1` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 1º Ano` / `Ensino Fundamental de 8 e 9 anos - 1º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «1º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_2` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 2º Ano` / `Ensino Fundamental de 8 e 9 anos - 2º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «2º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_3` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 3º Ano` / `Ensino Fundamental de 8 e 9 anos - 3º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «3º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_4` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 4º Ano` / `Ensino Fundamental de 8 e 9 anos - 4º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «4º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_5` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 5º Ano` / `Ensino Fundamental de 8 e 9 anos - 5º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «5º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_6` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 6º Ano` / `Ensino Fundamental de 8 e 9 anos - 6º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «6º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_7` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 7º Ano` / `Ensino Fundamental de 8 e 9 anos - 7º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «7º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_8` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 8º Ano` / `Ensino Fundamental de 8 e 9 anos - 8º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «8º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_fundamental_ano_9` | `Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - 9º Ano` / `Ensino Fundamental de 8 e 9 anos - 9º Ano` | número | Taxa de não resposta na etapa «Ensino Fundamental», recorte «9º ano»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_medio_total` | `Taxa de Não-Resposta - Ensino Médio - Total Médio` / `Ensino Médio - Total` | número | Taxa de não resposta na etapa «Ensino Médio», recorte «total da etapa»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_medio_serie_1` | `Taxa de Não-Resposta - Ensino Médio - 1ª série` / `Ensino Médio - 1ª série` | número | Taxa de não resposta na etapa «Ensino Médio», recorte «1ª série»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_medio_serie_2` | `Taxa de Não-Resposta - Ensino Médio - 2ª série` / `Ensino Médio - 2ª série` | número | Taxa de não resposta na etapa «Ensino Médio», recorte «2ª série»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_medio_serie_3` | `Taxa de Não-Resposta - Ensino Médio - 3ª série` / `Ensino Médio - 3ª série` | número | Taxa de não resposta na etapa «Ensino Médio», recorte «3ª série»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_medio_serie_4` | `Taxa de Não-Resposta - Ensino Médio - 4ª série` / `Ensino Médio - 4ª série` | número | Taxa de não resposta na etapa «Ensino Médio», recorte «4ª série»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `taxa_nao_resposta_medio_nao_seriado` | `Taxa de Não-Resposta - Ensino Médio - Total Médio Não-Seriado` / `Ensino Médio - Não-Seriado` | número | Taxa de não resposta na etapa «Ensino Médio», recorte «ensino médio não seriado»: percentual de alunos do recorte sem informação de rendimento ou movimento escolar no Censo Escolar, por falta de informação ou por inconsistências. | % | 2011 a 2025 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2011 a 2025 |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação. | — | 2011 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2011 a 2025 |
| `nome_municipio` | `Município` / `Nome do Município` | texto | Nome do município, como a planilha publica (em maiúsculas sem acento em parte das edições). | — | 2011 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Código INEP da escola (8 dígitos). | — | 2011 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Nome da escola, como a planilha publica. | — | 2011 a 2025 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região ou UF, pelo nome (arquivos de Brasil, regiões e UFs a partir de 2017). | — | 2017 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/taxas-nao-resposta`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Rótulos de etapa e série diferentes entre as edições.** Nas edições de 2011 a 2015 a planilha escreve «Taxa de Não-Resposta - Ensino Fundamental de 8 e 9 anos - Total Ens. Fundamental», «Anos Iniciais (1º ao 5º Ano)» e «Total Médio»; de 2016 em diante, «Ensino Fundamental de 8 e 9 anos - Total», «Anos Iniciais» e «Ensino Médio - Total». O contrato junta os dois rótulos de cada recorte numa só coluna (`taxa_nao_resposta_fundamental_anos_iniciais`, `taxa_nao_resposta_medio_total`...). Os recortes que a fonte não calcula numa edição ficam nulos.
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `tnr_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, taxa_nao_resposta_fundamental_total
    FROM read_parquet('lake/inep/taxas-nao-resposta/ano=2025/taxas-nao-resposta-tnr-brasil-regioes-ufs-2025__tnr_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
