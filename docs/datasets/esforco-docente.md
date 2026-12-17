---
dataset:
  id: esforco-docente
  fonte: inep
  titulo: Indicadores — Esforço docente
  resumo: Percentual de docentes por nível do Indicador de Esforço Docente (níveis 1 a 6), por etapa e recorte geográfico.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2013'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola) numa edição, com o percentual de docentes por etapa e nível
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 35
  unidades_de_medida:
    ano: ano ou código
    codigo_municipio_ibge: ano ou código
    codigo_escola: ano ou código
    percentual_docentes_nivel_1_ensino_fundamental_total: '%'
    percentual_docentes_nivel_2_ensino_fundamental_total: '%'
    percentual_docentes_nivel_3_ensino_fundamental_total: '%'
    percentual_docentes_nivel_4_ensino_fundamental_total: '%'
    percentual_docentes_nivel_5_ensino_fundamental_total: '%'
    percentual_docentes_nivel_6_ensino_fundamental_total: '%'
    percentual_docentes_nivel_1_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_nivel_2_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_nivel_3_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_nivel_4_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_nivel_5_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_nivel_6_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_nivel_1_ensino_fundamental_anos_finais: '%'
    percentual_docentes_nivel_2_ensino_fundamental_anos_finais: '%'
    percentual_docentes_nivel_3_ensino_fundamental_anos_finais: '%'
    percentual_docentes_nivel_4_ensino_fundamental_anos_finais: '%'
    percentual_docentes_nivel_5_ensino_fundamental_anos_finais: '%'
    percentual_docentes_nivel_6_ensino_fundamental_anos_finais: '%'
    percentual_docentes_nivel_1_ensino_medio: '%'
    percentual_docentes_nivel_2_ensino_medio: '%'
    percentual_docentes_nivel_3_ensino_medio: '%'
    percentual_docentes_nivel_4_ensino_medio: '%'
    percentual_docentes_nivel_5_ensino_medio: '%'
    percentual_docentes_nivel_6_ensino_medio: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Esforço docente

## Resumo

O Indicador de Esforço Docente (IED) do Inep classifica os docentes em níveis de 1 a 6 conforme o esforço empreendido no exercício da profissão; níveis elevados indicam maior esforço. As planilhas trazem o percentual de docentes por nível e etapa.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/esforco-docente` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2013 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola) numa edição, com o percentual de docentes por etapa e nível |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 35 |
| Unidades de medida | `ano`: ano ou código; `codigo_municipio_ibge`: ano ou código; `codigo_escola`: ano ou código; `percentual_docentes_nivel_1_ensino_fundamental_total`: %; `percentual_docentes_nivel_2_ensino_fundamental_total`: %; `percentual_docentes_nivel_3_ensino_fundamental_total`: %; `percentual_docentes_nivel_4_ensino_fundamental_total`: %; `percentual_docentes_nivel_5_ensino_fundamental_total`: %; `percentual_docentes_nivel_6_ensino_fundamental_total`: %; `percentual_docentes_nivel_1_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_nivel_2_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_nivel_3_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_nivel_4_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_nivel_5_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_nivel_6_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_nivel_1_ensino_fundamental_anos_finais`: %; `percentual_docentes_nivel_2_ensino_fundamental_anos_finais`: %; `percentual_docentes_nivel_3_ensino_fundamental_anos_finais`: %; `percentual_docentes_nivel_4_ensino_fundamental_anos_finais`: %; `percentual_docentes_nivel_5_ensino_fundamental_anos_finais`: %; `percentual_docentes_nivel_6_ensino_fundamental_anos_finais`: %; `percentual_docentes_nivel_1_ensino_medio`: %; `percentual_docentes_nivel_2_ensino_medio`: %; `percentual_docentes_nivel_3_ensino_medio`: %; `percentual_docentes_nivel_4_ensino_medio`: %; `percentual_docentes_nivel_5_ensino_medio`: %; `percentual_docentes_nivel_6_ensino_medio`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 39 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/IED_2025_BRASIL_REGIOES_UFS.zip`.
- No bruto, cada arquivo se chama `indicadores/esforco-docente/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Percentual de docentes por níveis do indicador de esforço docente".
- Nota da fonte: o indicador classifica o docente em níveis de 1 a 6 de acordo com o esforço no exercício da profissão, a partir de características dos dados do Censo da Educação Básica (detalhadas na nota da planilha).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2013 | `ied_brasil` (27); `ied_regioes` (27); `ied_ufs` (28) |
| 2014 | `ied_brasil` (27); `ied_regioes` (27); `ied_ufs` (28) |
| 2015 | `ied_brasil` (27); `ied_regioes` (27); `ied_ufs` (28) |
| 2016 | `ied_brasil` (27); `ied_regioes` (27); `ied_ufs` (28) |
| 2017 | `ied_brasil_regioes_ufs` (27) |
| 2018 | `ied_brasil_regioes_ufs` (27) |
| 2019 | `ied_brasil_regioes_ufs` (27) |
| 2020 | `ied_brasil_regioes_ufs` (27) |
| 2021 | `ied_brasil_regioes_ufs` (27) |
| 2022 | `ied_brasil_regioes_ufs` (27) |
| 2023 | `ied_brasil_regioes_ufs` (27) |
| 2024 | `ied_brasil_regioes_ufs` (27) |
| 2025 | `ied_brasil_regioes_ufs` (27); `ied_escolas` (32); `ied_municipios` (30) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Básica); é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2013 a 2016 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2013 a 2025 |
| `dependencia_administrativa` | `Dependência Administrativa` | texto | Dependência administrativa das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha. | — | 2013 a 2025 |
| `percentual_docentes_nivel_1_ensino_fundamental_total` | `Ensino Fundamental - Total - Nível 1` | número | Percentual de docentes do recorte no nível 1 do indicador de esforço docente, na etapa «Ensino Fundamental - Total»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_2_ensino_fundamental_total` | `Ensino Fundamental - Total - Nível 2` | número | Percentual de docentes do recorte no nível 2 do indicador de esforço docente, na etapa «Ensino Fundamental - Total»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_3_ensino_fundamental_total` | `Ensino Fundamental - Total - Nível 3` | número | Percentual de docentes do recorte no nível 3 do indicador de esforço docente, na etapa «Ensino Fundamental - Total»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_4_ensino_fundamental_total` | `Ensino Fundamental - Total - Nível 4` | número | Percentual de docentes do recorte no nível 4 do indicador de esforço docente, na etapa «Ensino Fundamental - Total»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_5_ensino_fundamental_total` | `Ensino Fundamental - Total - Nível 5` | número | Percentual de docentes do recorte no nível 5 do indicador de esforço docente, na etapa «Ensino Fundamental - Total»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_6_ensino_fundamental_total` | `Ensino Fundamental - Total - Nível 6` | número | Percentual de docentes do recorte no nível 6 do indicador de esforço docente, na etapa «Ensino Fundamental - Total»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_1_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Nível 1` | número | Percentual de docentes do recorte no nível 1 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Iniciais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_2_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Nível 2` | número | Percentual de docentes do recorte no nível 2 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Iniciais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_3_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Nível 3` | número | Percentual de docentes do recorte no nível 3 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Iniciais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_4_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Nível 4` | número | Percentual de docentes do recorte no nível 4 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Iniciais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_5_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Nível 5` | número | Percentual de docentes do recorte no nível 5 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Iniciais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_6_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais - Nível 6` | número | Percentual de docentes do recorte no nível 6 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Iniciais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_1_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Nível 1` | número | Percentual de docentes do recorte no nível 1 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Finais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_2_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Nível 2` | número | Percentual de docentes do recorte no nível 2 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Finais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_3_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Nível 3` | número | Percentual de docentes do recorte no nível 3 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Finais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_4_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Nível 4` | número | Percentual de docentes do recorte no nível 4 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Finais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_5_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Nível 5` | número | Percentual de docentes do recorte no nível 5 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Finais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_6_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais - Nível 6` | número | Percentual de docentes do recorte no nível 6 do indicador de esforço docente, na etapa «Ensino Fundamental - Anos Finais»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_1_ensino_medio` | `Ensino Médio - Nível 1` | número | Percentual de docentes do recorte no nível 1 do indicador de esforço docente, na etapa «Ensino Médio»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_2_ensino_medio` | `Ensino Médio - Nível 2` | número | Percentual de docentes do recorte no nível 2 do indicador de esforço docente, na etapa «Ensino Médio»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_3_ensino_medio` | `Ensino Médio - Nível 3` | número | Percentual de docentes do recorte no nível 3 do indicador de esforço docente, na etapa «Ensino Médio»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_4_ensino_medio` | `Ensino Médio - Nível 4` | número | Percentual de docentes do recorte no nível 4 do indicador de esforço docente, na etapa «Ensino Médio»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_5_ensino_medio` | `Ensino Médio - Nível 5` | número | Percentual de docentes do recorte no nível 5 do indicador de esforço docente, na etapa «Ensino Médio»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
| `percentual_docentes_nivel_6_ensino_medio` | `Ensino Médio - Nível 6` | número | Percentual de docentes do recorte no nível 6 do indicador de esforço docente, na etapa «Ensino Médio»; os níveis vão de 1 (menor esforço: poucos alunos, uma escola, um turno e uma etapa) a 6 (maior esforço), conforme a nota técnica do Inep. | % | 2013 a 2025 |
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
- Dataset `inep/esforco-docente`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `ied_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, percentual_docentes_nivel_1_ensino_fundamental_total
    FROM read_parquet('lake/inep/esforco-docente/ano=2025/esforco-docente-ied-2025-brasil-regioes-ufs__ied_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
