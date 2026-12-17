---
dataset:
  id: regularidade-corpo-docente
  fonte: inep
  titulo: Indicadores — Regularidade do corpo docente
  resumo: Distribuição das escolas por faixa do Indicador de Regularidade do Docente (IRD), por recorte geográfico, localização e dependência.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2013'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola) numa edição, com a distribuição de escolas por faixa do IRD
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 17
  unidades_de_medida:
    ano_indicador: ano ou código
    codigo_municipio_ibge: ano ou código
    codigo_escola: ano ou código
    Baixa regularidade (0-/2): '%'
    Média-baixa (2-/3): '%'
    Média-alta (3-/4): '%'
    Alta (4-/5): '%'
    media_indicador_regularidade_docente: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Regularidade do corpo docente

## Resumo

O Indicador de Regularidade do Docente (IRD) do Inep avalia a regularidade do corpo docente das escolas pela permanência dos professores nas escolas nos últimos cinco anos. As planilhas trazem a distribuição das escolas por faixa do indicador.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/regularidade-corpo-docente` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2013 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola) numa edição, com a distribuição de escolas por faixa do IRD |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 17 |
| Unidades de medida | `ano_indicador`: ano ou código; `codigo_municipio_ibge`: ano ou código; `codigo_escola`: ano ou código; `Baixa regularidade (0-/2)`: %; `Média-baixa (2-/3)`: %; `Média-alta (3-/4)`: %; `Alta (4-/5)`: %; `media_indicador_regularidade_docente`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 39 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/IRD_2025_BRASIL_REGIOES_UFS.zip`.
- No bruto, cada arquivo se chama `indicadores/regularidade-corpo-docente/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Distribuição das escolas segundo faixa do Indicador de Regularidade do Docente (IRD)".
- Nota da fonte: o indicador avalia a regularidade do corpo docente a partir da permanência dos professores nas escolas nos últimos cinco anos; a pontuação por docente está descrita na nota da planilha.
- As colunas são as faixas do indicador, por exemplo `Baixa regularidade (0-2)` (no lake, com `/` no lugar de `|`).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2013 | `ird_brasil` (8); `ird_regioes` (8); `ird_ufs` (9) |
| 2014 | `ird_brasil` (8); `ird_regioes` (8); `ird_ufs` (9) |
| 2015 | `ird_brasil` (8); `ird_regioes` (8); `ird_ufs` (9) |
| 2016 | `ird_brasil` (8); `ird_regioes` (8); `ird_ufs` (9) |
| 2017 | `ird_brasil_regioes_ufs` (8) |
| 2018 | `ird_brasil_regioes_ufs` (8) |
| 2019 | `ird_brasil_regioes_ufs` (8) |
| 2020 | `ird_brasil_regioes_ufs` (8) |
| 2021 | `ird_brasil_regioes_ufs` (8) |
| 2022 | `ird_brasil_regioes_ufs` (8) |
| 2023 | `ird_brasil_regioes_ufs` (8) |
| 2024 | `ird_brasil_regioes_ufs` (8) |
| 2025 | `ird_brasil_regioes_ufs` (8); `ird_escolas` (10); `ird_municipios` (11) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna está no título da planilha, nos cabeçalhos e nas notas de rodapé. A descrição de cada coluna abaixo é derivada do nome da coluna no lake, que reúne os níveis do cabeçalho da planilha separados por ` - `.
A coluna *Arquivos* diz de que arquivo do lake vem a coluna (o nome do arquivo sem o ano); a coluna *Período* diz em que edições ela existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano_indicador` | `Ano` | inteiro | Ano de referência do arquivo: o ano do nome do arquivo de origem (nos arquivos que cobrem um período, o primeiro ano). | — | 2013 a 2025 |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil, grande região ou UF (nos arquivos de Brasil, regiões e UFs). | — | 2013 a 2016 |
| `localizacao` | `Localização` | texto | Localização da escola (urbana, rural ou total), conforme a planilha. | — | 2013 a 2025 |
| `dependencia_administrativa` | `Dependência Administrativa` | texto | Dependência administrativa da escola (federal, estadual, municipal, privada ou total), conforme a planilha. | — | 2013 a 2025 |
| `percentual_docentes_baixa_regularidade` | `Baixa regularidade (0-\|2)` | número | Variável BAIXA REGULARIDADE (0-\|2) da fonte. | — | 2013 a 2025 |
| `percentual_docentes_media_baixa_regularidade` | `Média-baixa (2-\|3)` | número | Variável MÉDIA-BAIXA (2-\|3) da fonte. | — | 2013 a 2025 |
| `percentual_docentes_media_alta_regularidade` | `Média-alta (3-\|4)` | número | Variável MÉDIA-ALTA (3-\|4) da fonte. | — | 2013 a 2025 |
| `percentual_docentes_alta_regularidade` | `Alta (4-\|5)` | número | Variável ALTA (4-\|5) da fonte. | — | 2013 a 2025 |
| `nome_regiao` | `Região` | texto | Brasil ou grande região da linha, conforme a planilha. | — | 2013 a 2025 |
| `nome_uf` | `Unidades da Federação` | texto | Coluna «Unidades da Federação» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2016 |
| `sigla_uf` | `UF` | texto | Coluna «UF» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Coluna «Código do Município» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2025 |
| `nome_municipio` | `Nome do Município` | texto | Coluna «Nome do Município» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Coluna «Código da Escola» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Coluna «Nome da Escola» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2025 |
| `media_indicador_regularidade_docente` | `Média do Indicador de Regularidade do Docente (IRD)` | número | Coluna «Média do Indicador de Regularidade do Docente (IRD)» da planilha; descrição derivada do cabeçalho, que a fonte não explica à parte. | — | 2013 a 2025 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região, UF ou município, conforme o arquivo. | — | 2017 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/regularidade-corpo-docente`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Nomes de coluna saem como estão na planilha (com maiúsculas, acentos e espaços). Nesta página, espaços nas pontas foram removidos e `|` virou `/`, porque a verificação da documentação não os aceita.

## Cuidados de uso

- **Os nomes de coluna mudam entre edições.** Os títulos das planilhas e os níveis do cabeçalho variam; junte edições pelo nome e confira a coluna *Período*.
- **Tipos mistos.** Uma coluna que aparece com mais de um tipo no esquema (número e texto) é número em umas edições e texto em outras, por exemplo por causa de marcadores de ausência ou sigilo da planilha; faça o cast ao empilhar.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições derivadas do cabeçalho.** A fonte não traz dicionário; consulte o título e as notas da planilha de origem e a nota técnica do Inep para a definição do indicador.

## Exemplos

Primeiras linhas do arquivo `ird_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT "Ano", "unidade_geografica", "localizacao", "Baixa regularidade (0-|2)"
    FROM read_parquet('lake/inep/regularidade-corpo-docente/ano=2025/regularidade-corpo-docente-ird-2025-brasil-regioes-ufs__ird_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
