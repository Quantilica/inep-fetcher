---
dataset:
  id: nivel-socioeconomico
  fonte: inep
  titulo: Indicadores — Nível socioeconômico das escolas (INSE)
  resumo: Indicador de Nível Socioeconômico (INSE) por escola, a partir dos questionários do Saeb.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: a cada edição do Saeb (2015, 2019, 2021, 2023 no lake)
  cobertura:
    inicio: '2015'
    fim: '2023'
  unidade: uma escola numa edição do INSE
  granularidade:
    espacial: escola (com UF e município)
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 27
  unidades_de_medida:
    quantidade_alunos_inse: alunos
    inse_valor_absoluto: pontos do INSE
    percentual_alunos_nivel_1: '%'
    percentual_alunos_nivel_2: '%'
    percentual_alunos_nivel_3: '%'
    percentual_alunos_nivel_4: '%'
    percentual_alunos_nivel_5: '%'
    percentual_alunos_nivel_6: '%'
    percentual_alunos_nivel_7: '%'
    percentual_alunos_nivel_8: '%'
    inse_media: pontos do INSE
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Nível socioeconômico das escolas (INSE)

## Resumo

O Indicador de Nível Socioeconômico (INSE) do Inep resume o nível socioeconômico dos estudantes de cada escola, a partir das respostas aos questionários do Saeb. A planilha traz o número de alunos com INSE, o valor médio, a classificação e o percentual de alunos em cada nível.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/nivel-socioeconomico` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | a cada edição do Saeb (2015, 2019, 2021, 2023 no lake) |
| Cobertura | 2015 a 2023 |
| Unidade (uma linha) | uma escola numa edição do INSE |
| Granularidade | espacial: escola (com UF e município); temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 27 |
| Unidades de medida | `quantidade_alunos_inse`: alunos; `inse_valor_absoluto`: pontos do INSE; `percentual_alunos_nivel_1`: %; `percentual_alunos_nivel_2`: %; `percentual_alunos_nivel_3`: %; `percentual_alunos_nivel_4`: %; `percentual_alunos_nivel_5`: %; `percentual_alunos_nivel_6`: %; `percentual_alunos_nivel_7`: %; `percentual_alunos_nivel_8`: %; `inse_media`: pontos do INSE |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 13 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2023/nivel_socioeconomico/INSE_2023_brasil.xlsx`.
- No bruto, cada arquivo se chama `indicadores/nivel-socioeconomico/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título da planilha: "Indicador de Nível Socioeconômico por escola". A fonte remete à nota técnica para mais informações.
- Colunas: identificação da escola, UF e município, dependência, localização, quantidade de alunos com INSE, valor do indicador, classificação e percentuais por nível (`percentual_alunos_nivel_1` a `percentual_alunos_nivel_8`).
- Cada edição publica planilhas por recorte: por escola (2015, 2019, 2021, 2023), por município (2019, 2021, 2023), por UF (2019, 2021, 2023) e do Brasil (2021, 2023). As planilhas de agregados trazem o recorte de rede (`codigo_tipo_rede`), de localização (`codigo_tipo_localizacao`) e de capital ou interior (`codigo_tipo_capital`), com o código 0 para o total; as planilhas por escola trazem um registro por escola.
- A planilha «Indicador INSE por escola» (2015) é a mais antiga e usa outra codificação e outros rótulos que a planilha «INSE 2015» e as de 2019 em diante (ver *Cuidados de uso*).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2015 | `inse` (12) |
| 2019 | `nivel-socioeconomico-inse-estados` (16) |
| 2021 | `nivel-socioeconomico-inse-brasil` (14); `nivel-socioeconomico-inse-estados` (17) |
| 2023 | `nivel-socioeconomico-inse-brasil` (14); `nivel-socioeconomico-inse-escolas` (22); `nivel-socioeconomico-inse-estados` (17); `nivel-socioeconomico-inse-municipios` (19) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_escola` | `CO_ESCOLA` / `ID_ESCOLA` / `COD_ESCOLA` | texto | Código INEP da escola (8 dígitos). Cabeçalhos da fonte: `CO_ESCOLA` (2015 e 2019), `COD_ESCOLA` (planilha «Indicador INSE por escola», 2015) e `ID_ESCOLA` (2021 e 2023). | — | 2015 a 2023 |
| `nome_escola` | `NOME_ESCOLA` / `NO_ESCOLA` | texto | Nome da escola, como a planilha publica. | — | 2015 a 2023 |
| `codigo_uf` | `CO_UF` / `COD_ESTADO` | texto | Código IBGE (2 dígitos) da unidade da federação. | — | 2015 a 2023 |
| `nome_uf` | `NOME_UF` / `NO_UF` | texto | Nome da unidade da federação, como a planilha publica (por exemplo «São Paulo»). | — | 2015 a 2023 |
| `codigo_municipio_ibge` | `CO_MUNICIPIO` / `COD_MUNICIPIO` | texto | Código IBGE (7 dígitos) do município. | — | 2015 a 2023 |
| `nome_municipio` | `NOME_MUNICIPIO` / `NO_MUNICIPIO` | texto | Nome do município, como a planilha publica (em maiúsculas sem acento na planilha de 2015 por escola; com acento nas demais). Na planilha «INSE 2015» o cabeçalho `NOME_MUNICIPIO` traz, por erro da fonte, o código IBGE do município em vez do nome. | — | 2015 a 2023 |
| `codigo_area` | `ID_AREA` | texto | Código da área da escola, só nas planilhas por escola de 2015 e 2019. Na planilha «INSE 2015» vale 0 para interior e 1 para capital; na planilha «Indicador INSE por escola» (2015) e na de 2019, 1 para capital e 2 para interior. | — | 2015 a 2019 |
| `codigo_tipo_rede` | `TP_DEPENDENCIA` / `TP_TIPO_REDE` / `ID_REDE` | texto | Código da rede de ensino. 0 total; 1 federal; 2 estadual; 3 municipal; 4 privada; 5 estaduais e municipais somadas; 6 as três redes públicas somadas (5 e 6 só nas planilhas de agregados de 2019 a 2023). Cabeçalhos da fonte: `TP_TIPO_REDE` (2019 a 2023), `TP_DEPENDENCIA` (2015 e 2019 por escola) e `ID_REDE` (planilha «Indicador INSE por escola», 2015). | — | 2015 a 2023 |
| `codigo_tipo_localizacao` | `TP_LOCALIZACAO` / `ID_LOCALIZACAO` | texto | Código da localização da escola: 0 total (só nos agregados de 2019 a 2023), 1 urbana, 2 rural. Cabeçalhos da fonte: `TP_LOCALIZACAO` e `ID_LOCALIZACAO` (planilha «Indicador INSE por escola», 2015). | — | 2015 a 2023 |
| `quantidade_alunos_inse` | `QTD_ALUNOS_INSE` | inteiro | Quantidade de alunos com INSE calculado no recorte da linha (escola, município, UF ou Brasil). | alunos | 2015 a 2023 |
| `inse_valor_absoluto` | `INSE_VALOR_ABSOLUTO` / `INSE - VALOR ABSOLUTO` | número | Valor do INSE da escola. A escala muda entre as edições: em 2015 vai de cerca de 9 a 77 (planilha «INSE 2015») e de 14 a 77 (planilha «Indicador INSE por escola»); na planilha por escola de 2019, de 2 a 7; a partir de 2021 o valor da escola vem em `inse_media`. Não compare valores de edições diferentes sem conferir a nota técnica do Inep. | pontos do INSE | 2015 a 2019 |
| `inse_classificacao` | `INSE_CLASSIFICACAO` / `INSE - CLASSIFICAÇÃO` | texto | Classificação do INSE da escola. Os rótulos mudam entre as edições: «Grupo 1» a «Grupo 6» (planilha «INSE 2015»); «Muito Baixo», «Baixo», «Médio Baixo», «Médio», «Médio Alto», «Alto» e «Muito Alto» (planilha «Indicador INSE por escola», 2015); «Nível I» a «Nível VII» (2019 a 2023). | — | 2015 a 2023 |
| `percentual_alunos_nivel_1` | `PC_NIVEL_1` | número | Percentual de alunos do recorte da linha no nível 1 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_2` | `PC_NIVEL_2` | número | Percentual de alunos do recorte da linha no nível 2 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_3` | `PC_NIVEL_3` | número | Percentual de alunos do recorte da linha no nível 3 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_4` | `PC_NIVEL_4` | número | Percentual de alunos do recorte da linha no nível 4 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_5` | `PC_NIVEL_5` | número | Percentual de alunos do recorte da linha no nível 5 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_6` | `PC_NIVEL_6` | número | Percentual de alunos do recorte da linha no nível 6 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_7` | `PC_NIVEL_7` | número | Percentual de alunos do recorte da linha no nível 7 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `percentual_alunos_nivel_8` | `PC_NIVEL_8` | número | Percentual de alunos do recorte da linha no nível 8 do INSE (de 2019 a 2023, os níveis I a VIII da escala do indicador; vazio quando o recorte não tem alunos nesse nível ou não é divulgado). | % | 2019 a 2023 |
| `sigla_uf` | `SIGLA_UF` / `SG_UF` / `NOME_ESTADO` | texto | Sigla da unidade da federação. Na planilha «Indicador INSE por escola» (2015) a sigla vem no cabeçalho `NOME_ESTADO`. | — | 2019 a 2023 |
| `codigo_tipo_capital` | `TP_CAPITAL` | texto | Código do recorte capital/interior (2019 a 2023): 0 total, 1 capital, 2 interior. | — | 2019 a 2023 |
| `inse_media` | `MEDIA_INSE` | número | Valor médio do INSE do recorte da linha (escola, município, UF ou Brasil), de 2019 a 2023, na escala de cerca de 2 a 7 dessas edições (as planilhas de agregados trazem 0 quando o recorte não tem alunos com INSE). | pontos do INSE | 2019 a 2023 |
| `ano_saeb` | `NU_ANO_SAEB` | inteiro | Ano da edição do Saeb a que o INSE se refere, nas planilhas de 2021 e 2023 (as de 2015 e 2019 não trazem a coluna, e o lake as deixa nulas); onde existe, é igual à partição `ano` do lake. | — | 2021 a 2023 |
| `descricao_area` | `AREA` | texto | Rótulo da área da escola: «Capital» ou «Interior» (planilha «Indicador INSE por escola», 2015). | — | — |
| `descricao_rede` | `REDE` | texto | Rótulo da rede de ensino: Federal, Estadual, Municipal ou Privada (planilha «Indicador INSE por escola», 2015). | — | — |
| `descricao_localizacao` | `LOCALIZACAO` | texto | Rótulo da localização da escola: «Urbana» ou «Rural» (planilha «Indicador INSE por escola», 2015). | — | — |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/nivel-socioeconomico`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **A escala do INSE muda entre as edições.** Em 2015 o valor da escola vai de cerca de 9 a 77; de 2019 em diante, de cerca de 2 a 7. O valor de cada escola está em `inse_valor_absoluto` (2015 e planilha por escola de 2019) ou em `inse_media` (2021 e 2023, e todos os agregados); os rótulos de `inse_classificacao` também mudam («Grupo 1» a «Grupo 6» em 2015, «Muito Baixo» a «Muito Alto» na planilha «Indicador INSE por escola» e «Nível I» a «Nível VII» de 2019 em diante). Não compare valores de edições diferentes sem a nota técnica do Inep.
- **Códigos de área, rede e localização.** `codigo_area` tem codificação diferente na planilha «INSE 2015» (0 interior, 1 capital) e nas demais planilhas por escola (1 capital, 2 interior). `codigo_tipo_rede` junta os cabeçalhos `TP_DEPENDENCIA`, `ID_REDE` e `TP_TIPO_REDE`; os códigos 5 (estadual e municipal juntas) e 6 (as três redes públicas) só existem nos agregados, e o 0 é o total. Os rótulos em texto (`descricao_area`, `descricao_rede`, `descricao_localizacao`) só existem na planilha «Indicador INSE por escola».
- **Município sem nome em 2015.** Na planilha «INSE 2015» a coluna `NOME_MUNICIPIO` traz o código IBGE do município, não o nome; por isso `nome_municipio` guarda números como texto nessa edição. Use `codigo_municipio_ibge` e um cadastro de municípios.
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `nivel-socioeconomico-inse-2023-brasil.parquet` da edição mais recente do lake (ano 2023):

```python
import duckdb

duckdb.sql("""
    SELECT ano_saeb, codigo_tipo_rede, codigo_tipo_localizacao
    FROM read_parquet('lake/inep/nivel-socioeconomico/ano=2023/nivel-socioeconomico-inse-2023-brasil.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
