---
dataset:
  id: pnd
  fonte: inep
  titulo: PND 2025 — Prova Nacional Docente (microdados)
  resumo: 'Microdados da Prova Nacional Docente 2025: resultados e questionário dos concluintes de licenciatura do Enade e dos demais participantes graduados em licenciatura, em 13 arquivos.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/pnd
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; a edição de 2025 é a primeira (prova aplicada em 26/10/2025 e reaplicada em 30/11/2025)
  cobertura:
    inicio: '2025'
    fim: '2025'
  unidade: um participante inscrito na PND 2025, em cada arquivo, sem ligação entre arquivos; na tabela de parâmetros, um item de prova por área
  granularidade:
    espacial: área de avaliação (`codigo_grupo`), com município e UF do local de prova
    temporal: ano da edição (2025)
  formato_bruto: RAR (`microdados_pnd_2025.rar`) com as pastas 1.LEIA-ME (manual, questionário contextual em PDF, dicionário em xlsx e ods) e 2.DADOS (13 TXT com ponto e vírgula e CRLF, mais a tabela de parâmetros dos itens em xlsx e ods)
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 47
  unidades_de_medida:
    numero_item_prova_1: número do item (sem unidade)
    numero_item_prova_2: número do item (sem unidade)
    numero_item_prova_3: número do item (sem unidade)
    numero_item_prova_4: número do item (sem unidade)
    numero_item_prova_5: número do item (sem unidade)
    item_mantido: indicador 0 ou 1
    correlacao_bisserial: correlação (de -1 a 1)
    parametro_dificuldade_b: parâmetro de dificuldade na escala da TRI
    infit: estatística de ajuste (sem unidade)
    outfit: estatística de ajuste (sem unidade)
    codigo_grupo: código da área (sem unidade)
  dados_pessoais:
  - coluna: sexo
    categoria: sexo do participante
  - coluna: idade
    categoria: idade do participante (da base da Receita Federal)
  - coluna: resposta_questionario_01
    categoria: estado civil
  - coluna: resposta_questionario_02
    categoria: cor ou raça declarada
  - coluna: resposta_questionario_03
    categoria: deficiência, transtorno global do desenvolvimento ou altas habilidades
  - coluna: resposta_questionario_04
    categoria: renda familiar
  - coluna: resposta_questionario_07
    categoria: escolaridade, trabalho e experiência como professor
  - coluna: resposta_questionario_08
    categoria: escolaridade, trabalho e experiência como professor
  - coluna: resposta_questionario_09
    categoria: escolaridade, trabalho e experiência como professor
  - coluna: resposta_questionario_05
    categoria: escolaridade, trabalho e experiência como professor
  - coluna: resposta_questionario_06
    categoria: escolaridade, trabalho e experiência como professor
  - coluna: codigo_municipio_prova
    categoria: local de prova do participante
  - coluna: sigla_uf_municipio_prova
    categoria: local de prova do participante
  - coluna: vetor_gabarito_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: vetor_respostas_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: vetor_acertos_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: proficiencia
    categoria: desempenho individual do participante na prova
  - coluna: nota_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: nota_discursiva
    categoria: desempenho individual do participante na prova
  - coluna: nota_geral
    categoria: desempenho individual do participante na prova
  - coluna: quantidade_acertos
    categoria: desempenho individual do participante na prova
  eras:
  - desde: '2025'
    mudanca: primeira edição da PND; versão original dos microdados de 04/05/2026, com revisões do manual em 25/05/2026 e 09/09/2026
  revisado_em: '2026-12-09'
  versao_fetcher: 0.13.0
---

# PND 2025 — Prova Nacional Docente (microdados)

## Resumo

Microdados da Prova Nacional Docente (PND), exame anual do Ministério da Educação e do Inep, instituído em 2025 como um dos eixos do Programa Mais Professores (Decreto nº 12.358, de 14/01/2025), para auxiliar estados e municípios a selecionar professores para as suas redes. A PND de 2025 usou as matrizes e os instrumentos da avaliação teórica do Enade das Licenciaturas, em 17 áreas, e tem dois públicos: os concluintes de licenciatura participantes do Enade das Licenciaturas e os demais participantes, graduados em licenciatura. Por exigência da LGPD, os dados vêm em 13 arquivos ordenados por variáveis diferentes, ligados só pela área (`codigo_grupo`); o desempenho e as respostas ao Questionário Contextual de um mesmo participante não podem ser ligados.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/pnd` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/pnd |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; a edição de 2025 é a primeira (prova aplicada em 26/10/2025 e reaplicada em 30/11/2025) |
| Cobertura | 2025 a 2025 |
| Unidade (uma linha) | um participante inscrito na PND 2025, em cada arquivo, sem ligação entre arquivos; na tabela de parâmetros, um item de prova por área |
| Granularidade | espacial: área de avaliação (`codigo_grupo`), com município e UF do local de prova; temporal: ano da edição (2025) |
| Formato bruto | RAR (`microdados_pnd_2025.rar`) com as pastas 1.LEIA-ME (manual, questionário contextual em PDF, dicionário em xlsx e ods) e 2.DADOS (13 TXT com ponto e vírgula e CRLF, mais a tabela de parâmetros dos itens em xlsx e ods) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 49 |
| Unidades de medida | `numero_item_prova_1`: número do item (sem unidade); `numero_item_prova_2`: número do item (sem unidade); `numero_item_prova_3`: número do item (sem unidade); `numero_item_prova_4`: número do item (sem unidade); `numero_item_prova_5`: número do item (sem unidade); `item_mantido`: indicador 0 ou 1; `correlacao_bisserial`: correlação (de -1 a 1); `parametro_dificuldade_b`: parâmetro de dificuldade na escala da TRI; `infit`: estatística de ajuste (sem unidade); `outfit`: estatística de ajuste (sem unidade); `codigo_grupo`: código da área (sem unidade) |
| Dados pessoais | `sexo` (sexo do participante); `idade` (idade do participante (da base da Receita Federal)); `resposta_questionario_01` (estado civil); `resposta_questionario_02` (cor ou raça declarada); `resposta_questionario_03` (deficiência, transtorno global do desenvolvimento ou altas habilidades); `resposta_questionario_04` (renda familiar); `resposta_questionario_07` (escolaridade, trabalho e experiência como professor); `resposta_questionario_08` (escolaridade, trabalho e experiência como professor); `resposta_questionario_09` (escolaridade, trabalho e experiência como professor); `resposta_questionario_05` (escolaridade, trabalho e experiência como professor); `resposta_questionario_06` (escolaridade, trabalho e experiência como professor); `codigo_municipio_prova` (local de prova do participante); `sigla_uf_municipio_prova` (local de prova do participante); `vetor_gabarito_objetiva` (desempenho individual do participante na prova); `vetor_respostas_objetiva` (desempenho individual do participante na prova); `vetor_acertos_objetiva` (desempenho individual do participante na prova); `proficiencia` (desempenho individual do participante na prova); `nota_objetiva` (desempenho individual do participante na prova); `nota_discursiva` (desempenho individual do participante na prova); `nota_geral` (desempenho individual do participante na prova); `quantidade_acertos` (desempenho individual do participante na prova) |
| Eras | 2025: primeira edição da PND; versão original dos microdados de 04/05/2026, com revisões do manual em 25/05/2026 e 09/09/2026 |
| Revisado em | 2026-12-09 |
| Versão do fetcher | 0.13.0 |

## Origem e coleta

- **URL do arquivo.** A fonte publica `https://download.inep.gov.br/microdados/microdados_pnd_2025.rar` (RAR, 44.084.875 bytes; última modificação na fonte em 2026-09-09; a página diz "Arquivo atualizado em 09/09/2026"; conferido em 2026-12-09, resposta 200). Até a versão 0.13.0 o catálogo do fetcher pedia `microdados_pnd_2025.zip`, que responde 404 e que a verificação de frescor tratava como indisponível, sem erro: a coleta não baixou nada e a pasta do dataset ficou vazia. O catálogo passa a pedir o `.rar`. A amostra do lake desta documentação foi obtida desse RAR.
- No bruto, o arquivo fica em `pnd/pnd-microdados_2025@AAAAMMDD.rar`, em que o sufixo é a data de modificação na fonte.
- O RAR tem `Microdados_PND_2025/1.LEIA-ME` (manual do usuário de 09/09/2026, `QUESTIONARIO_CONTEXTUAL_PND.pdf` e o dicionário de arquivos e variáveis em xlsx e ods, cujo nome traz a data "09-09-2029", provável erro de ano) e `2.DADOS` com `microdados2025_pnd_arq1.txt` a `arq13.txt` e `microdados2025_parametros_itens` em xlsx e ods. O arquivo `arq1` tem 371.539.465 bytes descompactado; os demais, entre 15,0 e 16,1 MB.
- Cada um dos 13 TXT tem 1.087.359 linhas de dados (conferido na fonte em 2026-11-15).
- O histórico de alterações do manual registra a versão original de 04/05/2026; em 25/05/2026, a padronização do texto das categorias de `DS_VT_GAB_OBJ` e `DS_VT_ACE_OBJ` e a correção da descrição das categorias de `NU_QUESTAO_04` e `TP_INSCRICAO_PND`; e, em 09/09/2026, a descrição da estrutura de `DS_VT_ACE_OBJ`.

## Conteúdo

- **Dois públicos.** Segundo o manual, a PND é composta por dois públicos: os estudantes concluintes que fizeram a avaliação teórica do Enade das Licenciaturas e os demais participantes, graduados em licenciatura. A coluna `codigo_tipo_inscricao` diz o perfil: 1 = concluinte do Enade, 2 = demais participantes e 3 = concluinte do Enade que optou por fazer a prova em outra área. Contagens na fonte: 283.015 concluintes (1), 794.251 demais participantes (2) e 10.093 concluintes que mudaram de área (3).
- **Questionários.** Os concluintes respondem ao Questionário do Estudante, cujas respostas estão nos microdados do Enade das Licenciaturas, não aqui. Os demais participantes respondem ao Questionário Contextual (perfil socioeconômico, experiência docente e interesse na PND), cujas respostas estão nestes microdados (`resposta_questionario_01` a `resposta_questionario_10`). Todos podem responder ao Questionário de Percepção de Prova (`resposta_percepcao_prova_1` a `resposta_percepcao_prova_9`).
- **Áreas.** 17 áreas, como as do Enade das Licenciaturas: Artes Visuais, Ciências Biológicas, Ciência da Computação, Ciências Sociais, Educação Física, Filosofia, Física, Geografia, História, Letras (Português, Português e Espanhol, Português e Inglês, Inglês), Matemática, Música, Pedagogia e Química.
- **Por que há 13 arquivos.** Para atender à LGPD, os dados vêm em arquivos distintos, ordenados por variáveis diferentes; só é possível agrupá-los por `codigo_grupo`, e não por participante. Os resultados de concluintes de cursos com um único participante com presença válida foram excluídos (também dos microdados do Enade das Licenciaturas).
- **O que é cada `arqN`:**

| Arquivo | Conteúdo (do dicionário de arquivos do Inep) | Colunas |
|---|---|---|
| `microdados2025_pnd_arq1` | área, município e UF do local de prova, perfil do participante, reaplicação, caderno, vetores, presença, situação na parte discursiva, proficiência, notas, acertos e respostas do Questionário de Percepção de Prova | `ano`, `codigo_grupo`, `codigo_municipio_prova`, `sigla_uf_municipio_prova`, `codigo_tipo_inscricao`, `prova_reaplicacao`, `codigo_caderno` a `resposta_percepcao_prova_9` (26 colunas) |
| `arq2` | sexo | `sexo` |
| `arq3` | idade no dia da prova | `idade` |
| `arq4` a `arq13` | uma questão do Questionário Contextual por arquivo, na ordem (`arq4` é `resposta_questionario_01`, `arq5` é `resposta_questionario_02` e assim até `arq13`, que é `resposta_questionario_10`): estado civil, cor ou raça, deficiência, renda, tempo desde a conclusão da licenciatura, escolaridade, trabalho atual, experiência como professor, carga horária semanal e interesse em participar da PND | `resposta_questionario_01` a `resposta_questionario_10` |
| `parametros_itens` | tabela de parâmetros dos itens por área (`codigo_grupo`): número do item em cada caderno, se foi mantido, correlação bisserial, parâmetro de dificuldade e ajustes INFIT e OUTFIT | colunas em maiúsculas |

- A pesquisa individualizada só é possível pelo Serviço de Acesso a Dados Protegidos (Sedap) do Inep, segundo o manual.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2025 | 14 arquivos, de 3 a 26 colunas |

## Variáveis

As descrições e os códigos vêm do dicionário de variáveis (xlsx), aba `DICIONÁRIO_DE_VARIAVÉIS`; a tabela de parâmetros dos itens não tem dicionário nesta edição (as descrições de suas colunas são as do dicionário do Enamed, que traz a mesma tabela, e as colunas estão em maiúsculas no lake).
A coluna *Arquivos* indica em qual arquivo `arqN` do lake a coluna aparece; `ano` e `codigo_grupo` estão em todos os arquivos de `arq1` a `arq13`. As respostas do Questionário Contextual são letras (A, B, …); `.` marca "sem resposta".

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_grupo` | `CO_GRUPO` / `CO_GRUPO` | texto | Código da área de enquadramento na PND, na tabela de parâmetros dos itens (coluna em maiúsculas, distinta de `co_grupo`); não consta do dicionário desta edição. | — | 2025 |
| `numero_item_prova_1` | `NU_ITEM_PROVA_1` | inteiro | Número do item na prova 1 (caderno 1) (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `numero_item_prova_2` | `NU_ITEM_PROVA_2` | inteiro | Número do item na prova 2 (caderno 2) (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `numero_item_prova_3` | `NU_ITEM_PROVA_3` | inteiro | Número do item na prova 3 (caderno 3); a numeração dos cadernos segue a coluna de mesmo nome (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `numero_item_prova_4` | `NU_ITEM_PROVA_4` | inteiro | Número do item na prova 4 (caderno 4); a numeração dos cadernos segue a coluna de mesmo nome (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `item_mantido` | `ITEM_MANTIDO` | lógico | Indica se o item foi mantido no cálculo (1 = sim, 0 = não) (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2025 |
| `correlacao_bisserial` | `COR_BISSERIAL` | número | Correlação bisserial do item (de -1 a 1) (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `parametro_dificuldade_b` | `PARAMETRO_B` | número | Parâmetro de dificuldade do item na TRI (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `infit` | `INFIT` | número | Estatística de ajuste INFIT na TRI (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `outfit` | `OUTFIT` | número | Estatística de ajuste OUTFIT na TRI (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `numero_item_prova_5` | `NU_ITEM_PROVA_5` | inteiro | Número do item na prova 5 (caderno 5, o da reaplicação); a numeração dos cadernos segue a coluna de mesmo nome (descrição do dicionário do Enamed para a coluna de mesmo nome; o dicionário da PND não descreve a tabela de parâmetros). | — | 2025 |
| `ano` | `NU_ANO` | inteiro | Ano de realização do exame (2025). | — | — |
| `codigo_municipio_prova` | `CO_MUNICIPIO_PROVA` | texto | Código do município do local de prova (Entre 1100015 e 5300108 (Identificação do Município conforme IBGE - Ir para Planilha MUNICÍPIOS)). | — | 2025 |
| `sigla_uf_municipio_prova` | `SG_UF_MUNICIPIO_PROVA` | texto | Sigla da UF do município do local de prova (Conforme código do IBGE; Rondônia (RO); Acre (AC); Amazonas (AM); Roraima (RR); Pará (PA); Amapa (AP); Tocantins (TO); Maranhão (MA); Piauí (PI); Ceará (CE); Rio Grande do Norte (RN); Paraíba (PB); Pernambuco (PE); Alagoas (AL); Sergipe (SE); Bahia (BA); Minas gerais (MG); Espírito Santo (ES); Rio de Janeiro (RJ); São Paulo (SP); Paraná (PR); Santa Catarina (SC); Rio Grande do Sul (RS); Mato Grosso do Sul (MS); Mato Grosso (MT); Goiás (GO); Distrito federal (DF)). | — | 2025 |
| `codigo_tipo_inscricao` | `TP_INSCRICAO_PND` | texto | Perfil de participante na PND (Identifica a origem da inscrição do estudante no PROVA_DOCENTE.Valores possíveis:). | — | 2025 |
| `prova_reaplicacao` | `IN_REAPLICACAO` | lógico | Indicação da prova válida para o inscrito: aplicação ou reaplicação. Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2025 |
| `codigo_caderno` | `CO_CADERNO` | texto | Código do caderno (Códigos dos cadernos 1 a 4 referentes a aplicação e código do caderno 5 à reaplicação). | — | 2025 |
| `vetor_gabarito_objetiva` | `DS_VT_GAB_OBJ` | texto | Vetor que representa o gabarito final da prova. (1 letra por item (intervalo de A a D)). | — | 2025 |
| `vetor_respostas_objetiva` | `DS_VT_ESC_OBJ` | texto | Vetor que representa a escolha de resposta da prova. A ordem das questões está de acordo ordem de caderno, consultar variável CO_CADERNO. (1 letra por item (intervalo de A a D)). | — | 2025 |
| `vetor_acertos_objetiva` | `DS_VT_ACE_OBJ` | texto | Vetor que representa os acertos da prova, a variável representa o vetor de acertos rotacionados, tendo como base a sequência das questões do Caderno 1. | — | 2025 |
| `codigo_presenca` | `TP_PRES` | texto | Tipo de presença na prova. | — | 2025 |
| `codigo_situacao_prova_discursiva` | `TP_SIT_DISC` | texto | Tipo de situação na parte discursiva (Nota: (*) resultado considerado para o cálculo da nota do estudante;; (**) resultado desconsiderado para o cálculo da nota do estudante.). | — | 2025 |
| `proficiencia` | `PROFICIENCIA` | número | Proficiência da TRI na prova objetiva (valor de theta) (Min = -9,999; Max = 9,999; Se TP_PRES = 222 ou 334, então = .). | — | 2025 |
| `nota_objetiva` | `NT_OBJ` | número | Nota da prova objetiva (Min = 0,00; Max = 100,00; Se TP_PRES = 222 ou 334, então = .). | pontos | 2025 |
| `nota_discursiva` | `NT_DIS` | número | Nota final da questão discursiva (Min = 0,00; Max = 10,00; Se TP_PRES = 222 ou 334, então = .). | pontos (0 a 10) | 2025 |
| `nota_geral` | `NT_GER` | número | Nota Geral na PND (objetiva x 0,8 + 2x discursiva) (Min = 0,0; Max = 100,0; Se TP_PRES = 222 ou 334, então = .). | pontos | 2025 |
| `quantidade_acertos` | `QT_ACERTOS` | inteiro | Quatidade de acertos na prova objetiva (Min = 0; Max = 80). | — | 2025 |
| `resposta_percepcao_prova_1` | `CO_RS_I1` | texto | Qual o grau de dificuldade das questões? (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_2` | `CO_RS_I2` | texto | Qual foi o tempo gasto por você para concluir a prova? (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_3` | `CO_RS_I3` | texto | Em relação ao tempo total de aplicação, você considera que a prova foi (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_4` | `CO_RS_I4` | texto | Os enunciados das questões estavam claros e objetivos? (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_5` | `CO_RS_I5` | texto | As informações/instruções fornecidas para a resolução das questões foram suficientes para resolvê-las? (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_6` | `CO_RS_I6` | texto | Você se deparou com alguma dificuldade ao responder à prova? Qual? (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_7` | `CO_RS_I7` | texto | Considerando as questões da prova, você percebeu que (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_8` | `CO_RS_I8` | texto | Como você avalia a sequência das questões na prova? (. = Sem resposta). | — | 2025 |
| `resposta_percepcao_prova_9` | `CO_RS_I9` | texto | As atividades práticas desenvolvidas ao longo do seu curso contribuíram para a resolução das questões dessa prova? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_07` | `NU_QUESTAO_07` | texto | Você está trabalhando atualmente? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_08` | `NU_QUESTAO_08` | texto | Quanto tempo de experiência como professor(a) você possui? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_09` | `NU_QUESTAO_09` | texto | Qual sua carga horária de trabalho semanal atualmente? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_10` | `NU_QUESTAO_10` | texto | Qual o seu interesse em participar da PND - 2025? (. = Sem resposta). | — | 2025 |
| `sexo` | `TP_SEXO` | texto | Sexo. | — | 2025 |
| `idade` | `NU_IDADE` | inteiro | Idade do inscrito em 26/10/2025 ( aplicação) Idade do inscrito em 30/11/2025 (reaplicação) (Dados provenientes da base da Receita Federal). | — | 2025 |
| `resposta_questionario_01` | `NU_QUESTAO_01` | texto | Qual o seu estado civil? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_02` | `NU_QUESTAO_02` | texto | Qual é a sua cor ou raça? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_03` | `NU_QUESTAO_03` | texto | Você tem alguma deficiência, transtorno global do desenvolvimento ou altas habilidades? (Você pode marcar quantas alternativas considerar necessárias). (. = Sem resposta). | — | 2025 |
| `resposta_questionario_04` | `NU_QUESTAO_04` | texto | Qual a renda total de sua família, incluindo seus rendimentos? (considere como família a sua unidade de origem composta por pessoas que possuem vínculos consanguíneos e/ou de parentesco, todas moradoras do mesmo domicílio). (. = Sem resposta). | — | 2025 |
| `resposta_questionario_05` | `NU_QUESTAO_05` | texto | Há quanto tempo você concluiu o curso de licenciatura? (. = Sem resposta). | — | 2025 |
| `resposta_questionario_06` | `NU_QUESTAO_06` | texto | Qual é o mais alto nível de escolaridade que você concluiu? (. = Sem resposta). | — | 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/pnd`, particionado por `ano` (única partição: 2025); um Parquet por TXT, no padrão `pnd-microdados_2025__microdados2025_pnd_arq<N>.parquet`, mais um Parquet por aba da tabela de parâmetros, `pnd-microdados_2025__microdados2025_parametros_itens_pnd_2025_aplicacao.parquet` e `pnd-microdados_2025__microdados2025_parametros_itens_pnd_2025_reaplicacao.parquet`.
- Nos arquivos `arq1` a `arq13`, os nomes e os tipos vêm do contrato de colunas: as notas e a proficiência (`proficiencia`, `nota_objetiva`, `nota_discursiva`, `nota_geral`, em `arq1`) são decimais lidos com vírgula; as respostas do questionário e os vetores de resposta ficam como texto.
- A coluna `ano` é a edição, tirada do nome do arquivo; `ano` é o ano dentro do dado.

## Cuidados de uso

- **Arquivo em RAR.** A fonte publica `microdados_pnd_2025.rar` (o `.zip` dá 404). Abrir o RAR exige um 7-Zip com suporte a RAR ou a biblioteca `libarchive`; um leitor de ZIP não o abre. Enquanto o catálogo pediu o `.zip` (até a versão 0.13.0), o dataset não chegou ao lake.
- **Não há ligação entre arquivos por participante, e a chave do dataset fica vazia.** A única coluna comum útil é `codigo_grupo` (a área); juntar dois `arqN` por ela multiplica as linhas por área (um produto cartesiano por área, sem sentido por participante). Agregue cada arquivo por área, e por `codigo_tipo_inscricao` quando for o caso, antes de juntar.
- **Decimais com vírgula e `NA`.** O manual manda importar decimais com ponto e valores ausentes como aspas duplas, mas `proficiencia`, `nota_objetiva`, `nota_discursiva` e `nota_geral` vêm com vírgula nos TXT (por exemplo, `-2,46117`) e, para os ausentes, com o texto `NA`. O conversor troca a vírgula por ponto, tipa essas colunas como `double` e grava os `NA` como nulos. 
- **Presença.** `codigo_presenca` na fonte: 555 (presente com resultado válido) em 760.106 linhas, 222 (ausente) em 325.879, 334 (eliminado por participação indevida) em 1.268, 444 (ausente por múltiplas inscrições) em 94 e 888 (presença com resultado desconsiderado pelo Inep) em 12. Os ausentes fazem parte do arquivo; filtre `codigo_presenca` = 555 antes de calcular desempenho.
- **Aplicação e reaplicação.** `prova_reaplicacao` 1 marca quem fez a prova na reaplicação de 30/11/2025 (7.944 linhas) e `codigo_caderno` 5 é o caderno da reaplicação. O xlsx da tabela de parâmetros tem duas abas (aplicação, com 10 colunas, e reaplicação, com 4 colunas e `numero_item_prova_5`), e o lake guarda uma por aba (`..._parametros_itens_pnd_2025_aplicacao` e `..._reaplicacao`); até a versão 0.11 a conversão lia só a primeira aba e a de reaplicação ficava de fora.
- **Nome das colunas da tabela de parâmetros.** Ficam em maiúsculas, e `codigo_grupo` difere de `codigo_grupo` dos outros arquivos só pela caixa: ao unir os arquivos em um motor sem distinção de maiúsculas, as duas colidem.
- **Nota geral.** O dicionário descreve `nota_geral` como "objetiva x 0,8 + 2x discursiva"; o Enade das Licenciaturas, que usa o mesmo instrumento, descreve a nota como 80% da objetiva e 20% da discursiva. Confira antes de reproduzir a nota.
- **Dados pessoais.** Os arquivos trazem sexo, idade, cor ou raça, deficiência, estado civil, renda, escolaridade e experiência como professor, com município e UF do local de prova, sem nome ou identificador, em arquivos ordenados de forma diferente. Os concluintes do Enade só entram com as informações do Questionário do Estudante nos microdados do Enade das Licenciaturas. Evite recortes com poucos casos.
- **Uma edição só.** O lake tem apenas 2025.

## Exemplos

Número de participantes presentes com resultado válido (`codigo_presenca` 555) e nota geral média por perfil (`codigo_tipo_inscricao`), no arquivo principal, com a nota já como número. Na amostra do lake, o arquivo tem só as primeiras 1.500 linhas:

```python
import duckdb

duckdb.sql("""
    SELECT codigo_tipo_inscricao AS perfil, count(*) AS participantes,
           round(avg(nota_geral), 1) AS nota_geral_media
    FROM read_parquet('lake/inep/pnd/ano=2025/*pnd_arq1.parquet')
    WHERE codigo_presenca = '555'
    GROUP BY ALL
    ORDER BY perfil
""").show()
```

## Referências

- Microdados da Prova Nacional Docente: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/pnd
- Manual do usuário, questionário contextual e dicionário de arquivos e variáveis, dentro do RAR em https://download.inep.gov.br/microdados/microdados_pnd_2025.rar
