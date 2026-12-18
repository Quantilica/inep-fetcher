---
dataset:
  id: enade
  fonte: inep
  titulo: Enade — microdados
  resumo: 'Microdados do Exame Nacional de Desempenho dos Estudantes (Enade), edições 2010 a 2023 e a de 2025 (bacharelados e cursos superiores de tecnologia): curso, presença, notas e questionário do estudante, em arquivos separados que só se ligam pelo código do curso.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual por ciclo; uma edição por ano de 2010 a 2023 e em 2025, exceto 2020 (sem edição) e 2024 (sem microdados publicados)
  cobertura:
    inicio: '2010'
    fim: '2025'
  unidade: um estudante concluinte inscrito no Enade em cada arquivo `arqN`; os arquivos têm a mesma população, mas as linhas não correspondem entre arquivos
  granularidade:
    espacial: curso (código do curso, município, UF e região do curso e instituição); sem identificação do estudante
    temporal: ano da edição
  formato_bruto: ZIP anual (em 2022, RAR) com `LEIA-ME` (manual do usuário, questionário e dicionário em xlsx e ods) e `DADOS` com arquivos `.txt` separados por ponto e vírgula, um por grupo de variáveis (em 2025, também a planilha do mapa de rotação dos itens por caderno)
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 241
  unidades_de_medida:
    nota_bruta_geral: pontos de 0 a 100
    nota_bruta_formacao_geral: pontos de 0 a 100
    nota_bruta_objetiva_formacao_geral: pontos de 0 a 100
    nota_bruta_discursiva_formacao_geral: pontos de 0 a 100
    nota_discursiva_formacao_geral_questao_1: pontos de 0 a 100
    nota_discursiva_formacao_geral_questao_2: pontos de 0 a 100
    nota_bruta_componente_especifico: pontos de 0 a 100
    nota_bruta_objetiva_componente_especifico: pontos de 0 a 100
    nota_bruta_discursiva_componente_especifico: pontos de 0 a 100
    nota_discursiva_componente_especifico_questao_1: pontos de 0 a 100
    nota_discursiva_componente_especifico_questao_2: pontos de 0 a 100
    nota_discursiva_componente_especifico_questao_3: pontos de 0 a 100
    nota_discursiva_formacao_geral_questao_1_lingua_portuguesa: pontos de 0 a 100
    nota_discursiva_formacao_geral_questao_1_conteudo: pontos de 0 a 100
    nota_discursiva_formacao_geral_questao_2_lingua_portuguesa: pontos de 0 a 100
    nota_discursiva_formacao_geral_questao_2_conteudo: pontos de 0 a 100
    idade: anos
    quantidade_itens_objetivos_formacao_geral: itens
    quantidade_itens_objetivos_componente_especifico: itens
    quantidade_itens_anulados_formacao_geral: itens
    quantidade_itens_excluidos_bisserial_formacao_geral: itens
    quantidade_itens_nao_aplicaveis_formacao_geral: itens
    quantidade_itens_anulados_componente_especifico: itens
    quantidade_itens_excluidos_bisserial_componente_especifico: itens
    quantidade_itens_nao_aplicaveis_componente_especifico: itens
    ano_conclusao_ensino_medio: ano
    ano_inicio_graduacao: ano
    nota_prova_objetiva: pontos de 0 a 100
    nota_questao_discursiva: pontos de 0 a 20
    quantidade_acertos: itens
    codigo_item: código do item (sem unidade)
    ordem_item: posição na sequência de referência (sem unidade)
  dados_pessoais:
  - coluna: sexo
    categoria: sexo do estudante (arquivo próprio, sem ligação com as demais respostas)
  - coluna: idade
    categoria: idade do estudante no dia da prova
  - coluna: resposta_questionario_estudante_04
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_05
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_06
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_07
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_08
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_09
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_10
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_11
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_12
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_13
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_14
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_15
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_16
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_17
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_18
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_19
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_20
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_21
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_22
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_23
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_24
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_25
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_26
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_27
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_28
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_29
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_30
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_31
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_32
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_33
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_34
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_35
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_36
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_37
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_38
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_39
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_40
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_41
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_42
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_43
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_44
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_45
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_46
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_47
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_48
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_49
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_50
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_51
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_52
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_53
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_54
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_01
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_02
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_03
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_55
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_56
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_57
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_58
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_59
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_60
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_61
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_62
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_63
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_64
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_65
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_66
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_67
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_69
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_70
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_71
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_72
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_73
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_74
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_75
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_68
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_76
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_77
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_78
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_79
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_80
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_81
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_82
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_83
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_84
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_85
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_86
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_87
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_88
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_89
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_90
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_91
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_questionario_estudante_92
    categoria: resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)
  - coluna: resposta_percepcao_prova_01
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_02
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_03
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_04
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_05
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_06
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_07
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_08
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: resposta_percepcao_prova_09
    categoria: resposta individual ao questionário de percepção da prova
  - coluna: ano_conclusao_ensino_medio
    categoria: trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)
  - coluna: ano_inicio_graduacao
    categoria: trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)
  - coluna: cursa_turno_matutino
    categoria: trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)
  - coluna: cursa_turno_vespertino
    categoria: trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)
  - coluna: cursa_turno_noturno
    categoria: trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)
  - coluna: codigo_turno_graduacao
    categoria: trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)
  - coluna: vetor_resposta_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: vetor_acerto_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: vetor_resposta_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: vetor_acerto_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_presenca
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_presenca_prova
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_presenca_objetiva_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_presenca_discursiva_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_presenca_objetiva_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_presenca_discursiva_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_situacao_discursiva_formacao_geral_1
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_situacao_discursiva_formacao_geral_2
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_situacao_discursiva_componente_especifico_1
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_situacao_discursiva_componente_especifico_2
    categoria: presença e desempenho individual do estudante na prova
  - coluna: codigo_tipo_situacao_discursiva_componente_especifico_3
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_objetiva_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_discursiva_formacao_geral
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_formacao_geral_questao_1
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_formacao_geral_questao_2
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_objetiva_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_bruta_discursiva_componente_especifico
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_componente_especifico_questao_1
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_componente_especifico_questao_2
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_componente_especifico_questao_3
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_formacao_geral_questao_1_lingua_portuguesa
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_formacao_geral_questao_1_conteudo
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_formacao_geral_questao_2_lingua_portuguesa
    categoria: presença e desempenho individual do estudante na prova
  - coluna: nota_discursiva_formacao_geral_questao_2_conteudo
    categoria: presença e desempenho individual do estudante na prova
  eras:
  - desde: '2010'
    mudanca: o exame passa a ser censitário para todos os estudantes habilitados; os dados chegam já separados em arquivos `arqN` (27 arquivos em 2010 a 2012)
  - desde: '2011'
    mudanca: só os estudantes concluintes fazem a prova; os ingressantes são dispensados do exame
  - desde: '2013'
    mudanca: novo Questionário do Estudante (25 perguntas, 31 arquivos); a avaliação do processo formativo vai de QE_I26 a QE_I67
  - desde: '2014'
    mudanca: as edições com licenciaturas (2014, 2017 e 2021) trazem perguntas de licenciatura (QE_I69 a QE_I81) em arquivos próprios, e o Questionário do Estudante passa a ter 26 perguntas e QE_I27 a QE_I68 de avaliação do processo formativo
  - desde: '2017'
    mudanca: o turno deixa de vir em IN_MATUT, IN_VESPER e IN_NOTURNO e passa a vir agregado em CO_TURNO_GRADUACAO; em 2017 o Inep também registra a adequação dos microdados à LGPD e a exclusão de respostas de questionário quando há só um respondente no curso
  - desde: '2021'
    mudanca: questionário complementar da pandemia em arquivo próprio (QE_I82 a QE_I92 em 2021; QE_I69 a QE_I79 em 2022)
  - desde: '2022'
    mudanca: o pacote vem em RAR, único formato desse tipo no catálogo do Inep; o dicionário é o único documento do pacote
  - desde: '2025'
    mudanca: o Inep divide o Enade 2025 em dois pacotes, bacharelados e cursos superiores de tecnologia (este dataset) e licenciaturas (`enade-licenciaturas`); novo Questionário do Estudante (QE1 a QE17, mais a avaliação do processo formativo em QE18 a QE42 e a recomendação do curso e da instituição em QE43 e QE44), prova objetiva e discursiva com nota geral de 80% e 20%, `arq3` com 21 colunas (sem as colunas de formação geral e componente específico), 25 arquivos `arqN` e a planilha do mapa de rotação dos itens; as notas vêm com vírgula decimal
  revisado_em: '2026-12-15'
  versao_fetcher: 0.13.1
---

# Enade — microdados

## Resumo

Microdados do Enade, exame do Sistema Nacional de Avaliação da Educação Superior (Sinaes) aplicado pelo Inep aos estudantes concluintes dos cursos de graduação de cada área avaliada no ano. Cada edição traz, por estudante, a caracterização do curso e da instituição, a situação de presença, as notas e os vetores de respostas da prova (formação geral e componente específico), as respostas do Questionário do Estudante e do questionário de percepção da prova. Em atenção à LGPD, os dados vêm repartidos em dezenas de arquivos `arqN` ordenados por variáveis diferentes: dá para agrupar os arquivos por curso, mas não por estudante. O lake cobre as edições de 2010 a 2023 (sem 2020, quando o exame não foi aplicado) e a de 2025, que o Inep publicou em dois pacotes: este, de bacharelados e cursos superiores de tecnologia (CST), e o das licenciaturas (dataset `enade-licenciaturas`). A fonte não publica microdados de 2024.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/enade` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual por ciclo; uma edição por ano de 2010 a 2023 e em 2025, exceto 2020 (sem edição) e 2024 (sem microdados publicados) |
| Cobertura | 2010 a 2025 |
| Unidade (uma linha) | um estudante concluinte inscrito no Enade em cada arquivo `arqN`; os arquivos têm a mesma população, mas as linhas não correspondem entre arquivos |
| Granularidade | espacial: curso (código do curso, município, UF e região do curso e instituição); sem identificação do estudante; temporal: ano da edição |
| Formato bruto | ZIP anual (em 2022, RAR) com `LEIA-ME` (manual do usuário, questionário e dicionário em xlsx e ods) e `DADOS` com arquivos `.txt` separados por ponto e vírgula, um por grupo de variáveis (em 2025, também a planilha do mapa de rotação dos itens por caderno) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 241 |
| Unidades de medida | `nota_bruta_geral`: pontos de 0 a 100; `nota_bruta_formacao_geral`: pontos de 0 a 100; `nota_bruta_objetiva_formacao_geral`: pontos de 0 a 100; `nota_bruta_discursiva_formacao_geral`: pontos de 0 a 100; `nota_discursiva_formacao_geral_questao_1`: pontos de 0 a 100; `nota_discursiva_formacao_geral_questao_2`: pontos de 0 a 100; `nota_bruta_componente_especifico`: pontos de 0 a 100; `nota_bruta_objetiva_componente_especifico`: pontos de 0 a 100; `nota_bruta_discursiva_componente_especifico`: pontos de 0 a 100; `nota_discursiva_componente_especifico_questao_1`: pontos de 0 a 100; `nota_discursiva_componente_especifico_questao_2`: pontos de 0 a 100; `nota_discursiva_componente_especifico_questao_3`: pontos de 0 a 100; `nota_discursiva_formacao_geral_questao_1_lingua_portuguesa`: pontos de 0 a 100; `nota_discursiva_formacao_geral_questao_1_conteudo`: pontos de 0 a 100; `nota_discursiva_formacao_geral_questao_2_lingua_portuguesa`: pontos de 0 a 100; `nota_discursiva_formacao_geral_questao_2_conteudo`: pontos de 0 a 100; `idade`: anos; `quantidade_itens_objetivos_formacao_geral`: itens; `quantidade_itens_objetivos_componente_especifico`: itens; `quantidade_itens_anulados_formacao_geral`: itens; `quantidade_itens_excluidos_bisserial_formacao_geral`: itens; `quantidade_itens_nao_aplicaveis_formacao_geral`: itens; `quantidade_itens_anulados_componente_especifico`: itens; `quantidade_itens_excluidos_bisserial_componente_especifico`: itens; `quantidade_itens_nao_aplicaveis_componente_especifico`: itens; `ano_conclusao_ensino_medio`: ano; `ano_inicio_graduacao`: ano; `nota_prova_objetiva`: pontos de 0 a 100; `nota_questao_discursiva`: pontos de 0 a 20; `quantidade_acertos`: itens; `codigo_item`: código do item (sem unidade); `ordem_item`: posição na sequência de referência (sem unidade) |
| Dados pessoais | `sexo` (sexo do estudante (arquivo próprio, sem ligação com as demais respostas)); `idade` (idade do estudante no dia da prova); `resposta_questionario_estudante_04` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_05` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_06` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_07` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_08` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_09` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_10` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_11` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_12` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_13` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_14` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_15` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_16` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_17` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_18` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_19` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_20` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_21` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_22` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_23` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_24` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_25` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_26` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_27` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_28` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_29` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_30` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_31` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_32` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_33` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_34` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_35` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_36` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_37` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_38` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_39` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_40` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_41` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_42` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_43` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_44` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_45` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_46` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_47` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_48` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_49` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_50` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_51` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_52` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_53` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_54` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_01` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_02` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_03` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_55` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_56` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_57` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_58` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_59` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_60` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_61` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_62` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_63` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_64` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_65` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_66` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_67` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_69` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_70` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_71` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_72` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_73` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_74` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_75` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_68` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_76` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_77` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_78` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_79` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_80` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_81` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_82` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_83` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_84` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_85` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_86` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_87` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_88` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_89` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_90` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_91` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_questionario_estudante_92` (resposta individual do Questionário do Estudante (estado civil, cor ou raça, renda, trabalho, escola, família e outras)); `resposta_percepcao_prova_01` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_02` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_03` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_04` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_05` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_06` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_07` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_08` (resposta individual ao questionário de percepção da prova); `resposta_percepcao_prova_09` (resposta individual ao questionário de percepção da prova); `ano_conclusao_ensino_medio` (trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)); `ano_inicio_graduacao` (trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)); `cursa_turno_matutino` (trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)); `cursa_turno_vespertino` (trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)); `cursa_turno_noturno` (trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)); `codigo_turno_graduacao` (trajetória escolar do estudante (ano de conclusão do ensino médio, ingresso na graduação e turno)); `vetor_resposta_formacao_geral` (presença e desempenho individual do estudante na prova); `vetor_acerto_formacao_geral` (presença e desempenho individual do estudante na prova); `vetor_resposta_componente_especifico` (presença e desempenho individual do estudante na prova); `vetor_acerto_componente_especifico` (presença e desempenho individual do estudante na prova); `codigo_tipo_presenca` (presença e desempenho individual do estudante na prova); `codigo_tipo_presenca_prova` (presença e desempenho individual do estudante na prova); `codigo_tipo_presenca_objetiva_formacao_geral` (presença e desempenho individual do estudante na prova); `codigo_tipo_presenca_discursiva_formacao_geral` (presença e desempenho individual do estudante na prova); `codigo_tipo_presenca_objetiva_componente_especifico` (presença e desempenho individual do estudante na prova); `codigo_tipo_presenca_discursiva_componente_especifico` (presença e desempenho individual do estudante na prova); `codigo_tipo_situacao_discursiva_formacao_geral_1` (presença e desempenho individual do estudante na prova); `codigo_tipo_situacao_discursiva_formacao_geral_2` (presença e desempenho individual do estudante na prova); `codigo_tipo_situacao_discursiva_componente_especifico_1` (presença e desempenho individual do estudante na prova); `codigo_tipo_situacao_discursiva_componente_especifico_2` (presença e desempenho individual do estudante na prova); `codigo_tipo_situacao_discursiva_componente_especifico_3` (presença e desempenho individual do estudante na prova); `nota_bruta_geral` (presença e desempenho individual do estudante na prova); `nota_bruta_formacao_geral` (presença e desempenho individual do estudante na prova); `nota_bruta_objetiva_formacao_geral` (presença e desempenho individual do estudante na prova); `nota_bruta_discursiva_formacao_geral` (presença e desempenho individual do estudante na prova); `nota_discursiva_formacao_geral_questao_1` (presença e desempenho individual do estudante na prova); `nota_discursiva_formacao_geral_questao_2` (presença e desempenho individual do estudante na prova); `nota_bruta_componente_especifico` (presença e desempenho individual do estudante na prova); `nota_bruta_objetiva_componente_especifico` (presença e desempenho individual do estudante na prova); `nota_bruta_discursiva_componente_especifico` (presença e desempenho individual do estudante na prova); `nota_discursiva_componente_especifico_questao_1` (presença e desempenho individual do estudante na prova); `nota_discursiva_componente_especifico_questao_2` (presença e desempenho individual do estudante na prova); `nota_discursiva_componente_especifico_questao_3` (presença e desempenho individual do estudante na prova); `nota_discursiva_formacao_geral_questao_1_lingua_portuguesa` (presença e desempenho individual do estudante na prova); `nota_discursiva_formacao_geral_questao_1_conteudo` (presença e desempenho individual do estudante na prova); `nota_discursiva_formacao_geral_questao_2_lingua_portuguesa` (presença e desempenho individual do estudante na prova); `nota_discursiva_formacao_geral_questao_2_conteudo` (presença e desempenho individual do estudante na prova) |
| Eras | 2010: o exame passa a ser censitário para todos os estudantes habilitados; os dados chegam já separados em arquivos `arqN` (27 arquivos em 2010 a 2012); 2011: só os estudantes concluintes fazem a prova; os ingressantes são dispensados do exame; 2013: novo Questionário do Estudante (25 perguntas, 31 arquivos); a avaliação do processo formativo vai de QE_I26 a QE_I67; 2014: as edições com licenciaturas (2014, 2017 e 2021) trazem perguntas de licenciatura (QE_I69 a QE_I81) em arquivos próprios, e o Questionário do Estudante passa a ter 26 perguntas e QE_I27 a QE_I68 de avaliação do processo formativo; 2017: o turno deixa de vir em IN_MATUT, IN_VESPER e IN_NOTURNO e passa a vir agregado em CO_TURNO_GRADUACAO; em 2017 o Inep também registra a adequação dos microdados à LGPD e a exclusão de respostas de questionário quando há só um respondente no curso; 2021: questionário complementar da pandemia em arquivo próprio (QE_I82 a QE_I92 em 2021; QE_I69 a QE_I79 em 2022); 2022: o pacote vem em RAR, único formato desse tipo no catálogo do Inep; o dicionário é o único documento do pacote; 2025: o Inep divide o Enade 2025 em dois pacotes, bacharelados e cursos superiores de tecnologia (este dataset) e licenciaturas (`enade-licenciaturas`); novo Questionário do Estudante (QE1 a QE17, mais a avaliação do processo formativo em QE18 a QE42 e a recomendação do curso e da instituição em QE43 e QE44), prova objetiva e discursiva com nota geral de 80% e 20%, `arq3` com 21 colunas (sem as colunas de formação geral e componente específico), 25 arquivos `arqN` e a planilha do mapa de rotação dos itens; as notas vêm com vírgula decimal |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 0.13.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/microdados_enade_<ano>.zip` (2010, 2011, 2021, 2023), `microdados_enade_bacharelado_CST_2025.zip` (2025), `microdados_enade_<ano>_LGPD.zip` (2004 a 2009 e 2012 a 2019) e `microdados_enade_2022_LGPD.rar` (2022), conforme o catálogo; o nome do arquivo na fonte não segue uma regra única.
- Não houve edição em 2020 (o catálogo registra que o exame não foi aplicado). As edições de 2004 a 2009 existem na fonte, só com o sufixo `_LGPD` (o nome sem ele responde 404, e por isso o catálogo as deu por removidas até a versão 0.13.1; HEAD de 2026-12-14: ZIP de 40 a 135 MB, com a assinatura de um ZIP). Constam do catálogo depois da versão 0.13.1 e entram no lake na próxima conversão; esta página, o dicionário e o esquema descrevem 2010 em diante e não foram conferidos contra essas seis edições.
- A edição de 2025 está na página de microdados do Enade como "Microdados do Enade Bacharelado e CST 2025" (`microdados_enade_bacharelado_CST_2025.zip`; HEAD de 2026-12-15: ZIP de 48.916.529 bytes, `Last-Modified` de 2026-12-10). A página lista as licenciaturas de 2025 à parte, e o catálogo as mantém no grupo `enade_licenciaturas`. O ZIP tem 25 `.txt` em `DADOS` (358 MB descompactado: `arq3`, com a prova, 120 MB, e `arq1`, 21 MB), a planilha `Mapa de rotação dos itens por caderno.xlsx` na mesma pasta e, em `LEIA-ME`, dois manuais do usuário (versões de 26/11/2025 e 10/12/2026), o questionário do estudante e o dicionário em xlsx e ods.
- Cada ZIP tem a pasta `LEIA-ME` (manual do usuário, questionário do estudante, dicionário de arquivos e de variáveis; em 2014, 2017 e 2021 também o questionário de licenciatura e, em 2021, as questões complementares da pandemia) e a pasta `DADOS` com os `.txt`. O conversor lê só os `.txt` de `DADOS`.
- O manual diz que os arquivos usam ponto e vírgula, cabeçalho na primeira linha, decimal com ponto e valores faltantes como ponto nas variáveis numéricas e em branco nas de texto; `DS_VT_ACE_OFG` e `DS_VT_ACE_OCE` devem ser lidos como texto. Os arquivos de 2025 trazem as notas com vírgula decimal (`10,287`) e `.` como ausente nos itens do questionário de percepção.
- Tamanhos descompactados do índice dos ZIP: `arq3` (prova e notas) é o maior, com 100 MB em 2010, 121 MB em 2021 e 92 MB em 2023; `arq1` tem 17,8 MB em 2023 e os arquivos de uma pergunta do questionário, 6,1 MB em 2023.
- O pacote de 2022 que o conversor lê traz só o dicionário em `LEIA-ME`, sem manual do usuário em PDF.

## Conteúdo

Os arquivos `microdados<ano>_arq1`, `arq2`, ... são colunas do mesmo exame repartidas por grupo de variáveis (Manual do usuário, seção 6 de cada edição; dicionário de arquivos). **Todos trazem `ano_realizacao` e `codigo_curso`**, e a linha de um arquivo não é a mesma pessoa da mesma linha de outro arquivo. O conteúdo de cada arquivo segue o dicionário:

| Arquivo | Conteúdo |
|---|---|
| `arq1` | caracterização do curso: código da IES, categoria administrativa, organização acadêmica, área de enquadramento no Enade (`codigo_area_enquadramento_enade`), modalidade, município, UF e região do curso |
| `arq2` | informações acadêmicas do estudante: ano de término do ensino médio, ano de ingresso na graduação e turno (`cursa_turno_matutino`, `cursa_turno_vespertino`, `cursa_turno_noturno` até 2016; `codigo_turno_graduacao` desde 2017) |
| `arq3` | a prova: número de itens válidos por seção, gabaritos e vetores de respostas, tipos de presença (`codigo_tipo_presenca`), situação das questões discursivas, notas de formação geral e componente específico (`nota_bruta_*` e `nota_discursiva_*`) e as respostas do questionário de percepção da prova (`resposta_percepcao_prova_01` a `resposta_percepcao_prova_09`) |
| `arq4` | avaliação do processo formativo pelo estudante (organização didático-pedagógica, infraestrutura e oportunidades de ampliação da formação): `resposta_questionario_estudante_22` a `resposta_questionario_estudante_54` em 2010 a 2012, `resposta_questionario_estudante_26` a `resposta_questionario_estudante_67` em 2013, `resposta_questionario_estudante_27` a `resposta_questionario_estudante_68` desde 2014 |
| `arq5` | sexo (`sexo`) |
| `arq6` | idade do inscrito no dia da prova (`idade`) |
| `arq7` em diante | perguntas do Questionário do Estudante, uma por arquivo: o arquivo `arq<6+n>` traz a pergunta QE`n` (`resposta_questionario_estudante_<n>`, com dois dígitos; na fonte `QE_I<n>`): estado civil (QE1), cor ou raça (QE2), nacionalidade, escolaridade dos pais, moradia, renda, trabalho, bolsas, ensino médio e razões de escolha do curso, entre outras |

Número de arquivos e perguntas por edição (dicionário de arquivos de cada edição):

| Edições | Arquivos | Perguntas do questionário e arquivos extras |
|---|---|---|
| 2010, 2011, 2012 | 27 | QE1 a QE21 em `arq7` a `arq27` |
| 2013 | 31 | QE1 a QE25 em `arq7` a `arq31` |
| 2015, 2016, 2018, 2019 | 32 | QE1 a QE26 em `arq7` a `arq32` |
| 2014, 2017 | 42 | QE1 a QE26 em `arq7` a `arq32`; perguntas de licenciatura QE69 a QE77 em `arq33` a `arq41`; `arq42` com as questões de licenciatura sobre o curso (`resposta_questionario_estudante_78` a `resposta_questionario_estudante_81`) |
| 2021 | 43 | como 2014 e 2017, mais `arq43` com o questionário complementar da pandemia (`resposta_questionario_estudante_82` a `resposta_questionario_estudante_92`) |
| 2022 | 33 | QE1 a QE26 em `arq7` a `arq32`; `arq33` com o questionário complementar da pandemia (`resposta_questionario_estudante_69` a `resposta_questionario_estudante_79`) |
| 2023 | 32 | QE1 a QE26 em `arq7` a `arq32`; o índice do dicionário ainda lista um `arq33` da pandemia que o ZIP não traz |
| 2025 | 25 | QE1 a QE17 em `arq7` a `arq23`; avaliação do processo formativo, QE18 a QE42, em `arq4`; recomendação do curso (`resposta_questionario_estudante_43`) em `arq24` e da instituição (`resposta_questionario_estudante_44`) em `arq25` |

- **Layout de 2025 (bacharelados e CST).** Os nomes de `arq1`, `arq2`, `arq5` e `arq6` seguem os das edições anteriores, mas `arq3` passa a ter 21 colunas, no padrão do Enade das Licenciaturas e da PND: `codigo_caderno`, os vetores `vetor_gabarito_prova_objetiva`, `vetor_resposta_prova_objetiva` e `vetor_acerto_prova_objetiva` (no lugar dos vetores de formação geral e componente específico, `*_ofg` e `*_oce`), `codigo_tipo_situacao_discursiva`, `nota_prova_objetiva`, `nota_questao_discursiva`, `nota_bruta_geral` e `quantidade_acertos`; as notas separadas por parte (`nota_bruta_formacao_geral`, `nota_bruta_componente_especifico` e derivadas) e o número de itens por seção deixam de existir. O Questionário do Estudante é novo (QE1 a QE17 em `arq7` a `arq23`), a avaliação do processo formativo (QE18 a QE42) está em `arq4` e as perguntas de recomendação (QE43 e QE44) têm arquivo próprio. A planilha `Mapa de rotação dos itens por caderno.xlsx` (uma aba por área, com o código de cada item e a posição em cada caderno) entra no lake como um Parquet por aba (a aba vazia `Sheet1` fica de fora). O dicionário lista ainda `TP_INSCRICAO_ADM` e `TP_INSCRICAO`, que não constam de nenhum `.txt` do pacote.
- O Enade avalia a cada edição os concluintes de um conjunto de áreas (por exemplo, em 2023, bacharelados como Agronomia, Medicina, Engenharias e tecnologias como Agronegócio e Radiologia, segundo o Manual); o conjunto de cursos muda entre edições.
- Os Manuais de 2021 e 2023 informam que os microdados trazem estudantes concluintes inscritos regularmente, e que resultados de curso com um só estudante com resultado válido (`codigo_tipo_presenca` = 555) e respostas de questionário de curso com um só respondente foram excluídos, em cumprimento ao art. 5º, § 9º, da Lei do Sinaes e à LGPD.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas que a edição traz na fonte) |
|---|---|
| 2010 | 27 arquivos, de 3 a 42 colunas |
| 2011 | 27 arquivos, de 3 a 42 colunas |
| 2012 | 27 arquivos, de 3 a 42 colunas |
| 2013 | 31 arquivos, de 3 a 46 colunas |
| 2014 | 42 arquivos, de 3 a 52 colunas |
| 2015 | 32 arquivos, de 3 a 52 colunas |
| 2016 | 32 arquivos, de 3 a 52 colunas |
| 2017 | 42 arquivos, de 3 a 52 colunas |
| 2018 | 32 arquivos, de 3 a 52 colunas |
| 2019 | 32 arquivos, de 3 a 52 colunas |
| 2021 | 43 arquivos, de 3 a 52 colunas |
| 2022 | 33 arquivos, de 3 a 52 colunas |
| 2023 | 32 arquivos, de 3 a 44 colunas |
| 2025 | 25 arquivos, de 3 a 27 colunas, e 9 abas do mapa de rotação, de 7 colunas (conferido na conversão da edição completa, 2026-12-15) |

## Variáveis

As descrições e os códigos vêm do dicionário de variáveis (xlsx) de cada edição, lido edição a edição; a coluna descreve a edição mais recente em que aparece e, quando a pergunta muda, mostra o enunciado mais recente e o mais antigo.
As colunas `qe_iNN` **não têm o mesmo significado em todas as edições**: por exemplo, `resposta_questionario_estudante_04` é o número de pessoas da família que moram com o estudante em 2010 a 2012 e a escolaridade do pai em 2013 em diante, e `resposta_questionario_estudante_69` é pergunta de licenciatura em 2014, 2017 e 2021 e do questionário da pandemia em 2022. Confira o *Período* e o dicionário da edição.
A coluna *Arquivos* indica em quais arquivos do lake a coluna aparece (o nome do arquivo sem o ano, `microdados_arqN`).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano_realizacao` | `NU_ANO` | inteiro | Ano de realização do Enade, como gravado em cada arquivo de dados (o mapa de rotação dos itens de 2025 não traz a coluna); a partição `ano` do lake traz o ano em todos os arquivos. | — | 2010 a 2023 |
| `codigo_tipo_inscricao` | `TP_INSCRICAO` | texto | Tipo de inscrição do estudante (edições de 2004 a 2009). Códigos: 0 = concluinte; os demais códigos, do dicionário da fonte. | — | 2004 |
| `codigo_curso` | `CO_CURSO` | texto | Código do curso no Enade. | — | 2010 a 2023 |
| `codigo_ies` | `CO_IES` | texto | Código da IES (e-MEC). | — | 2010 a 2023 |
| `codigo_categoria_administrativa` | `CO_CATEGAD` | texto | Código da categoria administrativa da IES (1 = Pública Federal; 2 = Pública Estadual; 3 = Pública Municipal; 4 = Privada com fins lucrativos; 5 = Privada sem fins lucrativos; 7 = Especial; 8 = Comunitária/Confessional) Códigos da edição 2025; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_organizacao_academica` | `CO_ORGACAD` | texto | Código da organização acadêmica da IES (10019 = Centro Federal de Educação Tecnológica; 10020 = Centro Universitário; 10022 = Faculdade; 10026 = Instituto Federal de Educação, Ciência e Tecnologia; 10028 = Universidade) Códigos da edição 2025; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_area_enquadramento_enade` | `CO_GRUPO` | texto | Código da Área de enquadramento do curso no Enade (lista de códigos no dicionário da fonte) Códigos da edição 2025; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_modalidade_ensino` | `CO_MODALIDADE` | texto | Código da Modalidade de Ensino (0 = EaD; 1 = Presencial); em 2025 o dicionário chama a variável de Código de Formato de Oferta. | — | 2010 a 2023 |
| `codigo_municipio_ibge` | `CO_MUNIC_CURSO` | texto | Código IBGE (7 dígitos) do município de funcionamento do curso. | — | 2010 a 2023 |
| `codigo_uf` | `CO_UF_CURSO` | texto | Código IBGE (2 dígitos) da unidade da federação de funcionamento do curso. | — | 2010 a 2023 |
| `codigo_regiao` | `CO_REGIAO_CURSO` | texto | Código da região de funcionamento do curso (1 = Região Norte (N); 2 = Região Nordeste (NE); 3 = Região Sudeste (SE); 4 = Região Sul (SUL); 5 = Região Centro-Oeste (CO)). | — | 2010 a 2023 |
| `codigo_subarea` | `CO_SUBAREA` | texto | Código da subárea do curso no Enade (edições de 2006, 2008 e 2009), com a lista de códigos no dicionário da fonte. | — | — |
| `codigo_inscricao_regular_pela_ies` | `IN_INSCR` | texto | Indica se o estudante está regularmente inscrito pela IES (edição de 2008); a fonte grava 0 = Sim e outros códigos conforme o dicionário. | — | — |
| `peso_amostra` | `PESO_AMOSTRA` | número | Peso da amostra de estudantes, de 0 a 98,8571 (edições de 2004 a 2008). | — | 2004 |
| `sexo` | `TP_SEXO` | texto | Sexo do inscrito: M = masculino; F = feminino; 9 = indefinido. | — | 2010 a 2023 |
| `idade` | `NU_IDADE` | inteiro | Idade do inscrito no dia da prova. | anos | 2010 a 2023 |
| `ano_conclusao_ensino_medio` | `ANO_FIM_EM` | inteiro | Ano de conclusão do Ensino Médio. | — | 2010 a 2023 |
| `ano_inicio_graduacao` | `ANO_IN_GRAD` | inteiro | Ano de início da graduação. | — | 2010 a 2023 |
| `codigo_turno_graduacao` | `CO_TURNO_GRADUACAO` | texto | Código do turno de graduação cursado pelo estudante (1 = Matutino; 2 = Vespertino; 3 = Integral; 4 = Noturno). | — | 2017 a 2023 |
| `cursa_turno_matutino` | `IN_MATUT` | lógico | Indicador de turno matutino (0 = Não; 1 = Sim). | — | 2010 a 2016 |
| `cursa_turno_noturno` | `IN_NOTURNO` | lógico | Indicador de turno noturno (0 = Não; 1 = Sim). | — | 2010 a 2016 |
| `cursa_turno_vespertino` | `IN_VESPER` | lógico | Indicador de turno vespertino (0 = Não; 1 = Sim). | — | 2010 a 2016 |
| `codigo_caderno` | `CO_CADERNO` | texto | Código do caderno de prova: quatro dígitos, os dois primeiros da área de avaliação (ordem alfabética das áreas) e os dois últimos do caderno da área. Códigos: 1801 a 1808 = Administração; 1901 a 1911 = Ciências Contábeis; 2001 a 2014 = Ciências Econômicas; 2101 a 2105 = Design; 2201 a 2220 = Direito; … (lista completa no dicionário da fonte). | — | 2025 |
| `quantidade_itens_anulados_componente_especifico` | `NU_ITEM_OCE_Z` | inteiro | Número de itens da parte objetiva de Componente Específico que foram excluídos devido a anulação. | itens | 2014 a 2023 |
| `quantidade_itens_anulados_formacao_geral` | `NU_ITEM_OFG_Z` | inteiro | Número de itens da parte objetiva da Formação Geral que foram excluídos devido a anulação. | itens | 2014 a 2023 |
| `quantidade_itens_discursivos_componente_especifico` | `NU_ITEM_DICE` | inteiro | Número de itens da parte discursiva de Componente Específico (edições de 2004 a 2009). | itens | — |
| `quantidade_itens_discursivos_formacao_geral` | `NU_ITEM_DIFG` | inteiro | Número de itens da parte discursiva da Formação Geral (edições de 2004 a 2009). | itens | — |
| `quantidade_itens_excluidos_bisserial_componente_especifico` | `NU_ITEM_OCE_X` | inteiro | Número de itens da parte objetiva de Componente Específico que foram excluídos devido ao coeficiente ponto-bisserial menor que 0,20. | itens | 2014 a 2023 |
| `quantidade_itens_excluidos_bisserial_formacao_geral` | `NU_ITEM_OFG_X` | inteiro | Número de itens da parte objetiva da Formação Geral que foram excluídos devido ao coeficiente ponto-bisserial menor que 0,20. | itens | 2014 a 2023 |
| `quantidade_itens_nao_aplicaveis_componente_especifico` | `NU_ITEM_OCE_N` | inteiro | Número de itens da parte objetiva de Componente Específico que não se aplicam ao grupo de curso. | itens | 2014 a 2023 |
| `quantidade_itens_nao_aplicaveis_formacao_geral` | `NU_ITEM_OFG_N` | inteiro | Número de itens da parte objetiva da Formação Geral que não se aplicam ao grupo de curso. | itens | 2014 a 2023 |
| `quantidade_itens_objetivos_componente_especifico` | `NU_ITEM_OCE` | inteiro | Número de itens da parte objetiva de Componente Específico. | itens | 2010 a 2023 |
| `quantidade_itens_objetivos_formacao_geral` | `NU_ITEM_OFG` | inteiro | Número de itens da parte objetiva da Formação Geral. | itens | 2010 a 2023 |
| `vetor_acerto_componente_especifico` | `DS_VT_ACE_OCE` | texto | Vetor que representa os acertos da parte objetiva do Componente Específico (0 = Errado; 1 = Certo; 8 = Anulada pela comissão; 9 = Anulada pelo índice de discriminação). | — | 2010 a 2023 |
| `vetor_acerto_formacao_geral` | `DS_VT_ACE_OFG` | texto | Vetor que representa os acertos da parte objetiva na Formação Geral (0 = Errado; 1 = Certo; 8 = Anulada pela comissão; 9 = Anulada pelo índice de discriminação (correlação pontobisserial < 0,20)). | — | 2010 a 2023 |
| `vetor_acerto_prova_objetiva` | `DS_VT_ACE_OBJ` | texto | Vetor que representa os acertos das questões objetivas (resultado de cada item). Códigos: 0 = Errada; 1 = Correta; 4 = Participante eliminado; 6 = Questão anulada pela Comissão Assessora de Área; 7 = Questão que não faz parte do caderno; 8 = Questão desconsiderada pelo coeficiente de correlação bisserial; 9 = Participante ausente. | — | 2025 |
| `vetor_gabarito_componente_especifico` | `DS_VT_GAB_OCE_FIN` | texto | Vetor que representa o gabarito final de Componente Específico (1 letra por item (intervalo de A a E); 8 = questão excluída devido à anulação; 9 = questão excluída devido ao coeficiente ponto-bisserial < 0,20) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `vetor_gabarito_formacao_geral` | `DS_VT_GAB_OFG_FIN` | texto | Vetor que representa o gabarito final de Formação Geral (1 letra por item (intervalo de A a E); Z = questão excluída devido à anulação; X = questão excluída devido ao coeficiente ponto-bisserial < 0,20). | — | 2010 a 2023 |
| `vetor_gabarito_prova_objetiva` | `DS_VT_GAB_OBJ` | texto | Vetor que representa o gabarito final das questões objetivas (uma letra por item, de A a D). Códigos: 6 = Questão anulada pela Comissão Assessora de Área ou administrativamente pelo Inep. | — | 2025 |
| `vetor_resposta_componente_especifico` | `DS_VT_ESC_OCE` | texto | Vetor que representa a escolha de resposta da parte objetiva do Componente Específico. | — | 2010 a 2023 |
| `vetor_resposta_formacao_geral` | `DS_VT_ESC_OFG` | texto | Vetor que representa a escolha de resposta da parte objetiva da Formação Geral. | — | 2010 a 2023 |
| `vetor_resposta_prova_objetiva` | `DS_VT_ESC_OBJ` | texto | Vetor que representa a escolha de resposta das questões objetivas (uma letra por item, de A a D). Códigos: . = em branco; * = múltiplas escolhas. | — | 2025 |
| `codigo_tipo_presenca` | `TP_PRES` | texto | Tipo de presença no Enade (222 = Ausente; 334 = Eliminado; 444 = Ausente devido a múltiplas inscrições; 555 = Presente com resultado válido; 571 = Dispensado pelo Inep, munícipio com poucos inscritos; . = Ausência de ensalamento) Códigos da edição 2025; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_presenca_discursiva_componente_especifico` | `TP_PR_DI_CE` | texto | Tipo de presença na parte discursiva no componente específico (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_presenca_discursiva_formacao_geral` | `TP_PR_DI_FG` | texto | Tipo de presença na parte discursiva na formação geral (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_presenca_objetiva_componente_especifico` | `TP_PR_OB_CE` | texto | Tipo de presença na parte objetiva no componente específico (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_presenca_objetiva_formacao_geral` | `TP_PR_OB_FG` | texto | Tipo de presença na parte objetiva na formação geral (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_presenca_prova` | `TP_PR_GER` | texto | Tipo de presença na prova (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_situacao_discursiva_formacao_geral_1` | `TP_SFG_D1` | texto | Tipo de situação da questão 1 da parte discursiva da formação geral (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_situacao_discursiva_formacao_geral_2` | `TP_SFG_D2` | texto | Tipo de situação da questão 2 da parte discursiva da formação geral (lista de códigos no dicionário da fonte) Códigos da edição 2022; podem mudar em edições anteriores. | — | 2010 a 2021 |
| `codigo_tipo_situacao_discursiva_formacao_geral_3` | `TP_SFG_D3` | texto | Tipo de situação da questão 3 da parte discursiva da formação geral (edição de 2005). Códigos: 222 = não se aplica (estudante ausente); demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva` | `TP_SIT_DISC` | texto | Tipo de situação na parte discursiva (um asterisco: resultado considerado no cálculo da nota do estudante; dois: desconsiderado). Códigos: 222 = Não se aplica (estudante ausente)**; 333 = Questão em branco - estudante presente (nota=zero)*; 335 = Questão zerada por motivo de resposta nula (nota=zero)*; 336 = Questão com resposta divergente da temática (nota=zero)*; 555 = Questão com resultado válido*; . = Ausência de ensalamento. | — | 2025 |
| `codigo_tipo_situacao_discursiva_componente_especifico_1` | `TP_SCE_D1` | texto | Tipo de situação da questão 1 da parte discursiva do componente específico (lista de códigos no dicionário da fonte) Códigos da edição 2023; podem mudar em edições anteriores. | — | 2010 a 2023 |
| `codigo_tipo_situacao_discursiva_componente_especifico_2` | `TP_SCE_D2` | texto | Tipo de situação da questão 2 da parte discursiva do componente específico (lista de códigos no dicionário da fonte) Códigos da edição 2022; podem mudar em edições anteriores. | — | 2010 a 2021 |
| `codigo_tipo_situacao_discursiva_componente_especifico_3` | `TP_SCE_D3` | texto | Tipo de situação da questão 3 da parte discursiva do componente específico (lista de códigos no dicionário da fonte) Códigos da edição 2022; podem mudar em edições anteriores. | — | 2010 a 2021 |
| `codigo_tipo_situacao_discursiva_componente_especifico_4` | `TP_SCE_D4` | texto | Tipo de situação da questão 4 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_5` | `TP_SCE_D5` | texto | Tipo de situação da questão 5 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_6` | `TP_SCE_D6` | texto | Tipo de situação da questão 6 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_7` | `TP_SCE_D7` | texto | Tipo de situação da questão 7 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_8` | `TP_SCE_D8` | texto | Tipo de situação da questão 8 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_9` | `TP_SCE_D9` | texto | Tipo de situação da questão 9 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_10` | `TP_SCE_D10` | texto | Tipo de situação da questão 10 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_11` | `TP_SCE_D11` | texto | Tipo de situação da questão 11 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_12` | `TP_SCE_D12` | texto | Tipo de situação da questão 12 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_13` | `TP_SCE_D13` | texto | Tipo de situação da questão 13 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_14` | `TP_SCE_D14` | texto | Tipo de situação da questão 14 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_15` | `TP_SCE_D15` | texto | Tipo de situação da questão 15 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_16` | `TP_SCE_D16` | texto | Tipo de situação da questão 16 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_17` | `TP_SCE_D17` | texto | Tipo de situação da questão 17 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `codigo_tipo_situacao_discursiva_componente_especifico_18` | `TP_SCE_D18` | texto | Tipo de situação da questão 18 da parte discursiva do componente específico (edições de 2004 a 2009 que trazem a questão). Códigos: 0 = estudante fora do cadastro geral de participantes, implantado por liminar ou recurso administrativo; demais códigos no dicionário da fonte. | — | — |
| `nota_bruta_geral` | `NT_GER` | número | Nota bruta da prova (valor de 0 a 100): média ponderada da formação geral (25%) e do componente específico (75%) até 2023; em 2025, da prova objetiva (80%) e da questão discursiva (20%). Em 2025 o decimal vem com vírgula (`10,287`). | pontos (0 a 100) | 2010 a 2023 |
| `nota_bruta_componente_especifico` | `NT_CE` | número | Nota bruta no componente específico - Média ponderada da parte objetiva (85%) e discursiva (15%) no componente específico. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_bruta_discursiva_componente_especifico` | `NT_DIS_CE` | número | Nota bruta na parte discursiva do componente específico. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_bruta_discursiva_formacao_geral` | `NT_DIS_FG` | número | Nota bruta na parte discursiva da formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_bruta_formacao_geral` | `NT_FG` | número | Nota bruta na formação geral - Média ponderada da parte objetiva (60%) e discursiva (40%) na formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_bruta_objetiva_componente_especifico` | `NT_OBJ_CE` | número | Nota bruta na parte objetiva do componente específico. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_bruta_objetiva_formacao_geral` | `NT_OBJ_FG` | número | Nota bruta na parte objetiva da formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_discursiva_componente_especifico_questao_1` | `NT_CE_D1` | número | Nota da questão 1 da parte discursiva do componente específico. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_discursiva_componente_especifico_questao_2` | `NT_CE_D2` | número | Nota da questão 2 da parte discursiva do componente específico. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2021 |
| `nota_discursiva_componente_especifico_questao_3` | `NT_CE_D3` | número | Nota da questão 3 da parte discursiva do componente específico. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2021 |
| `nota_discursiva_componente_especifico_questao_4` | `NT_CE_D4` | número | Nota da questão 4 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_5` | `NT_CE_D5` | número | Nota da questão 5 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_6` | `NT_CE_D6` | número | Nota da questão 6 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_7` | `NT_CE_D7` | número | Nota da questão 7 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_8` | `NT_CE_D8` | número | Nota da questão 8 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_9` | `NT_CE_D9` | número | Nota da questão 9 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_10` | `NT_CE_D10` | número | Nota da questão 10 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_11` | `NT_CE_D11` | número | Nota da questão 11 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_12` | `NT_CE_D12` | número | Nota da questão 12 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_13` | `NT_CE_D13` | número | Nota da questão 13 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_14` | `NT_CE_D14` | número | Nota da questão 14 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_15` | `NT_CE_D15` | número | Nota da questão 15 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_16` | `NT_CE_D16` | número | Nota da questão 16 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_17` | `NT_CE_D17` | número | Nota da questão 17 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_componente_especifico_questao_18` | `NT_CE_D18` | número | Nota da questão 18 da parte discursiva do componente específico (de 0 a 100; edições de 2004 a 2009 que trazem a questão). | pontos (0 a 100) | — |
| `nota_discursiva_formacao_geral_questao_1` | `NT_FG_D1` | número | Nota da questão 1 da parte discursiva da formação geral - Média ponderada da parte de Língua Portuguesa (20%) e Conteúdo (80%) da Questão 1 da parte discursiva (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2023 |
| `nota_discursiva_formacao_geral_questao_1_conteudo` | `NT_FG_D1_CT` | número | Nota de Conteúdo da questão 1 da parte discursiva da formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2013 a 2023 |
| `nota_discursiva_formacao_geral_questao_1_lingua_portuguesa` | `NT_FG_D1_PT` | número | Nota de Língua Portuguesa da questão 1 da parte discursiva da formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2013 a 2023 |
| `nota_discursiva_formacao_geral_questao_2` | `NT_FG_D2` | número | Nota da questão 2 da parte discursiva na formação geral - Média ponderada da parte de Língua Portuguesa (20%) e Conteúdo (80%) da Questão 2 da parte discursiva. (valor de 0 a 100). | pontos (0 a 100) | 2010 a 2021 |
| `nota_discursiva_formacao_geral_questao_2_conteudo` | `NT_FG_D2_CT` | número | Nota de Conteúdo da questão 2 da parte discursiva da formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2013 a 2021 |
| `nota_discursiva_formacao_geral_questao_2_lingua_portuguesa` | `NT_FG_D2_PT` | número | Nota de Língua Portuguesa da questão 2 da parte discursiva da formação geral. (valor de 0 a 100). | pontos (0 a 100) | 2013 a 2021 |
| `nota_discursiva_formacao_geral_questao_3` | `NT_FG_D3` | número | Nota da questão 3 da parte discursiva da formação geral, média ponderada de Língua Portuguesa (20%) e Conteúdo (80%) (edição de 2005; de 0 a 100). | pontos (0 a 100) | — |
| `nota_prova_objetiva` | `NT_OBJ` | número | Nota da prova objetiva, de 0 a 100 (edição de 2025, em que a fonte grafa o decimal com vírgula). | pontos (0 a 100) | 2025 |
| `nota_questao_discursiva` | `NT_DIS` | número | Nota da questão discursiva, de 0 a 20 (edição de 2025, em que a fonte grafa o decimal com vírgula). | pontos (0 a 20) | 2025 |
| `quantidade_acertos` | `QT_ACERTOS` | inteiro | Quantidade de acertos na prova objetiva (de 0 a 45). | acertos | 2025 |
| `codigo_situacao_questionario_socioeconomico` | `TP_SIT_SOC` | texto | Situação do questionário socioeconômico (edições de 2004 a 2009). Códigos: 0 = não respondeu; os demais códigos, do dicionário da fonte. | — | — |
| `resposta_questionario_estudante_00` | `QE_I00` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2007): Em qual Unidade da Federação você nasceu? | — | — |
| `resposta_questionario_estudante_01` | `QE_I01` | texto | Item do questionário; as alternativas de resposta mudam entre as edições (aqui, 2025): Qual o seu estado civil? (A = Solteiro(a); B = Casado(a) ou vivendo em união estável; C = Separado(a) judicialmente/divorciado(a); D = Viúvo(a); E = Outro). | — | 2010 a 2023 |
| `resposta_questionario_estudante_02` | `QE_I02` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Você tem filhos? Em 2010: Como você se considera [raça/cor]? | — | 2010 a 2023 |
| `resposta_questionario_estudante_03` | `QE_I03` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Qual é a sua cor ou raça? Em 2010: Onde e com quem você mora atualmente? | — | 2010 a 2023 |
| `resposta_questionario_estudante_04` | `QE_I04` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Você tem alguma deficiência, transtorno global do desenvolvimento ou altas habilidades? Em 2010: Quantas pessoas, da sua família, moram com você na mesma casa? (Contando com seus pais, irmãos, cônjuge, filhos ou outros parentes que moram na mesma casa com você). | — | 2010 a 2023 |
| `resposta_questionario_estudante_05` | `QE_I05` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Alguém em sua família concluiu um curso superior? Em 2010: Somando a sua renda com a renda dos familiares que moram com você, quanto é, aproximadamente, a renda familiar? (Considere a renda de todos os seus familiares que moram…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_06` | `QE_I06` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Até que etapa de escolarização sua mãe concluiu? Em 2010: Assinale a situação [financeira] abaixo que melhor descreve seu caso (incluindo bolsa). | — | 2010 a 2023 |
| `resposta_questionario_estudante_07` | `QE_I07` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Até que etapa de escolarização seu pai concluiu? Em 2010: Indique a resposta que melhor descreve sua atual situação de trabalho (Não contar estágio, bolsas de pesquisa ou monitoria). | — | 2010 a 2023 |
| `resposta_questionario_estudante_08` | `QE_I08` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Qual alternativa a seguir melhor descreve sua situação financeira (incluindo bolsas)? Em 2010: Durante o curso de graduação (responder somente no caso de ser concluinte):. | — | 2010 a 2023 |
| `resposta_questionario_estudante_09` | `QE_I09` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Qual a renda total de sua família, incluindo seus rendimentos? (considere como família a sua unidade de origem composta por pessoas que possuem vínculos consanguíneos e/ou de parentesco, todas moradoras do mesmo domicílio). Em 2010: Você recebe ou recebeu algum tipo de bolsa de estudos ou financiamento para custear as mensalidades do curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_10` | `QE_I10` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Qual alternativa melhor descreve a sua situação de trabalho durante a maior parte do curso? (Excluindo trabalhos acadêmicos e bolsas). Em 2010: Que tipo de bolsa de estudos ou financiamento você recebe ou recebeu para custear as mensalidades do curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_10a` | `QE_I10A` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2007): Que tipo de bolsa de estudos você recebe ou recebeu para auxiliar a sua formação universitária? | — | — |
| `resposta_questionario_estudante_11` | `QE_I11` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Seu ingresso no curso de graduação se deu por meio de políticas de ação afirmativa ou inclusão social? (Exemplos de políticas de ação afirmativa ou inclusão social são as Cotas e o Prouni.) Em 2010: Você recebe ou recebeu alguma bolsa para custear outras despesas do curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_12` | `QE_I12` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Qual a principal razão para você ter escolhido a sua instituição de educação superior? Em 2010: Seu ingresso no curso de graduação se deu por meio de políticas de ação afirmativa? | — | 2010 a 2023 |
| `resposta_questionario_estudante_12a` | `QE_I12A` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2007): Em qual Unidade da Federação você concluiu o ensino fundamental? | — | — |
| `resposta_questionario_estudante_12b` | `QE_I12B` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2007): Em qual Unidade da Federação você concluiu o ensino médio? | — | — |
| `resposta_questionario_estudante_13` | `QE_I13` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Que tipo de bolsa de estudos ou financiamento do curso você recebeu para custear todas ou a maior parte das mensalidades? No caso de haver mais de uma opção, marcar apenas a bolsa de maior duração. Em 2010: Até que nível seu pai estudou? | — | 2010 a 2023 |
| `resposta_questionario_estudante_14` | `QE_I14` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Algum fator dificultou sua permanência no ensino superior? Em 2010: Até que nível de ensino sua mãe estudou? | — | 2010 a 2023 |
| `resposta_questionario_estudante_15` | `QE_I15` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Ao longo da sua trajetória acadêmica, você recebeu algum tipo de auxílio permanência? No caso de haver mais de uma opção, marcar apenas a bolsa de maior duração. Em 2010: Em que unidade da Federação você concluiu o ensino médio? | — | 2010 a 2023 |
| `resposta_questionario_estudante_16` | `QE_I16` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Ao longo da sua trajetória acadêmica, você recebeu algum tipo de bolsa acadêmica? (Você pode marcar quantas alternativas considerar necessário). Em 2010: Você mudou de cidade, estado ou país para realizar este curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_17` | `QE_I17` | texto | Item do questionário; as alternativas de resposta mudam entre as edições (aqui, 2025): Quantas horas por semana, aproximadamente, você dedicou aos estudos, excetuando as horas de aula? (A = Nenhuma, apenas assisto às aulas; B = De uma a três; C = De quatro a sete; D = De oito a doze; E = Mais de doze). | — | 2010 a 2023 |
| `resposta_questionario_estudante_18` | `QE_I18` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Foram oferecidas oportunidades para os estudantes participarem de programas, projetos ou atividades de extensão universitária. Em 2010: Que tipo de curso de ensino médio você concluiu? | — | 2010 a 2023 |
| `resposta_questionario_estudante_19` | `QE_I19` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As atividades realizadas durante seu trabalho de conclusão de curso contribuíram para qualificar sua formação profissional. Em 2010: Excetuando-se os livros indicados na bibliografia do seu curso, quantos livros você leu este ano? | — | 2010 a 2023 |
| `resposta_questionario_estudante_20` | `QE_I20` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As relações professor-aluno ao longo do curso foram positivas, estimulando os estudantes a estudar e aprender. Em 2010: Quantas horas por semana, aproximadamente, você dedica aos estudos, excetuando as horas de aula? | — | 2010 a 2023 |
| `resposta_questionario_estudante_21` | `QE_I21` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os professores apresentaram e discutiram os planos de ensino/curso das disciplinas com os estudantes. Em 2010: Até o momento, qual turno concentrou a maior parte das disciplinas do seu curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_22` | `QE_I22` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As referências bibliográficas indicadas pelos professores contribuíram para seus estudos e aprendizagens. Em 2010: As condições gerais das instalações físicas de salas de aula, bibliotecas e ambientes de trabalho e estudo para o funcionamento do curso são adequadas? (Se for estudante…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_23` | `QE_I23` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As avaliações da aprendizagem realizadas durante o curso foram compatíveis com os conteúdos ou temas trabalhados pelos professores. Em 2010: As salas de aula são adequadas à quantidade de estudantes? (Se for estudante de EAD - Educação a distância, considere as condições do polo de apoio presencial e/ou sede). | — | 2010 a 2023 |
| `resposta_questionario_estudante_24` | `QE_I24` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os professores demonstraram domínio dos conteúdos abordados nas disciplinas. Em 2010: As instalações de laboratórios, os equipamentos, os materiais e os serviços de apoio específicos do curso são adequados? (Se for estudante de EAD - Educação a distância…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_25` | `QE_I25` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os professores utilizaram estratégias e instrumentos de avaliação diversificados (provas, seminários, trabalhos em grupo, portfólio, autoavaliação, etc) Em 2010: Os ambientes para aulas práticas específicas do curso são adequados à quantidade de estudantes? (Se for estudante de EAD - Educação a distância, considere as condições…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_26` | `QE_I26` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os professores ofereceram devolutivas das avaliações (comentários, explicações, sugestões para melhoria) que auxiliaram os estudantes a avançar em suas aprendizagens. Em 2010: Os equipamentos e/ou materiais disponíveis nos ambientes para aulas práticas são suficientes para o número de estudantes? (Se for estudante de EAD - Educação a…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_27` | `QE_I27` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os professores estimularam a participação ativa dos estudantes durante as aulas (por meio de atividades em grupo, discussões, seminários, etc) não se limitando às aulas expositivas. Em 2010: Como a sua instituição viabiliza o acesso dos estudantes de graduação à Internet para atender às necessidades do curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_28` | `QE_I28` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: O curso disponibilizou quantidade suficiente de professores ou tutores para auxiliar os estudantes nas disciplinas a distância. Em 2010: Como você caracteriza o uso de recursos audiovisuais e tecnológicos no seu curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_29` | `QE_I29` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Nas disciplinas a distância, houve interação ao vivo (presencial ou síncrona, mediada por tecnologia) entre os estudantes e o professor. Em 2010: Com que frequência você normalmente utiliza a biblioteca de sua instituição? (Se for estudante de EAD – Educação a distância, considere as condições do polo de apoio…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_30` | `QE_I30` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Foram oferecidas oportunidades para os estudantes superarem dificuldades relacionadas ao processo de formação. Em 2010: Dentre as vezes em que precisou utilizar o acervo da biblioteca, você conseguiu? (Se for estudante de EAD – Educação a distância, considere as condições do polo de apoio…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_31` | `QE_I31` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: A coordenação do curso esteve disponível para orientação acadêmica dos estudantes. Em 2010: Como você avalia o acervo da biblioteca, quanto à atualização, em face das necessidades curriculares do seu curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_32` | `QE_I32` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: O curso favoreceu a articulação do conhecimento teórico com atividades práticas. Em 2010: Como você avalia o acervo de periódicos científicos/acadêmicos disponíveis na biblioteca quanto à atualização? | — | 2010 a 2023 |
| `resposta_questionario_estudante_33` | `QE_I33` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: O curso propiciou acesso a conhecimentos atualizados e/ou contemporâneos em sua área de formação. Em 2010: O horário de funcionamento da biblioteca atende às suas necessidades? (Se for estudante de EAD – Educação a distância, considere as condições do polo de apoio presencial…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_34` | `QE_I34` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As disciplinas cursadas contribuíram para sua formação como profissional. Em 2010: Na maioria das vezes, os planos de ensino apresentados pelos professores contêm os seguintes aspectos: objetivos, metodologias de ensino e critérios de avaliação…. | — | 2010 a 2023 |
| `resposta_questionario_estudante_35` | `QE_I35` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As metodologias de ensino utilizadas no curso desafiaram você a se posicionar mais criticamente diante do conhecimento. Em 2010: Os conteúdos trabalhados pela maioria dos professores são coerentes com os que foram apresentados nos respectivos planos de ensino? | — | 2010 a 2023 |
| `resposta_questionario_estudante_36` | `QE_I36` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os estudantes participaram de avaliações periódicas das condições de formação (disciplinas, atuação dos professores, infraestrutura). Em 2010: Os professores solicitam em suas disciplinas a realização de atividades de pesquisa? | — | 2010 a 2023 |
| `resposta_questionario_estudante_37` | `QE_I37` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: O Ambiente Virtual de Aprendizagem - AVA (Moodle, Google Classroom, etc.) apresentou materiais, recursos e tecnologias apropriados para o desenvolvimento das disciplinas. Em 2010: Os professores indicam como material de estudo a utilização de livros-texto ? | — | 2010 a 2023 |
| `resposta_questionario_estudante_38` | `QE_I38` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: O curso proporcionou condições de acesso adequado às bibliografias indicadas nas disciplinas, de forma física ou virtual. Em 2010: Os professores indicam como material de estudo a utilização de artigos de periódicos especializados (artigos científicos)? | — | 2010 a 2023 |
| `resposta_questionario_estudante_39` | `QE_I39` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As salas de aula apresentaram tamanho, mobiliário e recursos tecnológicos adequados. Em 2010: Os professores indicam a utilização em suas disciplinas materiais elaborados por eles? | — | 2010 a 2023 |
| `resposta_questionario_estudante_40` | `QE_I40` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: As condições de infraestrutura dos polos foram adequadas para os encontros presenciais (não se aplica para cursos presenciais). Em 2010: As disciplinas do curso exigem domínio de língua estrangeira? | — | 2010 a 2023 |
| `resposta_questionario_estudante_41` | `QE_I41` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Durante o curso, utilizei o polo de apoio presencial para atividades além da realização de provas (não se aplica para cursos presenciais). Em 2010: Os professores têm disponibilidade para atendimento fora do período de aula? | — | 2010 a 2023 |
| `resposta_questionario_estudante_42` | `QE_I42` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Os ambientes e equipamentos destinados às aulas práticas foram adequados ao curso e à quantidade de estudantes. Em 2010: Os professores demonstram domínio do conteúdo das disciplinas? | — | 2010 a 2023 |
| `resposta_questionario_estudante_43` | `QE_I43` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Em uma escala de 0 a 10, o quanto você recomendaria o seu curso para um amigo ou colega? Em 2010: O curso contextualiza o conhecimento da área (teorias, procedimentos, técnicas, instrumentos, etc.) com os temas gerais e situações do cotidiano da realidade brasileira? | — | 2010 a 2023 |
| `resposta_questionario_estudante_44` | `QE_I44` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2025: Em uma escala de 0 a 10, o quanto você recomendaria a sua Instituição de Educação Superior para um amigo ou colega? Em 2010: Como você avalia o currículo do seu curso em relação à integração entre os conteúdos das diferentes disciplinas? | — | 2010 a 2023 |
| `resposta_questionario_estudante_45` | `QE_I45` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: O curso ofereceu condições para os estudantes participarem de eventos internos e/ou externos à instituição. Em 2010: Seu curso oferece atividades complementares? | — | 2010 a 2023 |
| `resposta_questionario_estudante_46` | `QE_I46` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: A instituição ofereceu oportunidades para os estudantes atuarem como representantes em órgãos colegiados. Em 2010: Você participou de programas de iniciação científica? Como foi a contribuição para a sua formação? | — | 2010 a 2023 |
| `resposta_questionario_estudante_47` | `QE_I47` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: O curso favoreceu a articulação do conhecimento teórico com atividades práticas. Em 2010: Você participou de programas de monitoria? Como foi a contribuição para a sua formação? | — | 2010 a 2023 |
| `resposta_questionario_estudante_48` | `QE_I48` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: As atividades práticas foram suficientes para relacionar os conteúdos do curso com a prática, contribuindo para sua formação profissional. Em 2010: Você participou de programas de extensão? Como foi a contribuição para a sua formação? | — | 2010 a 2023 |
| `resposta_questionario_estudante_49` | `QE_I49` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: O curso propiciou acesso a conhecimentos atualizados e/ou contemporâneos em sua área de formação. Em 2010: Sua IES apoia financeiramente a participação dos estudantes em eventos (congressos, encontros, seminários, visitas técnicas etc.)? | — | 2010 a 2023 |
| `resposta_questionario_estudante_50` | `QE_I50` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: O estágio supervisionado proporcionou experiências diversificadas para a sua formação. Em 2010: Como você avalia o nível de exigência do curso? | — | 2010 a 2023 |
| `resposta_questionario_estudante_51` | `QE_I51` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: As atividades realizadas durante seu trabalho de conclusão de curso contribuíram para qualificar sua formação profissional. Em 2010: Você considera que seu curso contribui para a aquisição de cultura geral? | — | 2010 a 2023 |
| `resposta_questionario_estudante_52` | `QE_I52` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Foram oferecidas oportunidades para os estudantes realizarem intercâmbios e/ou estágios no país. Em 2010: Você considera que seu curso contribui para a aquisição de formação teórica na área? | — | 2010 a 2023 |
| `resposta_questionario_estudante_53` | `QE_I53` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Foram oferecidas oportunidades para os estudantes realizarem intercâmbios e/ou estágios fora do país. Em 2010: Você considera que seu curso contribui na preparação para o exercício profissional? | — | 2010 a 2023 |
| `resposta_questionario_estudante_54` | `QE_I54` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Os estudantes participaram de avaliações periódicas do curso (disciplinas, atuação dos professores, infraestrutura). Em 2010: Como você avalia a contribuição do curso para a sua formação? | — | 2010 a 2023 |
| `resposta_questionario_estudante_55` | `QE_I55` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: As avaliações de aprendizagem realizadas durante o curso foram compatíveis com os conteúdos ou temas trabalhados pelos professores. Em 2013: Os professores apresentaram disponibilidade para atender os estudantes. | — | 2013 a 2023 |
| `resposta_questionario_estudante_56` | `QE_I56` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Os professores apresentaram disponibilidade para atender os estudantes fora do horário das aulas. Em 2013: Os professores demonstraram domínio do conteúdo das disciplinas que ministraram. | — | 2013 a 2023 |
| `resposta_questionario_estudante_57` | `QE_I57` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Os professores demonstraram domínio dos conteúdos abordados nas disciplinas. Em 2013: Os professores utilizaram tecnologias de informação e comunicação (TICs) no processo de ensino‐aprendizagem. | — | 2013 a 2023 |
| `resposta_questionario_estudante_58` | `QE_I58` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Os professores utilizaram tecnologias da informação e comunicação (TIC's) como estratégia de ensino (projetor, multimídia, laboratório de informática, ambiente virtual… Em 2013: A instituição dispôs de quantidade suficiente de funcionários para o apoio administrativo e acadêmico. | — | 2013 a 2023 |
| `resposta_questionario_estudante_59` | `QE_I59` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: A instituição dispôs de quantidade suficiente de funcionários para o apoio administrativo e acadêmico. Em 2013: O curso disponibilizou monitores ou tutores para auxiliar os estudantes. | — | 2013 a 2023 |
| `resposta_questionario_estudante_60` | `QE_I60` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: O curso disponibilizou monitores ou tutores para auxiliar os estudantes. Em 2013: As condições de infraestrutura das salas de aula foram adequadas. | — | 2013 a 2023 |
| `resposta_questionario_estudante_61` | `QE_I61` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: As condições de infraestrutura das salas de aula foram adequadas. Em 2013: Os equipamentos e materiais disponíveis para as aulas práticas foram adequados para a quantidade de estudantes. | — | 2013 a 2023 |
| `resposta_questionario_estudante_62` | `QE_I62` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Os equipamentos e materiais disponíveis para as aulas práticas foram adequados para a quantidade de estudantes. Em 2013: Os ambientes e equipamentos destinados às aulas práticas foram adequados ao curso. | — | 2013 a 2023 |
| `resposta_questionario_estudante_63` | `QE_I63` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: Os ambientes e equipamentos destinados às aulas práticas foram adequados ao curso. Em 2013: A biblioteca dispôs das referências bibliográficas que os estudantes necessitaram. | — | 2013 a 2023 |
| `resposta_questionario_estudante_64` | `QE_I64` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: A biblioteca dispôs das referências bibliográficas que os estudantes necessitaram. Em 2013: A instituição contou com biblioteca virtual ou conferiu acesso a obras disponíveis em acervos virtuais. | — | 2013 a 2023 |
| `resposta_questionario_estudante_65` | `QE_I65` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: A instituição contou com biblioteca virtual ou conferiu acesso a obras disponíveis em acervos virtuais. Em 2013: O ambiente acadêmico favoreceu a reflexão e convivência social de forma a promover um clima de respeito à diversidade. | — | 2013 a 2023 |
| `resposta_questionario_estudante_66` | `QE_I66` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: As atividades acadêmicas desenvolvidas dentro e fora da sala de aula possibilitaram reflexão, convivência e respeito à diversidade. Em 2013: A instituição contou com espaços de cultura, de lazer, de convívio e interação social. | — | 2013 a 2023 |
| `resposta_questionario_estudante_67` | `QE_I67` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2023: A instituição promoveu atividades de cultura, de lazer e de interação social. Em 2013: A instituição dispôs de refeitório, cantina e banheiros em condições adequadas que atenderam as necessidades dos seus usuários. | — | 2013 a 2023 |
| `resposta_questionario_estudante_68` | `QE_I68` | texto | Item do questionário; as alternativas de resposta mudam entre as edições (aqui, 2023): A instituição dispôs de refeitório, cantina e banheiros em condições adequadas que atenderam as necessidades dos seus usuários. (1 = Discordo totalmente). | — | 2014 a 2023 |
| `resposta_questionario_estudante_69` | `QE_I69` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: Com o início da pandemia sua instituição passou rapidamente a ofertar aulas não presenciais. Em 2014: Você pretende exercer o magistério após o término do curso? | — | 2014 a 2021 |
| `resposta_questionario_estudante_70` | `QE_I70` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: Sua instituição ofereceu suporte para os estudantes superarem dificuldades tecnológicas de acesso às atividades não presenciais. Em 2014: Qual a principal razão para você ter escolhido a Licenciatura? | — | 2014 a 2021 |
| `resposta_questionario_estudante_71` | `QE_I71` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: As referências bibliográficas (livros, artigos, textos) necessárias às aulas continuaram acessíveis após o início da pandemia. Em 2014: Você já tem experiência profissional no magistério, qual a forma de contrato? Assinale a alternativa mais relevante para você. | — | 2014 a 2021 |
| `resposta_questionario_estudante_72` | `QE_I72` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: As atividades de pesquisa e/ou extensão que você participava antes do início da pandemia continuaram sendo ofertadas. Em 2014: Se você tem experiência no magistério, em qual etapa/modalidade atuou? Assinale a alternativa mais relevante para você. | — | 2014 a 2021 |
| `resposta_questionario_estudante_73` | `QE_I73` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: As atividades de estágio supervisionado puderam ser realizadas ao longo da pandemia Em 2014: Em que instituição você realizou seu estágio curricular obrigatório? Assinale a alternativa mais relevante para você. | — | 2014 a 2021 |
| `resposta_questionario_estudante_74` | `QE_I74` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: Os professores demonstraram domínio dos recursos tecnológicos que passaram a ser utilizados nas aulas não presenciais. Em 2014: Em qual turno você realizou o estágio curricular obrigatório? | — | 2014 a 2021 |
| `resposta_questionario_estudante_75` | `QE_I75` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: A didática dos seus professores foi adequada para as aulas não presenciais. Em 2014: Em qual etapa/modalidade de ensino você realizou seu estágio curricular obrigatório? Assinale a alternativa mais relevante para você. | — | 2014 a 2021 |
| `resposta_questionario_estudante_76` | `QE_I76` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: Os recursos tecnológicos e o acesso à internet que você possuía no início da pandemia eram adequados para acompanhar as aulas não presenciais. Em 2014: Quantas horas de estágio curricular obrigatório você integralizou? | — | 2014 a 2021 |
| `resposta_questionario_estudante_77` | `QE_I77` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: Durante a pandemia, você desenvolveu a capacidade de aprender por meio do ensino não presencial. Em 2014: Onde você pretende atuar daqui a cinco anos? | — | 2014 a 2021 |
| `resposta_questionario_estudante_78` | `QE_I78` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: A implementação de aulas não presenciais e uso de tecnologias digitais decorrentes da pandemia prejudicaram seu processo formativo. Em 2014: A fundamentação teórica oferecida no curso de Licenciatura foi suficiente para sua compreensão sobre a educação escolar e sua preparação para o exercício da docência? | — | 2014 a 2021 |
| `resposta_questionario_estudante_79` | `QE_I79` | texto | Item do questionário cujo enunciado muda entre as edições. Em 2022: As dificuldades geradas pela pandemia para a continuidade dos estudos levaram você a pensar em trancar ou desistir do curso. Em 2014: Você vivenciou, durante o curso de graduação, experiências pedagógicas que gostaria de proporcionar aos seus futuros alunos? | — | 2014 a 2021 |
| `resposta_questionario_estudante_80` | `QE_I80` | texto | No decorrer do estágio curricular obrigatório, você teve suficiente orientação e supervisão de professores do seu curso? (A = Sim, durante todo o tempo; B = Sim, em grande parte do tempo; C = Apenas em algumas disciplinas/situações; D = Não). | — | 2014 a 2021 |
| `resposta_questionario_estudante_81` | `QE_I81` | texto | No decorrer do estágio curricular obrigatório, você teve adequado acompanhamento de um ou mais professores da instituição em que estagiou? (A = Sim, durante todo o tempo; B = Sim, em grande parte do tempo; C = Apenas em algumas disciplinas/situações; D = Não). | — | 2014 a 2021 |
| `resposta_questionario_estudante_82` | `QE_I82` | texto | Com o início da pandemia sua instituição passou rapidamente a ofertar aulas não presenciais. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_83` | `QE_I83` | texto | Sua instituição ofereceu suporte para os estudantes superarem dificuldades tecnológicas de acesso às atividades não presenciais. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_84` | `QE_I84` | texto | As referências bibliográficas (livros, artigos, textos) necessárias às aulas continuaram acessíveis após o início da pandemia. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_85` | `QE_I85` | texto | As atividades de pesquisa e/ou extensão que você participava antes do início da pandemia continuaram sendo ofertadas. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_86` | `QE_I86` | texto | As atividades de estágio supervisionado puderam ser realizadas ao longo da pandemia (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_87` | `QE_I87` | texto | Os professores demonstraram domínio dos recursos tecnológicos que passaram a ser utilizados nas aulas não presenciais. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_88` | `QE_I88` | texto | A didática dos seus professores foi adequada para as aulas não presenciais. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_89` | `QE_I89` | texto | Os recursos tecnológicos e o acesso à internet que você possuía no início da pandemia eram adequados para acompanhar as aulas não presenciais. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_90` | `QE_I90` | texto | Durante a pandemia, você desenvolveu a capacidade de aprender por meio do ensino não presencial. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_91` | `QE_I91` | texto | A implementação de aulas não presenciais e uso de tecnologias digitais decorrentes da pandemia prejudicaram seu processo formativo. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_92` | `QE_I92` | texto | As dificuldades geradas pela pandemia para a continuidade dos estudos levaram você a pensar em trancar ou desistir do curso. (1 = Discordo totalmente; 2 = Discordo; 3 = Discordo parcialmente; 4 = Concordo parcialmente; 5 = Concordo; 6 = Concordo totalmente; 7 = Não se aplica; 8 = Não sei responder). | — | 2021 |
| `resposta_questionario_estudante_93` | `QE_I93` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Extensão. | — | 2004 |
| `resposta_questionario_estudante_94` | `QE_I94` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Monitoria. | — | 2004 |
| `resposta_questionario_estudante_95` | `QE_I95` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Seu curso apoia a participação dos estudantes em eventos de caráter científico (congressos, encontros, seminários etc.)? | — | 2004 |
| `resposta_questionario_estudante_96` | `QE_I96` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Como você avalia o nível de exigência do curso? | — | 2004 |
| `resposta_questionario_estudante_97` | `QE_I97` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Qual você considera a principal contribuição do curso? | — | 2004 |
| `resposta_questionario_estudante_98` | `QE_I98` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Como você avalia a contribuição do curso para sua formação? | — | 2004 |
| `resposta_questionario_estudante_99` | `QE_I99` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Atuação ética, com responsabilidade social, para a construção de uma sociedade includente e solidária. | — | 2004 |
| `resposta_questionario_estudante_100` | `QE_I100` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Organização, expressão e comunicação do pensamento. | — | 2004 |
| `resposta_questionario_estudante_101` | `QE_I101` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Raciocínio lógico e análise crítica. | — | 2004 |
| `resposta_questionario_estudante_102` | `QE_I102` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Compreensão de processos, tomada de decisão e resolução de problemas no âmbito de sua área de atuação. | — | 2004 |
| `resposta_questionario_estudante_103` | `QE_I103` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Atuação em equipes multi, pluri e interdisciplinares. | — | 2004 |
| `resposta_questionario_estudante_104` | `QE_I104` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Atuação profissional responsável em relação ao meio ambiente. | — | — |
| `resposta_questionario_estudante_105` | `QE_I105` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Observação, interpretação e análise de dados e informações. | — | — |
| `resposta_questionario_estudante_106` | `QE_I106` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Utilização de procedimentos de metodologia científica e de conhecimentos tecnológicos para a prática da profissão. | — | — |
| `resposta_questionario_estudante_107` | `QE_I107` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Utilização de recursos de informática necessários para o exercício profissional. | — | — |
| `resposta_questionario_estudante_108` | `QE_I108` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Assimilação crítica de novos conceitos científicos e de novas tecnologias. | — | — |
| `resposta_questionario_estudante_109` | `QE_I109` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Qual o período em que você está matriculado? | — | — |
| `resposta_questionario_estudante_110` | `QE_I110` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Entre as alternativas a seguir, assinale a que melhor expressa sua perspectiva profissional futura. | — | — |
| `resposta_questionario_estudante_111` | `QE_I111` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Você quer ser professor? | — | — |
| `resposta_questionario_estudante_112` | `QE_I112` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Você já teve experiência no magistério? | — | — |
| `resposta_questionario_estudante_113` | `QE_I113` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Se a sua resposta na questão 112 foi afirmativa, onde você atua / atuou como professor? | — | — |
| `resposta_questionario_estudante_114` | `QE_I114` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): Qual foi a principal razão que levou você a escolher a Licenciatura? Escolha apenas a razão principal. | — | — |
| `resposta_questionario_estudante_115` | `QE_I115` | texto | Item do questionário do estudante nas edições de 2004 a 2009; o enunciado muda entre as edições (aqui, 2008): O seu curso oferece / ofereceu um conjunto de competências que vão facilitar sua tarefa de professor? | — | — |
| `resposta_percepcao_prova_01` | `CO_RS_I1` | texto | 1 - Qual o grau de dificuldade desta prova na parte de Formação Geral? (A = Muito fácil; B = Fácil; C = Médio; D = Difícil; E = Muito difícil; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_02` | `CO_RS_I2` | texto | 2 - Qual o grau de dificuldade desta prova na parte do Componente Específico? (A = Muito fácil; B = Fácil; C = Médio; D = Difícil; E = Muito difícil; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_03` | `CO_RS_I3` | texto | 3 - Considerando a extensão da prova, em relação ao tempo total, você considera que a prova foi: (A = Muito longa; B = Longa; C = Adequada; D = Curta; E = Muito curta; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_04` | `CO_RS_I4` | texto | 4 - Os enunciados das questões da prova na parte de Formação Geral estavam claros e objetivos? (A = Sim, todos; B = Sim, a maioria; C = Apenas cerca da metade; D = Poucos; E = Não, nenhum; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_05` | `CO_RS_I5` | texto | Item do questionário; as alternativas de resposta mudam entre as edições (aqui, 2025): 5 - Os enunciados das questões na parte do Componente Específico estavam claros e objetivos? (A = Sim, todos; B = Sim, a maioria; C = Apenas cerca da metade; D = Poucos se apresentam; E = Não, nenhum; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_06` | `CO_RS_I6` | texto | 6 - As informações/instruções fornecidas para a resolução das questões foram suficientes para resolvê-las? (A = Sim, até excessivas; B = Sim, em todas elas; C = Sim, na maioria delas; D = Sim, somente em algumas; E = Não, em nenhuma delas; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_07` | `CO_RS_I7` | texto | Item do questionário; as alternativas de resposta mudam entre as edições (aqui, 2025): 7 - Você se deparou com alguma dificuldade ao responder à prova. Qual? (A = Desconhecimento do conteúdo; B = Forma diferente de abordagem do conteúdo; C = Espaço insuficiente para responder às questões; D = Falta de motivação para fazer a prova; E = Não tive qualquer tipo de dificuldade para responder à prova; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_08` | `CO_RS_I8` | texto | 8 - Considerando apenas as questões objetivas da prova, você percebeu que: (A = Não estudou ainda a maioria desses conteúdos; B = Estudou alguns desses conteúdos, mas não os aprendeu; C = Estudou a maioria desses conteúdos, mas não os aprendeu; D = Estudou e aprendeu muitos desses conteúdos; E = Estudou e aprendeu todos esses conteúdos; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `resposta_percepcao_prova_09` | `CO_RS_I9` | texto | 9 - Qual foi o tempo gasto por você para concluir a prova? (A = Menos de uma hora; B = Entre uma e duas horas; C = Entre duas e três horas; D = Entre três e quatro horas; E = Quatro horas e não consegui terminar; * = Resposta anulada; . = Sem resposta; Valor em branco= Resposta não válida). | — | 2010 a 2023 |
| `codigo_item` | `CODIGO_ITEM` | texto | Código do item (questão) no mapa de rotação dos itens por caderno (planilha de 2025, uma aba por área de avaliação). | — | 2025 |
| `ordem_item` | `ORDEM_ITEM` | inteiro | Ordem do item na sequência de referência do mapa de rotação, de 1 a 75. | — | 2025 |
| `posicao_item_caderno_01` | `01` | texto | Posição do item no caderno 1 da área (últimos dois dígitos de `codigo_caderno`: 01), no mapa de rotação; `-` quando o item não consta do caderno. | — | — |
| `posicao_item_caderno_02` | `02` | texto | Posição do item no caderno 2 da área (últimos dois dígitos de `codigo_caderno`: 02), no mapa de rotação; `-` quando o item não consta do caderno. | — | — |
| `posicao_item_caderno_03` | `03` | texto | Posição do item no caderno 3 da área (últimos dois dígitos de `codigo_caderno`: 03), no mapa de rotação; `-` quando o item não consta do caderno. | — | — |
| `posicao_item_caderno_04` | `04` | texto | Posição do item no caderno 4 da área (últimos dois dígitos de `codigo_caderno`: 04), no mapa de rotação; `-` quando o item não consta do caderno. | — | — |
| `posicao_item_caderno_05` | `05` | texto | Posição do item no caderno 5 da área (últimos dois dígitos de `codigo_caderno`: 05), no mapa de rotação; `-` quando o item não consta do caderno. | — | — |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- **Todas as colunas em todos os arquivos.** Cada Parquet do dataset tem as 241 colunas do contrato, na mesma ordem e com os mesmos tipos; a variável que a edição ou o arquivo não traz fica nula. As contagens por arquivo da seção *Conteúdo* são das colunas que a fonte traz.
- Dataset `inep/enade`, particionado por `ano`; um Parquet por `.txt` de `DADOS`, no padrão `enade-microdados_<ano>__microdados<ano>_arq<N>.parquet`. Não há arquivo único por edição, e os `arqN` não são intercambiáveis entre edições: consulte a tabela de conteúdo.
- Tipos por coluna (contrato de colunas): códigos, identificadores, vetores e respostas do questionário são texto (`string`); idade, anos, contagens de itens (`quantidade_itens_*`), `quantidade_acertos`, `ordem_item` e `ano_realizacao` são inteiros (`int32`); os indicadores 0/1 de turno (`cursa_turno_*`) são lógicos (`bool`); todas as notas (`nota_*`) e o `peso_amostra` são `float64`, em todas as edições, de modo que a mesma coluna tem o mesmo tipo em 2010 e em 2025. O decimal vem com ponto até 2023 e com vírgula em 2025: `nota_bruta_geral` declara as duas grafias, e `nota_prova_objetiva` e `nota_questao_discursiva`, que só existem em 2025, declaram a vírgula. Campo vazio, `NA` e `.` viram nulo nas colunas numéricas; o valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão do arquivo. Colunas de texto que a fonte preenche com espaços (presença, situação das questões, respostas do questionário) saem sem os espaços das pontas. A planilha do mapa de rotação (2025) traz `codigo_item` (texto), `ordem_item` (inteiro) e `posicao_item_caderno_01` a `posicao_item_caderno_05` (texto).
- A coluna `ano` é a partição (a edição, tirada do nome do arquivo); `ano_realizacao` (do dicionário) é o ano dentro do dado, que não existe no mapa de rotação de 2025.
- Campos em branco no `.txt` ficam vazios no Parquet. Onde o manual define o ponto como valor faltante, ele chega como texto (`.`), por exemplo em `resposta_percepcao_prova_01` e, por item, nos vetores `vetor_resposta_formacao_geral` (`........`).

## Cuidados de uso

- **Os arquivos só se juntam pelo curso, nunca pelo estudante.** O Manual (seção 2) diz que cada arquivo está ordenado por variáveis distintas e que a primeira linha de um arquivo não é o mesmo indivíduo da primeira linha de outro. Não use posição de linha nem `ano_realizacao` para casar `arq3` (nota) com `arq5` (sexo) ou `arq8` (cor ou raça). Só se pode agregar por `codigo_curso` (e `ano_realizacao`) e cruzar os agregados.
- **`codigo_curso` repete-se em todas as linhas de um curso.** Em `arq1` há uma linha por estudante com a caracterização do curso repetida; use `DISTINCT` antes de juntar com outro arquivo para não multiplicar linhas.
- **O mesmo nome de coluna muda de pergunta entre edições** (exemplos na seção Variáveis); em 2025 o Questionário do Estudante é outro: `resposta_questionario_estudante_01` a `resposta_questionario_estudante_17` são as perguntas de perfil novas e `resposta_questionario_estudante_18` a `resposta_questionario_estudante_42`, a avaliação do processo formativo em escala de 1 a 6 (7 = não sei responder; 8 = não se aplica). `resposta_questionario_estudante_43` e `resposta_questionario_estudante_44` são notas de 0 a 10 de recomendação do curso e da instituição. Casar `resposta_questionario_estudante_NN` entre anos só vale depois de comparar os enunciados dos dicionários.
- **A numeração dos arquivos também muda.** No questionário geral a pergunta QE`n` está em `arq<6+n>` em todas as edições, mas o número de perguntas varia (21, 25 ou 26) e os arquivos extras de licenciatura e pandemia aparecem só em algumas, com números de arquivo diferentes.
- **A estrutura de colunas dos arquivos de prova e de turno muda.** `arq2` tem 7 colunas até 2016 (turnos em indicadores) e 5 desde 2017; `arq3` tem 42 colunas em 2010 a 2012, 46 em 2013, 52 de 2014 a 2022, 44 em 2023 e 21 em 2025 (prova no layout do Enade das Licenciaturas, ver Conteúdo).
- **Valores de `codigo_tipo_presenca` e de situação das questões mudam.** Os históricos dos manuais de 2017 e 2019 registram a criação do código 334 (eliminado por participação indevida) nos campos de situação da prova e a padronização, em 2022, das descrições dos tipos de presença; os códigos disponíveis variam por edição (em 2025: 222, 334, 444, 555, 571 e `.`; o 571 é o dispensado pelo Inep em município com poucos inscritos). Nas notas e vetores, filtre por `codigo_tipo_presenca = '555'` (presente com resultado válido) antes de calcular médias.
- **Bacharelados e CST em 2025; licenciaturas à parte.** Este dataset traz só os cursos de bacharelado e tecnologia de 2025; os estudantes de licenciatura estão em `enade-licenciaturas` (e a PND, em `pnd`). Somar os dois pacotes para ter o Enade 2025 completo exige alinhar as colunas das provas, que têm o mesmo layout, e as mesmas colunas de nota (`nota_prova_objetiva`, `nota_questao_discursiva`, `nota_bruta_geral`), `float64` nos dois datasets.
- **Exclusões.** Cursos com apenas um estudante com resultado válido e questionários de cursos com apenas um respondente foram retirados dos microdados (Manual 2021 e 2023); os números por curso podem ser menores que os da divulgação oficial. Inscrições indevidas atestadas pelas IES também ficam fora.
- **Formato numérico: as notas são `float64`, com ponto ou vírgula na fonte.** De 2010 a 2023 a nota usa ponto decimal (`10.7`), embora o dicionário de 2010 a 2012 mostre a faixa com vírgula; nos arquivos de 2025 as notas (`nota_prova_objetiva`, `nota_questao_discursiva`, `nota_bruta_geral`) vêm com vírgula (`10,287`). O lake grava as notas como `float64` em todas as edições, então `avg(nota_bruta_geral)` e a união das edições funcionam sem conversão. As notas vão de 0 a 100 no dicionário (a discursiva de 2025, `nota_questao_discursiva`, de 0 a 20); vetores como `vetor_acerto_formacao_geral` são texto e podem começar com dígitos, não os converta.
- **Anonimização.** Não há código nem nome do estudante. Mesmo assim sexo, idade, cor ou raça e renda aparecem em arquivos por estudante; use só agregados e respeite a regra de cursos com poucos respondentes.
- **O pacote de 2022 é RAR.** É o único do catálogo; o conversor o lê, mas sem manual do usuário na pasta `LEIA-ME`.
- **Edições de 2004 a 2009: contrato conferido só em amostra.** O contrato de colunas declara também as colunas dessas edições (coluna *Período* da tabela *Variáveis*; por exemplo, `peso_amostra`, `codigo_tipo_inscricao` e as questões discursivas 4 a 18 do componente específico), conferidas na conversão de ensaio da edição de 2004; o texto desta página descreve sobretudo 2010 em diante, e o layout dos arquivos e do questionário dessas edições não foi conferido item a item. O Manual diz que o exame é censitário desde 2010 e que só concluintes fazem a prova desde 2011, de modo que a edição de 2010 já é anterior a essa regra e as séries não são comparáveis sem cuidado.

## Exemplos

Número de estudantes e média da nota geral por tipo de presença na edição 2019 (`arq3`; `nota_bruta_geral` já é número):

```python
import duckdb

duckdb.sql("""
    SELECT codigo_tipo_presenca, count(*) AS estudantes,
           round(avg(nota_bruta_geral), 1) AS media_nt_ger
    FROM read_parquet('lake/inep/enade/ano=2019/*arq3.parquet')
    GROUP BY ALL
    ORDER BY codigo_tipo_presenca
""").show()
```

Nota média por categoria administrativa da IES juntando por curso (agrega `arq3` por `codigo_curso` e junta com a caracterização do curso de `arq1`):

```python
import duckdb

duckdb.sql("""
    WITH nota AS (
        SELECT codigo_curso, avg(nota_bruta_geral) AS media_nt_ger
        FROM read_parquet('lake/inep/enade/ano=2019/*arq3.parquet')
        WHERE codigo_tipo_presenca = '555'
        GROUP BY codigo_curso
    ), curso AS (
        SELECT DISTINCT codigo_curso, codigo_categoria_administrativa
        FROM read_parquet('lake/inep/enade/ano=2019/*arq1.parquet')
    )
    SELECT c.codigo_categoria_administrativa, count(*) AS cursos, round(avg(n.media_nt_ger), 1) AS media
    FROM nota n JOIN curso c USING (codigo_curso)
    GROUP BY ALL
    ORDER BY 1
""").show()
```

## Referências

- Microdados do Enade: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade
- Manual do usuário, questionário do estudante e dicionário de arquivos e de variáveis, dentro de cada pacote em https://download.inep.gov.br/microdados/
