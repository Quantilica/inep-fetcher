---
dataset:
  id: competencias-redacao-enem
  fonte: inep
  titulo: Enem — competências da redação (microdados)
  resumo: 'Notas da redação do Enem por competência (1 a 5) e por avaliador, com a situação da redação, uma linha por inscrito, nas edições de 2019 a 2024.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano, publicada à parte dos microdados do Enem (as seis edições de 2019 a 2024 têm a mesma data de modificação na fonte, 27/07/2026)
  cobertura:
    inicio: '2019'
    fim: '2024'
  unidade: um inscrito no Enem numa edição (inclui quem faltou ou teve a redação sem nota)
  granularidade:
    espacial: nenhuma (o arquivo não traz escola, UF nem município)
    temporal: ano da edição
  formato_bruto: ZIP anual com as pastas DADOS (um CSV em UTF-8, ponto e vírgula), DICIONÁRIO (xlsx e ods), INPUTS (leitura em R, SAS e SPSS) e LEIA-ME (edital e complemento em PDF)
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 37
  unidades_de_medida:
    nota_competencia_1: pontos
    nota_competencia_2: pontos
    nota_competencia_3: pontos
    nota_competencia_4: pontos
    nota_competencia_5: pontos
    nota_redacao: pontos
    nota_redacao_avaliador_1: pontos
    nota_competencia_1_avaliador_1: pontos
    nota_competencia_2_avaliador_1: pontos
    nota_competencia_3_avaliador_1: pontos
    nota_competencia_4_avaliador_1: pontos
    nota_competencia_5_avaliador_1: pontos
    nota_redacao_avaliador_2: pontos
    nota_competencia_1_avaliador_2: pontos
    nota_competencia_2_avaliador_2: pontos
    nota_competencia_3_avaliador_2: pontos
    nota_competencia_4_avaliador_2: pontos
    nota_competencia_5_avaliador_2: pontos
    nota_redacao_avaliador_3: pontos
    nota_competencia_1_avaliador_3: pontos
    nota_competencia_2_avaliador_3: pontos
    nota_competencia_3_avaliador_3: pontos
    nota_competencia_4_avaliador_3: pontos
    nota_competencia_5_avaliador_3: pontos
    nota_redacao_avaliador_4: pontos
    nota_competencia_1_avaliador_4: pontos
    nota_competencia_2_avaliador_4: pontos
    nota_competencia_3_avaliador_4: pontos
    nota_competencia_4_avaliador_4: pontos
    nota_competencia_5_avaliador_4: pontos
  dados_pessoais:
  - coluna: codigo_inscricao
    categoria: identificador do participante (número de inscrição mascarado pela fonte)
  eras: []
  revisado_em: '2026-12-25'
  versao_fetcher: 0.15.1
---

# Enem — competências da redação (microdados)

## Resumo

Notas da prova de redação do Enem detalhadas por competência (as cinco competências da matriz de correção) e por avaliador, mais a situação da redação (sem problemas, anulada, em branco, fuga ao tema etc.). É uma linha por inscrito, com o número de inscrição mascarado e o ano da edição, e nenhuma outra característica do participante: para escola, UF, sexo, cor ou raça e demais notas é preciso o dataset `enem` da mesma edição. O Inep publica estes arquivos à parte dos microdados do Enem, na mesma página, desde as edições de 2019.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/competencias-redacao-enem` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano, publicada à parte dos microdados do Enem (as seis edições de 2019 a 2024 têm a mesma data de modificação na fonte, 27/07/2026) |
| Cobertura | 2019 a 2024 |
| Unidade (uma linha) | um inscrito no Enem numa edição (inclui quem faltou ou teve a redação sem nota) |
| Granularidade | espacial: nenhuma (o arquivo não traz escola, UF nem município); temporal: ano da edição |
| Formato bruto | ZIP anual com as pastas DADOS (um CSV em UTF-8, ponto e vírgula), DICIONÁRIO (xlsx e ods), INPUTS (leitura em R, SAS e SPSS) e LEIA-ME (edital e complemento em PDF) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 37 |
| Unidades de medida | `nota_competencia_1`: pontos; `nota_competencia_2`: pontos; `nota_competencia_3`: pontos; `nota_competencia_4`: pontos; `nota_competencia_5`: pontos; `nota_redacao`: pontos; `nota_redacao_avaliador_1`: pontos; `nota_competencia_1_avaliador_1`: pontos; `nota_competencia_2_avaliador_1`: pontos; `nota_competencia_3_avaliador_1`: pontos; `nota_competencia_4_avaliador_1`: pontos; `nota_competencia_5_avaliador_1`: pontos; `nota_redacao_avaliador_2`: pontos; `nota_competencia_1_avaliador_2`: pontos; `nota_competencia_2_avaliador_2`: pontos; `nota_competencia_3_avaliador_2`: pontos; `nota_competencia_4_avaliador_2`: pontos; `nota_competencia_5_avaliador_2`: pontos; `nota_redacao_avaliador_3`: pontos; `nota_competencia_1_avaliador_3`: pontos; `nota_competencia_2_avaliador_3`: pontos; `nota_competencia_3_avaliador_3`: pontos; `nota_competencia_4_avaliador_3`: pontos; `nota_competencia_5_avaliador_3`: pontos; `nota_redacao_avaliador_4`: pontos; `nota_competencia_1_avaliador_4`: pontos; `nota_competencia_2_avaliador_4`: pontos; `nota_competencia_3_avaliador_4`: pontos; `nota_competencia_4_avaliador_4`: pontos; `nota_competencia_5_avaliador_4`: pontos |
| Dados pessoais | `codigo_inscricao` (identificador do participante (número de inscrição mascarado pela fonte)) |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.15.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/competencias_redacao_enem_<ano>.zip` para os anos de 2019 a 2024 (grupo `competencias_redacao_enem`, apelido `redacao`). A página do Enem lista os seis arquivos; nenhuma edição de 2025 estava publicada em 2026-12-25.
- No bruto, o arquivo se chama `competencias-redacao-enem/competencias-redacao-enem-microdados_<ano>@AAAAMMDD.zip`, em que o sufixo é a data de modificação na fonte (`20260727` nas seis).
- Tamanho dos ZIP: 2019, 494.209.982 bytes; 2020, 491.180.900; 2021, 316.667.126; 2022, 327.416.062; 2023, 377.423.159; 2024, 417.488.311 (lidos no cabeçalho HTTP em 2026-12-25).
- Cada ZIP tem `COMPETENCIAS_REDACAO_<ano>/DADOS/COMPETENCIAS_REDACAO_<ano>.csv` (de 316 MB, em 2021, a 493 MB, em 2019, descompactado), o dicionário de variáveis, os programas de leitura e o edital do Enem da edição. O conversor lê só o CSV de `DADOS`.
- Linhas de dados conferidas no CSV bruto em 2026-12-25 (linhas menos o cabeçalho): 2019, 5.095.171; 2020, 5.783.109; 2021, 3.389.832; 2022, 3.476.105; 2023, 3.933.955; 2024, 4.332.944. O Parquet tem o mesmo número de linhas em cada edição.

## Conteúdo

- **Os seis CSV têm o mesmo cabeçalho de 37 colunas**, na mesma ordem: o número de inscrição, o ano, a nota final e a situação da redação, e, para cada um de quatro corretores, a situação, a nota total e as cinco notas por competência.
- **Nota final (`nota_redacao`, `nota_competencia_1` a `5`).** Média das notas dos avaliadores considerados válidos pelas regras do edital, de 0 a 1.000 pontos; cada competência vale 0, 20, 40, até 200 pontos, em passos de 20.
- **Avaliadores.** O avaliador 1 e o 2 corrigem a redação; o 3 ("se convocado", diz o dicionário) e o 4 (banca de três avaliadores, "se convocada") só têm dados nos casos que o edital manda para nova correção. Linhas com situação do avaliador 3 e do 4, por edição: 2019, 1.143.226 e 138.338; 2020, 870.905 e 113.882; 2021, 536.725 e 55.938; 2022, 587.352 e 64.676; 2023, 988.100 e 185.447; 2024, 1.039.551 e 171.463. As colunas dos avaliadores que não foram convocados ficam vazias.
- **Situação da redação** (`codigo_tipo_status_redacao`): 1 = sem problemas; 2 = anulada; 3 = cópia do texto motivador; 4 = em branco; 6 = fuga ao tema; 7 = não atendimento ao tipo textual; 8 = texto insuficiente; 9 = parte desconectada. **Em 2019 e 2020 a coluna só traz 1 ou vazio**: as redações com problema e as de quem faltou ficam sem situação e sem nota. De 2021 em diante os códigos 2 a 9 aparecem, com nota 0. Em 2024: 3.002.710 sem problemas, 1.164.989 sem situação (ausentes), 89.792 em branco, 33.354 fuga ao tema, 17.724 cópia do texto motivador, 14.387 texto insuficiente, 4.397 parte desconectada, 3.159 fora do tipo textual e 2.432 anuladas.

Arquivos do lake por ano (conferido em 2026-12-25 num lake de ensaio, com o conversor deste ramo):

| Ano | Arquivos (colunas) | Linhas |
|---|---|---|
| 2019 | 1 (37) | 5.095.171 |
| 2020 | 1 (37) | 5.783.109 |
| 2021 | 1 (37) | 3.389.832 |
| 2022 | 1 (37) | 3.476.105 |
| 2023 | 1 (37) | 3.933.955 |
| 2024 | 1 (37) | 4.332.944 |

## Variáveis

As descrições e os códigos vêm do dicionário de variáveis que acompanha cada ZIP (as seis edições o trazem igual). Os nomes são os mesmos que o dataset `enem` dá às colunas de redação (`codigo_inscricao`, `ano_realizacao`, `nota_competencia_1` a `5`, `nota_redacao` e as dos avaliadores), o que dá a ligação com os microdados do Enem pela edição e pelo número de inscrição.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_inscricao` | `NU_INSCRICAO` | texto | Número de inscrição do participante (identificador, não um número para cálculo). | — | 2019 a 2024 |
| `ano_realizacao` | `NU_ANO` | inteiro | Ano da edição do Enem, como gravado em cada arquivo de dados; a partição `ano` do lake traz o mesmo ano. | — | 2019 a 2024 |
| `codigo_tipo_status_redacao` | `TP_STATUS_REDACAO` | texto | Situação da redação do participante. Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2019 a 2024 |
| `nota_competencia_1` | `NU_NOTA_COMP1` | número | Nota média da competência 1 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) – Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | pontos | 2019 a 2024 |
| `nota_competencia_2` | `NU_NOTA_COMP2` | número | Nota média da competência 2 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | pontos | 2019 a 2024 |
| `nota_competencia_3` | `NU_NOTA_COMP3` | número | Nota média da competência 3 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | pontos | 2019 a 2024 |
| `nota_competencia_4` | `NU_NOTA_COMP4` | número | Nota média da competência 4 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | pontos | 2019 a 2024 |
| `nota_competencia_5` | `NU_NOTA_COMP5` | número | Nota média da competência 5 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | pontos | 2019 a 2024 |
| `nota_redacao` | `NU_NOTA_REDACAO` | número | Nota final da prova de redação. | pontos | 2019 a 2024 |
| `codigo_tipo_status_redacao_avaliador_1` | `TP_STATUS_REDACAO_AV1` | texto | Situação da redação do participante atribuída pelo avaliador 1. Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2019 a 2024 |
| `nota_redacao_avaliador_1` | `NU_NOTA_AV1` | número | Nota da prova de redação atribuída pelo avaliador 1. | — | 2019 a 2024 |
| `nota_competencia_1_avaliador_1` | `NU_NOTA_COMP1_AV1` | número | Nota da competência 1 atribuída pelo avaliador 1 - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2019 a 2024 |
| `nota_competencia_2_avaliador_1` | `NU_NOTA_COMP2_AV1` | número | Nota da competência 2 atribuída pelo avaliador 1 - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2019 a 2024 |
| `nota_competencia_3_avaliador_1` | `NU_NOTA_COMP3_AV1` | número | Nota da competência 3 atribuída pelo avaliador 1 - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2019 a 2024 |
| `nota_competencia_4_avaliador_1` | `NU_NOTA_COMP4_AV1` | número | Nota da competência 4 atribuída pelo avaliador 1 - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2019 a 2024 |
| `nota_competencia_5_avaliador_1` | `NU_NOTA_COMP5_AV1` | número | Nota da competência 5 atribuída pelo avaliador 1 - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2019 a 2024 |
| `codigo_tipo_status_redacao_avaliador_2` | `TP_STATUS_REDACAO_AV2` | texto | Situação da redação do participante atribuída pelo avaliador 2. Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2019 a 2024 |
| `nota_redacao_avaliador_2` | `NU_NOTA_AV2` | número | Nota da prova de redação atribuída pelo avaliador 2. | — | 2019 a 2024 |
| `nota_competencia_1_avaliador_2` | `NU_NOTA_COMP1_AV2` | número | Nota da competência 1 atribuída pelo avaliador 2 - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2019 a 2024 |
| `nota_competencia_2_avaliador_2` | `NU_NOTA_COMP2_AV2` | número | Nota da competência 2 atribuída pelo avaliador 2 - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2019 a 2024 |
| `nota_competencia_3_avaliador_2` | `NU_NOTA_COMP3_AV2` | número | Nota da competência 3 atribuída pelo avaliador 2 - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2019 a 2024 |
| `nota_competencia_4_avaliador_2` | `NU_NOTA_COMP4_AV2` | número | Nota da competência 4 atribuída pelo avaliador 2 - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2019 a 2024 |
| `nota_competencia_5_avaliador_2` | `NU_NOTA_COMP5_AV2` | número | Nota da competência 5 atribuída pelo avaliador 2 - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2019 a 2024 |
| `codigo_tipo_status_redacao_avaliador_3` | `TP_STATUS_REDACAO_AV3` | texto | Situação da redação do participante atribuída pelo avaliador 3 (se convocado). Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2019 a 2024 |
| `nota_redacao_avaliador_3` | `NU_NOTA_AV3` | número | Nota da prova de redação atribuída pelo avaliador 3 (se convocado). | — | 2019 a 2024 |
| `nota_competencia_1_avaliador_3` | `NU_NOTA_COMP1_AV3` | número | Nota da competência 1 atribuída pelo avaliador 3 (se convocado) - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2019 a 2024 |
| `nota_competencia_2_avaliador_3` | `NU_NOTA_COMP2_AV3` | número | Nota da competência 2 atribuída pelo avaliador 3 (se convocado) - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2019 a 2024 |
| `nota_competencia_3_avaliador_3` | `NU_NOTA_COMP3_AV3` | número | Nota da competência 3 atribuída pelo avaliador 3 (se convocado) - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2019 a 2024 |
| `nota_competencia_4_avaliador_3` | `NU_NOTA_COMP4_AV3` | número | Nota da competência 4 atribuída pelo avaliador 3 (se convocado) - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2019 a 2024 |
| `nota_competencia_5_avaliador_3` | `NU_NOTA_COMP5_AV3` | número | Nota da competência 5 atribuída pelo avaliador 3 (se convocado) - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2019 a 2024 |
| `codigo_tipo_status_redacao_avaliador_4` | `TP_STATUS_REDACAO_AV4` | texto | Situação da redação do participante atribuída por banca composta por 3 avaliadores (se convocada). Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2019 a 2024 |
| `nota_redacao_avaliador_4` | `NU_NOTA_AV4` | número | Nota da prova de redação atribuída por banca composta por 3 avaliadores (se convocada). | — | 2019 a 2024 |
| `nota_competencia_1_avaliador_4` | `NU_NOTA_COMP1_AV4` | número | Nota da competência 1 atribuída por banca composta por 3 avaliadores (se convocada) - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2019 a 2024 |
| `nota_competencia_2_avaliador_4` | `NU_NOTA_COMP2_AV4` | número | Nota da competência 2 por banca composta por 3 avaliadores (se convocada) - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2019 a 2024 |
| `nota_competencia_3_avaliador_4` | `NU_NOTA_COMP3_AV4` | número | Nota da competência 3 por banca composta por 3 avaliadores (se convocada) - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2019 a 2024 |
| `nota_competencia_4_avaliador_4` | `NU_NOTA_COMP4_AV4` | número | Nota da competência 4 por banca composta por 3 avaliadores (se convocada) - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2019 a 2024 |
| `nota_competencia_5_avaliador_4` | `NU_NOTA_COMP5_AV4` | número | Nota da competência 5 por banca composta por 3 avaliadores (se convocada) - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2019 a 2024 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2): o número de inscrição e as situações como texto, o ano como inteiro e as notas como número, sem coluna nula e sem perda de linha.
- Dataset `inep/competencias-redacao-enem`, particionado por `ano`, com um Parquet por edição, no padrão `competencias-redacao-enem-microdados_<ano>__competencias_redacao_<ano>.parquet`.
- A partição `ano` é a edição, tirada do nome do arquivo; `ano_realizacao` é o ano gravado dentro do CSV (igual).
- O contrato foi montado a partir do do `enem` (mesmos nomes e descrições das 37 colunas): se o Inep mudar o cabeçalho de uma edição, a conversão dessa edição falha, com o nome da coluna na mensagem, até alguém declará-la.

## Cuidados de uso

- **Ausentes e sem nota na mesma tabela.** A tabela traz todo inscrito, não só quem fez a redação. Filtre `codigo_tipo_status_redacao` = '1' para as redações com nota válida.
- **Redação com problema: nota 0 ou vazia, conforme a edição.** De 2021 a 2024 as situações 2 a 9 trazem nota 0 (em 2024, as 165.245 redações com problema); em 2019 e 2020 essas redações vêm sem situação e sem nota. Entre as redações sem problemas (situação 1) a menor nota é 40 em todas as edições. Calcule médias sobre a situação 1, nunca sobre as linhas com nota.
- **Sem escola nem local.** Para segmentar por escola, UF, dependência administrativa ou perfil, junte com o dataset `enem` por `ano_realizacao` e `codigo_inscricao`. A ligação por número de inscrição depende de a fonte manter a mesma máscara nos dois arquivos; confira o casamento antes de usá-la (não foi verificado no ensaio, que só tinha estes arquivos).
- **Sem 2025 ainda.** O Inep publicou as competências de 2019 a 2024; o catálogo avisa pela descoberta (`inep discover`) quando um arquivo novo aparecer na página do Enem.
- **Dados pessoais.** O número de inscrição é um identificador mascarado; a tabela não traz nome nem outras características do participante.

## Exemplos

Média das cinco competências e da nota final, por edição, só das redações sem problemas:

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS redacoes,
           round(avg(nota_competencia_1), 1) AS c1, round(avg(nota_competencia_2), 1) AS c2,
           round(avg(nota_competencia_3), 1) AS c3, round(avg(nota_competencia_4), 1) AS c4,
           round(avg(nota_competencia_5), 1) AS c5, round(avg(nota_redacao), 1) AS nota_final
    FROM read_parquet('lake/inep/competencias-redacao-enem/ano=*/*.parquet', hive_partitioning = true)
    WHERE codigo_tipo_status_redacao = '1'
    GROUP BY ano
    ORDER BY ano
""").show()
```

## Referências

- Microdados do Enem (arquivos de competências da redação): https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem
- Dicionário de variáveis e edital, dentro de cada ZIP em https://download.inep.gov.br/microdados/competencias_redacao_enem_<ano>.zip
