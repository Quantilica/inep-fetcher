---
dataset:
  id: enade-licenciaturas
  fonte: inep
  titulo: Enade das Licenciaturas 2024 e 2025 — microdados
  resumo: 'Microdados do Enade das Licenciaturas 2024 e 2025: resultados da avaliação teórica e respostas ao Questionário do Estudante dos concluintes de licenciaturas, em 25 arquivos por tema em 2024 e 28 em 2025.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade-das-licenciaturas
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; a fonte publica as edições de 2024 e de 2025 (a prova de 2025 foi aplicada em 26/10/2025 e reaplicada em 30/11/2025); a de 2024 foi publicada depois, em 19/11/2026
  cobertura:
    inicio: '2025'
    fim: '2025'
  unidade: um estudante concluinte de licenciatura inscrito regularmente no Enade 2025, em cada arquivo, sem ligação entre arquivos; na tabela de parâmetros, um item de prova por área
  granularidade:
    espacial: curso (código do curso no Enade), com IES, município, UF e região do curso
    temporal: ano da edição (2025)
  formato_bruto: ZIP com as pastas 1.LEIA-ME (manual do usuário, Questionário do Estudante, dicionário em xlsx e ods) e 2.DADOS (28 TXT com ponto e vírgula e CRLF, mais a tabela de parâmetros dos itens em xlsx e ods)
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 124
  unidades_de_medida:
    numero_item_prova_1: número do item (sem unidade)
    numero_item_prova_2: número do item (sem unidade)
    numero_item_prova_3: número do item (sem unidade)
    numero_item_prova_4: número do item (sem unidade)
    numero_item_prova_5: número do item (sem unidade)
    item_foi_mantido: indicador 0 ou 1
    correlacao_bisserial: correlação (de -1 a 1)
    parametro_dificuldade: parâmetro de dificuldade na escala da TRI
    estatistica_infit: estatística de ajuste (sem unidade)
    estatistica_outfit: estatística de ajuste (sem unidade)
    codigo_area_enquadramento_enade: código da área (sem unidade)
  dados_pessoais:
  - coluna: sexo
    categoria: sexo do estudante
  - coluna: idade
    categoria: idade do estudante (da base da Receita Federal)
  - coluna: resposta_questionario_estudante_01
    categoria: estado civil
  - coluna: resposta_questionario_estudante_02
    categoria: ter filhos
  - coluna: resposta_questionario_estudante_03
    categoria: cor ou raça declarada
  - coluna: resposta_questionario_estudante_04
    categoria: deficiência, transtorno global do desenvolvimento ou altas habilidades
  - coluna: resposta_questionario_estudante_05
    categoria: escolaridade da família
  - coluna: resposta_questionario_estudante_06
    categoria: escolaridade da família
  - coluna: resposta_questionario_estudante_07
    categoria: escolaridade da família
  - coluna: resposta_questionario_estudante_08
    categoria: situação financeira, renda familiar e situação de trabalho
  - coluna: resposta_questionario_estudante_09
    categoria: situação financeira, renda familiar e situação de trabalho
  - coluna: resposta_questionario_estudante_10
    categoria: situação financeira, renda familiar e situação de trabalho
  - coluna: resposta_questionario_estudante_11
    categoria: ingresso por ação afirmativa ou inclusão social
  - coluna: resposta_questionario_estudante_13
    categoria: bolsas e auxílios recebidos
  - coluna: resposta_questionario_estudante_15
    categoria: bolsas e auxílios recebidos
  - coluna: resposta_questionario_estudante_16
    categoria: bolsas e auxílios recebidos
  - coluna: ano_conclusao_ensino_medio
    categoria: trajetória acadêmica do estudante
  - coluna: ano_inicio_graduacao
    categoria: trajetória acadêmica do estudante
  - coluna: codigo_turno_graduacao
    categoria: trajetória acadêmica do estudante
  - coluna: codigo_municipio_ibge
    categoria: local de funcionamento do curso do estudante
  - coluna: codigo_uf
    categoria: local de funcionamento do curso do estudante
  - coluna: codigo_regiao
    categoria: local de funcionamento do curso do estudante
  - coluna: vetor_gabarito_prova_objetiva
    categoria: desempenho individual do estudante na prova
  - coluna: vetor_resposta_prova_objetiva
    categoria: desempenho individual do estudante na prova
  - coluna: vetor_acerto_prova_objetiva
    categoria: desempenho individual do estudante na prova
  - coluna: proficiencia
    categoria: desempenho individual do estudante na prova
  - coluna: nota_prova_objetiva
    categoria: desempenho individual do estudante na prova
  - coluna: nota_questao_discursiva
    categoria: desempenho individual do estudante na prova
  - coluna: nota_bruta_geral
    categoria: desempenho individual do estudante na prova
  - coluna: quantidade_acertos
    categoria: desempenho individual do estudante na prova
  eras:
  - desde: '2024'
    mudanca: 'edição de 2024, publicada depois da de 2025 e com layout diferente: 25 TXT em vez de 28 (sem as colunas de reaplicação e de interesse na Prova Nacional Docente), `NA` no lugar do valor ausente das notas, da proficiência e dos números de item, códigos de presença 565 e 571, e a tabela de parâmetros dos itens em xlsx (abas CD, CE e FG, com os parâmetros a, b e c da TRI) em vez de TXT'
  - desde: '2025'
    mudanca: primeira edição publicada do Enade das Licenciaturas (modalidade instituída em 2024 pela Portaria MEC nº 610); desde 2025 o instrumento da avaliação teórica é o mesmo da Prova Nacional Docente
  revisado_em: '2026-12-25'
  versao_fetcher: 0.7.1
---

# Enade das Licenciaturas 2024 e 2025 — microdados

## Resumo

Microdados do Enade das Licenciaturas, modalidade do Exame Nacional de Desempenho de Estudantes instituída em 2024 para avaliar os concluintes dos cursos de licenciatura; a edição de 2025 é a primeira publicada. Reúnem os resultados da avaliação teórica e as respostas do Questionário do Estudante e do Questionário de Percepção de Prova dos concluintes inscritos regularmente em 17 áreas de licenciatura, mais as características dos cursos e a tabela de parâmetros dos itens. Por exigência da LGPD, os dados vêm separados em 28 arquivos (`arq1` a `arq28`), cada um ordenado por uma variável diferente: só é possível agrupar os arquivos pelo código do curso, nunca ligar as informações de um mesmo estudante.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/enade-licenciaturas` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade-das-licenciaturas |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; a fonte publica as edições de 2024 e de 2025 (a prova de 2025 foi aplicada em 26/10/2025 e reaplicada em 30/11/2025); a de 2024 foi publicada depois, em 19/11/2026 |
| Cobertura | 2025 a 2025 |
| Unidade (uma linha) | um estudante concluinte de licenciatura inscrito regularmente no Enade 2025, em cada arquivo, sem ligação entre arquivos; na tabela de parâmetros, um item de prova por área |
| Granularidade | espacial: curso (código do curso no Enade), com IES, município, UF e região do curso; temporal: ano da edição (2025) |
| Formato bruto | ZIP com as pastas 1.LEIA-ME (manual do usuário, Questionário do Estudante, dicionário em xlsx e ods) e 2.DADOS (28 TXT com ponto e vírgula e CRLF, mais a tabela de parâmetros dos itens em xlsx e ods) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 124 |
| Unidades de medida | `numero_item_prova_1`: número do item (sem unidade); `numero_item_prova_2`: número do item (sem unidade); `numero_item_prova_3`: número do item (sem unidade); `numero_item_prova_4`: número do item (sem unidade); `numero_item_prova_5`: número do item (sem unidade); `item_foi_mantido`: indicador 0 ou 1; `correlacao_bisserial`: correlação (de -1 a 1); `parametro_dificuldade`: parâmetro de dificuldade na escala da TRI; `estatistica_infit`: estatística de ajuste (sem unidade); `estatistica_outfit`: estatística de ajuste (sem unidade); `codigo_area_enquadramento_enade`: código da área (sem unidade) |
| Dados pessoais | `sexo` (sexo do estudante); `idade` (idade do estudante (da base da Receita Federal)); `resposta_questionario_estudante_01` (estado civil); `resposta_questionario_estudante_02` (ter filhos); `resposta_questionario_estudante_03` (cor ou raça declarada); `resposta_questionario_estudante_04` (deficiência, transtorno global do desenvolvimento ou altas habilidades); `resposta_questionario_estudante_05` (escolaridade da família); `resposta_questionario_estudante_06` (escolaridade da família); `resposta_questionario_estudante_07` (escolaridade da família); `resposta_questionario_estudante_08` (situação financeira, renda familiar e situação de trabalho); `resposta_questionario_estudante_09` (situação financeira, renda familiar e situação de trabalho); `resposta_questionario_estudante_10` (situação financeira, renda familiar e situação de trabalho); `resposta_questionario_estudante_11` (ingresso por ação afirmativa ou inclusão social); `resposta_questionario_estudante_13` (bolsas e auxílios recebidos); `resposta_questionario_estudante_15` (bolsas e auxílios recebidos); `resposta_questionario_estudante_16` (bolsas e auxílios recebidos); `ano_conclusao_ensino_medio` (trajetória acadêmica do estudante); `ano_inicio_graduacao` (trajetória acadêmica do estudante); `codigo_turno_graduacao` (trajetória acadêmica do estudante); `codigo_municipio_ibge` (local de funcionamento do curso do estudante); `codigo_uf` (local de funcionamento do curso do estudante); `codigo_regiao` (local de funcionamento do curso do estudante); `vetor_gabarito_prova_objetiva` (desempenho individual do estudante na prova); `vetor_resposta_prova_objetiva` (desempenho individual do estudante na prova); `vetor_acerto_prova_objetiva` (desempenho individual do estudante na prova); `proficiencia` (desempenho individual do estudante na prova); `nota_prova_objetiva` (desempenho individual do estudante na prova); `nota_questao_discursiva` (desempenho individual do estudante na prova); `nota_bruta_geral` (desempenho individual do estudante na prova); `quantidade_acertos` (desempenho individual do estudante na prova) |
| Eras | 2024: edição de 2024, publicada depois da de 2025 e com layout diferente: 25 TXT em vez de 28 (sem as colunas de reaplicação e de interesse na Prova Nacional Docente), `NA` no lugar do valor ausente das notas, da proficiência e dos números de item, códigos de presença 565 e 571, e a tabela de parâmetros dos itens em xlsx (abas CD, CE e FG, com os parâmetros a, b e c da TRI) em vez de TXT; 2025: primeira edição publicada do Enade das Licenciaturas (modalidade instituída em 2024 pela Portaria MEC nº 610); desde 2025 o instrumento da avaliação teórica é o mesmo da Prova Nacional Docente |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/microdados_enade_licenciaturas_2025.zip` (25.731.801 bytes; última modificação na fonte em 2026-09-09, lido em 2026-11-15). A página oficial lista só a edição de 2025 ("Arquivo atualizado em 09/09/2026").
- No bruto, o arquivo se chama `enade-licenciaturas/enade-licenciaturas-microdados_2025@AAAAMMDD.zip`, em que o sufixo é a data de modificação na fonte.
- O ZIP tem `Microdados_Enade_Licenciaturas_2025/1.LEIA-ME` (manual do usuário de 09/09/2026, Questionário do Estudante em PDF e o dicionário de arquivos e variáveis em xlsx e ods) e `2.DADOS` com 28 arquivos `microdados2025_arq1.txt` a `arq28.txt` e a tabela `microdados2025_parametros_itens` em xlsx e ods. O maior arquivo é `arq3` (93.756.019 bytes descompactado), seguido de `arq4` (31.394.979) e `arq1` (13.312.075); os demais ficam entre 4,5 e 7,4 MB.
- Cada um dos 28 TXT tem 293.082 linhas de dados (conferido na fonte em 2026-11-15), uma por inscrito regular que o Inep manteve nos microdados. O arquivo `arq1` traz 4.948 cursos, de 840 IES, em 17 áreas.
- O histórico de alterações do manual registra a versão original de 04/05/2026 e, em 09/09/2026, a complementação da descrição de `DS_VT_ACE_OBJ`.
- **Edição de 2024.** O catálogo também baixa `https://download.inep.gov.br/microdados/microdados_enade_licenciaturas_2024.zip` (24.558.093 bytes; última modificação na fonte em 2026-11-19, lido em 2026-12-25), no bruto `enade-licenciaturas/enade-licenciaturas-microdados_2024@AAAAMMDD.zip`. A página oficial lista as duas edições.
- O ZIP de 2024 tem `Microdados_Enade_Licenciaturas_2024/1. LEIA-ME` (manual, Questionário do Estudante, dicionário em xlsx e ods) e `2. DADOS` com 25 TXT (`microdados2024_arq1.txt` a `arq25.txt`) e a tabela de parâmetros dos itens em xlsx e ods (`microdados2024_parametros_itens`, com as abas CD, CE e FG; o conversor lê o xlsx e deixa o ods, cópia do mesmo conteúdo). Linhas conferidas no bruto em 2026-12-25 (linhas menos o cabeçalho; o Parquet tem as mesmas): cada um dos 25 arquivos tem 287.154 e a tabela de parâmetros tem 1.785 (CD), 1.020 (CE) e 45 (FG).

## Conteúdo

- **Estudantes cobertos.** Concluintes de cursos de licenciatura inscritos regularmente (pela IES ou, administrativamente, pelo Inep) no Enade das Licenciaturas 2025, nas áreas Artes Visuais, Ciências Biológicas, Ciência da Computação, Ciências Sociais, Educação Física, Filosofia, Física, Geografia, História, Letras (Português, Português e Espanhol, Português e Inglês, Inglês), Matemática, Música, Pedagogia e Química. Os resultados de cursos com um único estudante com resultado válido (`codigo_tipo_presenca` 555) e as respostas dos questionários de cursos com um único respondente foram excluídos.
- **Por que há 28 arquivos.** Para atender à LGPD, o Inep dividiu os microdados em arquivos temáticos, cada um com `ano_realizacao` e `codigo_curso` mais um grupo de variáveis, e cada um ordenado por uma variável diferente. A primeira linha de um arquivo não é o mesmo estudante da primeira linha de outro: não existe ligação por estudante, e por isso os arquivos não devem ser concatenados lado a lado nem juntados por posição de linha (fabricaria registros). O manual diz que a junção de arquivos só é possível pelo código do curso (`codigo_curso`), e que nessa junção os estudantes ficam distribuídos de forma aleatória dentro de cada curso.
- **O que é cada `arqN`:**

| Arquivo | Conteúdo (do dicionário de arquivos do Inep) | Colunas |
|---|---|---|
| `arq1` | caracterização do curso: IES, categoria administrativa, organização acadêmica, área, modalidade, município, UF e região do curso | `ano_realizacao`, `codigo_curso`, `codigo_ies`, `codigo_categoria_administrativa`, `codigo_organizacao_academica`, `codigo_area_enquadramento_enade`, `codigo_modalidade_ensino`, `codigo_municipio_ibge`, `codigo_uf`, `codigo_regiao` |
| `arq2` | informações acadêmicas dos estudantes: ano de conclusão do ensino médio, ano de início da graduação e turno | `ano_conclusao_ensino_medio`, `ano_inicio_graduacao`, `codigo_turno_graduacao` |
| `arq3` | prova: caderno, reaplicação, vetores de gabarito, escolha e acertos, tipo de presença, situação na parte discursiva, proficiência, notas, quantidade de acertos e respostas do Questionário de Percepção de Prova | `codigo_caderno` a `resposta_percepcao_prova_09` (21 colunas) |
| `arq4` | avaliação dos estudantes sobre o processo formativo (organização didático-pedagógica, infraestrutura e oportunidades de ampliação da formação) | `resposta_questionario_estudante_20` a `resposta_questionario_estudante_66` |
| `arq5` | sexo | `sexo` |
| `arq6` | idade do inscrito no dia da prova | `idade` |
| `arq7` a `arq25` | uma questão do Questionário do Estudante por arquivo, na ordem das questões 1 a 19 (`arq7` é `resposta_questionario_estudante_01`, `arq8` é `resposta_questionario_estudante_02` e assim até `arq25`, que é `resposta_questionario_estudante_19`) | `resposta_questionario_estudante_01` a `resposta_questionario_estudante_19` |
| `arq26`, `arq27` | recomendação do curso (`resposta_questionario_estudante_68`) e da instituição (`resposta_questionario_estudante_69`) a um amigo ou colega | `resposta_questionario_estudante_68`, `resposta_questionario_estudante_69` |
| `arq28` | interesse em participar da Prova Nacional Docente 2025 | `resposta_questionario_estudante_70` |
| `parametros_itens` | tabela de parâmetros dos itens por área (`codigo_area_enquadramento_enade`): número do item em cada caderno, se foi mantido, correlação bisserial, parâmetro de dificuldade e ajustes INFIT e OUTFIT | `codigo_area_enquadramento_enade`, `numero_item_prova_1` a `numero_item_prova_5`, `item_foi_mantido`, `correlacao_bisserial`, `parametro_dificuldade`, `estatistica_infit`, `estatistica_outfit` |

- A pesquisa individualizada, com identificação do estudante, só é possível pelo Serviço de Acesso a Dados Protegidos (Sedap) do Inep, segundo o manual.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas que a edição traz na fonte) |
|---|---|
| 2024 | 28 arquivos, de 3 a 49 colunas |
| 2025 | 29 arquivos, de 3 a 49 colunas |

- **Edição de 2024.** Os 25 arquivos têm o mesmo desenho dos de 2025, com estas diferenças: `arq1` traz `codigo_tipo_inscricao` (`TP_INSCRICAO`, sempre 0 = concluinte); `arq3` (prova e resultados) tem 19 colunas, sem `prova_valida_e_da_reaplicacao`; `arq4` agrupa `resposta_questionario_estudante_20` a `66`; `arq5` e `arq6` são sexo e idade, e `arq7` a `arq25` trazem uma questão por arquivo (`resposta_questionario_estudante_01` a `19`).
- **Tabela de parâmetros de 2024.** Uma aba por bloco: `CD` (itens do componente específico por caderno, com `numero_item_prova_1` a `10`), `CE` (itens do componente específico por área) e `FG` (formação geral), com os três parâmetros da TRI (`parametro_discriminacao`, `parametro_dificuldade` e `parametro_acerto_casual`) e `item_foi_mantido`. A de 2025 é um TXT com só o parâmetro b, a correlação bisserial e o INFIT.

## Variáveis

As descrições e os códigos vêm do dicionário de variáveis (xlsx), aba `DICIONÁRIO DE VARIÁVEIS`; a tabela de parâmetros dos itens não tem dicionário próprio nesta edição (as descrições de suas colunas são as do dicionário do Enamed, que traz a mesma tabela).
A coluna *Arquivos* indica em qual arquivo `arqN` do lake a coluna aparece; `ano_realizacao` e `codigo_curso` estão em todos os arquivos de `arq1` a `arq28`.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano_realizacao` | `NU_ANO` | inteiro | Ano de realização do Enade (2025), como gravado em cada arquivo de dados (a tabela de parâmetros dos itens não traz a coluna); a partição `ano` do lake traz o ano em todos os arquivos. | — | 2024 a 2025 |
| `codigo_curso` | `CO_CURSO` | texto | Código do curso no Enade. | — | 2024 a 2025 |
| `codigo_ies` | `CO_IES` | texto | Código da IES (e-MEC). | — | 2024 a 2025 |
| `codigo_categoria_administrativa` | `CO_CATEGAD` | texto | Código da categoria administrativa da IES. Códigos: 1 = Pública Federal; 2 = Pública Estadual; 3 = Pública Municipal; 4 = Privada com fins lucrativos; 5 = Privada sem fins lucrativos; 7 = Especial; 8 = Comunitária/Confessional. | — | 2024 a 2025 |
| `codigo_organizacao_academica` | `CO_ORGACAD` | texto | Código da organização acadêmica da IES. Códigos: 10019 = Centro Federal de Educação Tecnológica; 10020 = Centro Universitário; 10022 = Faculdade; 10026 = Instituto Federal de Educação, Ciência e Tecnologia; 10028 = Universidade. | — | 2024 a 2025 |
| `codigo_area_enquadramento_enade` | `CO_GRUPO` | texto | Código da área de enquadramento do curso no Enade. Códigos: 702 = MATEMÁTICA (LICENCIATURA); 904 = LETRAS - PORTUGUÊS (LICENCIATURA); 905 = LETRAS -PORTUGUÊS E INGLÊS (LICENCIATURA); 906 = LETRAS - PORTUGUÊS E ESPANHOL (LICENCIATURA); 1402 = FÍSICA (LICENCIATURA); 1502 = QUÍMICA (LICENCIATURA); demais códigos no dicionário da fonte. | — | 2024 a 2025 |
| `codigo_modalidade_ensino` | `CO_MODALIDADE` | texto | Código da Modalidade de Ensino. Códigos: 0 = EaD; 1 = Presencial. | — | 2024 a 2025 |
| `codigo_municipio_ibge` | `CO_MUNIC_CURSO` | texto | Código IBGE (7 dígitos) do município de funcionamento do curso. | — | 2024 a 2025 |
| `codigo_uf` | `CO_UF_CURSO` | texto | Código IBGE (2 dígitos) da unidade da federação de funcionamento do curso. | — | 2024 a 2025 |
| `codigo_regiao` | `CO_REGIAO_CURSO` | texto | Código da região de funcionamento do curso. Códigos: 1 = Região Norte (N); 2 = Região Nordeste (NE); 3 = Região Sudeste (SE); 4 = Região Sul (SUL); 5 = Região Centro-Oeste (CO). | — | 2024 a 2025 |
| `sexo` | `TP_SEXO` | texto | Sexo do inscrito: M = masculino; F = feminino; 9 = indefinido. | — | 2024 a 2025 |
| `idade` | `NU_IDADE` | inteiro | Idade do inscrito em 26/10/2025 (aplicação) ou em 30/11/2025 (reaplicação), com dados da base da Receita Federal. | anos | 2024 a 2025 |
| `ano_conclusao_ensino_medio` | `ANO_FIM_EM` | inteiro | Ano de conclusão do Ensino Médio (AAAA, conforme lançado pelo estudante). | — | 2024 a 2025 |
| `ano_inicio_graduacao` | `ANO_IN_GRAD` | inteiro | Ano de início da graduação (AAAA, conforme lançado pelo estudante). | — | 2024 a 2025 |
| `codigo_turno_graduacao` | `CO_TURNO_GRADUACAO` | texto | Código do turno de graduação cursado pelo estudante. Códigos: 1 = Matutino; 2 = Vespertino; 3 = Integral; 4 = Noturno. | — | 2024 a 2025 |
| `codigo_caderno` | `CO_CADERNO` | texto | Código do caderno (Códigos dos cadernos 1 a 4 referentes a aplicação e código do caderno 5 à reaplicação). Códigos: 1 = Caderno 1; 2 = Caderno 2; 3 = Caderno 3; 4 = Caderno 4; 5 = Caderno 5; . = Estudante que escolheu fazer a prova na área distinta da área do Enade. | — | 2024 a 2025 |
| `prova_valida_e_da_reaplicacao` | `IN_REAPLICACAO` | lógico | Indica a prova válida do inscrito: falso (0) é a prova feita no dia da aplicação (26/10/2025); verdadeiro (1) é a prova feita no dia da reaplicação (30/11/2025). | — | 2025 |
| `vetor_acerto_prova_objetiva` | `DS_VT_ACE_OBJ` | texto | Vetor que representa os acertos da prova, a variável representa o vetor de acertos rotacionados, tendo como base a sequência das questões do Caderno 1. (Indica o resultado do Item.). Códigos: 0 = Errada - escolha da alternativa diferente do gabarito; 1 = Correta - escolha da alternativa igual ao gabarito; 4 = Eliminado; 6 = Questão anulada pela Comissão Assessora de Área ou administrativamente pelo Inep; 8 = Questão desconsiderada pela TRI; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `vetor_gabarito_prova_objetiva` | `DS_VT_GAB_OBJ` | texto | Vetor que representa o gabarito final das questões objetivas (Uma letra por item (intervalo de A a D)). Códigos: 6 = Questão anulada pela Comissão Assessora de Área ou administrativamente pelo Inep. | — | 2024 a 2025 |
| `vetor_resposta_prova_objetiva` | `DS_VT_ESC_OBJ` | texto | Vetor que representa a escolha de resposta das questões objetivas (Escolha de resposta no Item = Uma letra por item (intervalo de A a D); Códigos possíveis:; A; B; C; D). Códigos: . = em branco; * = múltiplas escolhas. | — | 2024 a 2025 |
| `codigo_tipo_presenca` | `TP_PRES` | texto | Tipo de presença na prova. Códigos: 222 = Ausente; 334 = Eliminado; 444 = Ausente devido a múltiplas inscrições; 555 = Presente com resultado válido; 565 = Dispensado da prova, por ausência de ensalamento (2024); 571 = Dispensado pelo Inep, município com poucos inscritos (2024); 888 = Presente na prova, com resultado desconsiderado pelo Inep; . = Estudante que escolheu fazer a prova na área distinta da área do Enade. | — | 2024 a 2025 |
| `codigo_tipo_inscricao` | `TP_INSCRICAO` | texto | Tipo de inscrição no Enade das Licenciaturas de 2024. Códigos: 0 = Concluinte. | — | 2024 |
| `codigo_tipo_situacao_discursiva` | `TP_SIT_DISC` | texto | Tipo de situação na parte discursiva (Nota: (*) resultado considerado para o cálculo da nota do estudante;; (**) resultado desconsiderado para o cálculo da nota do estudante.). Códigos: 222 = Não se aplica (estudante ausente)**; 333 = Questão em branco - estudante presente (nota=zero)*; 335 = Questão zerada por motivo de resposta nula (nota=zero)*; 336 = Questão com resposta divergente da temática (nota=zero)*; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `proficiencia` | `PROFICIENCIA` | número | Proficiência da TRI na prova objetiva (valor de theta, de -4 a 4). | theta (escala da TRI) | 2024 a 2025 |
| `nota_bruta_geral` | `NT_GER` | número | Nota geral da prova - Média ponderada considerando a nota da prova objetiva (80%) e a nota da questão discursiva (20%). (valor de 0 a 100) (Min = 0,000; Max = 100,000). | pontos (0 a 100) | 2024 a 2025 |
| `nota_prova_objetiva` | `NT_OBJ` | número | Nota da prova objetiva, de 0 a 100. | pontos (0 a 100) | 2024 a 2025 |
| `nota_questao_discursiva` | `NT_DIS` | número | Nota da questão discursiva, de 0 a 20 na fonte (nos dados de 2025 os valores vão de 0 a 10). | pontos (0 a 20) | 2024 a 2025 |
| `quantidade_acertos` | `QT_ACERTOS` | inteiro | Quantidade de acertos na prova objetiva (de 0 a 80). | acertos | 2025 |
| `resposta_questionario_estudante_01` | `QE_I01` | texto | Qual o seu estado civil? Códigos: A = Solteiro(a); B = Casado(a) ou vivendo em união estável; C = Separado(a) judicialmente/divorciado(a); D = Viúvo(a); E = Outro. | — | 2024 a 2025 |
| `resposta_questionario_estudante_02` | `QE_I02` | texto | Você tem filhos? Códigos: A = Não; B = Sim, 1 filho; C = Sim, 2 filhos; D = Sim, 3 filhos ou mais. | — | 2024 a 2025 |
| `resposta_questionario_estudante_03` | `QE_I03` | texto | Qual é a sua cor ou raça? Códigos: A = Branca; B = Preta; C = Amarela; D = Parda; E = Indígena; F = Não quero declarar. | — | 2024 a 2025 |
| `resposta_questionario_estudante_04` | `QE_I04` | texto | Você tem alguma deficiência, transtorno global do desenvolvimento ou altas habilidades? (Você pode marcar quantas alternativas considerar necessárias). Códigos: A = Não possuo; B = Cegueira; C = Baixa Visão; D = Surdez; E = Deficiência Auditiva; F = Deficiência Física; G = Transtorno do Espectro Autista (TEA); H = Altas habilidades/superdotação; I = Deficiência Intelectual; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_05` | `QE_I05` | texto | Alguém em sua família concluiu um curso superior? Códigos: A = Sim; B = Não; C = Não sei responder. | — | 2024 a 2025 |
| `resposta_questionario_estudante_06` | `QE_I06` | texto | Até que etapa de escolarização sua mãe concluiu? Códigos: A = Nenhuma; B = Ensino Fundamental: 1º ao 5º ano (1ª a 4ª série); C = Ensino Fundamental: 6º ao 9º ano (5ª a 8ª série); D = Ensino Médio; E = Ensino Superior - Graduação; F = Pós-graduação (Especialização); G = Pós-Graduação (Mestrado ou Doutorado); … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_07` | `QE_I07` | texto | Até que etapa de escolarização seu pai concluiu? Códigos: A = Nenhuma; B = Ensino Fundamental: 1º ao 5º ano (1ª a 4ª série); C = Ensino Fundamental: 6º ao 9º ano (5ª a 8ª série); D = Ensino Médio; E = Ensino Superior - Graduação; F = Pós-graduação (Especialização); G = Pós-Graduação (Mestrado ou Doutorado); … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_08` | `QE_I08` | texto | Qual alternativa a seguir melhor descreve sua situação financeira (incluindo bolsas)? Códigos: A = Não tenho renda e meus gastos são financiados por programas governamentais; B = Não tenho renda e meus gastos são financiados pela minha família ou por outras pessoas; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_09` | `QE_I09` | texto | Qual a renda total de sua família, incluindo seus rendimentos? (considere como família a sua unidade de origem composta por pessoas que possuem vínculos consanguíneos e/ou de parentesco, todas moradoras do mesmo domicílio). Códigos: A = Até 1,5 salário mínimo (até R$ 2.277,00); B = De 1,5 a 3 salários mínimos (R$ 2.277,00 a R$ 4.554,00); C = De 3 a 4,5 salários mínimos (R$ 4.554,00 a R$ 6.831,00); D = De 4,5 a 6 salários mínimos (R$ 6.831,00 a R$ 9.108,00); … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_10` | `QE_I10` | texto | Qual alternativa melhor descreve a sua situação de trabalho durante a maior parte do curso? (Excluindo trabalhos acadêmicos e bolsas). Códigos: A = Não trabalhei durante o curso; B = Trabalhei 20 horas semanais; C = Trabalhei 30 horas semanais; D = Trabalhei 40 horas semanais; E = Trabalhei com jornada de trabalho flexível de horários. | — | 2024 a 2025 |
| `resposta_questionario_estudante_11` | `QE_I11` | texto | Seu ingresso no curso de graduação se deu por meio de políticas de ação afirmativa ou inclusão social? (Exemplos de políticas de ação afirmativa ou inclusão social são as Cotas e o Prouni.). Códigos: A = Não; B = Sim, por critério étnico-racial; C = Sim, por critério de renda; D = Sim, por ter estudado em escola pública ou particular com bolsa de estudos; E = Sim, por sistema que combina dois ou mais critérios anteriores; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_12` | `QE_I12` | texto | Qual a principal razão para você ter escolhido a sua instituição de educação superior? Códigos: A = Gratuidade; B = Preço da mensalidade; C = Proximidade da minha residência; D = Proximidade do meu trabalho; E = Facilidade de acesso; F = Qualidade/reputação; G = Foi a única onde tive aprovação; H = Possibilidade de ter bolsa de estudo; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_13` | `QE_I13` | texto | Que tipo de bolsa de estudos ou financiamento do curso você recebeu para custear todas ou a maior parte das mensalidades? No caso de haver mais de uma opção, marcar apenas a bolsa de maior duração. Códigos: A = Nenhum, pois meu curso é gratuito; B = Nenhum, embora meu curso não seja gratuito; C = ProUni integral; D = ProUni parcial, apenas; E = FIES, apenas; F = ProUni Parcial e FIES; G = Bolsa oferecida por governo estadual, distrital ou municipal; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_14` | `QE_I14` | texto | Algum fator dificultou sua permanência no ensino superior? Códigos: A = Não tive dificuldades; B = Falta de recursos financeiros para pagar mensalidades; C = Falta de recursos financeiros para se manter estudando; D = Falta de recursos financeiros para comprar material e/ou equipamentos requeridos pelo curso; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_15` | `QE_I15` | texto | Ao longo da sua trajetória acadêmica, você recebeu algum tipo de auxílio permanência? No caso de haver mais de uma opção, marcar apenas a bolsa de maior duração. Códigos: A = Nenhum; B = Auxílio moradia; C = Auxílio alimentação; D = Auxílio moradia e alimentação; E = Auxílio permanência; F = Outro tipo de auxílio. | — | 2024 a 2025 |
| `resposta_questionario_estudante_16` | `QE_I16` | texto | Ao longo da sua trajetória acadêmica, você recebeu algum tipo de bolsa acadêmica? (Você pode marcar quantas alternativas considerar necessário). Códigos: A = Nenhum; B = Bolsa de iniciação científica; C = Bolsa de extensão; D = Bolsa de monitoria/tutoria; E = Bolsa PET; F = Bolsa PIBID; G = Bolsa Residência Pedagógica; H = Outro tipo de bolsa acadêmica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_17` | `QE_I17` | texto | Quantas horas por semana, aproximadamente, você dedicou aos estudos, excetuando as horas de aula? Códigos: A = Nenhuma, apenas assisto às aulas; B = De uma a três; C = De quatro a sete; D = De oito a doze; E = Mais de doze. | — | 2024 a 2025 |
| `resposta_questionario_estudante_18` | `QE_I18` | texto | Você pretende exercer o magistério após o término do curso? Códigos: A = Sim, como atuação profissional principal; B = Sim, mas esta não será a minha atuação profissional principal; C = Não; D = Ainda não decidi. | — | 2024 a 2025 |
| `resposta_questionario_estudante_19` | `QE_I19` | texto | Onde você pretende atuar daqui a cinco anos? Códigos: A = Em escola pública, como professor; B = Em escola privada, como professor; C = Em escola/instituição pública, na gestão educacional; D = Em escola/instituição privada, na gestão educacional; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_questionario_estudante_20` | `QE_I20` | texto | Foram oferecidas oportunidades para os estudantes participarem de programas, projetos ou atividades de extensão universitária. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_21` | `QE_I21` | texto | Foram oferecidas oportunidades para os estudantes participarem de projetos de iniciação científica e/ou de atividades que estimularam a investigação acadêmica. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_22` | `QE_I22` | texto | As atividades realizadas durante seu trabalho de conclusão de curso contribuíram para qualificar sua formação profissional. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_23` | `QE_I23` | texto | As relações professor-aluno ao longo do curso foram positivas, estimulando os estudantes a estudar e aprender. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_24` | `QE_I24` | texto | Os professores apresentaram e discutiram os planos de ensino/curso das disciplinas com os estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_25` | `QE_I25` | texto | As referências bibliográficas indicadas pelos professores contribuíram para seus estudos e aprendizagens. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_26` | `QE_I26` | texto | As avaliações da aprendizagem realizadas durante o curso foram compatíveis com os conteúdos ou temas trabalhados pelos professores. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_27` | `QE_I27` | texto | Os professores demonstraram domínio dos conteúdos abordados nas disciplinas. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_28` | `QE_I28` | texto | Os professores utilizaram estratégias e instrumentos de avaliação diversificados (provas, seminários, trabalhos em grupo, portfólio, autoavaliação, etc). Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_29` | `QE_I29` | texto | Os professores ofereceram devolutivas das avaliações (comentários, explicações, sugestões para melhoria) que auxiliaram os estudantes a avançar em suas aprendizagens. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_30` | `QE_I30` | texto | Os professores estimularam a participação ativa dos estudantes durante as aulas (por meio de atividades em grupo, discussões, seminários, etc) não se limitando às aulas expositivas. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_31` | `QE_I31` | texto | O curso disponibilizou quantidade suficiente de professores ou tutores para auxiliar os estudantes nas disciplinas a distância. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_32` | `QE_I32` | texto | Nas disciplinas a distância, houve interação ao vivo (presencial ou síncrona, mediada por tecnologia) entre os estudantes e o professor. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_33` | `QE_I33` | texto | Foram oferecidas oportunidades para os estudantes superarem dificuldades relacionadas ao processo de formação. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_34` | `QE_I34` | texto | A coordenação do curso esteve disponível para orientação acadêmica dos estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_35` | `QE_I35` | texto | O curso favoreceu a articulação do conhecimento teórico com atividades práticas. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_36` | `QE_I36` | texto | O curso propiciou acesso a conhecimentos atualizados e/ou contemporâneos em sua área de formação. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_37` | `QE_I37` | texto | As disciplinas cursadas contribuíram para sua formação como profissional. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_38` | `QE_I38` | texto | As metodologias de ensino utilizadas no curso desafiaram você a se posicionar mais criticamente diante do conhecimento. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_39` | `QE_I39` | texto | Os estudantes participaram de avaliações periódicas das condições de formação (disciplinas, atuação dos professores, infraestrutura). Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_40` | `QE_I40` | texto | O Ambiente Virtual de Aprendizagem - AVA (Moodle, Google Classroom, etc.) apresentou materiais, recursos e tecnologias apropriados para o desenvolvimento das disciplinas. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_41` | `QE_I41` | texto | O curso proporcionou condições de acesso adequado às bibliografias indicadas nas disciplinas, de forma física ou virtual. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_42` | `QE_I42` | texto | As salas de aula apresentaram tamanho, mobiliário e recursos tecnológicos adequados. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_43` | `QE_I43` | texto | As condições de infraestrutura dos polos foram adequadas para os encontros presenciais (não se aplica para cursos presenciais). Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_44` | `QE_I44` | texto | Os ambientes e equipamentos destinados às aulas práticas foram adequados ao curso e à quantidade de estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_45` | `QE_I45` | texto | Os ambientes e equipamentos destinados às aulas práticas foram adequados ao curso e à quantidade de estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_46` | `QE_I46` | texto | Planejar o ensino considerando a proposta curricular, os conhecimentos prévios, as origens culturais, as experiências de vida e os interesses de todos os estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_47` | `QE_I47` | texto | Propor objetivos de aprendizagem desafiadores aos estudantes, considerando os diferentes níveis cognitivos e dimensões do conhecimento. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_48` | `QE_I48` | texto | Planejar sequências didáticas, articulando diferentes estratégias de ensino, recursos e formas de avaliação coerentes com os objetivos de aprendizagem e objetos de conhecimento. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_49` | `QE_I49` | texto | Utilizar estratégias e recursos diversificados das Tecnologias da Informação e Comunicação (TICs), de maneira apropriada e contextualizada ao processo de ensino e aprendizagem. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_50` | `QE_I50` | texto | Dominar os conhecimentos específicos da minha área de formação e saber como ensiná-los. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_51` | `QE_I51` | texto | Analisar como os estudantes aprendem, em cada faixa etária e etapa de ensino, utilizando estratégias, recursos e materiais adequados e contextualizados a todos os estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_52` | `QE_I52` | texto | Utilizar diferentes estratégias e recursos para a aprendizagem dos estudantes do público da educação especial (alunos com deficiência, alunos com transtornos globais do desenvolvimento, alunos com altas habilidades/superdotação). Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_53` | `QE_I53` | texto | Dominar as informações sobre a estrutura e organização do sistema educacional brasileiro, incluindo suas etapas, modalidades e as políticas a elas associadas. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_54` | `QE_I54` | texto | Conhecer o aluno surdo, sua cultura, identidade e a utilizar os princípios básicos da Língua Brasileira de Sinais (LIBRAS). Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_55` | `QE_I55` | texto | Trabalhar com o tema das relações étnico-raciais e o ensino de história e cultura afro-brasileira, africana e indígena. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_56` | `QE_I56` | texto | Realizar a gestão da sala de aula, considerando diferentes aspectos como a organização de espaços físicos, o aproveitamento do tempo, a seleção de materiais e recursos pedagógicos. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_57` | `QE_I57` | texto | Identificar e desenvolver estratégias pedagógicas preventivas e corretivas para lidar com fenômenos como a indisciplina, o bullying e as diferentes formas de violência escolar. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_58` | `QE_I58` | texto | Desenvolver estratégias de gestão de sala de aula que busquem manter os alunos interessados e engajados nas atividades pedagógicas, criando um ambiente seguro, organizado e respeitoso. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_59` | `QE_I59` | texto | Monitorar o processo de aprendizagem dos estudantes, por meio de diferentes estratégias, para identificar avanços e necessidades. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_60` | `QE_I60` | texto | Utilizar estratégias e instrumentos de avaliação diversificados, considerando a heterogeneidade dos estudantes (provas, seminários, trabalhos em grupo, portfólio, autoavaliação, etc). Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_61` | `QE_I61` | texto | Oferecer devolutivas das avaliações compreensíveis aos estudantes, com comentários, explicações e sugestões que os auxiliem a avançar em suas aprendizagens. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_62` | `QE_I62` | texto | Dominar as informações sobre as avaliações externas, sabendo integrá-las ao planejamento das ações didático-pedagógicas da escola. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_63` | `QE_I63` | texto | Trabalhar em equipe dialogando sobre minhas práticas pedagógicas, de modo colaborativo e solidário. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_64` | `QE_I64` | texto | Refletir permanentemente sobre a minha prática pedagógica, revisando-a e readequando-a sempre que necessário. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_65` | `QE_I65` | texto | Reconhecer a importância de participar da comunidade escolar de maneira propositiva, respeitando as decisões tomadas nas instâncias colegiadas, colaborando para a melhoria da escola como um todo. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_66` | `QE_I66` | texto | Interagir com as famílias, respeitando as suas culturas e múltiplas formas de organização, visando a melhoria da aprendizagem de todos os estudantes. Códigos: 1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não sei responder; 8 = Não se aplica. | — | 2024 a 2025 |
| `resposta_questionario_estudante_68` | `QE_I68` | inteiro | Em uma escala de 0 a 10, o quanto o estudante recomendaria o seu curso a um amigo ou colega. | — | 2025 |
| `resposta_questionario_estudante_69` | `QE_I69` | inteiro | Em uma escala de 0 a 10, o quanto o estudante recomendaria a sua instituição de educação superior a um amigo ou colega. | — | 2025 |
| `resposta_questionario_estudante_70` | `QE_I70` | texto | Qual o seu interesse em participar da Prova Nacional Docente – 2025? Códigos: A = Quero ser professor da rede pública; B = Sou professor da rede pública e quero ampliar a carga horária na mesma rede de ensino; C = Sou professor da rede pública e quero complementar a carga horária de trabalho em outra rede de ensino; … (lista completa no dicionário da fonte). | — | 2025 |
| `resposta_percepcao_prova_01` | `CO_RS_I1` | texto | 1 - Qual o grau de dificuldade desta prova na parte de Formação Geral? O valor "." indica sem resposta. Códigos: A = Muito fácil; B = Fácil; C = Médio; D = Difícil; E = Muito difícil; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `resposta_percepcao_prova_02` | `CO_RS_I2` | texto | 2 - Qual o grau de dificuldade desta prova na parte do Componente Específico? O valor "." indica sem resposta. Códigos: A = Muito fácil; B = Fácil; C = Médio; D = Difícil; E = Muito difícil; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `resposta_percepcao_prova_03` | `CO_RS_I3` | texto | 3 - Considerando a extensão da prova, em relação ao tempo total, você considera que a prova foi: O valor "." indica sem resposta. Códigos: A = Muito longa; B = Longa; C = Adequada; D = Curta; E = Muito curta; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `resposta_percepcao_prova_04` | `CO_RS_I4` | texto | 4 - Os enunciados das questões da prova na parte de Formação Geral estavam claros e objetivos? O valor "." indica sem resposta. Códigos: A = Sim, todos; B = Sim, a maioria; C = Apenas cerca da metade; D = Poucos; E = Não, nenhum; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `resposta_percepcao_prova_05` | `CO_RS_I5` | texto | 5 - Os enunciados das questões na parte do Componente Específico estavam claros e objetivos? O valor "." indica sem resposta. Códigos: A = Sim, todos; B = Sim, a maioria; C = Apenas cerca da metade; D = Poucos se apresentam; E = Não, nenhum; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `resposta_percepcao_prova_06` | `CO_RS_I6` | texto | 6 - As informações/instruções fornecidas para a resolução das questões foram suficientes para resolvê-las? O valor "." indica sem resposta. Códigos: A = Sim, até excessivas; B = Sim, em todas elas; C = Sim, na maioria delas; D = Sim, somente em algumas; E = Não, em nenhuma delas; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `resposta_percepcao_prova_07` | `CO_RS_I7` | texto | 7 - Você se deparou com alguma dificuldade ao responder à prova. Qual? O valor "." indica sem resposta. Códigos: A = Desconhecimento do conteúdo; B = Forma diferente de abordagem do conteúdo; C = Espaço insuficiente para responder às questões; D = Falta de motivação para fazer a prova; E = Não tive qualquer tipo de dificuldade para responder à prova; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_percepcao_prova_08` | `CO_RS_I8` | texto | 8 - Considerando apenas as questões objetivas da prova, você percebeu que: O valor "." indica sem resposta. Códigos: A = Não estudou ainda a maioria desses conteúdos; B = Estudou alguns desses conteúdos, mas não os aprendeu; C = Estudou a maioria desses conteúdos, mas não os aprendeu; D = Estudou e aprendeu muitos desses conteúdos; … (lista completa no dicionário da fonte). | — | 2024 a 2025 |
| `resposta_percepcao_prova_09` | `CO_RS_I9` | texto | 9 - Qual foi o tempo gasto por você para concluir a prova? O valor "." indica sem resposta. Códigos: A = Menos de uma hora; B = Entre uma e duas horas; C = Entre duas e três horas; D = Entre três e quatro horas; E = Quatro horas e não consegui terminar; * = Resposta anulada; Valor em branco = Resposta não válida. | — | 2024 a 2025 |
| `numero_item_prova_1` | `NU_ITEM_PROVA_1` | inteiro | Número do item na prova 1 (caderno 1). | — | 2024 a 2025 |
| `numero_item_prova_2` | `NU_ITEM_PROVA_2` | inteiro | Número do item na prova 2 (caderno 2). | — | 2024 a 2025 |
| `numero_item_prova_3` | `NU_ITEM_PROVA_3` | inteiro | Número do item na prova 3 (caderno 3). | — | 2024 a 2025 |
| `numero_item_prova_4` | `NU_ITEM_PROVA_4` | inteiro | Número do item na prova 4 (caderno 4). | — | 2024 a 2025 |
| `numero_item_prova_5` | `NU_ITEM_PROVA_5` | inteiro | Número do item na prova 5 (caderno de reaplicação em 2025; caderno 5 em 2024). | — | 2024 a 2025 |
| `numero_item_prova_6` | `NU_ITEM_PROVA_6` | inteiro | Número do item na prova 6 (caderno 6); a tabela de parâmetros de 2024 tem dez cadernos; "NA" na fonte indica item que não está na prova. | — | 2024 |
| `numero_item_prova_7` | `NU_ITEM_PROVA_7` | inteiro | Número do item na prova 7 (caderno 7); a tabela de parâmetros de 2024 tem dez cadernos; "NA" na fonte indica item que não está na prova. | — | 2024 |
| `numero_item_prova_8` | `NU_ITEM_PROVA_8` | inteiro | Número do item na prova 8 (caderno 8); a tabela de parâmetros de 2024 tem dez cadernos; "NA" na fonte indica item que não está na prova. | — | 2024 |
| `numero_item_prova_9` | `NU_ITEM_PROVA_9` | inteiro | Número do item na prova 9 (caderno 9); a tabela de parâmetros de 2024 tem dez cadernos; "NA" na fonte indica item que não está na prova. | — | 2024 |
| `numero_item_prova_10` | `NU_ITEM_PROVA_10` | inteiro | Número do item na prova 10 (caderno 10); a tabela de parâmetros de 2024 tem dez cadernos; "NA" na fonte indica item que não está na prova. | — | 2024 |
| `numero_item_bloco` | `NU_ITEM_BLOCO` | inteiro | Número do item no bloco (formação geral, ou componente específico da área CO_GRUPO) na tabela de parâmetros de 2024, que traz uma aba por bloco (CD, CE e FG). | — | 2024 |
| `item_foi_mantido` | `ITEM_MANTIDO` | lógico | Indica se o item foi mantido no cálculo da proficiência: 1 = sim (verdadeiro); 0 = não (falso). | — | 2024 a 2025 |
| `parametro_discriminacao` | `PARAMETRO_A` | número | Parâmetro de discriminação (a) do item na TRI (tabela de parâmetros de 2024, modelo de três parâmetros). | — | 2024 |
| `parametro_dificuldade` | `PARAMETRO_B` | número | Parâmetro de dificuldade (b) do item na TRI. | — | 2024 a 2025 |
| `parametro_acerto_casual` | `PARAMETRO_C` | número | Parâmetro de acerto casual (c) do item na TRI (tabela de parâmetros de 2024, modelo de três parâmetros). | — | 2024 |
| `correlacao_bisserial` | `COR_BISSERIAL` | número | Correlação bisserial do item, de -1 a 1. | — | 2025 |
| `estatistica_infit` | `INFIT` | número | Estatística de ajuste INFIT do item na TRI. | — | 2025 |
| `estatistica_outfit` | `OUTFIT` | número | Estatística de ajuste OUTFIT do item na TRI. | — | 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- **Todas as colunas em todos os arquivos.** Cada Parquet do dataset tem as 115 colunas do contrato, na mesma ordem e com os mesmos tipos; a variável que a edição ou o arquivo não traz fica nula. As contagens por arquivo da seção *Conteúdo* são das colunas que a fonte traz.
- Dataset `inep/enade-licenciaturas`, particionado por `ano` (única partição: 2025); um Parquet por TXT, no padrão `enade-licenciaturas-microdados_2025__microdados2025_arq<N>.parquet`, mais um Parquet por aba da tabela de parâmetros, `enade-licenciaturas-microdados_2025__microdados2025_parametros_itens_pnd_2025_aplicacao.parquet` e `enade-licenciaturas-microdados_2025__microdados2025_parametros_itens_pnd_2025_reaplicacao.parquet`.
- Tipos por coluna (contrato de colunas): códigos, identificadores e respostas do questionário são texto (`string`); `ano_realizacao`, `idade`, `quantidade_acertos` e os `numero_item_prova_*` são inteiros (`int32`); `proficiencia`, `nota_prova_objetiva`, `nota_questao_discursiva` e `nota_bruta_geral` (em `arq3`) são `float64` (a fonte grafa o decimal com vírgula, que o conversor lê, e o espaço que ela põe nos ausentes vira nulo, 97.247 linhas); `prova_valida_e_da_reaplicacao` e `item_foi_mantido` são lógicos (`bool`, 0 = falso e 1 = verdadeiro). Um valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão do arquivo, e as falhas abaixo disso viram nulo e são contadas. Colunas de texto que a fonte preenche com espaços (códigos de caderno, presença, vetores, respostas do questionário) saem sem os espaços das pontas. A tabela de parâmetros dos itens lê-se da planilha, com um Parquet por aba, e tem as mesmas colunas tipadas.
- A coluna `ano` é a partição (a edição, tirada do nome do arquivo); `ano_realizacao` é o ano dentro do dado, que não existe na tabela de parâmetros dos itens.
- A partição `ano=2024` tem 28 arquivos (25 TXT e as três abas da tabela de parâmetros, `microdados2024_parametros_itens_cd`, `_ce` e `_fg`), de 3 a 49 colunas. A edição de 2024 foi convertida em 2026-12-25 num lake de ensaio com o conversor deste ramo.
- `NA` na nota e na proficiência vira nulo (sentinela do contrato), e o mesmo vale para os `NA` dos números de item.

## Cuidados de uso

- **Não há ligação entre arquivos por estudante, e a chave do dataset fica vazia.** `codigo_curso` é a única coluna comum útil: ela permite montar o perfil e os resultados do curso, mas, ao juntar `arqN` por `codigo_curso`, cada linha de um arquivo casa com todas as linhas do outro para o mesmo curso (um produto cartesiano por curso, sem sentido por estudante). Agregue cada arquivo por curso antes de juntar; nunca junte por posição de linha.
- **Decimais com vírgula, apesar do manual.** O manual manda importar os decimais com ponto, mas `proficiencia`, `nota_prova_objetiva`, `nota_questao_discursiva` e `nota_bruta_geral` vêm com vírgula nos TXT (por exemplo, `-2,72395` e `0,24`) e, nos ausentes, com um espaço. O contrato declara o separador decimal vírgula e tipa as colunas como `float64`; o espaço dos ausentes vira nulo.
- **Códigos de ausência.** `.` marca "sem resposta" nas perguntas do questionário (em `resposta_questionario_estudante_03`, 57.737 linhas na fonte; vazio em 1.552); nas respostas do Questionário de Percepção de Prova (`resposta_percepcao_prova_01` a `resposta_percepcao_prova_09`), `.` é sem resposta, `*` é resposta anulada e valor em branco é resposta não válida; em `codigo_caderno`, `codigo_tipo_presenca` e `codigo_tipo_situacao_discursiva`, o dicionário usa `.` para o estudante que escolheu fazer a prova em área distinta da do Enade (`codigo_tipo_presenca` está vazio em 10.469 linhas). `sexo` tem o código 9 ("indefinido") em 25 linhas.
- **Presença.** `codigo_tipo_presenca` na fonte: 555 (presente com resultado válido) em 196.059 linhas, 222 (ausente) em 84.999, 444 (ausente por múltiplas inscrições) em 1.187, 334 (eliminado) em 356 e 888 (presença com resultado desconsiderado pelo Inep) em 12. As linhas de ausentes e eliminados fazem parte do arquivo; filtre `codigo_tipo_presenca` = 555 antes de calcular médias de desempenho.
- **Vetores.** `vetor_acerto_prova_objetiva` é o vetor de acertos reordenado pela sequência das questões do caderno 1; use a tabela de parâmetros dos itens para voltar à ordem original do caderno. As colunas `vetor_gabarito_prova_objetiva`, `vetor_resposta_prova_objetiva` e `vetor_acerto_prova_objetiva` são texto, uma posição por item.
- **A tabela de parâmetros tem outros problemas.** O xlsx da fonte tem duas abas, `PND 2025 - Aplicacao` (10 colunas) e `PND 2025 - Reaplicacao` (4 colunas, com `numero_item_prova_5`); é o mesmo arquivo (mesmo SHA-256) que acompanha a PND 2025, e o lake guarda uma aba por Parquet (`..._parametros_itens_pnd_2025_aplicacao` e `..._reaplicacao`). Até a versão 0.11 a conversão lia só a primeira aba. As colunas da tabela têm os mesmos nomes descritivos do contrato (por exemplo, `codigo_area_enquadramento_enade`, igual ao dos outros arquivos, o que permite juntá-los por essa coluna).
- **Escala do dicionário.** O dicionário lista, para `resposta_questionario_estudante_68` e `resposta_questionario_estudante_69` ("em uma escala de 0 a 10"), as categorias de concordância de 1 a 8 das demais afirmações; na fonte, as duas colunas assumem valores de 0 a 10 (por exemplo, `resposta_questionario_estudante_68` vale 10 em 126.881 linhas e fica vazio em 59.323). Use a escala de 0 a 10.
- **Dados pessoais.** Os arquivos trazem sexo, idade, cor ou raça, deficiência, estado civil, filhos, renda, escolaridade da família, ações afirmativas e bolsas, sem nome ou identificador do estudante, em arquivos ordenados de forma diferente. Mesmo assim, evite recortes com poucos casos (cursos pequenos).
- **Uma edição só.** O lake tem apenas 2025; comparar com o Enade regular (dataset `enade`) exige atenção, porque a estrutura de arquivos e as áreas são outras.
- **Duas edições com layouts diferentes.** Colunas que só existem em 2024: `codigo_tipo_inscricao`, `numero_item_prova_6` a `10`, `numero_item_bloco`, `parametro_discriminacao` e `parametro_acerto_casual`. Em 2025 não há `codigo_tipo_inscricao` nem os parâmetros a e c, e `prova_valida_e_da_reaplicacao` e a questão de interesse na Prova Nacional Docente só existem em 2025. O dataset junta as edições por nome de coluna, então essas colunas ficam nulas ou ausentes na outra edição.
- **Presença em 2024.** `codigo_tipo_presenca` no arquivo de prova e resultados de 2024: 555 (presente com resultado válido) em 199.166 linhas, 222 (ausente) em 82.316, 571 (dispensado pelo Inep, município com poucos inscritos) em 3.837, 444 (ausente por múltiplas inscrições) em 1.283, 334 (eliminado) em 313 e 565 (dispensado da prova, por ausência de ensalamento) em 239. A proficiência e as notas só existem para 555 e estão em 198.902 dessas linhas. A nota da questão discursiva vai de 0 a 20 em 2024 (de 0 a 10 em 2025).

## Exemplos

Número de inscritos por área (`codigo_area_enquadramento_enade`) e sexo, juntando por curso o arquivo de sexo (agregado por curso antes de juntar, para não multiplicar linhas) ao de caracterização dos cursos. Na amostra do lake, cada arquivo tem só as primeiras 1.500 linhas, ordenadas de forma diferente, de modo que poucos cursos aparecem nos dois:

```python
import duckdb

duckdb.sql("""
    WITH sexo AS (
        SELECT codigo_curso, count(*) FILTER (WHERE sexo = 'F') AS mulheres, count(*) FILTER (WHERE sexo = 'M') AS homens
        FROM read_parquet('lake/inep/enade-licenciaturas/ano=2025/*arq5.parquet')
        GROUP BY codigo_curso
    ), curso AS (
        SELECT DISTINCT codigo_curso, codigo_area_enquadramento_enade
        FROM read_parquet('lake/inep/enade-licenciaturas/ano=2025/*arq1.parquet')
    )
    SELECT c.codigo_area_enquadramento_enade, sum(s.mulheres) AS mulheres, sum(s.homens) AS homens
    FROM sexo s JOIN curso c USING (codigo_curso)
    GROUP BY c.codigo_area_enquadramento_enade
    ORDER BY c.codigo_area_enquadramento_enade
""").show()
```

## Referências

- Microdados do Enade das Licenciaturas: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade-das-licenciaturas
- Manual do usuário, Questionário do Estudante e dicionário de arquivos e variáveis, dentro do ZIP em https://download.inep.gov.br/microdados/microdados_enade_licenciaturas_2025.zip
- Edição de 2024: https://download.inep.gov.br/microdados/microdados_enade_licenciaturas_2024.zip

