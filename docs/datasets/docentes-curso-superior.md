---
dataset:
  id: docentes-curso-superior
  fonte: inep
  titulo: Indicadores — Percentual de docentes com curso superior
  resumo: Percentual de docentes com curso superior na educação básica, por etapa, recorte geográfico, localização e rede.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2011'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com o percentual de docentes com curso superior por etapa
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 23
  unidades_de_medida:
    ano: ano ou código
    codigo_uf: ano ou código
    codigo_municipio_ibge: ano ou código
    codigo_escola: ano ou código
    percentual_docentes_superior_educacao_infantil_total: '%'
    percentual_docentes_superior_educacao_infantil_creche: '%'
    percentual_docentes_superior_educacao_infantil_pre_escola: '%'
    percentual_docentes_superior_ensino_fundamental_total: '%'
    percentual_docentes_superior_ensino_fundamental_anos_iniciais: '%'
    percentual_docentes_superior_ensino_fundamental_anos_finais: '%'
    percentual_docentes_superior_ensino_medio: '%'
    percentual_docentes_superior_educacao_profissional: '%'
    percentual_docentes_superior_eja: '%'
    percentual_docentes_superior_educacao_especial: '%'
    percentual_docentes_superior_eja: '%'
    percentual_docentes_superior_eja_ensino_fundamental: '%'
    percentual_docentes_superior_eja_ensino_medio: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Percentual de docentes com curso superior

## Resumo

Indicador do Inep com o percentual de docentes com curso superior, calculado a partir do Censo da Educação Básica, por etapa de ensino, recorte geográfico, localização e rede.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/docentes-curso-superior` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2011 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com o percentual de docentes com curso superior por etapa |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 23 |
| Unidades de medida | `ano`: ano ou código; `codigo_uf`: ano ou código; `codigo_municipio_ibge`: ano ou código; `codigo_escola`: ano ou código; `percentual_docentes_superior_educacao_infantil_total`: %; `percentual_docentes_superior_educacao_infantil_creche`: %; `percentual_docentes_superior_educacao_infantil_pre_escola`: %; `percentual_docentes_superior_ensino_fundamental_total`: %; `percentual_docentes_superior_ensino_fundamental_anos_iniciais`: %; `percentual_docentes_superior_ensino_fundamental_anos_finais`: %; `percentual_docentes_superior_ensino_medio`: %; `percentual_docentes_superior_educacao_profissional`: %; `percentual_docentes_superior_eja`: %; `percentual_docentes_superior_educacao_especial`: %; `percentual_docentes_superior_eja_ensino_fundamental`: %; `percentual_docentes_superior_eja_ensino_medio`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 45 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/DSU_2025_BRASIL_REGIOES_UFS.zip`.
- No bruto, cada arquivo se chama `indicadores/docentes-curso-superior/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Percentual de Docentes com Curso Superior".
- Colunas por etapa: Educação Infantil (total, creche, pré-escola), Ensino Fundamental (total, anos iniciais e finais), Ensino Médio, Educação Profissional, conforme o cabeçalho.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2011 | `dsu_brasil` (13); `dsu_estados` (15); `dsu_regies` (13) |
| 2012 | `dsu_brasil` (13); `dsu_estados` (15); `dsu_regies` (13) |
| 2013 | `dsu_brasil` (13); `dsu_estados` (15); `dsu_regies` (13) |
| 2014 | `dsu_brasil` (13); `dsu_regies` (13); `dsu_ufs` (15) |
| 2015 | `dsu_brasil` (13); `dsu_regioes` (13); `dsu_uf` (15) |
| 2016 | `dsu_brasil` (13); `dsu_regioes` (13); `dsu_ufs` (14) |
| 2017 | `dsu_brasil_regioes_ufs` (13) |
| 2018 | `dsu_brasil_regioes_ufs_atualizado` (13) |
| 2019 | `dsu_brasil_regioes_ufs` (13) |
| 2020 | `dsu_brasil_regioes_ufs` (13) |
| 2021 | `dsu_brasil_regioes_ufs` (13) |
| 2022 | `dsu_brasil_regioes_ufs` (13) |
| 2023 | `dsu_brasil_regioes_ufs` (13) |
| 2024 | `dsu_brasil_regioes_ufs` (13) |
| 2025 | `dsu_brasil_regioes_ufs` (13); `dsu_escolas` (18); `dsu_municipios` (16) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Básica); é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2011 a 2016 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2011 a 2025 |
| `dependencia_administrativa` | `Rede` / `Dependência Administrativa` | texto | Dependência administrativa (rede) das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha (cabeçalho «Rede» nos arquivos de Brasil, regiões e UFs até 2015). | — | 2011 a 2025 |
| `percentual_docentes_superior_educacao_infantil_total` | `Educação Infantil - Total` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Educação Infantil - Total» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_educacao_infantil_creche` | `Educação Infantil - Creche` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Educação Infantil - Creche» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_educacao_infantil_pre_escola` | `Educação Infantil - Pré-Escola` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Educação Infantil - Pré-Escola» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_ensino_fundamental_total` | `Ensino Fundamental - Total` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Ensino Fundamental - Total» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_ensino_fundamental_anos_iniciais` | `Ensino Fundamental - Anos Iniciais` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Ensino Fundamental - Anos Iniciais» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_ensino_fundamental_anos_finais` | `Ensino Fundamental - Anos Finais` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Ensino Fundamental - Anos Finais» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_ensino_medio` | `Ensino Médio` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Ensino Médio» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_educacao_profissional` | `Educação Profissional` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Educação Profissional» no recorte da linha. | % | 2011 a 2024 |
| `percentual_docentes_superior_eja` | `EJA` / `Educação de Jovens e Adultos (EJA)` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «EJA» no recorte da linha. | % | 2011 a 2025 |
| `percentual_docentes_superior_educacao_especial` | `Educação Especial` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «Educação Especial» no recorte da linha. | % | 2011 a 2024 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2011 a 2025 |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação. | — | 2011 a 2025 |
| `codigo_uf` | `Código da UF` | texto | Código IBGE (2 dígitos) da unidade da federação. | — | 2011 a 2015 |
| `nome_municipio` | `Município` / `Nome do Município` | texto | Nome do município, como a planilha publica (cabeçalho «Município», em maiúsculas sem acento em parte das edições, até 2015). | — | 2011 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2011 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Código INEP da escola (8 dígitos). | — | 2011 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Nome da escola, como a planilha publica. | — | 2011 a 2025 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região ou UF, pelo nome (arquivos de Brasil, regiões e UFs a partir de 2017). | — | 2017 a 2025 |
| `percentual_docentes_superior_eja_ensino_fundamental` | `Educação de Jovens e Adultos (EJA - Ensino Fundamental)` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «EJA - Ensino Fundamental» no recorte da linha. | % | 2025 |
| `percentual_docentes_superior_eja_ensino_medio` | `Educação de Jovens e Adultos (EJA - Ensino Médio)` | número | Percentual de docentes com curso superior (graduação ou mais) na etapa «EJA - Ensino Médio» no recorte da linha. | % | 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/docentes-curso-superior`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `dsu_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, percentual_docentes_superior_educacao_infantil_total
    FROM read_parquet('lake/inep/docentes-curso-superior/ano=2025/docentes-curso-superior-dsu-2025-brasil-regioes-ufs__dsu_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
