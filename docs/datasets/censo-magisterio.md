---
dataset:
  id: censo-magisterio
  fonte: inep
  titulo: Censo dos Profissionais do Magistério da Educação Básica 2003 — microdados
  resumo: 'Microdados do levantamento de 2003 com os profissionais do magistério da educação básica: perfil, vínculo, remuneração, formação e condições de trabalho; edição única.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-dos-profissionais-do-magisterio
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: edição única, 2003 (não se repetiu)
  cobertura:
    inicio: '2003'
    fim: '2003'
  unidade: um profissional do magistério da educação básica que respondeu ao questionário
  granularidade:
    espacial: profissional, com a escola em que leciona (máscara da escola, município, UF, região, rede, dependência administrativa e localização) e o município e a UF do endereço do profissional
    temporal: 2003; os vencimentos referem-se a setembro de 2003
  formato_bruto: ZIP com uma pasta de dados (um CSV com ponto e vírgula, não em UTF-8, lido como latin-1) e o Leia-me em PDF, que traz a nota técnica, o dicionário de variáveis e o questionário
  lake:
    estado: convertido
    particoes:
    - ano
    chave:
    - codigo_profissional
    colunas: 240
  unidades_de_medida:
    salario_bruto_total: valor monetário bruto de setembro de 2003 (a fonte não informa a unidade monetária)
    carga_horaria_total: horas (carga horária total do professor)
    q19: filhos (número)
    q25_a_2: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária)
    q25_b_2: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária)
    q25_c_2: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária)
    q25_diurno_2: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária)
    q35_a_3: horas semanais por fonte pagadora
    q25_b_3: horas semanais por fonte pagadora
    q25_c_3: horas semanais por fonte pagadora
    q25_diurno_3: horas semanais por fonte pagadora
    q3_dia: data de nascimento (dia, mês ou ano)
    q3_mes: data de nascimento (dia, mês ou ano)
    q3_ano: data de nascimento (dia, mês ou ano)
    q43_a_1: tempo (anos ou meses, conforme a descrição)
    q43_a_2: tempo (anos ou meses, conforme a descrição)
    q43_b_1: tempo (anos ou meses, conforme a descrição)
    q43_b_2: tempo (anos ou meses, conforme a descrição)
    q44_1: tempo (anos ou meses, conforme a descrição)
    q44_2: tempo (anos ou meses, conforme a descrição)
  dados_pessoais:
  - coluna: codigo_profissional
    categoria: identificador do profissional na base
  - coluna: q3_dia
    categoria: data de nascimento
  - coluna: q3_mes
    categoria: data de nascimento
  - coluna: q3_ano
    categoria: data de nascimento
  - coluna: q11
    categoria: município e UF do endereço do profissional
  - coluna: q12
    categoria: município e UF do endereço do profissional
  - coluna: q16
    categoria: sexo
  - coluna: q17
    categoria: cor ou raça declarada
  - coluna: q18
    categoria: estado civil e número de filhos
  - coluna: q19
    categoria: estado civil e número de filhos
  - coluna: q66
    categoria: endereço eletrônico do profissional
  - coluna: q25_a_2
    categoria: salário bruto e carga horária individuais
  - coluna: q35_a_3
    categoria: salário bruto e carga horária individuais
  - coluna: q25_b_2
    categoria: salário bruto e carga horária individuais
  - coluna: q25_b_3
    categoria: salário bruto e carga horária individuais
  - coluna: q25_c_2
    categoria: salário bruto e carga horária individuais
  - coluna: q25_c_3
    categoria: salário bruto e carga horária individuais
  - coluna: q25_diurno_2
    categoria: salário bruto e carga horária individuais
  - coluna: q25_diurno_3
    categoria: salário bruto e carga horária individuais
  - coluna: carga_horaria_total
    categoria: salário bruto e carga horária individuais
  - coluna: salario_bruto_total
    categoria: salário bruto e carga horária individuais
  - coluna: q62
    categoria: moradia, número de moradores e renda familiar
  - coluna: q63
    categoria: moradia, número de moradores e renda familiar
  - coluna: q64
    categoria: moradia, número de moradores e renda familiar
  eras:
  - desde: '2003'
    mudanca: edição única; o Leia-me tem a data de 2006 e a anotação de versão revisada em 2025
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Censo dos Profissionais do Magistério da Educação Básica 2003 — microdados

## Resumo

Microdados do Censo dos Profissionais do Magistério da Educação Básica de 2003, realizado pelo Inep para atualizar os dados dos profissionais do magistério e orientar a implementação do Fundo de Manutenção e de Desenvolvimento do Ensino Fundamental e de Valorização do Magistério (Fundef). Cada registro é um profissional que respondeu ao questionário: identificação e perfil, situação contratual, vencimentos, níveis de atuação, formação e experiência, capacitação, uso de recursos, ocorrências na escola e condições de vida. O levantamento foi planejado como censo, mas não alcançou a cobertura prevista (ver Cuidados). É uma edição única; não há outros anos.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/censo-magisterio` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-dos-profissionais-do-magisterio |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | edição única, 2003 (não se repetiu) |
| Cobertura | 2003 a 2003 |
| Unidade (uma linha) | um profissional do magistério da educação básica que respondeu ao questionário |
| Granularidade | espacial: profissional, com a escola em que leciona (máscara da escola, município, UF, região, rede, dependência administrativa e localização) e o município e a UF do endereço do profissional; temporal: 2003; os vencimentos referem-se a setembro de 2003 |
| Formato bruto | ZIP com uma pasta de dados (um CSV com ponto e vírgula, não em UTF-8, lido como latin-1) e o Leia-me em PDF, que traz a nota técnica, o dicionário de variáveis e o questionário |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | `codigo_profissional` |
| Colunas | 240 |
| Unidades de medida | `salario_bruto_total`: valor monetário bruto de setembro de 2003 (a fonte não informa a unidade monetária); `carga_horaria_total`: horas (carga horária total do professor); `q19`: filhos (número); `q25_a_2`: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária); `q25_b_2`: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária); `q25_c_2`: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária); `q25_diurno_2`: valor monetário bruto de setembro de 2003 por fonte pagadora (a fonte não informa a unidade monetária); `q35_a_3`: horas semanais por fonte pagadora; `q25_b_3`: horas semanais por fonte pagadora; `q25_c_3`: horas semanais por fonte pagadora; `q25_diurno_3`: horas semanais por fonte pagadora; `q3_dia`: data de nascimento (dia, mês ou ano); `q3_mes`: data de nascimento (dia, mês ou ano); `q3_ano`: data de nascimento (dia, mês ou ano); `q43_a_1`: tempo (anos ou meses, conforme a descrição); `q43_a_2`: tempo (anos ou meses, conforme a descrição); `q43_b_1`: tempo (anos ou meses, conforme a descrição); `q43_b_2`: tempo (anos ou meses, conforme a descrição); `q44_1`: tempo (anos ou meses, conforme a descrição); `q44_2`: tempo (anos ou meses, conforme a descrição) |
| Dados pessoais | `codigo_profissional` (identificador do profissional na base); `q3_dia` (data de nascimento); `q3_mes` (data de nascimento); `q3_ano` (data de nascimento); `q11` (município e UF do endereço do profissional); `q12` (município e UF do endereço do profissional); `q16` (sexo); `q17` (cor ou raça declarada); `q18` (estado civil e número de filhos); `q19` (estado civil e número de filhos); `q66` (endereço eletrônico do profissional); `q25_a_2` (salário bruto e carga horária individuais); `q35_a_3` (salário bruto e carga horária individuais); `q25_b_2` (salário bruto e carga horária individuais); `q25_b_3` (salário bruto e carga horária individuais); `q25_c_2` (salário bruto e carga horária individuais); `q25_c_3` (salário bruto e carga horária individuais); `q25_diurno_2` (salário bruto e carga horária individuais); `q25_diurno_3` (salário bruto e carga horária individuais); `carga_horaria_total` (salário bruto e carga horária individuais); `salario_bruto_total` (salário bruto e carga horária individuais); `q62` (moradia, número de moradores e renda familiar); `q63` (moradia, número de moradores e renda familiar); `q64` (moradia, número de moradores e renda familiar) |
| Eras | 2003: edição única; o Leia-me tem a data de 2006 e a anotação de versão revisada em 2025 |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/microdados_censo_profissionais_do_magisterio_2003.zip` (uma única edição).
- No bruto, o arquivo se chama `censo-magisterio/censo-magisterio-microdados_2003@AAAAMMDD.zip`, em que o sufixo é a data de modificação na fonte.
- O ZIP tem a pasta `dados` com `microdados_censo_professor_2003.csv` (807 MB descompactado, lido no índice do ZIP em 2026-11-15) e o arquivo de checksum, e a pasta `leia-me` com `LEIA-ME.pdf` (1,4 MB). O Leia-me tem a capa "Brasília, 2006" e a anotação "Versão revisada em 2025".
- O Leia-me é o único documento do ZIP: não há dicionário em planilha. As descrições do lake vêm do dicionário de variáveis dentro do Leia-me.

## Conteúdo

- Um único arquivo (`microdados_censo_professor_2003`), com uma linha por profissional respondente e 241 colunas (incluída a partição `ano`).
- **Controle da escola:** `codigo_profissional`, `codigo_mascara_escola`, `ano_mascara_escola`, `codigo_municipio_escola`, `nome_uf_escola`, `sigla_uf_escola`, `municipal_escola`, `codigo_regiao`, `codigo_rede`, `codigo_dependencia_administrativa`, `loc1`, `loc2`. A combinação `ano_mascara_escola` + `codigo_mascara_escola`, informa o Leia-me, permite obter os dados da escola nos microdados do Censo Escolar.
- **Bloco I, identificação:** data de nascimento (quesito 3), município e UF do endereço (11 e 12), sexo, cor ou raça, estado civil e número de filhos (16 a 19); os demais quesitos do bloco não estão no CSV.
- **Bloco II, situação contratual, vencimentos e níveis de atuação:** regência de sala de aula, função, níveis e modalidades em que atua, disciplinas que ministra, vencimentos, fonte pagadora, carga horária semanal e situação contratual por rede (quesitos 20 a 27).
- **Bloco III do dicionário, formação acadêmica e experiência profissional (quesitos 28 a 58):** formação, cursos que frequenta, pós-graduação, tempo de magistério e na escola, turnos, capacitação continuada (quem promoveu, carga horária, avaliação, conteúdos), uso de recursos com os alunos e ocorrências na escola.
- **Bloco VI do dicionário, condições socioeconômicas (quesitos 59 a 66):** situação socioeconômica dos alunos, atividades fora do trabalho, objetos e moradia, número de moradores, renda familiar, satisfação profissional e endereço eletrônico.
- **Bloco VII, variáveis agregadas:** `carga_horaria_total` (carga horária total do professor) e `salario_bruto_total` (salário bruto total do professor); `autorizacao` registra a autorização para inscrição no Sistema Nacional de Certificação e Formação Continuada de Professores da Educação Básica.
- O CSV não traz nome, número de identidade, órgão expedidor, endereço (rua, número, complemento e bairro), CEP, DDD nem telefone, que constam do questionário (quesitos 2, 4 a 10 e 13 a 15); a fonte não os lista no dicionário.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2003 | `microdados_censo_professor` (240) |

## Variáveis

As descrições vêm do dicionário de variáveis do Leia-me (PDF). Os nomes das colunas seguem o número do quesito do questionário (`q23_a_1` é o quesito 23, item a, opção 1); o texto da pergunta está na descrição e os códigos das respostas estão no Leia-me.
Nos quesitos de marcação múltipla (`q23_*`, `q24_*`), o dicionário lista 1 = atua ou ministra e 0 = não marcou; nos de escolha única, 0 = não marcou. Os códigos que cabem em poucas palavras estão entre parênteses na descrição; as demais listas de categorias estão no Leia-me.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_profissional` | `CAMPO_CHAVE` | texto | Identifica o profissional do magistério da educação básica. | — | 2003 |
| `codigo_mascara_escola` | `MASCARA_ESC` | texto | Possível obter os dados estatísticos da escola a partir dos microdados do Censo da. | — | 2003 |
| `ano_mascara_escola` | `ANO_MASCARA` | inteiro | Ano da máscara da escola em que o profissional leciona. | — | 2003 |
| `codigo_municipio_escola` | `CODMUNIC_ESC` | texto | 3º e 4º dígitos: mesoregião;. | — | 2003 |
| `nome_uf_escola` | `UF_ESC` | texto | Nome da Unidade da Federação da escola. | — | 2003 |
| `sigla_uf_escola` | `SIGLA` | texto | Sigla da UF da escola. | — | 2003 |
| `municipal_escola` | `MUN_ESC` | texto | Nome do município da escola em que leciona. | — | 2003 |
| `codigo_regiao` | `REG` | texto | Região da escola leciona. | — | 2003 |
| `codigo_rede` | `REDE` | texto | Rede (1 = pública; 2 = privada). | — | 2003 |
| `codigo_dependencia_administrativa` | `DEP` | texto | Dependencia administrativa da escola em que leciona (1 = federal; 2 = estadual; 3 = municipal; 4 = privada). | — | 2003 |
| `loc1` | `LOC1` | texto | Localização da escola em que leciona(Rural e Urbana) (1 = rural; 2 = urbana). | — | 2003 |
| `loc2` | `LOC2` | texto | Localização da escola em que leciona (Capital e Interior) (1 = capital; 2 = interior). | — | 2003 |
| `q3_dia` | `Q3_DIA` | inteiro | Data de nascimento - dia. | — | 2003 |
| `q3_mes` | `Q3_MES` | inteiro | Data de nascimento - mês. | — | 2003 |
| `q3_ano` | `Q3_ANO` | inteiro | Data de nascimento - ano. | — | 2003 |
| `q11` | `Q11` | texto | Município (quesito 11 do questionário, logo após o endereço do profissional). | — | 2003 |
| `q12` | `Q12` | texto | UF (quesito 12 do questionário, logo após o município do endereço do profissional). | — | 2003 |
| `q16` | `Q16` | texto | Sexo (M = masculino; F = feminino). | — | 2003 |
| `q17` | `Q17` | inteiro | Em relação à cor ou à raça, como você se considera (0 = não marcou; 1 = branco(a); 2 = pardo(a); 3 = preto(a); 4 = amarelo(a); 5 = indígena). | — | 2003 |
| `q18` | `Q18` | inteiro | Estado Civil (0 = não marcou; 1 = solteiro; 2 = casado ou com companheiro(a); 3 = divorciado, desquitado ou separado; 4 = viúvo(a)). | — | 2003 |
| `q19` | `Q19` | inteiro | Número de Filhos. | — | 2003 |
| `q20` | `Q20` | texto | Está em regência de sala de aula (S = sim; N = não). | — | 2003 |
| `q21` | `Q21` | texto | Está readaptado (S = sim; N = não). | — | 2003 |
| `q22` | `Q22` | inteiro | Função principal que exerce nesta escola (0 = não marcou; 1 = coordenador(a) pedagógico; 2 = diretor(a); 3 = outra função pedagógica; 4 = função administrativa; 5 = especialista; 6 = outra função na escola). | — | 2003 |
| `q23_a_1` | `Q23_A_1` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Regular - Creche (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_a_2` | `Q23_A_2` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Regular - Pré-escola (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_a_3` | `Q23_A_3` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Regular - Classe de Alfabetização (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_a_4` | `Q23_A_4` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Regular - Fundamental 1ª a 4ª série (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_a_5` | `Q23_A_5` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Regular - Fundamental 5ª a 8ª série (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_a_6` | `Q23_A_6` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Regular - Médio (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_b_1` | `Q23_B_1` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Especial - Creche (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_b_2` | `Q23_B_2` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Especial - Pré- escola (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_b_3` | `Q23_B_3` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Especial - Classe de Alfabetização (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_b_4` | `Q23_B_4` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Especial - Fundamental 1ª a 4ª série (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_b_5` | `Q23_B_5` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Especial - Fundamental 5ª a 8ª série (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_b_6` | `Q23_B_6` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Especial - Médio (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_c_1` | `Q23_C_1` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação de Jovens e Adultos - Alfabetização (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_c_2` | `Q23_C_2` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação de Jovens e Adultos - Fundamental 1ª a 4ª série (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_c_3` | `Q23_C_3` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação de Jovens e Adultos - Fundamental 5ª a 8ª série (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_c_4` | `Q23_C_4` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação de Jovens e Adultos - Médio (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_diurno_1` | `Q23_D_1` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Profissional - Nível básico (1 = atua; 0 = não marcou). | — | 2003 |
| `q23_diurno_2` | `Q23_D_2` | inteiro | Níveis e/ou modalidades de ensino em que atua nesta escola - Educação Profissional - Nível técnico (1 = atua; 0 = não marcou). | — | 2003 |
| `q24_1` | `Q24_1` | inteiro | Informe as disciplinas que ministra - Química (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_2` | `Q24_2` | inteiro | Informe as disciplinas que ministra - Física (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_3` | `Q24_3` | inteiro | Informe as disciplinas que ministra - Biologia (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_4` | `Q24_4` | inteiro | Informe as disciplinas que ministra - Matemática (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_5` | `Q24_5` | inteiro | Informe as disciplinas que ministra - Ciências (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_6` | `Q24_6` | inteiro | Informe as disciplinas que ministra - Língua Inglesa (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_7` | `Q24_7` | inteiro | Informe as disciplinas que ministra - Língua Espanhola (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_8` | `Q24_8` | inteiro | Informe as disciplinas que ministra - Língua Francesa (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_9` | `Q24_9` | inteiro | Informe as disciplinas que ministra - Outra língua estrangeira (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_10` | `Q24_10` | inteiro | Informe as disciplinas que ministra - Artes (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_11` | `Q24_11` | inteiro | Informe as disciplinas que ministra - Psicologia (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_12` | `Q24_12` | inteiro | Informe as disciplinas que ministra - Didática (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_13` | `Q24_13` | inteiro | Informe as disciplinas que ministra - Educação Física (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_14` | `Q24_14` | inteiro | Informe as disciplinas que ministra - História (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_15` | `Q24_15` | inteiro | Informe as disciplinas que ministra - Geografia (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_16` | `Q24_16` | inteiro | Informe as disciplinas que ministra - Filosofia (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_17` | `Q24_17` | inteiro | Informe as disciplinas que ministra - Educação Religiosa (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_18` | `Q24_18` | inteiro | Informe as disciplinas que ministra - Sociologia (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_19` | `Q24_19` | inteiro | Informe as disciplinas que ministra - Estudos Sociais (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_20` | `Q24_20` | inteiro | Informe as disciplinas que ministra - Língua Indígena (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_21` | `Q24_21` | inteiro | Informe as disciplinas que ministra - Outra disciplina (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_22` | `Q24_22` | inteiro | Informe as disciplinas que ministra - Língua Portuguesa ou Literatura de Língua Portuguesa (1 = ministra; 0 = não marcou). | — | 2003 |
| `q24_23` | `Q24_23` | texto | Informe as disciplinas que ministra - Outras (1 = ministra; 0 = não marcou). | — | 2003 |
| `q25_a_1` | `Q25_A_1` | inteiro | Fonte pagadora (Rede Federal). | — | 2003 |
| `q25_a_2` | `Q25_A_2` | número | Salário Bruto (Rede Federal). | — | 2003 |
| `q35_a_3` | `Q35_A_3` | inteiro | Carga Horária Semanal (Rede Federal) (nome como aparece no cabeçalho do CSV e no dicionário, na posição de Q25_a_3). | — | 2003 |
| `q25_a_4` | `Q25_A_4` | inteiro | Situação contratual ou de vínculo (Rede Federal). | — | 2003 |
| `q25_b_1` | `Q25_B_1` | inteiro | Fonte pagadora (Rede Estadual). | — | 2003 |
| `q25_b_2` | `Q25_B_2` | número | Salário Bruto (Rede Estadual). | — | 2003 |
| `q25_b_3` | `Q25_B_3` | inteiro | Carga Horária Semanal (Rede Estadual). | — | 2003 |
| `q25_b_4` | `Q25_B_4` | inteiro | Situação contratual ou de vínculo (Rede Estadual). | — | 2003 |
| `q25_c_1` | `Q25_C_1` | inteiro | Fonte pagadora (Rede Municipal). | — | 2003 |
| `q25_c_2` | `Q25_C_2` | número | Salário Bruto (Rede Municipal). | — | 2003 |
| `q25_c_3` | `Q25_C_3` | inteiro | Carga Horária Semanal (Rede Municipal). | — | 2003 |
| `q25_c_4` | `Q25_C_4` | inteiro | Situação contratual ou de vínculo (Rede Municipal). | — | 2003 |
| `q25_diurno_1` | `Q25_D_1` | inteiro | Fonte pagadora (Rede Privada). | — | 2003 |
| `q25_diurno_2` | `Q25_D_2` | número | Salário Bruto (Rede Privada). | — | 2003 |
| `q25_diurno_3` | `Q25_D_3` | inteiro | Carga Horária Semanal (Rede Privada). | — | 2003 |
| `q25_diurno_4` | `Q25_D_4` | inteiro | Situação contratual ou de vínculo (Rede Privada). | — | 2003 |
| `q26` | `Q26` | texto | Você tem outra atividade assalariada fora do magistério (quesito 26 do questionário). | — | 2003 |
| `q27` | `Q27` | texto | A atividade assalariada fora do magistério é mais rendosa. | — | 2003 |
| `q28` | `Q28` | inteiro | Qual o grau de formação abaixo representa o seu nível de escolaridade. | — | 2003 |
| `q29_a` | `Q29_A` | texto | Possui formação de conteúdo de Educação Especial - em Nível Médio. | — | 2003 |
| `q29_b` | `Q29_B` | texto | Possui formação de conteúdo de Educação Especial - em Nível Superior. | — | 2003 |
| `q30` | `Q30` | texto | Atualmente freqüenta algum curso de Nível Médio. | — | 2003 |
| `q31` | `Q31` | texto | O curso que freqüenta é na Modalidade Normal. | — | 2003 |
| `q32` | `Q32` | texto | O curso que freqüenta é em escola indígena. | — | 2003 |
| `q33_a_1` | `Q33_A_1` | texto | Código do Curso de formação acadêmica. | — | 2003 |
| `q33_b_1` | `Q33_B_1` | texto | Código do Curso de formação acadêmica. | — | 2003 |
| `q34_a` | `Q34_A` | inteiro | Ano de Conclusão do Curso de formação acadêmica. | — | 2003 |
| `q34_b` | `Q34_B` | inteiro | Ano de Conclusão do Curso de formação acadêmica. | — | 2003 |
| `q35_a` | `Q35_A` | inteiro | Dependência Administrativa da Instituição de formação acadêmica. | — | 2003 |
| `q35_b` | `Q35_B` | inteiro | Dependência Administrativa da Instituição de formação acadêmica. | — | 2003 |
| `q36` | `Q36` | texto | Atualmente freqüenta algum curso superior de graduação. | — | 2003 |
| `q37` | `Q37` | texto | O curso de graduação que freqüenta é de licenciatura. | — | 2003 |
| `q38` | `Q38` | inteiro | Qual a dependência administrativa da instituição em que freqüenta o curso de graduação. | — | 2003 |
| `q39` | `Q39` | inteiro | Código do Curso de graduação que freqüenta. | — | 2003 |
| `q40` | `Q40` | inteiro | Entre as modalidades de cursos de pós-graduação abaixo, marque a opção que corresponde ao curso de mais alta titulação que você possui. | — | 2003 |
| `q41` | `Q41` | inteiro | Qual o ano de conclusão do curso de pós-graduação. | — | 2003 |
| `q42` | `Q42` | inteiro | Qual a dependência administrativa da instituição em que fez o curso de pós-graduação. | — | 2003 |
| `q43_a_1` | `Q43_A_1` | inteiro | Alguma função do magistério da Educação Básica - Anos. | — | 2003 |
| `q43_a_2` | `Q43_A_2` | inteiro | Alguma função do magistério da Educação Básica - Meses. | — | 2003 |
| `q43_b_1` | `Q43_B_1` | inteiro | A função atual - Anos. | — | 2003 |
| `q43_b_2` | `Q43_B_2` | inteiro | A função atual - Meses. | — | 2003 |
| `q44_1` | `Q44_1` | inteiro | Há quantos anos você trabalha nesta escola - Anos. | — | 2003 |
| `q44_2` | `Q44_2` | inteiro | Há quantos anos você trabalha nesta escola - Meses. | — | 2003 |
| `q45` | `Q45` | inteiro | Em quantas escolas você trabalha. | — | 2003 |
| `q46_1` | `Q46_1` | inteiro | Em quais turnos você trabalha no exercício da atividade docente - Manhã. | — | 2003 |
| `q46_2` | `Q46_2` | inteiro | Em quais turnos você trabalha no exercício da atividade docente - Tarde. | — | 2003 |
| `q46_3` | `Q46_3` | inteiro | Em quais turnos você trabalha no exercício da atividade docente - Noite. | — | 2003 |
| `q46_4` | `Q46_4` | inteiro | Em quais turnos você trabalha no exercício da atividade docente - Intermediário. | — | 2003 |
| `q47` | `Q47` | inteiro | Considerando sua jornada de trabalho semanal nesta escola, quantas horas são dedicadas exclusivamente a atividades em sala de aula. | — | 2003 |
| `q48` | `Q48` | texto | Você participa ou participou de alguma atividade ou curso de formação continuada nos últimos 2 anos. | — | 2003 |
| `q49_1` | `Q49_1` | inteiro | Esta capacitação foi - Presencial. | — | 2003 |
| `q49_2` | `Q49_2` | inteiro | Esta capacitação foi - A Distância. | — | 2003 |
| `q49_3` | `Q49_3` | inteiro | Esta capacitação foi - Semipresencial. | — | 2003 |
| `q50_1` | `Q50_1` | inteiro | Qual a carga horária total dessa capacitação - horas (Presencial). | — | 2003 |
| `q50_2` | `Q50_2` | inteiro | Qual a carga horária total dessa capacitação - horas (à distancia). | — | 2003 |
| `q50_3` | `Q50_3` | inteiro | Qual a carga horária total dessa capacitação - horas (semipresencial). | — | 2003 |
| `q51_1` | `Q51_1` | inteiro | Quem promoveu a capacitação - MEC. | — | 2003 |
| `q51_2` | `Q51_2` | inteiro | Quem promoveu a capacitação - Secretaria Municipal de Educação. | — | 2003 |
| `q51_3` | `Q51_3` | inteiro | Quem promoveu a capacitação - Secretaria Estadual de Educação. | — | 2003 |
| `q51_4` | `Q51_4` | inteiro | Quem promoveu a capacitação - A própria escola. | — | 2003 |
| `q51_5` | `Q51_5` | inteiro | Quem promoveu a capacitação - Instituição de Ensino Superior Privada. | — | 2003 |
| `q51_6` | `Q51_6` | inteiro | Quem promoveu a capacitação - Instituição de Ensino Superior Pública. | — | 2003 |
| `q51_7` | `Q51_7` | inteiro | Quem promoveu a capacitação - ONG. | — | 2003 |
| `q51_8` | `Q51_8` | inteiro | Quem promoveu a capacitação - Sindicatos. | — | 2003 |
| `q52` | `Q52` | inteiro | Qual a sua avaliação sobre a qualidade dessa capacitação. | — | 2003 |
| `q53` | `Q53` | inteiro | Qual a sua avaliação dessa formação para melhoria da sua prática pedagógica. | — | 2003 |
| `q54_1` | `Q54_1` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Sexualidade, direitos reprodutivos, gênero, prevenção DST/AIDS. | — | 2003 |
| `q54_2` | `Q54_2` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Língua Indígena. | — | 2003 |
| `q54_3` | `Q54_3` | inteiro | Você participou: Educação para a paz e não-discriminatória, prevenção da violência e do. | — | 2003 |
| `q54_4` | `Q54_4` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Princípios da Avaliação. | — | 2003 |
| `q54_5` | `Q54_5` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Nova metodologias de ensino. | — | 2003 |
| `q54_6` | `Q54_6` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Conteúdo das disciplinas que você leciona. | — | 2003 |
| `q54_7` | `Q54_7` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Planejamento/Projeto de trabalho. | — | 2003 |
| `q54_8` | `Q54_8` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Mediação de conflitos. | — | 2003 |
| `q54_9` | `Q54_9` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Aspectos da Gestão Escolar. | — | 2003 |
| `q54_10` | `Q54_10` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: E.C.A. | — | 2003 |
| `q54_11` | `Q54_11` | inteiro | Esse conteúdo relacionado foi o que melhor representou o curso de capacitação que você participou: Alfabetização. | — | 2003 |
| `q55_a` | `Q55_A` | inteiro | Você participou de capacitação para o uso das seguintes tecnologias - TV e Vídeo. | — | 2003 |
| `q55_b` | `Q55_B` | inteiro | Você participou de capacitação para o uso das seguintes tecnologias - Computador. | — | 2003 |
| `q55_c` | `Q55_C` | inteiro | Você participou de capacitação para o uso das seguintes tecnologias - Internet. | — | 2003 |
| `q55_diurno` | `Q55_D` | inteiro | Você participou de capacitação para o uso das seguintes tecnologias - Rádio. | — | 2003 |
| `q56_a` | `Q56_A` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Quadro magnético/quadro branco. | — | 2003 |
| `q56_b` | `Q56_B` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Livro didático. | — | 2003 |
| `q56_c` | `Q56_C` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Biblioteca. | — | 2003 |
| `q56_diurno` | `Q56_D` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Jornais e/ou Revistas. | — | 2003 |
| `q56_e` | `Q56_E` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - TV/Vídeo. | — | 2003 |
| `q56_f` | `Q56_F` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Retroprojetor. | — | 2003 |
| `q56_g` | `Q56_G` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - DataShow. | — | 2003 |
| `q56_h` | `Q56_H` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Computador. | — | 2003 |
| `q56_i` | `Q56_I` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Internet. | — | 2003 |
| `q56_j` | `Q56_J` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Laboratório de Informática. | — | 2003 |
| `q56_k` | `Q56_K` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Laboratório de Ciências/Física/Química/Biologia. | — | 2003 |
| `q56_l` | `Q56_L` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Material esportivo. | — | 2003 |
| `q56_m` | `Q56_M` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Instrumentos musicais. | — | 2003 |
| `q56_noturno` | `Q56_N` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Copiadora/Mimeógrafo. | — | 2003 |
| `q56_o` | `Q56_O` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Brinquedos. | — | 2003 |
| `q56_p` | `Q56_P` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Materiais para artes. | — | 2003 |
| `q56_q` | `Q56_Q` | inteiro | Com que freqüência você usa os seguintes recursos com seus alunos - Plataforma PROINFO de Ensino a Distância. | — | 2003 |
| `q57_1` | `Q57_1` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Programas da TV Escola. | — | 2003 |
| `q57_2` | `Q57_2` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Programas do Salto para o Futuro. | — | 2003 |
| `q57_3` | `Q57_3` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Programas da TV Educativa. | — | 2003 |
| `q57_4` | `Q57_4` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Programas do canal Futura. | — | 2003 |
| `q57_5` | `Q57_5` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Programas de TV comercial. | — | 2003 |
| `q57_6` | `Q57_6` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Fitas alugadas ou cedidas. | — | 2003 |
| `q57_7` | `Q57_7` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Não utilizo. | — | 2003 |
| `q57_8` | `Q57_8` | inteiro | Quais os programas de TV/Vídeo que mais utiliza - Outros. | — | 2003 |
| `q58_a` | `Q58_A` | inteiro | Ocorreu na Escola - Insuficiência de recursos financeiros e materiais. | — | 2003 |
| `q58_b` | `Q58_B` | inteiro | Ocorreu na Escola - Falta de professores para alguma disciplina. | — | 2003 |
| `q58_c` | `Q58_C` | inteiro | Ocorreu na Escola - Carência de pessoal de apoio pedagógico. | — | 2003 |
| `q58_diurno` | `Q58_D` | inteiro | Ocorreu na Escola - Falta de recursos pedagógicos. | — | 2003 |
| `q58_e` | `Q58_E` | inteiro | Ocorreu na Escola - Interrupção das atividades escolares. | — | 2003 |
| `q58_f` | `Q58_F` | inteiro | Ocorreu na Escola - Muitas faltas por parte dos alunos. | — | 2003 |
| `q58_g` | `Q58_G` | inteiro | Ocorreu na Escola - Muitas faltas por parte dos professores. | — | 2003 |
| `q58_h` | `Q58_H` | inteiro | Ocorreu na Escola - Rotatividade do corpo docente. | — | 2003 |
| `q58_i` | `Q58_I` | inteiro | Ocorreu na Escola - Agressão física de professores/funcionários contra alunos. | — | 2003 |
| `q58_j` | `Q58_J` | inteiro | Ocorreu na Escola - Agressão física entre alunos. | — | 2003 |
| `q58_k` | `Q58_K` | inteiro | Ocorreu na Escola - Agressão física de alunos contra professores/funcionários. | — | 2003 |
| `q58_l` | `Q58_L` | inteiro | Ocorreu na Escola - Agressão física contra alunos/professores/funcionários por pessoas de fora. | — | 2003 |
| `q58_m` | `Q58_M` | inteiro | Ocorreu na Escola - Depredação da escola por pessoas de dentro da escola. | — | 2003 |
| `q58_noturno` | `Q58_N` | inteiro | Ocorreu na Escola - Depredação da escola por estranhos. | — | 2003 |
| `q58_o` | `Q58_O` | inteiro | Ocorreu na Escola - Roubos/furtos por pessoas de dentro da escola. | — | 2003 |
| `q58_p` | `Q58_P` | inteiro | Ocorreu na Escola - Roubos/furtos por pessoas de fora. | — | 2003 |
| `q58_q` | `Q58_Q` | inteiro | Ocorreu na Escola - Alunos sobre efeitos de drogas ilícitas. | — | 2003 |
| `q58_r` | `Q58_R` | inteiro | Ocorreu na Escola - Tráfico de drogas nas dependências da escola. | — | 2003 |
| `q58_s` | `Q58_S` | inteiro | Ocorreu na Escola - Situações de preconceitos/discriminação de gênero/raça. | — | 2003 |
| `q58_t` | `Q58_T` | inteiro | Ocorreu na Escola - Porte de armas de fogo por alunos nas dependências da escola. | — | 2003 |
| `q58_u` | `Q58_U` | inteiro | Ocorreu na Escola - Porte de armas brancas por alunos nas dependências da escola. | — | 2003 |
| `q58_v` | `Q58_V` | inteiro | Ocorreu na Escola - Alunos alcoolizados. | — | 2003 |
| `q59` | `Q59` | inteiro | É possível, na sua avaliação, caracterizar a situação socioeconômica da maioria dos alunos desta escola. | — | 2003 |
| `q60_1` | `Q60_1` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Leitura de livros. | — | 2003 |
| `q60_2` | `Q60_2` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Leitura de jornais e/ou revistas. | — | 2003 |
| `q60_3` | `Q60_3` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Participa de atividades religiosas/Igreja. | — | 2003 |
| `q60_4` | `Q60_4` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Vai a shows/festas. | — | 2003 |
| `q60_5` | `Q60_5` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Assiste a filmes em cinema. | — | 2003 |
| `q60_6` | `Q60_6` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Navega na Internet. | — | 2003 |
| `q60_7` | `Q60_7` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Pratica atividades físicas, desportiva ou recreativa. | — | 2003 |
| `q60_8` | `Q60_8` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Assiste a programas em TV comercial. | — | 2003 |
| `q60_9` | `Q60_9` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Assiste a peças teatrais. | — | 2003 |
| `q60_10` | `Q60_10` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Assiste a filmes e/ou programas de TV a cabo. | — | 2003 |
| `q60_11` | `Q60_11` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Assiste a filmes em casa. | — | 2003 |
| `q60_12` | `Q60_12` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Participa de atividades político e partidárias. | — | 2003 |
| `q60_13` | `Q60_13` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Freqüenta clube. | — | 2003 |
| `q60_14` | `Q60_14` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Participa de atividades comunitárias. | — | 2003 |
| `q60_15` | `Q60_15` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Participa de atividades sindicais. | — | 2003 |
| `q60_16` | `Q60_16` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Atua em ONG's. | — | 2003 |
| `q60_17` | `Q60_17` | inteiro | Atividades que freqüenta fora do ambiente de trabalho - Participa de outras atividades. | — | 2003 |
| `q61_a` | `Q61_A` | inteiro | Na sua casa existem estes objetos - Aparelho de TV. | — | 2003 |
| `q61_b` | `Q61_B` | inteiro | Na sua casa existem estes objetos - Aparelho de DVD. | — | 2003 |
| `q61_c` | `Q61_C` | inteiro | Na sua casa existem estes objetos - Secadora de roupa. | — | 2003 |
| `q61_diurno` | `Q61_D` | inteiro | Na sua casa existem estes objetos - Máquina de lavar roupa. | — | 2003 |
| `q61_e` | `Q61_E` | inteiro | Na sua casa existem estes objetos - Telefone celular. | — | 2003 |
| `q61_f` | `Q61_F` | inteiro | Na sua casa existem estes objetos - Videocassete. | — | 2003 |
| `q61_g` | `Q61_G` | inteiro | Na sua casa existem estes objetos - Fogão a gás. | — | 2003 |
| `q61_h` | `Q61_H` | inteiro | Na sua casa existem estes objetos - Rádio. | — | 2003 |
| `q61_i` | `Q61_I` | inteiro | Na sua casa existem estes objetos - Forno de microondas. | — | 2003 |
| `q61_j` | `Q61_J` | inteiro | Na sua casa existem estes objetos - Microcomputador. | — | 2003 |
| `q61_k` | `Q61_K` | inteiro | Na sua casa existem estes objetos - Motocicleta. | — | 2003 |
| `q61_l` | `Q61_L` | inteiro | Na sua casa existem estes objetos - Automóvel. | — | 2003 |
| `q61_m` | `Q61_M` | inteiro | Na sua casa existem estes objetos - Máquina de lavar louça. | — | 2003 |
| `q61_noturno` | `Q61_N` | inteiro | Na sua casa existem estes objetos - Aspirador de pó. | — | 2003 |
| `q61_o` | `Q61_O` | inteiro | Na sua casa existem estes objetos - Geladeira. | — | 2003 |
| `q61_p` | `Q61_P` | inteiro | Na sua casa existem estes objetos - Freezer. | — | 2003 |
| `q61_q` | `Q61_Q` | inteiro | Na sua casa existem estes objetos - Telefone fixo. | — | 2003 |
| `q61_r` | `Q61_R` | inteiro | Na sua casa existem estes objetos - Aparelho de som. | — | 2003 |
| `q61_s` | `Q61_S` | inteiro | Na sua casa existem estes objetos - Bicicleta. | — | 2003 |
| `q61_t` | `Q61_T` | inteiro | Na sua casa existem estes objetos - Ar-condicionado. | — | 2003 |
| `q61_u` | `Q61_U` | inteiro | Na sua casa existem estes objetos - Aquecedor. | — | 2003 |
| `q62` | `Q62` | inteiro | Você mora em casa. | — | 2003 |
| `q63` | `Q63` | inteiro | Quantas pessoas moram com você. | — | 2003 |
| `q64` | `Q64` | número | Aproximadamente a renda familiar da casa. | — | 2003 |
| `q65` | `Q65` | inteiro | Considerando sua situação atual, como você se considerea no exercício profissional. | — | 2003 |
| `q66` | `Q66` | texto | Endereço eletrônico. | — | 2003 |
| `autorizacao` | `AUTORIZACAO` | texto | Autoriza a inscrição no Sistema Nacional de Certificação e Formação Continuada de Professores da Educação Básica (S = sim; N = não). | — | 2003 |
| `carga_horaria_total` | `C_H_TOTAL` | número | Carga horária total do professor (variável agregada). | — | 2003 |
| `salario_bruto_total` | `S_B_TOTAL` | número | Salário bruto total do professor (variável agregada). | — | 2003 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/censo-magisterio`, particionado por `ano` (só `ano=2003`); um Parquet, `censo-magisterio-microdados_2003__microdados_censo_professor_2003.parquet`.
- Os tipos vêm do contrato de colunas: contagens e códigos numéricos de resposta como inteiros ou texto (códigos), e os valores decimais da fonte (ponto, como `935.00`) como número. Em 23 linhas da fonte o campo da carga horária traz `S` ou `N` (linha deslocada no CSV); esses valores não convertem e viram nulos, e a contagem fica em `quantilica.cast_nulls` no rodapé.
- A coluna `ano` é a edição, tirada do nome do arquivo; `ano_mascara_escola` é o ano da máscara da escola.
- O arquivo de checksum (`md5_*.txt`) é ignorado.

## Cuidados de uso

- **Não é um censo completo nem uma amostra planejada.** A Nota Técnica do Leia-me informa que o levantamento, planejado como censitário, não alcançou esse objetivo por problemas operacionais: responderam 164.780 dos 211.933 estabelecimentos do Censo Escolar 2003 (77,8%) e 1.542.878 profissionais, 61,8% das 2.497.918 funções docentes do Censo Escolar (36,1% na rede federal, 64,8% na estadual, 71,7% na municipal e 36,7% na particular). Distrito Federal (41%) e Rio de Janeiro (48,8%) têm as menores taxas entre as UF; Tocantins (87,4%) e Rio Grande do Norte (80,1%), as maiores.
- **Respondentes voluntários.** O Inep adverte que, sem delineamento amostral prévio, não é possível calcular o erro das estimativas, que médias salariais e de carga horária podem estar super ou subestimadas e que, quanto mais desagregados os dados, menos confiáveis; por isso prefere medianas.
- **Salário respondido por 89,9% dos profissionais.** O quesito de salário teve 1.386.418 respostas entre 1.542.878 respondentes (Tabela 4 da Nota Técnica); `salario_bruto_total` fica vazio para os demais. Na amostra convertida, 1.329 das 1.500 linhas têm `salario_bruto_total`.
- **Duplicidade possível.** O questionário (quesito 1) pergunta se o profissional já respondeu em outra escola; o Leia-me não informa como respostas repetidas de um mesmo profissional foram tratadas.
- **Dados pessoais publicados.** O arquivo traz data de nascimento, sexo, cor ou raça, estado civil, número de filhos, município e UF do endereço, remuneração, renda familiar e, em `q66`, endereço eletrônico informado pelo profissional (preenchido em 502 das 1.500 primeiras linhas). Trate o conjunto como dado pessoal, não o republique linha a linha e não use `q66` para contato.
- **Nome de coluna fora do padrão.** Entre `q25_a_2` e `q25_a_4` o cabeçalho do CSV traz `q35_a_3` (carga horária semanal na rede federal, descrita no dicionário com esse nome) onde se esperaria `q25_a_3`; não há coluna `q25_a_3`. Existem também `q35_a` e `q35_b` (dependência administrativa da instituição de formação), que são outros quesitos.
- **A máscara da escola vale só para 2003.** O Leia-me informa que a mesma `codigo_mascara_escola` em anos diferentes não identifica a mesma escola; ligue com o Censo Escolar usando `ano_mascara_escola` e `codigo_mascara_escola` e só com os microdados de 2003.
- **Descrições com a pergunta, sem as categorias.** Muitos quesitos de escala (por exemplo `q56_*`, frequência de uso de recursos, ou `q58_*`, ocorrências na escola) têm listas de resposta que estão apenas no Leia-me.
- **Quesitos que não se aplicam a todos.** Segundo o questionário, `q22` não precisa ser respondido por regentes de sala de aula, `q23_*` vale só para professores regentes e `q24_*` só para regentes do ensino fundamental, médio e educação profissional; a ausência de marcação nesses quesitos não é, por si, um zero informativo.

## Exemplos

Número de profissionais e mediana do salário bruto total por sexo (`q16`: M = masculino, F = feminino), com o texto convertido para número; a fonte recomenda medianas e cautela com recortes (ver Cuidados). A consulta usa a amostra do lake; no arquivo completo os números são outros:

```python
import duckdb

duckdb.sql("""
    SELECT q16 AS sexo,
           count(*) AS profissionais,
           count(try_cast(salario_bruto_total AS DOUBLE)) AS com_salario,
           round(median(try_cast(salario_bruto_total AS DOUBLE)), 2) AS mediana_salario_bruto
    FROM read_parquet('lake/inep/censo-magisterio/ano=2003/*.parquet')
    GROUP BY ALL
    ORDER BY sexo
""").show()
```

## Referências

- Microdados do Censo dos Profissionais do Magistério: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-dos-profissionais-do-magisterio
- Leia-me (apresentação, nota técnica, dicionário e questionário), dentro do ZIP em https://download.inep.gov.br/microdados/
