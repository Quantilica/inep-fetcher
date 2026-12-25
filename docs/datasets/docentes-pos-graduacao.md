---
dataset:
  id: docentes-pos-graduacao
  fonte: inep
  titulo: Indicadores — Docentes com pós-graduação stricto sensu (educação superior)
  resumo: Percentual de docentes em exercício na educação superior com pós-graduação stricto sensu, por recorte, categoria, organização, grau, modalidade e área do curso.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano do Censo da Educação Superior
  cobertura:
    inicio: '2010'
    fim: '2025'
  unidade: um recorte (unidade geográfica ou instituição; categoria, organização, grau, modalidade, área) numa edição, com o percentual de docentes com pós-graduação stricto sensu
  granularidade:
    espacial: Brasil, UF, município e instituição, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 17
  unidades_de_medida:
    ano: ano ou código
    codigo_ies: ano ou código
    codigo_municipio_ibge: ano ou código
    percentual_docentes_pos_graduacao_stricto_sensu_total: '%'
    percentual_docentes_pos_graduacao_stricto_sensu_mestrado: '%'
    percentual_docentes_pos_graduacao_stricto_sensu_doutorado: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-12-25'
  versao_fetcher: 0.7.1
---

# Indicadores — Docentes com pós-graduação stricto sensu (educação superior)

## Resumo

Indicador do Inep com o percentual de docentes em exercício com pós-graduação stricto sensu (mestrado e doutorado), calculado a partir do Censo da Educação Superior, para Brasil, UFs, instituições e outros recortes.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/docentes-pos-graduacao` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano do Censo da Educação Superior |
| Cobertura | 2010 a 2025 |
| Unidade (uma linha) | um recorte (unidade geográfica ou instituição; categoria, organização, grau, modalidade, área) numa edição, com o percentual de docentes com pós-graduação stricto sensu |
| Granularidade | espacial: Brasil, UF, município e instituição, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 17 |
| Unidades de medida | `ano`: ano ou código; `codigo_ies`: ano ou código; `codigo_municipio_ibge`: ano ou código; `percentual_docentes_pos_graduacao_stricto_sensu_total`: %; `percentual_docentes_pos_graduacao_stricto_sensu_mestrado`: %; `percentual_docentes_pos_graduacao_stricto_sensu_doutorado`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 15 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/dados_abertos/indicadores_educacionais/percentual_de_docentes_com_pos_graduacao_stricto_sensu/percentual_docente_2024.zip`.
- No bruto, cada arquivo se chama `indicadores/docentes-pos-graduacao/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.
- **Edição de 2025.** `https://download.inep.gov.br/dados_abertos/indicadores_educacionais/percentual_de_docentes_com_pos_graduacao_stricto_sensu/percentual_docente_2025.zip` (14.279.244 bytes; última modificação na fonte em 2026-11-26, lido em 2026-12-25), no bruto `indicadores/docentes-pos-graduacao/docentes-pos-graduacao-percentual-docente-2025@AAAAMMDD.zip`. Tem os quatro xlsx (`PERC_DOCENTES_BRASIL_2025`, `_IES_`, `_MUNICIPIO_` e `_REGIAO_UF_`, este com as abas REGIAO e UF), cópias em ods e os md5. Linhas de dados conferidas no bruto em 2026-12-25 (linhas com dado menos os 4 de cabeçalho; o Parquet tem as mesmas): Brasil 2.587, IES 2.550, município 93.297, região 3.327 e UF 12.194.

## Conteúdo

- Título das planilhas: "Percentual de Docentes em Exercício com Pós-Graduação Stricto Sensu".
- Colunas: total e por grau de formação (mestrado e doutorado), por categoria administrativa, organização acadêmica, grau acadêmico, modalidade e área geral do curso (Cine Brasil).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2010 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2011 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2012 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2013 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2014 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2015 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2016 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2017 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2018 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2019 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2020 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2021 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2022 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2023 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |
| 2024 | `perc_docentes_brasil` (9); `perc_docentes_ies` (10); `perc_docentes_municipio` (11); `perc_docentes_regiao_uf` (8) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Superior); é igual à partição `ano` do lake. | — | — |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: nos arquivos agregados, sempre Brasil. | — | 2010 a 2025 |
| `categoria_administrativa` | `Categoria Administrativa` | texto | Categoria administrativa das instituições do recorte (por exemplo Total, Privada, Pública Federal, Pública Estadual), conforme a planilha. | — | 2010 a 2025 |
| `organizacao_academica` | `Organização Acadêmica` | texto | Organização acadêmica das instituições do recorte (por exemplo Total, Universidade, Centro Universitário, Faculdade, IFs e Cefets), conforme a planilha. | — | 2010 a 2025 |
| `grau_academico` | `Grau Acadêmico` | texto | Grau acadêmico dos cursos do recorte (por exemplo Total, Bacharelado, Licenciatura, Tecnológico), conforme a planilha. | — | 2010 a 2025 |
| `modalidade_ensino` | `Modalidade de Ensino` / `Formato de Oferta (Modalidade de Ensino)` | texto | Modalidade de ensino (formato de oferta, nome do cabeçalho em 2025) dos cursos do recorte: total, presencial ou a distância (EaD). | — | 2010 a 2025 |
| `area_geral_curso_cine_brasil` | `Área Geral do Curso (Cine Brasil)` | texto | Área geral do curso na classificação CINE Brasil (ou Total), por nome. | — | 2010 a 2025 |
| `percentual_docentes_pos_graduacao_stricto_sensu_total` | `Percentual de Docentes com Pós-Graduação Stricto Sensu - Total` | número | Percentual de docentes com pós-graduação stricto sensu (mestrado ou doutorado) no recorte da linha. | % | 2010 a 2025 |
| `percentual_docentes_pos_graduacao_stricto_sensu_mestrado` | `Percentual de Docentes com Pós-Graduação Stricto Sensu - Grau de Formação - Mestrado` | número | Percentual de docentes com pós-graduação stricto sensu cujo grau de formação é o mestrado, no recorte da linha. | % | 2010 a 2025 |
| `percentual_docentes_pos_graduacao_stricto_sensu_doutorado` | `Percentual de Docentes com Pós-Graduação Stricto Sensu - Grau de Formação - Doutorado` | número | Percentual de docentes com pós-graduação stricto sensu cujo grau de formação é o doutorado, no recorte da linha. | % | 2010 a 2025 |
| `codigo_ies` | `Cógido da Instituição` | texto | Código da instituição de educação superior (IES) no Inep (a planilha grafa o cabeçalho «Cógido da Instituição»). | — | 2010 a 2025 |
| `nome_ies` | `Nome da Instituição` | texto | Nome da instituição de educação superior (IES), como a planilha publica. | — | 2010 a 2025 |
| `sigla_ies` | `Sigla da Instituição` | texto | Sigla da instituição de educação superior (IES); vazia quando a instituição não tem sigla. | — | 2010 a 2025 |
| `nome_regiao` | `Região Geográfica` / `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da instituição ou do município, como a planilha publica. | — | 2010 a 2025 |
| `nome_uf` | `Unidade da Federação` / `UF` | texto | Nome por extenso da unidade da federação da instituição ou do município (a planilha usa o cabeçalho «UF», mas traz o nome, não a sigla). | — | 2010 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2010 a 2025 |
| `nome_municipio` | `Nome do Município` | texto | Nome do município, como a planilha publica. | — | 2010 a 2025 |
| `codigo_uf` | `Código da Unidade da Federação` | texto | Código IBGE (2 dígitos) da unidade da federação. | — | 2010 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/docentes-pos-graduacao`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto). A pasta de trabalho de região e UF tem duas abas: o conversor grava um Parquet por aba, `perc_docentes_regiao_uf_AAAA` (região) e `perc_docentes_regiao_uf_AAAA_uf` (UF, com `codigo_uf` e `nome_uf`); a tabela de arquivos acima traz só a primeira.
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.
- **Cabeçalho da modalidade em 2025.** A fonte renomeou a coluna `Modalidade de Ensino` para `Formato de Oferta (Modalidade de Ensino)` em 2025; as duas vão para `modalidade_ensino`. A edição de 2025 foi convertida em 2026-12-25 num lake de ensaio, sem coluna inteira nula.

## Exemplos

Primeiras linhas do arquivo `perc_docentes_brasil_2024.parquet` da edição mais recente do lake (ano 2024):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, categoria_administrativa, percentual_docentes_pos_graduacao_stricto_sensu_total
    FROM read_parquet('lake/inep/docentes-pos-graduacao/ano=2024/docentes-pos-graduacao-percentual-docente-2024__perc_docentes_brasil_2024.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
