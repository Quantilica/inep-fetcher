---
dataset:
  id: media-horas-aula-diaria
  fonte: inep
  titulo: Indicadores — Média de horas-aula diária
  resumo: Média de horas-aula diária por etapa, por recorte geográfico, localização e rede.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano de referência do Censo da Educação Básica
  cobertura:
    inicio: '2010'
    fim: '2025'
  unidade: um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com a média de horas-aula diária por etapa
  granularidade:
    espacial: Brasil, grande região, UF, município e escola, conforme o arquivo
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 32
  unidades_de_medida:
    ano: ano ou código
    codigo_uf: ano ou código
    codigo_municipio_ibge: ano ou código
    codigo_escola: ano ou código
    media_horas_aula_diaria_infantil_creche: horas-aula por dia
    media_horas_aula_diaria_infantil_pre_escola: horas-aula por dia
    media_horas_aula_diaria_infantil_total: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_1: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_2: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_3: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_4: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_5: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_6: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_7: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_8: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_9: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_iniciais: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_finais: horas-aula por dia
    media_horas_aula_diaria_fundamental_total: horas-aula por dia
    media_horas_aula_diaria_medio_serie_1: horas-aula por dia
    media_horas_aula_diaria_medio_serie_2: horas-aula por dia
    media_horas_aula_diaria_medio_serie_3: horas-aula por dia
    media_horas_aula_diaria_medio_serie_4: horas-aula por dia
    media_horas_aula_diaria_medio_nao_seriado: horas-aula por dia
    media_horas_aula_diaria_medio_total: horas-aula por dia
    media_horas_aula_diaria_infantil_total: horas-aula por dia
    media_horas_aula_diaria_fundamental_total: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_iniciais: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_finais: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_2: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_3: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_4: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_5: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_6: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_7: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_8: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_9: horas-aula por dia
    media_horas_aula_diaria_medio_total: horas-aula por dia
    media_horas_aula_diaria_infantil_total: horas-aula por dia
    media_horas_aula_diaria_infantil_creche: horas-aula por dia
    media_horas_aula_diaria_infantil_pre_escola: horas-aula por dia
    media_horas_aula_diaria_fundamental_total: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_iniciais: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_finais: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_1: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_2: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_3: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_4: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_5: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_6: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_7: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_8: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_9: horas-aula por dia
    media_horas_aula_diaria_medio_total: horas-aula por dia
    media_horas_aula_diaria_medio_serie_1: horas-aula por dia
    media_horas_aula_diaria_medio_serie_2: horas-aula por dia
    media_horas_aula_diaria_medio_serie_3: horas-aula por dia
    media_horas_aula_diaria_medio_serie_4: horas-aula por dia
    media_horas_aula_diaria_medio_nao_seriado: horas-aula por dia
    media_horas_aula_diaria_fundamental_total: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_iniciais: horas-aula por dia
    media_horas_aula_diaria_fundamental_anos_finais: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_1: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_2: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_3: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_4: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_5: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_6: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_7: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_8: horas-aula por dia
    media_horas_aula_diaria_fundamental_ano_9: horas-aula por dia
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Indicadores — Média de horas-aula diária

## Resumo

Indicador do Inep com a média de horas-aula diária, calculada a partir do Censo da Educação Básica por etapa de ensino. As planilhas trazem a média por recorte geográfico, localização e rede.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/media-horas-aula-diaria` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano de referência do Censo da Educação Básica |
| Cobertura | 2010 a 2025 |
| Unidade (uma linha) | um recorte (Brasil, região, UF, município ou escola; localização e rede) numa edição, com a média de horas-aula diária por etapa |
| Granularidade | espacial: Brasil, grande região, UF, município e escola, conforme o arquivo; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 32 |
| Unidades de medida | `ano`: ano ou código; `codigo_uf`: ano ou código; `codigo_municipio_ibge`: ano ou código; `codigo_escola`: ano ou código; `media_horas_aula_diaria_infantil_creche`: horas-aula por dia; `media_horas_aula_diaria_infantil_pre_escola`: horas-aula por dia; `media_horas_aula_diaria_infantil_total`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_1`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_2`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_3`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_4`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_5`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_6`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_7`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_8`: horas-aula por dia; `media_horas_aula_diaria_fundamental_ano_9`: horas-aula por dia; `media_horas_aula_diaria_fundamental_anos_iniciais`: horas-aula por dia; `media_horas_aula_diaria_fundamental_anos_finais`: horas-aula por dia; `media_horas_aula_diaria_fundamental_total`: horas-aula por dia; `media_horas_aula_diaria_medio_serie_1`: horas-aula por dia; `media_horas_aula_diaria_medio_serie_2`: horas-aula por dia; `media_horas_aula_diaria_medio_serie_3`: horas-aula por dia; `media_horas_aula_diaria_medio_serie_4`: horas-aula por dia; `media_horas_aula_diaria_medio_nao_seriado`: horas-aula por dia; `media_horas_aula_diaria_medio_total`: horas-aula por dia |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 48 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/2025/HAD_2025_BRASIL_REGIOES_UFS.zip`.
- No bruto, cada arquivo se chama `indicadores/media-horas-aula-diaria/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.

## Conteúdo

- Título das planilhas: "Média de Horas-Aula Diária".
- Nota da fonte: só entram as turmas de escolarização na modalidade regular.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2010 | `media_horas_aula_brasil` (24); `media_horas_aula_regies` (24); `media_horas_aula_ufs` (26) |
| 2011 | `horas_aula_brasil` (24); `horas_aula_regioes` (24); `horas_aula_ufs` (26) |
| 2012 | `horas_aula_brasil` (24); `horas_aula_regioes` (24); `horas_aula_ufs` (26) |
| 2013 | `media_horas_aula_brasil` (24); `media_horas_aula_regies` (24); `media_horas_aula_ufs` (26) |
| 2014 | `media_horas_aula_brasil` (24); `media_horas_aula_regies` (24); `media_horas_aula_ufs` (26) |
| 2015 | `had_brasil` (24); `had_regioes` (24); `had_uf` (26) |
| 2016 | `had_brasil` (24); `had_regioes` (24); `had_ufs` (25) |
| 2017 | `had_brasil_regioes_ufs` (24) |
| 2018 | `had_brasil_regioes_ufs` (24) |
| 2019 | `had_brasil_regioes_ufs` (24) |
| 2020 | `had_brasil_regioes_ufs` (24) |
| 2021 | `had_brasil_regioes_ufs` (24) |
| 2022 | `had_brasil_regioes_ufs` (24) |
| 2023 | `had_brasil_regioes_ufs` (24) |
| 2024 | `had_brasil_regioes_ufs` (24) |
| 2025 | `had_brasil_regioes_ufs` (24); `had_escolas` (28); `had_municipios` (26) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do indicador (ano do Censo da Educação Básica); é igual à partição `ano` do lake. | — | — |
| `abrangencia` | `Abrangência` | texto | Abrangência geográfica da linha: Brasil ou grande região (arquivos de Brasil e de regiões até 2016). | — | 2010 a 2016 |
| `localizacao` | `Localização` | texto | Localização das escolas do recorte: urbana, rural ou total. | — | 2010 a 2025 |
| `dependencia_administrativa` | `Rede` / `Dependência Administrativa` | texto | Dependência administrativa (rede) das escolas do recorte: federal, estadual, municipal, privada, pública ou total, conforme a planilha (cabeçalho «Rede» nos arquivos de Brasil, regiões e UFs até 2015). | — | 2010 a 2025 |
| `media_horas_aula_diaria_infantil_creche` | `Hora-aula diária média - Educação Infantil - Creche` / `Educação Infantil - Creche` | número | Média de horas-aula diárias na etapa «Educação Infantil», recorte «creche», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_infantil_pre_escola` | `Hora-aula diária média - Educação Infantil - Pré-Escola` / `Educação Infantil - Pré-Escola` | número | Média de horas-aula diárias na etapa «Educação Infantil», recorte «pré-escola», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_infantil_total` | `Hora-aula diária média - Educação Infantil - Total Ed. Infantil` / `Hora-aula diária média - Educação Infantil - Total` / `Educação Infantil - Total` | número | Média de horas-aula diárias na etapa «Educação Infantil», recorte «total da etapa», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_1` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 1º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 1º Ano` / `Ensino Fundamental 8 e 9 anos - 1º Ano` / `Ensino Fundamental de 8 e 9 anos - 1º Ano` / `Ensino Fundamental - 1º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «1º ano», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_2` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 1ª Série/ - 2º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 2º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 2º Ano` / `Ensino Fundamental 8 e 9 anos - 2º Ano` / `Ensino Fundamental de 8 e 9 anos - 2º Ano` / `Ensino Fundamental - 2º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «2º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «1ª série/2º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_3` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 2ª Série/ - 3º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 3º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 3º Ano` / `Ensino Fundamental 8 e 9 anos - 3º Ano` / `Ensino Fundamental de 8 e 9 anos - 3º Ano` / `Ensino Fundamental - 3º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «3º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «2ª série/3º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_4` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 3ª Série/ - 4º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 4º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 4º Ano` / `Ensino Fundamental 8 e 9 anos - 4º Ano` / `Ensino Fundamental de 8 e 9 anos - 4º Ano` / `Ensino Fundamental - 4º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «4º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «3ª série/4º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_5` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 4ª Série/ - 5º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 5º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 5º Ano` / `Ensino Fundamental 8 e 9 anos - 5º Ano` / `Ensino Fundamental de 8 e 9 anos - 5º Ano` / `Ensino Fundamental - 5º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «5º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «4ª série/5º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_6` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 5ª Série/ - 6º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 6º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 6º Ano` / `Ensino Fundamental 8 e 9 anos - 6º Ano` / `Ensino Fundamental de 8 e 9 anos - 6º Ano` / `Ensino Fundamental - 6º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «6º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «5ª série/6º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_7` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 6ª Série/ - 7º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 7º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 7º Ano` / `Ensino Fundamental 8 e 9 anos - 7º Ano` / `Ensino Fundamental de 8 e 9 anos - 7º Ano` / `Ensino Fundamental - 7º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «7º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «6ª série/7º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_8` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 7ª Série/ - 8º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 8º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 8º Ano` / `Ensino Fundamental 8 e 9 anos - 8º Ano` / `Ensino Fundamental de 8 e 9 anos - 8º Ano` / `Ensino Fundamental - 8º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «8º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «7ª série/8º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_ano_9` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 8ª Série/ - 9º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 9º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 9º Ano` / `Ensino Fundamental 8 e 9 anos - 9º Ano` / `Ensino Fundamental de 8 e 9 anos - 9º Ano` / `Ensino Fundamental - 9º Ano` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «9º ano», no recorte geográfico da linha. Em 2010 a planilha rotula o mesmo ano como «8ª série/9º ano». | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_anos_iniciais` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 1ª a 4ª Série - 1º ao 5º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 1º ao 5º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 1º ao 5º Ano` / `Ensino Fundamental 8 e 9 anos - Anos Iniciais` / `Ensino Fundamental de 8 e 9 anos - Anos Iniciais` / `Ensino Fundamental - Anos Iniciais` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «anos iniciais (1º ao 5º ano)», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_anos_finais` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 5ª a 8ª Série - 6º ao 9º Ano` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - 6º ao 9º Ano` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - 6º ao 9º Ano` / `Ensino Fundamental 8 e 9 anos - Anos Finais` / `Ensino Fundamental de 8 e 9 anos - Anos Finais` / `Ensino Fundamental - Anos Finais` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «anos finais (6º ao 9º ano)», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_fundamental_total` | `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - TOTAL FUNDAMENTAL 8 E 9 ANOS` / `Hora-aula diária média - Ensino Fundamental 8 e 9 anos - Total` / `Hora-aula diária média - Ensino Fundamental de 8 e 9 anos - Total` / `Ensino Fundamental 8 e 9 anos - Total` / `Ensino Fundamental de 8 e 9 anos - Total` / `Ensino Fundamental - Total` | número | Média de horas-aula diárias na etapa «Ensino Fundamental», recorte «total da etapa», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_medio_serie_1` | `Hora-aula diária média - Ensino Médio - 1ª Série Médio` / `Ensino Médio - 1ª Série` | número | Média de horas-aula diárias na etapa «Ensino Médio», recorte «1ª série», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_medio_serie_2` | `Hora-aula diária média - Ensino Médio - 2ª Série Médio` / `Ensino Médio - 2ª Série` | número | Média de horas-aula diárias na etapa «Ensino Médio», recorte «2ª série», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_medio_serie_3` | `Hora-aula diária média - Ensino Médio - 3ª Série Médio` / `Ensino Médio - 3ª Série` | número | Média de horas-aula diárias na etapa «Ensino Médio», recorte «3ª série», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_medio_serie_4` | `Hora-aula diária média - Ensino Médio - 4ª Série Médio` / `Ensino Médio - 4ª Série` | número | Média de horas-aula diárias na etapa «Ensino Médio», recorte «4ª série», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_medio_nao_seriado` | `Hora-aula diária média - Ensino Médio - Médio Não-Seriado` / `Ensino Médio - Não-Seriado` | número | Média de horas-aula diárias na etapa «Ensino Médio», recorte «não seriado», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `media_horas_aula_diaria_medio_total` | `Hora-aula diária média - Ensino Médio - Total Médio` / `Hora-aula diária média - Ensino Médio - Total` / `Ensino Médio - Total` | número | Média de horas-aula diárias na etapa «Ensino Médio», recorte «total da etapa», no recorte geográfico da linha. | horas-aula por dia | 2010 a 2025 |
| `nome_regiao` | `Região` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste) da escola, do município ou da UF da linha, como a planilha publica (a grafia pode variar entre edições). | — | 2010 a 2025 |
| `sigla_uf` | `UF` / `Sigla da UF` | texto | Sigla da unidade da federação. | — | 2010 a 2025 |
| `codigo_uf` | `Código da UF` | texto | Código IBGE (2 dígitos) da unidade da federação. | — | 2010 a 2015 |
| `nome_municipio` | `Município` / `Nome do Município` | texto | Nome do município, como a planilha publica (cabeçalho «Município», em maiúsculas sem acento em parte das edições, até 2015). | — | 2010 a 2025 |
| `codigo_municipio_ibge` | `Código do Município` | texto | Código IBGE (7 dígitos) do município. | — | 2010 a 2025 |
| `codigo_escola` | `Código da Escola` | texto | Código INEP da escola (8 dígitos). | — | 2010 a 2025 |
| `nome_escola` | `Nome da Escola` | texto | Nome da escola, como a planilha publica. | — | 2010 a 2025 |
| `unidade_geografica` | `Unidade Geográfica` | texto | Unidade geográfica da linha: Brasil, grande região ou UF, pelo nome (arquivos de Brasil, regiões e UFs a partir de 2017). | — | 2017 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/media-horas-aula-diaria`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local de amostra: todas as edições do catálogo para Brasil, regiões e UFs e, nos arquivos de municípios e de escolas, só a edição mais recente (as colunas de identificação desses arquivos podem variar nas edições não amostradas).
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Rótulos de etapa e série que mudam.** Em 2010 a planilha rotula os anos do ensino fundamental como «1ª série/2º ano» etc. e os blocos «1ª a 4ª série/1º ao 5º ano» e «5ª a 8ª série/6º ao 9º ano»; o contrato junta esses cabeçalhos com o ano correspondente e com os anos iniciais e finais (`media_horas_aula_diaria_fundamental_ano_2`, `..._anos_iniciais`, `..._anos_finais`). Os rótulos «Ensino Fundamental 8 e 9 anos», «de 8 e 9 anos» e «Ensino Fundamental» (a partir de 2021) viram as mesmas colunas.
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.

## Exemplos

Primeiras linhas do arquivo `had_brasil_regioes_ufs_2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT unidade_geografica, localizacao, media_horas_aula_diaria_infantil_total
    FROM read_parquet('lake/inep/media-horas-aula-diaria/ano=2025/media-horas-aula-diaria-had-2025-brasil-regioes-ufs__had_brasil_regioes_ufs_2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
