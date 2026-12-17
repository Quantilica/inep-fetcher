---
dataset:
  id: remuneracao-docentes
  fonte: inep
  titulo: Indicadores — Remuneração dos docentes da educação básica
  resumo: Remuneração média de docentes em exercício na educação básica, por escolaridade, com dados do Censo da Educação Básica e da RAIS.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2014'
    fim: '2021'
  unidade: um recorte (Brasil, região, UF ou município; dependência e escolaridade) numa edição, com número de docentes e estatísticas de remuneração
  granularidade:
    espacial: Brasil, grande região, UF e município, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 16
  unidades_de_medida:
    ano: ano ou código
    codigo_municipio_ibge: ano ou código
    quantidade_docentes_censo_escolar: docentes
    percentual_docentes_localizados_rais: '%'
    carga_horaria_media_semanal: horas por semana
    remuneracao_bruta_primeiro_quartil: R$ ou %, conforme a coluna
    remuneracao_bruta_mediana: R$ ou %, conforme a coluna
    remuneracao_bruta_media: R$ ou %, conforme a coluna
    remuneracao_bruta_terceiro_quartil: R$ ou %, conforme a coluna
    remuneracao_bruta_desvio_padrao: R$ ou %, conforme a coluna
    remuneracao_media_padronizada_40h: R$ ou %, conforme a coluna
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Remuneração dos docentes da educação básica

## Resumo

Indicador do Inep com a remuneração dos docentes em exercício na educação básica por escolaridade, obtida pelo cruzamento do Censo da Educação Básica com a Relação Anual de Informações Sociais (RAIS). As planilhas trazem o número de docentes, o percentual localizado na RAIS e estatísticas da remuneração bruta.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/remuneracao-docentes` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2014 a 2021 |
| Unidade (uma linha) | um recorte (Brasil, região, UF ou município; dependência e escolaridade) numa edição, com número de docentes e estatísticas de remuneração |
| Granularidade | espacial: Brasil, grande região, UF e município, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 16 |
| Unidades de medida | `ano`: ano ou código; `codigo_municipio_ibge`: ano ou código; `quantidade_docentes_censo_escolar`: docentes; `percentual_docentes_localizados_rais`: %; `carga_horaria_media_semanal`: horas por semana; `remuneracao_bruta_primeiro_quartil`: R$ ou %, conforme a coluna; `remuneracao_bruta_mediana`: R$ ou %, conforme a coluna; `remuneracao_bruta_media`: R$ ou %, conforme a coluna; `remuneracao_bruta_terceiro_quartil`: R$ ou %, conforme a coluna; `remuneracao_bruta_desvio_padrao`: R$ ou %, conforme a coluna; `remuneracao_media_padronizada_40h`: R$ ou %, conforme a coluna |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 19 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2021/remuneracao_docentes_brasil_regioes_ufs_2021.zip`.
- No bruto, cada arquivo se chama `indicadores/remuneracao-docentes/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Fonte declarada nas planilhas: Censo da Educação Básica e Relação Anual de Informações Sociais (RAIS), ano base de cada edição.
- Nota da fonte: o número de docentes é o de docentes em exercício na educação básica registrados no Censo Escolar; o percentual localizado na RAIS conta os docentes encontrados em algum vínculo.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2014 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2015 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2016 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2017 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2018 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2019 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2020 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13) |
| 2021 | `remuneracao_docentes_brasil` (12); `remuneracao_docentes_uf` (13); `remuneracao_docentes_municipios` (15) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Básica e ano base da RAIS); é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha nos arquivos nacionais: Brasil. | — | 2014 a 2021 |
| `dependencia_administrativa` | `Dependência administrativa` | texto | Dependência administrativa das escolas dos docentes do recorte: federal, estadual, municipal, privada ou pública (federal, estadual e municipal juntas), conforme a planilha. | — | 2014 a 2021 |
| `escolaridade_docente` | `Escolaridade do docente` | texto | Escolaridade do docente no recorte da linha: total, com superior ou sem superior, conforme a planilha. | — | 2014 a 2021 |
| `quantidade_docentes_censo_escolar` | `Dados gerais - Número de docentes Censo Escolar` | inteiro | Número de docentes em exercício na educação básica registrados no Censo Escolar no recorte da linha. | docentes | 2014 a 2021 |
| `percentual_docentes_localizados_rais` | `Dados gerais - % de docentes localizados na RAIS` | número | Percentual dos docentes do Censo Escolar localizados na RAIS em algum vínculo do recorte (de 0 a 100). Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | % | 2014 a 2021 |
| `remuneracao_bruta_primeiro_quartil` | `Dados de remuneração dos docentes localizados na RAIS - Remuneração Bruta em R$ - 1º quartil` | número | Primeiro quartil da remuneração bruta mensal dos docentes localizados na RAIS, em reais. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | R$ por mês | 2014 a 2021 |
| `remuneracao_bruta_mediana` | `Dados de remuneração dos docentes localizados na RAIS - Remuneração Bruta em R$ - Mediana` | número | Mediana da remuneração bruta mensal dos docentes localizados na RAIS, em reais. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | R$ por mês | 2014 a 2021 |
| `remuneracao_bruta_media` | `Dados de remuneração dos docentes localizados na RAIS - Remuneração Bruta em R$ - Média` | número | Média da remuneração bruta mensal dos docentes localizados na RAIS, em reais. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | R$ por mês | 2014 a 2021 |
| `remuneracao_bruta_terceiro_quartil` | `Dados de remuneração dos docentes localizados na RAIS - Remuneração Bruta em R$ - 3º quartil` | número | Terceiro quartil da remuneração bruta mensal dos docentes localizados na RAIS, em reais. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | R$ por mês | 2014 a 2021 |
| `remuneracao_bruta_desvio_padrao` | `Dados de remuneração dos docentes localizados na RAIS - Remuneração Bruta em R$ - Desvio padrão` | número | Desvio padrão da remuneração bruta mensal dos docentes localizados na RAIS, em reais. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | R$ por mês | 2014 a 2021 |
| `carga_horaria_media_semanal` | `Dados de remuneração dos docentes localizados na RAIS - Carga horária média semanal` | número | Carga horária média semanal contratual dos docentes localizados na RAIS, em horas. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | horas por semana | 2014 a 2021 |
| `remuneracao_media_padronizada_40h` | `Dados de remuneração dos docentes localizados na RAIS - Remuneração média padronizada para 40h semanais em R$` | número | Remuneração média padronizada para 40 horas semanais, em reais: 40 vezes a média da remuneração bruta dividida pela carga horária média semanal. Os marcadores da planilha viram nulo: «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% ou 60% dos docentes do Censo, conforme a planilha); a coluna não distingue qual dos três motivos deixou o valor vazio. | R$ por mês | 2014 a 2021 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da linha, como a planilha publica. | — | 2014 a 2021 |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação da linha. | — | 2014 a 2021 |
| `codigo_municipio_ibge` | `Código do município` | texto | Código IBGE (7 dígitos) do município. | — | 2014 a 2021 |
| `nome_municipio` | `Nome do município` | texto | Nome do município, como a planilha publica. | — | 2014 a 2021 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/remuneracao-docentes`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Valores omitidos viram nulo.** Nas colunas de percentual de docentes localizados na RAIS, remuneração e carga horária, a planilha usa os marcadores «a» (menos de 4 docentes registrados no Censo Escolar), «c» (valor omitido para não identificar o docente) e «d» (remuneração localizada na RAIS para menos de 40% dos docentes nos arquivos de UF e menos de 60% nos de municípios). No lake os três viram nulo e a coluna não distingue o motivo: «a» se reconhece pelo número de docentes (`quantidade_docentes_censo_escolar` abaixo de 4) e «d» pelo `percentual_docentes_localizados_rais` abaixo do limite; o que sobra é «c».
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `remuneracao_docentes_brasil_2021.parquet` da edição mais recente do lake (ano 2021):

```python
import duckdb

duckdb.sql("""
    SELECT abrangencia, dependencia_administrativa, quantidade_docentes_censo_escolar
    FROM read_parquet('lake/inep/remuneracao-docentes/ano=2021/remuneracao-docentes-remuneracao-docentes-brasil-regioes-ufs-2021__remuneracao_docentes_brasil_2021.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
