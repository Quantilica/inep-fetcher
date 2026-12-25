---
dataset:
  id: enamed
  fonte: inep
  titulo: Enamed 2025 e 2026 — Exame Nacional de Avaliação da Formação Médica (microdados)
  resumo: 'Microdados do Enamed 2025 e 2026: resultados e questionários dos concluintes de Medicina (via Enade) e dos demais participantes, em 36 arquivos por tema por edição, mais a tabela de parâmetros dos itens.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enamed
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; a edição de 2025 é a primeira (prova aplicada em 19/10/2025, em 225 municípios) e a de 2026 a segunda (aplicação em 13/09/2026 e reaplicação em 18/10/2026)
  cobertura:
    inicio: '2025'
    fim: '2026'
  unidade: um participante do Enamed, em cada arquivo, sem ligação entre arquivos (concluinte de Medicina nos arquivos `microdados_enade_<ano>_*` e demais participantes nos `microdados_demais_part_<ano>_*`); na tabela de parâmetros, um item de prova
  granularidade:
    espacial: curso (concluintes), com IES, município, UF e região do curso; para os demais participantes, sem local
    temporal: ano da edição (2025 e 2026)
  formato_bruto: ZIP com `1. LEIA-ME` (manual, três questionários em PDF, dicionário em xlsx e ods) e `DADOS` (pastas `Enade` com 23 TXT e `Demais Participantes` com 13 TXT, em UTF-8 com BOM, ponto e vírgula e CRLF, mais a tabela de parâmetros dos itens em TXT; em 2026 os TXT têm o nome em maiúsculas e a pasta dos demais participantes se chama `Público Geral`)
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 121
  dados_pessoais:
  - coluna: sexo
    categoria: sexo do participante
  - coluna: idade
    categoria: idade do participante (da base da Receita Federal)
  - coluna: resposta_questionario_contextual_01
    categoria: estado civil
  - coluna: resposta_questionario_estudante_01
    categoria: estado civil
  - coluna: resposta_questionario_contextual_02
    categoria: ter filhos
  - coluna: resposta_questionario_estudante_02
    categoria: ter filhos
  - coluna: resposta_questionario_contextual_03
    categoria: cor ou raça declarada
  - coluna: resposta_questionario_estudante_03
    categoria: cor ou raça declarada
  - coluna: resposta_questionario_contextual_04
    categoria: deficiência, transtorno global do desenvolvimento ou altas habilidades
  - coluna: resposta_questionario_estudante_04
    categoria: deficiência, transtorno global do desenvolvimento ou altas habilidades
  - coluna: resposta_questionario_estudante_05
    categoria: escolaridade da família
  - coluna: resposta_questionario_estudante_06
    categoria: escolaridade da família
  - coluna: resposta_questionario_estudante_07
    categoria: escolaridade da família
  - coluna: resposta_questionario_contextual_05
    categoria: situação financeira, renda familiar e trabalho
  - coluna: resposta_questionario_estudante_08
    categoria: situação financeira, renda familiar e trabalho
  - coluna: resposta_questionario_estudante_09
    categoria: situação financeira, renda familiar e trabalho
  - coluna: resposta_questionario_estudante_10
    categoria: situação financeira, renda familiar e trabalho
  - coluna: resposta_questionario_estudante_11
    categoria: ingresso por ação afirmativa ou inclusão social
  - coluna: resposta_questionario_estudante_13
    categoria: bolsas e auxílios recebidos
  - coluna: resposta_questionario_estudante_15
    categoria: bolsas e auxílios recebidos
  - coluna: resposta_questionario_estudante_16
    categoria: bolsas e auxílios recebidos
  - coluna: resposta_questionario_contextual_07
    categoria: trajetória e atuação profissional do participante
  - coluna: resposta_questionario_contextual_08
    categoria: trajetória e atuação profissional do participante
  - coluna: resposta_questionario_contextual_09
    categoria: trajetória e atuação profissional do participante
  - coluna: resposta_questionario_contextual_10
    categoria: trajetória e atuação profissional do participante
  - coluna: resposta_questionario_contextual_06
    categoria: trajetória e atuação profissional do participante
  - coluna: ano_conclusao_ensino_medio
    categoria: trajetória acadêmica do estudante
  - coluna: ano_inicio_graduacao
    categoria: trajetória acadêmica do estudante
  - coluna: codigo_turno_graduacao
    categoria: trajetória acadêmica do estudante
  - coluna: ano_conclusao_curso
    categoria: trajetória acadêmica do estudante
  - coluna: semestre_conclusao_curso
    categoria: trajetória acadêmica do estudante
  - coluna: codigo_municipio_ibge
    categoria: local de funcionamento do curso do estudante
  - coluna: codigo_uf
    categoria: local de funcionamento do curso do estudante
  - coluna: codigo_regiao
    categoria: local de funcionamento do curso do estudante
  - coluna: vetor_gabarito_prova_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: vetor_resposta_prova_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: vetor_acerto_prova_objetiva
    categoria: desempenho individual do participante na prova
  - coluna: proficiencia
    categoria: desempenho individual do participante na prova
  - coluna: nota_bruta_geral
    categoria: desempenho individual do participante na prova
  - coluna: quantidade_acertos_clinica_medica
    categoria: desempenho individual do participante na prova
  - coluna: quantidade_acertos_pediatria
    categoria: desempenho individual do participante na prova
  - coluna: quantidade_acertos_cirurgia_geral
    categoria: desempenho individual do participante na prova
  - coluna: quantidade_acertos_ginecologia_obstetricia
    categoria: desempenho individual do participante na prova
  - coluna: quantidade_acertos_medicina_familia_saude_coletiva
    categoria: desempenho individual do participante na prova
  - coluna: percentual_acertos_enare
    categoria: desempenho individual do participante na prova
  - coluna: optou_por_usar_resultado_no_enare
    categoria: desempenho individual do participante na prova
  eras:
  - desde: '2025'
    mudanca: primeira edição do Enamed, censitária para os concluintes de Medicina; versão corrigida do Inep de 28/04/2026 (a variável `TP_PR_GER` passou a se chamar `TP_PRES` e entraram `IN_USO_ENARE`, `NU_ANO_CURSO` e `IN_SEMESTRE_CURSO`)
  - desde: '2026'
    mudanca: segunda edição, com aplicação e reaplicação (`IN_REAPLICACAO`); as áreas do Enare passam de cinco para sete (`QT_ACERTO_AREA_6`, Saúde Coletiva, e `QT_ACERTO_AREA_7`, Saúde Mental; a área 5 fica só com Medicina da Família e Comunidade); a tabela de parâmetros dos itens passa a ter vírgula decimal e uma linha por item de cada aplicação (98 da aplicação e 99 da reaplicação)
  revisado_em: '2026-12-25'
  versao_fetcher: 0.7.1
---

# Enamed 2025 e 2026 — Exame Nacional de Avaliação da Formação Médica (microdados)

## Resumo

Microdados do Exame Nacional de Avaliação da Formação Médica (Enamed), instituído pela Portaria MEC nº 330, de 23/04/2025, como modalidade do Enade para os cursos de Medicina, conduzido pelo Inep com a Ebserh e que unifica as matrizes do Enade de Medicina e a prova objetiva de acesso direto do Exame Nacional de Residência (Enare). Os dados das edições de 2025 e de 2026 cobrem dois públicos: os concluintes de Medicina inscritos no Enade (que podem usar a nota no Enare) e os demais participantes, profissionais graduados em Medicina inscritos só para o Enare. Por exigência da LGPD, os dados vêm em arquivos temáticos ordenados por variáveis diferentes (23 para os concluintes e 13 para os demais participantes), de modo que não é possível ligar as informações de um mesmo participante.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/enamed` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enamed |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; a edição de 2025 é a primeira (prova aplicada em 19/10/2025, em 225 municípios) e a de 2026 a segunda (aplicação em 13/09/2026 e reaplicação em 18/10/2026) |
| Cobertura | 2025 a 2026 |
| Unidade (uma linha) | um participante do Enamed, em cada arquivo, sem ligação entre arquivos (concluinte de Medicina nos arquivos `microdados_enade_<ano>_*` e demais participantes nos `microdados_demais_part_<ano>_*`); na tabela de parâmetros, um item de prova |
| Granularidade | espacial: curso (concluintes), com IES, município, UF e região do curso; para os demais participantes, sem local; temporal: ano da edição (2025 e 2026) |
| Formato bruto | ZIP com `1. LEIA-ME` (manual, três questionários em PDF, dicionário em xlsx e ods) e `DADOS` (pastas `Enade` com 23 TXT e `Demais Participantes` com 13 TXT, em UTF-8 com BOM, ponto e vírgula e CRLF, mais a tabela de parâmetros dos itens em TXT; em 2026 os TXT têm o nome em maiúsculas e a pasta dos demais participantes se chama `Público Geral`) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 121 |
| Unidades de medida | — |
| Dados pessoais | `sexo` (sexo do participante); `idade` (idade do participante (da base da Receita Federal)); `resposta_questionario_contextual_01` (estado civil); `resposta_questionario_estudante_01` (estado civil); `resposta_questionario_contextual_02` (ter filhos); `resposta_questionario_estudante_02` (ter filhos); `resposta_questionario_contextual_03` (cor ou raça declarada); `resposta_questionario_estudante_03` (cor ou raça declarada); `resposta_questionario_contextual_04` (deficiência, transtorno global do desenvolvimento ou altas habilidades); `resposta_questionario_estudante_04` (deficiência, transtorno global do desenvolvimento ou altas habilidades); `resposta_questionario_estudante_05` (escolaridade da família); `resposta_questionario_estudante_06` (escolaridade da família); `resposta_questionario_estudante_07` (escolaridade da família); `resposta_questionario_contextual_05` (situação financeira, renda familiar e trabalho); `resposta_questionario_estudante_08` (situação financeira, renda familiar e trabalho); `resposta_questionario_estudante_09` (situação financeira, renda familiar e trabalho); `resposta_questionario_estudante_10` (situação financeira, renda familiar e trabalho); `resposta_questionario_estudante_11` (ingresso por ação afirmativa ou inclusão social); `resposta_questionario_estudante_13` (bolsas e auxílios recebidos); `resposta_questionario_estudante_15` (bolsas e auxílios recebidos); `resposta_questionario_estudante_16` (bolsas e auxílios recebidos); `resposta_questionario_contextual_07` (trajetória e atuação profissional do participante); `resposta_questionario_contextual_08` (trajetória e atuação profissional do participante); `resposta_questionario_contextual_09` (trajetória e atuação profissional do participante); `resposta_questionario_contextual_10` (trajetória e atuação profissional do participante); `resposta_questionario_contextual_06` (trajetória e atuação profissional do participante); `ano_conclusao_ensino_medio` (trajetória acadêmica do estudante); `ano_inicio_graduacao` (trajetória acadêmica do estudante); `codigo_turno_graduacao` (trajetória acadêmica do estudante); `ano_conclusao_curso` (trajetória acadêmica do estudante); `semestre_conclusao_curso` (trajetória acadêmica do estudante); `codigo_municipio_ibge` (local de funcionamento do curso do estudante); `codigo_uf` (local de funcionamento do curso do estudante); `codigo_regiao` (local de funcionamento do curso do estudante); `vetor_gabarito_prova_objetiva` (desempenho individual do participante na prova); `vetor_resposta_prova_objetiva` (desempenho individual do participante na prova); `vetor_acerto_prova_objetiva` (desempenho individual do participante na prova); `proficiencia` (desempenho individual do participante na prova); `nota_bruta_geral` (desempenho individual do participante na prova); `quantidade_acertos_clinica_medica` (desempenho individual do participante na prova); `quantidade_acertos_pediatria` (desempenho individual do participante na prova); `quantidade_acertos_cirurgia_geral` (desempenho individual do participante na prova); `quantidade_acertos_ginecologia_obstetricia` (desempenho individual do participante na prova); `quantidade_acertos_medicina_familia_saude_coletiva` (desempenho individual do participante na prova); `percentual_acertos_enare` (desempenho individual do participante na prova); `optou_por_usar_resultado_no_enare` (desempenho individual do participante na prova) |
| Eras | 2025: primeira edição do Enamed, censitária para os concluintes de Medicina; versão corrigida do Inep de 28/04/2026 (a variável `TP_PR_GER` passou a se chamar `TP_PRES` e entraram `IN_USO_ENARE`, `NU_ANO_CURSO` e `IN_SEMESTRE_CURSO`); 2026: segunda edição, com aplicação e reaplicação (`IN_REAPLICACAO`); as áreas do Enare passam de cinco para sete (`QT_ACERTO_AREA_6`, Saúde Coletiva, e `QT_ACERTO_AREA_7`, Saúde Mental; a área 5 fica só com Medicina da Família e Comunidade); a tabela de parâmetros dos itens passa a ter vírgula decimal e uma linha por item de cada aplicação (98 da aplicação e 99 da reaplicação) |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/microdados_enamed_2025.zip` (9.255.524 bytes; última modificação na fonte em 2026-05-14, lido em 2026-11-15). A página oficial lista só a edição de 2025, com a nota "Atualizado em 14/05/2025", ano que difere do cabeçalho HTTP do arquivo e das datas do manual (2026).
- A edição de 2026 está em `https://download.inep.gov.br/microdados/microdados_enamed_2026.zip` (13.371.731 bytes; última modificação na fonte em 2026-12-16, lido em 2026-12-25) e a página oficial a lista desde então. O catálogo tem as duas edições.
- No bruto, o arquivo se chama `enamed/enamed-microdados_<ano>@AAAAMMDD.zip`, em que o sufixo é a data de modificação na fonte.
- O ZIP tem `microdados_enamed_2025/1. LEIA-ME` (manual do usuário, Questionário do Estudante, Questionário Contextual e Questionário de Percepção de Prova em PDF, dicionário em xlsx e ods e um arquivo temporário do Excel, `~$Dicionário_arquivos_variáveis_microdados_Enamed_2025.xlsx`, de 165 bytes, que não é planilha) e `DADOS` com `Enade` (`microdados_enade_2025_arq1.txt` a `arq23.txt`), `Demais Participantes` (`microdados_demais_part_2025_arq1.txt` a `arq13.txt`) e `microdados2025_parametros_itens.txt` (3.891 bytes).
- Linhas de dados conferidas na fonte em 2026-11-15: cada um dos 23 arquivos dos concluintes tem 39.794 linhas, cada um dos 13 dos demais participantes tem 56.833 e a tabela de parâmetros tem 93. O arquivo de caracterização dos concluintes (`arq1`) traz 351 cursos, de 295 IES, em 27 UF.
- O ZIP de 2026 tem `microdados_enamed_2026/1. LEIA-ME` (manual, três questionários e o questionário de percepção de prova em PDF e o dicionário em xlsx e ods) e `DADOS` com `Enade` (`MICRODADOS_ENADE_2026_ARQ1.txt` a `ARQ23.txt`), `Público Geral` (`MICRODADOS_DEMAIS_PART_2026_ARQ1.txt` a `ARQ13.txt`) e `microdados2026_parametros_itens.txt` (8.490 bytes). Linhas conferidas no bruto em 2026-12-25 (linhas menos o cabeçalho; o Parquet tem as mesmas): cada um dos 23 arquivos dos concluintes tem 57.880, cada um dos 13 dos demais participantes tem 68.085 e a tabela de parâmetros tem 197.
- O manual de 2025 registra duas versões: a original, de 16/01/2026, e uma de 28/04/2026, que alterou a categorização de `TP_INSCRICAO`, renomeou `TP_PR_GER` para `TP_PRES`, incluiu `IN_USO_ENARE`, `NU_ANO_CURSO` e `IN_SEMESTRE_CURSO`, atualizou notas e acertos por área (áreas 2 e 3), excluiu participantes com inscrição indevida e incluiu um participante de curso com apenas um concluinte.

## Conteúdo

- **Dois públicos, dois conjuntos de arquivos.** Os arquivos `microdados_enade_2025_arq<N>` trazem os concluintes de Medicina inscritos no Enade (`codigo_tipo_inscricao` 1), que responderam ao Questionário do Estudante e puderam optar por usar a nota no Enare (`optou_por_usar_resultado_no_enare`). Os arquivos `microdados_demais_part_2025_arq<N>` trazem os demais participantes (`codigo_tipo_inscricao` 2), graduados em Medicina inscritos só para o Enare, que responderam ao Questionário Contextual (variáveis `resposta_questionario_contextual_01` a `resposta_questionario_contextual_10`).
- **A prova.** Cem questões objetivas de múltipla escolha com quatro alternativas, em dois cadernos (`codigo_caderno` 1 e 2) com rotação de itens; a nota e a proficiência vêm da Teoria de Resposta ao Item combinada com o método de Angoff modificado, e os acertos por área foram reclassificados em cinco grandes áreas (Clínica Médica, Cirurgia Geral, Pediatria, Ginecologia e Obstetrícia e Medicina da Família e Comunidade) para o Enare.
- **Por que tantos arquivos.** Para atender à LGPD, os microdados foram divididos em arquivos temáticos ordenados por variáveis diferentes: a primeira linha de um arquivo não é o mesmo participante da primeira linha de outro. Entre os concluintes só se pode agrupar os arquivos por `codigo_curso`; para os demais participantes não há coluna de junção (o ano é o mesmo para todos), ou seja, não se junta nada em nível de participante. Os arquivos foram embaralhados de propósito: não os concatene lado a lado nem os junte por posição de linha, que casaria participantes diferentes e fabricaria registros que não existem; `codigo_curso` é o único nível de junção possível.
- **Concluintes do Enade (23 arquivos):**

| Arquivo | Conteúdo (do dicionário de arquivos do Inep) | Colunas |
|---|---|---|
| `microdados_enade_2025_arq1` | caracterização do curso | `ano_realizacao`, `codigo_tipo_inscricao`, `codigo_curso`, `codigo_ies`, `codigo_categoria_administrativa`, `codigo_organizacao_academica`, `codigo_area_enquadramento_enade`, `codigo_municipio_ibge`, `codigo_uf`, `codigo_regiao` |
| `arq2` | informações acadêmicas: ano de conclusão do ensino médio, ano de início da graduação e turno | `ano_conclusao_ensino_medio`, `ano_inicio_graduacao`, `codigo_turno_graduacao` |
| `arq3` | prova e resultados: caderno, número de itens válidos, anulados e desconsiderados, vetores, tipo de presença, proficiência, nota, acertos por área, percentual de acertos para o Enare, respostas do Questionário de Percepção de Prova e, a partir de 28/04/2026, opção de uso no Enare e ano e semestre de conclusão do curso | `codigo_caderno` a `semestre_conclusao_curso` (28 colunas) |
| `arq4` | avaliação dos estudantes sobre o processo formativo, em escala de concordância de 1 a 6, e itens de recomendação | `resposta_questionario_estudante_18` a `resposta_questionario_estudante_58` |
| `arq5`, `arq6` | sexo; idade no dia da prova | `sexo`; `idade` |
| `arq7` a `arq23` | uma questão do Questionário do Estudante por arquivo, em ordem (`arq7` é `resposta_questionario_estudante_01`, `arq8` é `resposta_questionario_estudante_02` e assim até `arq23`, que é `resposta_questionario_estudante_17`) | `resposta_questionario_estudante_01` a `resposta_questionario_estudante_17` |

- **Demais participantes (13 arquivos):**

| Arquivo | Conteúdo (do dicionário de arquivos do Inep) | Colunas |
|---|---|---|
| `microdados_demais_part_2025_arq1` | prova e resultados: caderno, itens válidos, anulados e desconsiderados, vetores, presença, proficiência, nota, acertos por área, percentual de acertos para o Enare e respostas do Questionário de Percepção de Prova | `ano_realizacao`, `codigo_tipo_inscricao`, `codigo_caderno` a `resposta_percepcao_prova_09` (27 colunas no arquivo) |
| `arq2`, `arq3` | sexo; idade no dia da prova | `sexo`; `idade` |
| `arq4` a `arq13` | uma questão do Questionário Contextual por arquivo, na ordem (`arq4` é `resposta_questionario_contextual_01`, até `arq13`, que é `resposta_questionario_contextual_10`): estado civil, filhos, cor ou raça, deficiência, renda, tempo desde a conclusão do curso, trabalho atual, tempo como médico, carga horária semanal e esferas de atuação pretendidas | `resposta_questionario_contextual_01` a `resposta_questionario_contextual_10` |

- **Tabela de parâmetros.** `microdados2025_parametros_itens` traz, por item, o número do item em cada uma das duas provas (`numero_item_prova_1` e `numero_item_prova_2`), se foi mantido no cálculo, o parâmetro de dificuldade, a correlação bisserial e as estatísticas INFIT e OUTFIT; serve para reordenar os itens entre os cadernos.
- **Edição de 2026.** Mesma estrutura de 23 + 13 + 1 arquivos, com três diferenças de conteúdo. (1) `quantidade_acertos_saude_coletiva` (área 6) e `quantidade_acertos_saude_mental` (área 7) passam a existir, e a área 5 deixa de incluir Saúde Coletiva (`quantidade_acertos_medicina_familia_saude_coletiva` vai de 0 a 15, e não mais de 0 a 20); o nome da coluna da área 5 foi mantido para não mudar o lake de 2025. (2) `realizou_prova_na_reaplicacao` (`IN_REAPLICACAO`) distingue quem fez a prova na reaplicação de 18/10/2026: 133 dos 57.880 concluintes e 272 dos 68.085 demais participantes; na tabela de parâmetros, a coluna marca a aplicação (0, 98 itens) e a reaplicação (1, 99 itens). (3) A tabela de parâmetros usa vírgula decimal (`-0,73676`).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2025 | 37 arquivos, de 2 a 43 colunas |
| 2026 | 37 arquivos, de 2 a 33 colunas (convertido em 2026-12-25 num lake de ensaio, com o conversor deste ramo) |

## Variáveis

As descrições e os códigos vêm do dicionário de variáveis (xlsx), com as abas `DICIONÁRIO DE VARIÁVEIS - ENADE`, `DICIONÁRIO DE VARIÁVEIS - DP` e `DICIONÁRIO - PARÂMETROS`. Quando uma coluna existe nos dois públicos com descrição diferente, a descrição junta as duas versões.
As tabelas da seção Conteúdo dizem em quais arquivos do lake cada coluna aparece; a coluna `ano_realizacao` está em todos os arquivos de dados, menos na tabela de parâmetros dos itens. Os códigos de resposta do Questionário do Estudante são letras (A, B, …); `.` marca "sem resposta" nas respostas de texto e nos números.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano_realizacao` | `NU_ANO` | inteiro | Ano de realização do exame (2025), como gravado em cada arquivo de dados; a tabela de parâmetros dos itens não traz a coluna. A partição `ano` do lake traz o mesmo ano em todos os arquivos. | — | 2025 a 2026 |
| `codigo_tipo_inscricao` | `TP_INSCRICAO` | texto | Tipo de inscrição. Códigos: 1 = Concluinte do Enade; 2 = Demais Participantes. | — | 2025 a 2026 |
| `codigo_curso` | `CO_CURSO` | texto | Código do curso no Enade. | — | 2025 a 2026 |
| `codigo_ies` | `CO_IES` | texto | Código da IES (e-MEC). | — | 2025 a 2026 |
| `codigo_categoria_administrativa` | `CO_CATEGAD` | texto | Código da categoria administrativa da IES. Códigos: 1 = Pública Federal; 2 = Pública Estadual; 3 = Pública Municipal; 4 = Privada com fins lucrativos; 5 = Privada sem fins lucrativos; 7 = Especial; 8 = Comunitária/Confessional. | — | 2025 a 2026 |
| `codigo_organizacao_academica` | `CO_ORGACAD` | texto | Código da organização acadêmica da IES. Códigos: 10020 = Centro Universitário; 10022 = Faculdade; 10028 = Universidade. | — | 2025 a 2026 |
| `codigo_area_enquadramento_enade` | `CO_GRUPO` | texto | Código da Área de enquadramento do curso no Enade. Códigos: 12 = MEDICINA. | — | 2025 a 2026 |
| `codigo_municipio_ibge` | `CO_MUNIC_CURSO` | texto | Código IBGE (7 dígitos) do município de funcionamento do curso. | — | 2025 a 2026 |
| `codigo_uf` | `CO_UF_CURSO` | texto | Código IBGE (2 dígitos) da unidade da federação de funcionamento do curso. | — | 2025 a 2026 |
| `codigo_regiao` | `CO_REGIAO_CURSO` | texto | Código da região de funcionamento do curso. Códigos: 1 = Região Norte (N); 2 = Região Nordeste (NE); 3 = Região Sudeste (SE); 4 = Região Sul (SUL); 5 = Região Centro-Oeste (CO). | — | 2025 a 2026 |
| `sexo` | `TP_SEXO` | texto | Sexo do inscrito: M = masculino; F = feminino; 9 = indefinido. | — | 2025 a 2026 |
| `idade` | `NU_IDADE` | inteiro | Idade do inscrito em 19/10/2025, com dados da base da Receita Federal. | anos | 2025 a 2026 |
| `ano_conclusao_curso` | `NU_ANO_CURSO` | inteiro | Ano de conclusão do curso (AAAA, conforme lançado pelo coordenador do curso). | — | 2025 a 2026 |
| `ano_conclusao_ensino_medio` | `ANO_FIM_EM` | inteiro | Ano de conclusão do Ensino Médio (AAAA, conforme lançado pelo estudante). | — | 2025 a 2026 |
| `ano_inicio_graduacao` | `ANO_IN_GRAD` | inteiro | Ano de início da graduação (AAAA, conforme lançado pelo estudante). | — | 2025 a 2026 |
| `codigo_turno_graduacao` | `CO_TURNO_GRADUACAO` | texto | Código do turno de graduação cursado pelo estudante. Códigos: 1 = Matutino; 2 = Vespertino; 3 = Integral; 4 = Noturno. | — | 2025 a 2026 |
| `optou_por_usar_resultado_no_enare` | `IN_USO_ENARE` | lógico | Indica se o estudante optou por utilizar o resultado do Enamed para fins do Enare: 1 = sim (verdadeiro); 0 = não (falso). | — | 2025 a 2026 |
| `semestre_conclusao_curso` | `IN_SEMESTRE_CURSO` | inteiro | Semestre de conclusão do curso (1 ou 2), conforme lançado pelo coordenador do curso. | — | 2025 a 2026 |
| `codigo_caderno` | `CO_CADERNO` | texto | Código do caderno respondido pelo participante (1 e 2). | — | 2025 a 2026 |
| `quantidade_itens_anulados` | `NU_ITEM_Z` | inteiro | Número de itens que foram anulados pela Comissão Assessora de Área ou administrativamente pelo Inep (7 itens). | itens | 2025 a 2026 |
| `quantidade_itens_desconsiderados` | `NU_ITEM_X` | inteiro | Número de itens que foram desconsiderdos devido à correlação bisserial menor ou igual a 0. (3 itens). | itens | 2025 a 2026 |
| `quantidade_itens_validos` | `NU_ITEM` | inteiro | Número de itens válidos. (90 itens). | itens | 2025 a 2026 |
| `vetor_acerto_prova_objetiva` | `DS_VT_ACE_OBJ` | texto | Vetor que representa os acertos da prova. Códigos: 0 = Errado; 1 = Certo; 6 = Questão anulada pela Comissão Assessora de Área ou administrativamente pelo Inep; 4 = Eliminado; 8 = Questão desconsiderada pela TRI; 9 = Ausente. | — | 2025 a 2026 |
| `vetor_gabarito_prova_objetiva` | `DS_VT_GAB_OBJ` | texto | Vetor que representa o gabarito final da prova. (1 letra por item (intervalo de A a D)). Códigos: 6 = Questão anulada pela Comissão Assessora de Área ou administrativamente pelo Inep. | — | 2025 a 2026 |
| `vetor_resposta_prova_objetiva` | `DS_VT_ESC_OBJ` | texto | Vetor que representa a escolha de resposta da prova. (1 letra por item (intervalo de A a D)). Códigos: . = em branco; * = múltiplo. | — | 2025 a 2026 |
| `codigo_tipo_presenca` | `TP_PRES` | texto | Tipo de presença na prova. Códigos: 222 = Ausente; 334 = Eliminado por participação indevida; 555 = Presente com resultado válido. | — | 2025 a 2026 |
| `proficiencia` | `PROFICIENCIA` | número | Proficiência da TRI na prova objetiva (valor de theta, de -9,999 a 9,999); vazia para quem não tem resultado válido (ausente ou eliminado). | theta (escala da TRI) | 2025 a 2026 |
| `nota_bruta_geral` | `NT_GER` | número | Nota da prova objetiva, de 0 a 100; vazia para quem não tem resultado válido (ausente ou eliminado). | pontos (0 a 100) | 2025 a 2026 |
| `quantidade_acertos_cirurgia_geral` | `QT_ACERTO_AREA_3` | inteiro | Número de acertos na Área 3 (Cirurgia Geral) (Min = 0; Max = 20). | acertos | 2025 a 2026 |
| `quantidade_acertos_clinica_medica` | `QT_ACERTO_AREA_1` | inteiro | Número de acertos na Área 1 (Clínica Médica) (Min = 0; Max = 20). | acertos | 2025 a 2026 |
| `quantidade_acertos_ginecologia_obstetricia` | `QT_ACERTO_AREA_4` | inteiro | Número de acertos na Área 4 (Ginecologia e Obstetrícia) (Min = 0; Max = 20). | acertos | 2025 a 2026 |
| `quantidade_acertos_medicina_familia_saude_coletiva` | `QT_ACERTO_AREA_5` | inteiro | Número de acertos na Área 5. Em 2025: Medicina da Família e Comunidade/Saúde Coletiva (Min = 0; Max = 20); em 2026, com sete áreas, só Medicina da Família e Comunidade (Min = 0; Max = 15). A coluna mantém o mesmo nome nas duas edições. | acertos | 2025 a 2026 |
| `quantidade_acertos_saude_coletiva` | `QT_ACERTO_AREA_6` | inteiro | Número de acertos na Área 6 (Saúde Coletiva) (Min = 0; Max = 10). Só existe a partir de 2026, quando as áreas passaram de cinco para sete. | acertos | 2026 |
| `quantidade_acertos_saude_mental` | `QT_ACERTO_AREA_7` | inteiro | Número de acertos na Área 7 (Saúde Mental) (Min = 0; Max = 10). Só existe a partir de 2026, quando as áreas passaram de cinco para sete. | acertos | 2026 |
| `realizou_prova_na_reaplicacao` | `IN_REAPLICACAO` | lógico | Indicação da prova válida para o inscrito: 0 = participante que fez a prova no dia da aplicação (13/09/2026); 1 = participante que fez a prova no dia da reaplicação (18/10/2026). Só existe a partir de 2026; na tabela de parâmetros dos itens indica se o item é da aplicação ou da reaplicação. | — | 2026 |
| `quantidade_acertos_pediatria` | `QT_ACERTO_AREA_2` | inteiro | Número de acertos na Área 2 (Pediatria) (Min = 0; Max = 20). | acertos | 2025 a 2026 |
| `percentual_acertos_enare` | `PER_ACERTO_ENARE` | número | Percentual de acertos para fins do Enare, calculado a partir do número de acertos somados ao número de questões anuladas/desconsideradas. (Min = 0; Max = 100). | % | 2025 |
| `resposta_questionario_estudante_01` | `QE_I01` | texto | Qual o seu estado civil? O valor "." indica sem resposta. Códigos: A = Solteiro(a); B = Casado(a) ou vivendo em união estável; C = Separado(a) judicialmente/divorciado(a); D = Viúvo(a); E = Outro. | — | 2025 a 2026 |
| `resposta_questionario_estudante_02` | `QE_I02` | texto | Você tem filhos? O valor "." indica sem resposta. Códigos: A = Não; B = Sim, 1 filho; C = Sim, 2 filhos; D = Sim, 3 filhos ou mais. | — | 2025 a 2026 |
| `resposta_questionario_estudante_03` | `QE_I03` | texto | Qual é a sua cor ou raça? O valor "." indica sem resposta. Códigos: A = Branca; B = Preta; C = Amarela; D = Parda; E = Indígena; F = Não quero declarar. | — | 2025 a 2026 |
| `resposta_questionario_estudante_04` | `QE_I04` | texto | Você tem alguma deficiência, transtorno global do desenvolvimento ou altas habilidades? (Você pode marcar quantas alternativas considerar necessárias). O valor "." indica sem resposta. Códigos: A = Não possuo; B = Cegueira; C = Baixa Visão; D = Surdez; E = Deficiência Auditiva; F = Deficiência Física; G = Transtorno do Espectro Autista (TEA); H = Altas habilidades/superdotação; I = Deficiência Intelectual; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_05` | `QE_I05` | texto | Alguém em sua família concluiu um curso superior? O valor "." indica sem resposta. Códigos: A = Sim; B = Não; C = Não sei responder. | — | 2025 a 2026 |
| `resposta_questionario_estudante_06` | `QE_I06` | texto | Até que etapa de escolarização sua mãe concluiu? O valor "." indica sem resposta. Códigos: A = Nenhuma; B = Ensino Fundamental: 1º ao 5º ano (1ª a 4ª série); C = Ensino Fundamental: 6º ao 9º ano (5ª a 8ª série); D = Ensino Médio; E = Ensino Superior - Graduação; F = Pós-graduação (Especialização); G = Pós-Graduação (Mestrado ou Doutorado); … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_07` | `QE_I07` | texto | Até que etapa de escolarização seu pai concluiu? O valor "." indica sem resposta. Códigos: A = Nenhuma; B = Ensino Fundamental: 1º ao 5º ano (1ª a 4ª série); C = Ensino Fundamental: 6º ao 9º ano (5ª a 8ª série); D = Ensino Médio; E = Ensino Superior - Graduação; F = Pós-graduação (Especialização); G = Pós-Graduação (Mestrado ou Doutorado); … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_08` | `QE_I08` | texto | Qual alternativa a seguir melhor descreve sua situação financeira (incluindo bolsas)? O valor "." indica sem resposta. Códigos: A = Não tenho renda e meus gastos são financiados por programas governamentais; B = Não tenho renda e meus gastos são financiados pela minha família ou por outras pessoas; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_09` | `QE_I09` | texto | Qual a renda total de sua família, incluindo seus rendimentos? (considere como família a sua unidade de origem composta por pessoas que possuem vínculos consanguíneos e/ou de parentesco, todas moradoras do mesmo domicílio). O valor "." indica sem resposta. Códigos: A = Até 1,5 salário mínimo (até R$ 2277,00); B = De 1,5 a 3 salários mínimos (R$ 2277,00 a R$ 4554,00); C = De 3 a 4,5 salários mínimos (R$ 4554,00 a R$ 6831,00); D = De 4,5 a 6 salários mínimos (R$ 6831,00 a R$ 9108,00); … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_10` | `QE_I10` | texto | Qual alternativa melhor descreve a sua situação de trabalho durante a maior parte do curso? (Excluindo trabalhos acadêmicos e bolsas). O valor "." indica sem resposta. Códigos: A = Não trabalhei durante o curso; B = Trabalhei 20 horas semanais; C = Trabalhei 30 horas semanais; D = Trabalhei 40 horas semanais; E = Trabalhei com jornada de trabalho flexível de horários. | — | 2025 a 2026 |
| `resposta_questionario_estudante_11` | `QE_I11` | texto | Seu ingresso no curso de graduação se deu por meio de políticas de ação afirmativa ou inclusão social? (Exemplos de políticas de ação afirmativa ou inclusão social são as Cotas e o Prouni.). O valor "." indica sem resposta. Códigos: A = Não; B = Sim, por critério étnico-racial; C = Sim, por critério de renda; D = Sim, por ter estudado em escola pública ou particular com bolsa de estudos; E = Sim, por sistema que combina dois ou mais critérios anteriores; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_12` | `QE_I12` | texto | Qual a principal razão para você ter escolhido a sua instituição de educação superior? O valor "." indica sem resposta. Códigos: A = Gratuidade; B = Preço da mensalidade; C = Proximidade da minha residência; D = Proximidade do meu trabalho; E = Facilidade de acesso; F = Qualidade/reputação; G = Foi a única onde tive aprovação; H = Possibilidade de ter bolsa de estudo; I = Outro motivo. | — | 2025 a 2026 |
| `resposta_questionario_estudante_13` | `QE_I13` | texto | Que tipo de bolsa de estudos ou financiamento do curso você recebeu para custear todas ou a maior parte das mensalidades? No caso de haver mais de uma opção, marcar apenas a bolsa de maior duração. O valor "." indica sem resposta. Códigos: A = Nenhum, pois meu curso é gratuito; B = Nenhum, embora meu curso não seja gratuito; C = ProUni integral; D = ProUni parcial, apenas; E = FIES, apenas; F = ProUni Parcial e FIES; G = Bolsa oferecida por governo estadual, distrital ou municipal; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_14` | `QE_I14` | texto | Algum fator dificultou sua permanência no ensino superior? O valor "." indica sem resposta. Códigos: A = Não tive dificuldades; B = Falta de recursos financeiros para pagar mensalidades; C = Falta de recursos financeiros para se manter estudando; D = Falta de recursos financeiros para comprar material e/ou equipamentos requeridos pelo curso; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_estudante_15` | `QE_I15` | texto | Ao longo da sua trajetória acadêmica, você recebeu algum tipo de auxílio permanência? No caso de haver mais de uma opção, marcar apenas a bolsa de maior duração. O valor "." indica sem resposta. Códigos: A = Nenhum; B = Auxílio moradia; C = Auxílio alimentação; D = Auxílio moradia e alimentação; E = Auxílio permanência; F = Outro tipo de auxílio. | — | 2025 a 2026 |
| `resposta_questionario_estudante_16` | `QE_I16` | texto | Ao longo da sua trajetória acadêmica, você recebeu algum tipo de bolsa acadêmica? (Você pode marcar quantas alternativas considerar necessário). O valor "." indica sem resposta. Códigos: A = Nenhum; B = Bolsa de iniciação científica; C = Bolsa de extensão; D = Bolsa de monitoria/tutoria; E = Bolsa PET; F = Bolsa PIBID; G = Bolsa Residência Pedagógica; H = Outro tipo de bolsa acadêmica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_17` | `QE_I17` | texto | Quantas horas por semana, aproximadamente, você dedicou aos estudos, excetuando as horas de aula? O valor "." indica sem resposta. Códigos: A = Nenhuma, apenas assisto às aulas; B = De uma a três; C = De quatro a sete; D = De oito a doze; E = Mais de doze. | — | 2025 a 2026 |
| `resposta_questionario_estudante_18` | `QE_I18` | texto | Foram oferecidas oportunidades para os estudantes participarem de programas, projetos ou atividades de extensão universitária. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_19` | `QE_I19` | texto | Foram oferecidas oportunidades para os estudantes participarem de projetos de iniciação científica e/ou de atividades que estimularam a investigação acadêmica. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_20` | `QE_I20` | texto | As atividades realizadas durante seu trabalho de conclusão de curso contribuíram para qualificar sua formação profissional. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_21` | `QE_I21` | texto | As relações professor-aluno ao longo do curso foram positivas, estimulando os estudantes a estudar e aprender. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_22` | `QE_I22` | texto | Os professores apresentaram e discutiram os planos de ensino/curso das disciplinas com os estudantes. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_23` | `QE_I23` | texto | As referências bibliográficas indicadas pelos professores contribuíram para seus estudos e aprendizagens. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_24` | `QE_I24` | texto | As avaliações da aprendizagem realizadas durante o curso foram compatíveis com os conteúdos ou temas trabalhados pelos professores. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_25` | `QE_I25` | texto | Os professores demonstraram domínio dos conteúdos abordados nas disciplinas. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_26` | `QE_I26` | texto | Os professores utilizaram estratégias e instrumentos de avaliação diversificados (provas, seminários, trabalhos em grupo, portfólio, autoavaliação etc.). O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_27` | `QE_I27` | texto | Os professores ofereceram devolutivas das avaliações (comentários, explicações, sugestões para melhoria) que auxiliaram os estudantes a avançar em suas aprendizagens. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_28` | `QE_I28` | texto | Os professores estimularam a participação ativa dos estudantes durante as aulas (por meio de atividades em grupo, discussões, seminários etc.) não se limitando às aulas expositivas. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_29` | `QE_I29` | texto | O curso disponibilizou quantidade suficiente de professores e preceptores para auxiliar os estudantes. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_30` | `QE_I30` | texto | As atividades práticas de ensino contemplaram a quantidade adequada de equipamentos em relação aos estudantes. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_31` | `QE_I31` | texto | Foram oferecidas oportunidades para os estudantes superarem dificuldades relacionadas ao processo de formação. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_32` | `QE_I32` | texto | A coordenação do curso esteve disponível para orientação acadêmica dos estudantes. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_33` | `QE_I33` | texto | O curso favoreceu a articulação do conhecimento teórico com atividades práticas. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_34` | `QE_I34` | texto | O curso propiciou acesso a conhecimentos atualizados e/ou contemporâneos em sua área de formação. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_35` | `QE_I35` | texto | As disciplinas cursadas contribuíram para sua formação como profissional. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_36` | `QE_I36` | texto | As metodologias de ensino utilizadas no curso desafiaram você a se posicionar mais criticamente diante do conhecimento. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_37` | `QE_I37` | texto | Os estudantes participaram de avaliações periódicas das condições de formação (disciplinas, atuação dos professores, infraestrutura). O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_38` | `QE_I38` | texto | O curso proporcionou condições de acesso adequado às bibliografias indicadas nas disciplinas, de forma física ou virtual. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_39` | `QE_I39` | texto | As salas de aula apresentaram tamanho, mobiliário e recursos tecnológicos adequados. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_40` | `QE_I40` | texto | Os ambientes e equipamentos destinados às aulas práticas foram adequados ao curso e à quantidade de estudantes. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_41` | `QE_I41` | texto | Os laboratórios de habilidades e simulação de atividade assistencial permitiram a capacitação dos estudantes nas diversas competências desenvolvidas nas diferentes fases do curso. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_42` | `QE_I42` | texto | Foram realizadas simulações de alta fidelidade em diferentes etapas do curso. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_43` | `QE_I43` | texto | A integração do curso com o sistema de saúde viabilizou a formação do estudante em serviço, conforme necessidades locais e regionais. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_44` | `QE_I44` | texto | Integrar conhecimentos básicos e clínicos na atenção integral à saúde de indivíduos e comunidades, considerando os princípios do SUS. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_45` | `QE_I45` | texto | Realizar o cuidado em saúde com base em práticas éticas, humanizadas e orientadas para a promoção, prevenção, recuperação e reabilitação da saúde. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_46` | `QE_I46` | texto | Utilizar evidências científicas para fundamentar a tomada de decisão clínica e terapêutica, em diferentes níveis de atenção à saúde. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_47` | `QE_I47` | texto | Vivenciar a formação a partir de metodologias ativas, como aprendizagem baseada em problemas (PBL) e simulação. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_48` | `QE_I48` | texto | Praticar medicina por meio de estágios supervisionados em diferentes níveis de atenção à saúde (primária, secundária e terciária), articulados às redes públicas de saúde. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_49` | `QE_I49` | texto | Praticar medicina por meio de estágios supervisionados em diferentes níveis de atenção à saúde (primária, secundária e terciária), articulados às redes privadas de saúde. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_50` | `QE_I50` | texto | Estabelecer comunicação efetiva com usuários do sistema de saúde, familiares, equipes de saúde e a comunidade, respeitando aspectos éticos e culturais. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_51` | `QE_I51` | texto | Atuar em equipes multiprofissionais de saúde de forma colaborativa, por meio de vivências em educação interprofissional. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_52` | `QE_I52` | texto | Utilizar recursos tecnológicos e de informação em saúde de maneira crítica, ética e segura. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_53` | `QE_I53` | texto | Desenvolver habilidades de liderança, resolução de conflitos e gestão de processos de trabalho em saúde. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_54` | `QE_I54` | texto | Refletir continuamente sobre a minha formação, buscando atualização permanente e compromisso com a qualidade do cuidado em saúde. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_55` | `QE_I55` | texto | Relacionar as atividades práticas de ensino ao contexto de saúde e bem-estar local e regional. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_56` | `QE_I56` | texto | Desenvolver competências práticas relacionadas a ações de atenção à saúde e ao bem-estar social, em uma perspectiva de integralidade, tanto individual quanto coletiva. O valor "." indica sem resposta. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2025 a 2026 |
| `resposta_questionario_estudante_57` | `QE_I57` | inteiro | Em uma escala de 0 a 10, o quanto você recomendaria o seu curso para um amigo ou colega? (1 a 10; . = Sem resposta). | — | 2025 a 2026 |
| `resposta_questionario_estudante_58` | `QE_I58` | inteiro | Em uma escala de 0 a 10, o quanto você recomendaria a sua Instituição de Educação Superior para um amigo ou colega? (1 a 10; . = Sem resposta). | — | 2025 a 2026 |
| `resposta_questionario_contextual_01` | `NU_QUESTAO_01` | texto | Qual o seu estado civil? O valor "." indica sem resposta. Códigos: A = Solteiro(a); B = Casado (a) ou vivendo em união estável; C = Separado(a) judicialmente/divorciado(a); D = Viúvo(a); E = Outro. | — | 2025 a 2026 |
| `resposta_questionario_contextual_02` | `NU_QUESTAO_02` | texto | Você tem filhos? O valor "." indica sem resposta. Códigos: A = Não; B = Sim, 1 filho; C = Sim, 2 filhos; D = Sim, 3 filhos ou mais. | — | 2025 a 2026 |
| `resposta_questionario_contextual_03` | `NU_QUESTAO_03` | texto | Qual é a sua cor ou raça? O valor "." indica sem resposta. Códigos: A = Branca; B = Preta; C = Amarela; D = Parda; E = Indígena; F = Não quero declarar. | — | 2025 a 2026 |
| `resposta_questionario_contextual_04` | `NU_QUESTAO_04` | texto | Você tem alguma deficiência, transtorno global do desenvolvimento ou altas habilidades? (Você pode marcar quantas alternativas considerar necessárias). O valor "." indica sem resposta. Códigos: A = Não possuo; B = Cegueira; C = Baixa Visão; D = Surdez; E = Deficiência Auditiva; F = Deficiência Física; G = Transtorno do Espectro Autista (TEA); H = Altas habilidades/superdotação; I = Deficiência Intelectual; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_contextual_05` | `NU_QUESTAO_05` | texto | Qual a renda total de sua família, incluindo seus rendimentos? (considere como família a sua unidade de origem composta por pessoas que possuem vínculos consanguíneos e/ou de parentesco, todas moradoras do mesmo domicílio). O valor "." indica sem resposta. Códigos: A = Até 1,5 salário mínimo (até R$ 2.277,00); B = De 1,5 a 3 salários mínimos (R$ 2.277,00 a R$ 4.554,00); C = De 3 a 4,5 salários mínimos (R$ 4.554,00 a R$ 6.831,00); D = De 4,5 a 6 salários mínimos (R$ 6.831,00 a R$ 9.108,00); … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_questionario_contextual_06` | `NU_QUESTAO_06` | texto | Há quanto tempo você concluiu o curso de medicina? O valor "." indica sem resposta. Códigos: A = Menos de 1 ano; B = Entre 1 e 2 anos; C = Entre 3 e 5 anos; D = Entre 6 e 10 anos; E = Mais de 10 anos; F = Não concluí. | — | 2025 a 2026 |
| `resposta_questionario_contextual_07` | `NU_QUESTAO_07` | texto | Você está trabalhando atualmente? O valor "." indica sem resposta. Códigos: A = Não; B = Sim, mas não na minha área de formação; C = Sim, na minha área de formação. | — | 2025 a 2026 |
| `resposta_questionario_contextual_08` | `NU_QUESTAO_08` | texto | Há quanto tempo você atua profissionalmente como médico? O valor "." indica sem resposta. Códigos: A = Nunca atuei como médico; B = Menos de 1 ano; C = Entre 1 e 2 anos; D = Entre 3 e 5 anos; E = Entre 6 e 10 anos; F = Mais de 10 anos. | — | 2025 a 2026 |
| `resposta_questionario_contextual_09` | `NU_QUESTAO_09` | texto | Qual sua carga horária atual de trabalho semanal como médico? O valor "." indica sem resposta. Códigos: A = Não estou trabalhando atualmente como médico; B = 20 horas semanais ou menos; C = 30 horas semanais; D = 40 horas semanais; E = Mais de 40 horas semanais. | — | 2025 a 2026 |
| `resposta_questionario_contextual_10` | `NU_QUESTAO_10` | texto | A partir da obtenção de especialidade médico-profissional, por meio de Residência Médica, você pretende inserir-se em quais esferas profissionais listadas a seguir: O valor "." indica sem resposta. Códigos: A = Prestação de serviço no Sistema único de Saúde (SUS); B = Prestação de serviço na rede hospitalar privada; C = Pesquisa aplicada no setor privado; D = Pesquisa e Ensino na área da formação médica; E = Outras. | — | 2025 a 2026 |
| `resposta_percepcao_prova_01` | `CO_RS_I1` | texto | Qual o grau de dificuldade das questões? O valor "." indica sem resposta. Códigos: A = Muito fácil; B = Fácil; C = Médio; D = Difícil; E = Muito difícil; * = Resposta anulada. | — | 2025 a 2026 |
| `resposta_percepcao_prova_02` | `CO_RS_I2` | texto | Qual foi o tempo gasto por você para concluir a prova? O valor "." indica sem resposta. Códigos: A = Menos de uma hora; B = Entre uma e duas horas; C = Entre três e quatro horas; D = Entre quatro e cinco horas; E = Cinco horas, e não consegui terminar; * = Resposta anulada. | — | 2025 a 2026 |
| `resposta_percepcao_prova_03` | `CO_RS_I3` | texto | Em relação ao tempo total de aplicação, você considera que a prova foi. O valor "." indica sem resposta. Códigos: A = Muito longa; B = Longa; C = Adequada; D = Curta; E = Muito curta; * = Resposta anulada. | — | 2025 a 2026 |
| `resposta_percepcao_prova_04` | `CO_RS_I4` | texto | Os enunciados das questões estavam claros e objetivos? O valor "." indica sem resposta. Códigos: A = Sim, todos; B = Sim, a maioria; C = Apenas cerca da metade; D = Poucos; E = Não, nenhum; * = Resposta anulada. | — | 2025 a 2026 |
| `resposta_percepcao_prova_05` | `CO_RS_I5` | texto | As informações/instruções fornecidas para a resolução das questões foram suficientes para resolvê-las? O valor "." indica sem resposta. Códigos: A = Sim, até excessivas; B = Sim, em todas elas; C = Sim, na maioria delas; D = Sim, somente em algumas; E = Não, em nenhuma delas; * = Resposta anulada. | — | 2025 a 2026 |
| `resposta_percepcao_prova_06` | `CO_RS_I6` | texto | Você se deparou com alguma dificuldade ao responder à prova? Qual? O valor "." indica sem resposta. Códigos: A = Desconhecimento do conteúdo; B = Forma diferente de abordagem do conteúdo; C = Espaço insuficiente para responder às questões; D = Falta de motivação para fazer a prova; E = Não tive qualquer tipo de dificuldade para responder à prova; * = Resposta anulada. | — | 2025 a 2026 |
| `resposta_percepcao_prova_07` | `CO_RS_I7` | texto | Considerando as questões da prova, você percebeu que. O valor "." indica sem resposta. Códigos: A = Não estudou ainda a maioria desses conteúdos; B = Estudou alguns desses conteúdos, mas não os aprendeu; C = Estudou a maioria desses conteúdos, mas não os aprendeu; D = Estudou e aprendeu muitos desses conteúdos; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_percepcao_prova_08` | `CO_RS_I8` | texto | Como você avalia a sequência das questões na prova? O valor "." indica sem resposta. Códigos: A = A sequência não interferiu nas minhas respostas; B = Preferiria a sequência por área; C = Preferiria a sequência por grau de dificuldade; D = A sequência dificultou meu raciocínio durante a prova; … (lista completa no dicionário da fonte). | — | 2025 a 2026 |
| `resposta_percepcao_prova_09` | `CO_RS_I9` | texto | As atividades práticas desenvolvidas ao longo do seu curso contribuíram para a resolução das questões dessa prova? O valor "." indica sem resposta. Códigos: A = Sim; B = Não; * = Resposta anulada. | — | 2025 a 2026 |
| `numero_item_prova_1` | `NU_ITEM_PROVA_1` | inteiro | Número do item na prova 1 (1 a 100). | — | 2025 a 2026 |
| `numero_item_prova_2` | `NU_ITEM_PROVA_2` | inteiro | Número do item na prova 2 (1 a 100). | — | 2025 a 2026 |
| `item_foi_mantido` | `ITEM_MANTIDO` | lógico | Indica se o item foi mantido no cálculo da proficiência: 1 = sim (verdadeiro); 0 = não (falso). | — | 2025 a 2026 |
| `parametro_dificuldade` | `PARAMETRO_B` | número | Parâmetro de dificuldade (Min = - 9,9999; Max = 9,9999). | — | 2025 a 2026 |
| `correlacao_bisserial` | `COR_BISSERIAL` | número | Correlação Bisserial (Min = - 1; Max = 1). | — | 2025 a 2026 |
| `estatistica_infit` | `INFIT` | número | Estatística de Ajuste INFIT na TRI (Min = - 9,9999; Max = 9,9999). | — | 2025 a 2026 |
| `estatistica_outfit` | `OUTFIT` | número | Estatística de Ajuste OUTFIT na TRI (Min = - 9,9999; Max = 9,9999). | — | 2025 a 2026 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/enamed`, particionado por `ano` (partições 2025 e 2026); um Parquet por TXT, no padrão `enamed-microdados_<ano>__microdados_enade_<ano>_arq<N>.parquet`, `enamed-microdados_<ano>__microdados_demais_part_<ano>_arq<N>.parquet` e `enamed-microdados_<ano>__microdados<ano>_parametros_itens.parquet` (os nomes do lake saem em minúsculas, embora os TXT de 2026 estejam em maiúsculas).
- Os TXT são lidos como UTF-8 e a marca BOM do início é descartada, de modo que a coluna de ano da fonte (`NU_ANO`) vira `ano_realizacao` (veja Cuidados de uso). Contagens, idade, anos, notas e proficiência saem numéricos; os códigos, as respostas dos questionários e os vetores de gabarito, resposta e acerto seguem como texto, com o `.` de "sem resposta" preservado.
- A partição `ano` é a edição, tirada do nome do arquivo; `ano_realizacao` é o ano gravado dentro dos TXT.

## Cuidados de uso

- **Lake construído até a versão 0.13.1: a coluna de ano se chamava `inu_ano`.** Os 36 TXT de dados começam com a marca de ordem de bytes UTF-8 (BOM), que aquelas versões liam como latin-1 e juntavam ao primeiro nome de coluna (`NU_ANO` virava `inu_ano`, sem coluna `nu_ano`). Depois dela a conversão lê UTF-8 e descarta o BOM; na reconstrução do lake a coluna passa a ser `ano_realizacao`, e a renomeação registra `inu_ano` como o nome antigo dela. Use `ano` (a partição), que vale nos dois casos.
- **Não há ligação entre arquivos por participante, e a chave do dataset fica vazia.** Entre os concluintes, só `codigo_curso` liga os arquivos (e cada linha de um casa com várias do outro no mesmo curso: agregue por curso antes de juntar). Entre os demais participantes só há o ano, igual para todos, e nada liga os arquivos. Nunca junte os arquivos por posição de linha.
- **Presença e notas.** `codigo_tipo_presenca` na fonte: concluintes, 555 (presente com resultado válido) em 39.257 linhas, 222 (ausente) em 517 e 334 (eliminado) em 20; demais participantes, 555 em 49.783, 222 em 7.021 e 334 em 29. O manual diz que `proficiencia` e `nota_bruta_geral` ficam em branco para ausentes e eliminados. Filtre `codigo_tipo_presenca` = 555 antes de calcular desempenho.
- **Dois públicos nas mesmas colunas.** `codigo_caderno`, `codigo_tipo_presenca`, `proficiencia`, `nota_bruta_geral`, `sexo` e `idade` existem nos dois conjuntos de arquivos (as tabelas de arquivos da seção Conteúdo mostram a origem); some só dentro de cada público. Cuidado com `codigo_tipo_inscricao` (1 concluinte, 2 demais participantes) ao empilhar `arq3` dos concluintes e `arq1` dos demais participantes.
- **Decimais com ponto e vazios de dois tipos.** Ao contrário do Enade das Licenciaturas e da PND, o Enamed usa ponto decimal (por exemplo, `2.900` e `-3.655`). O manual manda ler os valores faltantes numéricos como `.` e os de caractere como vazio; no lake, o `.` das colunas numéricas (as notas de recomendação do curso e da instituição, `resposta_questionario_estudante_57` e `_58`) vira nulo, e o `.` das respostas em letra continua sendo o texto `.`.
- **Questionário de percepção de prova e acertos por área.** `quantidade_acertos_clinica_medica` a `5` e `percentual_acertos_enare` têm a classificação em cinco áreas do Enare, não as áreas da matriz do Enamed. `vetor_acerto_prova_objetiva` deve ser lido como texto (vetor de 100 posições).
- **Dados pessoais.** Os arquivos trazem sexo, idade, cor ou raça, deficiência, estado civil, filhos, renda e escolaridade da família, ações afirmativas e bolsas (concluintes) e, para os demais participantes, também a trajetória profissional (tempo de formado, trabalho, carga horária e esferas de atuação pretendidas), sem nome ou identificador. Cursos com menos de dois estudantes com resultado válido ou menos de dois respondentes dos questionários foram excluídos pelo Inep. Evite recortes com poucos casos.
- **Arquivo temporário no ZIP.** O ZIP traz o arquivo de bloqueio `~$Dicionário_arquivos_variáveis_microdados_Enamed_2025.xlsx` (165 bytes), que não é uma planilha válida e não foi convertido para o lake.
- **Colunas que só existem em 2026.** `quantidade_acertos_saude_coletiva`, `quantidade_acertos_saude_mental` e `realizou_prova_na_reaplicacao` ficam nulas ou ausentes nos Parquets de 2025 (o dataset junta os arquivos por nome de coluna). Não some `quantidade_acertos_medicina_familia_saude_coletiva` entre as edições sem ver o máximo de cada uma (20 em 2025, 15 em 2026).
- **Decimais: ponto nos dados, vírgula na tabela de parâmetros de 2026.** Os arquivos de dados de 2026 seguem com ponto decimal, como em 2025; a tabela de parâmetros de 2026 grava `-0,73676`. As quatro colunas decimais dela (`parametro_dificuldade`, `correlacao_bisserial`, `estatistica_infit` e `estatistica_outfit`) aceitam os dois separadores, e a edição de 2025 (ponto) sai igual.
- **Reaplicação.** Em 2026 o participante que fez a prova na reaplicação (`realizou_prova_na_reaplicacao` verdadeiro) tem o resultado da reaplicação; a tabela de parâmetros traz os itens das duas aplicações (98 da aplicação e 99 da reaplicação), e `realizou_prova_na_reaplicacao` diz de qual é cada linha.
- **Duas edições.** O lake tem 2025 e 2026.

## Exemplos

Número de concluintes de Medicina por tipo de presença (`codigo_tipo_presenca`) no arquivo de prova e resultados, com a média de acertos na área 1 (Clínica Médica) dos presentes. Na amostra do lake, o arquivo tem só as primeiras 1.500 linhas:

```python
import duckdb

duckdb.sql("""
    SELECT codigo_tipo_presenca, count(*) AS participantes,
           round(avg(quantidade_acertos_clinica_medica), 1) AS media_acertos_clinica_medica
    FROM read_parquet('lake/inep/enamed/ano=2025/*microdados_enade_2025_arq3.parquet')
    GROUP BY codigo_tipo_presenca
    ORDER BY codigo_tipo_presenca
""").show()
```

## Referências

- Microdados do Enamed: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enamed
- Manual do usuário, questionários e dicionário de arquivos e variáveis, dentro do ZIP em https://download.inep.gov.br/microdados/microdados_enamed_2025.zip e https://download.inep.gov.br/microdados/microdados_enamed_2026.zip
