---
dataset:
  id: ana
  fonte: inep
  titulo: ANA — Avaliação Nacional da Alfabetização
  resumo: 'Microdados da Avaliação Nacional da Alfabetização (ANA) de 2014 e 2016: proficiência e respostas dos alunos do 3º ano do ensino fundamental, resultados por escola e parâmetros dos itens.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/ana
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'sem periodicidade regular: duas edições com microdados (2014 e 2016)'
  cobertura:
    inicio: '2014'
    fim: '2016'
  unidade: um aluno do 3º ano do ensino fundamental (arquivo `ts_aluno`); uma escola (arquivo `ts_escola`); um item de prova com seus parâmetros (arquivo `ts_item`)
  granularidade:
    espacial: aluno e escola, com região, UF e área (capital ou interior); os códigos de escola e de município são máscaras (códigos fictícios iniciados em 6)
    temporal: ano da edição
  formato_bruto: ZIP por edição com as pastas DADOS (três CSV com ponto e vírgula), DICIONÁRIO (xlsx e ods), INPUTS (SAS, SPSS e R), LEIA-ME e PLANILHAS DE RESULTADOS; o ZIP de 2014 traz também relatórios técnicos em PDF
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 135
  unidades_de_medida:
    proficiencia_leitura_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    desvio_padrao_proficiencia_leitura_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    proficiencia_escrita_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    desvio_padrao_proficiencia_escrita_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    proficiencia_matematica_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    desvio_padrao_proficiencia_matematica_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    erro_padrao_proficiencia_leitura_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    erro_padrao_proficiencia_escrita_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    erro_padrao_proficiencia_matematica_escala_ana: pontos na escala única da ANA (média 500 e desvio 100)
    proficiencia_leitura: escala única da ANA com média 0 e desvio 1 na população de referência
    desvio_padrao_proficiencia_leitura: escala única da ANA com média 0 e desvio 1 na população de referência
    proficiencia_escrita: escala única da ANA com média 0 e desvio 1 na população de referência
    desvio_padrao_proficiencia_escrita: escala única da ANA com média 0 e desvio 1 na população de referência
    proficiencia_matematica: escala única da ANA com média 0 e desvio 1 na população de referência
    desvio_padrao_proficiencia_matematica: escala única da ANA com média 0 e desvio 1 na população de referência
    erro_padrao_proficiencia_leitura: escala única da ANA com média 0 e desvio 1 na população de referência
    erro_padrao_proficiencia_escrita: escala única da ANA com média 0 e desvio 1 na população de referência
    erro_padrao_proficiencia_matematica: escala única da ANA com média 0 e desvio 1 na população de referência
    media_leitura: pontos na escala da ANA
    media_escrita: pontos na escala da ANA
    media_matematica: pontos na escala da ANA
    indicador_adequacao_formacao_docente: percentual
    percentual_participacao_lingua_portuguesa: percentual
    percentual_estudantes_nivel_1_leitura: percentual
    percentual_estudantes_nivel_2_leitura: percentual
    percentual_estudantes_nivel_3_leitura: percentual
    percentual_estudantes_nivel_4_leitura: percentual
    percentual_estudantes_escolas_similares_nivel_1_leitura: percentual
    percentual_estudantes_escolas_similares_nivel_2_leitura: percentual
    percentual_estudantes_escolas_similares_nivel_3_leitura: percentual
    percentual_estudantes_escolas_similares_nivel_4_leitura: percentual
    percentual_estudantes_nivel_1_escrita: percentual
    percentual_estudantes_nivel_2_escrita: percentual
    percentual_estudantes_nivel_3_escrita: percentual
    percentual_estudantes_nivel_4_escrita: percentual
    percentual_estudantes_nivel_5_escrita: percentual
    percentual_estudantes_escolas_similares_nivel_1_escrita: percentual
    percentual_estudantes_escolas_similares_nivel_2_escrita: percentual
    percentual_estudantes_escolas_similares_nivel_3_escrita: percentual
    percentual_estudantes_escolas_similares_nivel_4_escrita: percentual
    percentual_estudantes_escolas_similares_nivel_5_escrita: percentual
    percentual_participacao_matematica: percentual
    percentual_estudantes_nivel_1_matematica: percentual
    percentual_estudantes_nivel_2_matematica: percentual
    percentual_estudantes_nivel_3_matematica: percentual
    percentual_estudantes_nivel_4_matematica: percentual
    percentual_estudantes_escolas_similares_nivel_1_matematica: percentual
    percentual_estudantes_escolas_similares_nivel_2_matematica: percentual
    percentual_estudantes_escolas_similares_nivel_3_matematica: percentual
    percentual_estudantes_escolas_similares_nivel_4_matematica: percentual
    quantidade_matriculados_censo: alunos
    quantidade_presentes_lingua_portuguesa: alunos
    quantidade_validos_lingua_portuguesa: alunos
    quantidade_presentes_matematica: alunos
    quantidade_validos_matematica: alunos
    parametro_discriminacao: 'parâmetro do item na Teoria de Resposta ao Item (a: discriminação, b: dificuldade, c: acerto ao acaso)'
    parametro_dificuldade: 'parâmetro do item na Teoria de Resposta ao Item (a: discriminação, b: dificuldade, c: acerto ao acaso)'
    parametro_acerto_acaso: 'parâmetro do item na Teoria de Resposta ao Item (a: discriminação, b: dificuldade, c: acerto ao acaso)'
  dados_pessoais:
  - coluna: codigo_aluno
    categoria: código do aluno na ANA (identificador de estudante; sem nome ou CPF)
  - coluna: sala_separada_lingua_portuguesa
    categoria: atendimento em sala exclusiva para aluno com necessidade especial
  - coluna: sala_separada_matematica
    categoria: atendimento em sala exclusiva para aluno com necessidade especial
  - coluna: recurso_escola_auxilio_leitura
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_auxilio_transcricao
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_interprete_libras
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_guia_interprete
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_nenhum
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_aparelho_cd
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_aparelho_dvd
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_computador
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_maquina_escrever_perkins
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_monitor_televisao
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_puncao
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_reglete
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_sorabam
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_escola_software_tela
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_auxilio_leitura
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_auxilio_transcricao
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_interprete_libras
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_leitor_labial
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_guia_interprete
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_nenhum
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_aplicador_extra
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_prova_adaptada_surdos
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_prova_ampliada
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_prova_superampliada
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: recurso_inep_prova_braille
    categoria: recursos de acessibilidade solicitados (indicam necessidade especial do aluno)
  - coluna: respostas_teste_lingua_portuguesa
    categoria: desempenho individual do aluno
  - coluna: respostas_teste_matematica
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_1
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_2
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_3_ortografia
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_3_coesao
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_3_segmentacao
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_3_pontuacao
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_3_progressao_tematica
    categoria: desempenho individual do aluno
  - coluna: conceito_escrita_questao_3_elementos_narrativa
    categoria: desempenho individual do aluno
  - coluna: nivel_proficiencia_leitura
    categoria: desempenho individual do aluno
  - coluna: proficiencia_leitura
    categoria: desempenho individual do aluno
  - coluna: desvio_padrao_proficiencia_leitura
    categoria: desempenho individual do aluno
  - coluna: proficiencia_leitura_escala_ana
    categoria: desempenho individual do aluno
  - coluna: desvio_padrao_proficiencia_leitura_escala_ana
    categoria: desempenho individual do aluno
  - coluna: nivel_proficiencia_escrita
    categoria: desempenho individual do aluno
  - coluna: proficiencia_escrita
    categoria: desempenho individual do aluno
  - coluna: desvio_padrao_proficiencia_escrita
    categoria: desempenho individual do aluno
  - coluna: proficiencia_escrita_escala_ana
    categoria: desempenho individual do aluno
  - coluna: desvio_padrao_proficiencia_escrita_escala_ana
    categoria: desempenho individual do aluno
  - coluna: nivel_proficiencia_matematica
    categoria: desempenho individual do aluno
  - coluna: proficiencia_matematica
    categoria: desempenho individual do aluno
  - coluna: desvio_padrao_proficiencia_matematica
    categoria: desempenho individual do aluno
  - coluna: proficiencia_matematica_escala_ana
    categoria: desempenho individual do aluno
  - coluna: desvio_padrao_proficiencia_matematica_escala_ana
    categoria: desempenho individual do aluno
  - coluna: erro_padrao_proficiencia_leitura
    categoria: desempenho individual do aluno
  - coluna: erro_padrao_proficiencia_leitura_escala_ana
    categoria: desempenho individual do aluno
  - coluna: erro_padrao_proficiencia_escrita
    categoria: desempenho individual do aluno
  - coluna: erro_padrao_proficiencia_escrita_escala_ana
    categoria: desempenho individual do aluno
  - coluna: erro_padrao_proficiencia_matematica
    categoria: desempenho individual do aluno
  - coluna: erro_padrao_proficiencia_matematica_escala_ana
    categoria: desempenho individual do aluno
  eras:
  - desde: '2016'
    mudanca: TS_ALUNO separa leitura e escrita de língua portuguesa (cadernos e pesos próprios) e traz situação de presença, sala separada e recursos de acessibilidade; "desvio padrão" da proficiência passa a "erro padrão"; os códigos de CO_QUESITO mudam (9 a 14 em 2014; 16 a 21 em 2016); TS_ITEM ganha IN_ITEM_ADAPTADO e TP_ADAPTACAO
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# ANA — Avaliação Nacional da Alfabetização

## Resumo

Microdados da Avaliação Nacional da Alfabetização (ANA), aplicada pelo Inep ao final do ciclo de alfabetização (3º ano do ensino fundamental) das escolas públicas com ao menos 10 estudantes matriculados. A ANA mede leitura e escrita em língua portuguesa e matemática. Cada edição traz três arquivos: alunos (respostas, conceitos de escrita e proficiência), escolas (médias, distribuição por nível de proficiência e indicadores contextuais) e itens (gabarito, descritor e parâmetros da Teoria de Resposta ao Item). O lake cobre as duas edições com microdados publicadas (2014 e 2016); o piloto de 2013 não tem microdados na página oficial.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/ana` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/ana |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | sem periodicidade regular: duas edições com microdados (2014 e 2016) |
| Cobertura | 2014 a 2016 |
| Unidade (uma linha) | um aluno do 3º ano do ensino fundamental (arquivo `ts_aluno`); uma escola (arquivo `ts_escola`); um item de prova com seus parâmetros (arquivo `ts_item`) |
| Granularidade | espacial: aluno e escola, com região, UF e área (capital ou interior); os códigos de escola e de município são máscaras (códigos fictícios iniciados em 6); temporal: ano da edição |
| Formato bruto | ZIP por edição com as pastas DADOS (três CSV com ponto e vírgula), DICIONÁRIO (xlsx e ods), INPUTS (SAS, SPSS e R), LEIA-ME e PLANILHAS DE RESULTADOS; o ZIP de 2014 traz também relatórios técnicos em PDF |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 136 |
| Unidades de medida | `proficiencia_leitura_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `desvio_padrao_proficiencia_leitura_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `proficiencia_escrita_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `desvio_padrao_proficiencia_escrita_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `proficiencia_matematica_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `desvio_padrao_proficiencia_matematica_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `erro_padrao_proficiencia_leitura_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `erro_padrao_proficiencia_escrita_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `erro_padrao_proficiencia_matematica_escala_ana`: pontos na escala única da ANA (média 500 e desvio 100); `proficiencia_leitura`: escala única da ANA com média 0 e desvio 1 na população de referência; `desvio_padrao_proficiencia_leitura`: escala única da ANA com média 0 e desvio 1 na população de referência; `proficiencia_escrita`: escala única da ANA com média 0 e desvio 1 na população de referência; `desvio_padrao_proficiencia_escrita`: escala única da ANA com média 0 e desvio 1 na população de referência; `proficiencia_matematica`: escala única da ANA com média 0 e desvio 1 na população de referência; `desvio_padrao_proficiencia_matematica`: escala única da ANA com média 0 e desvio 1 na população de referência; `erro_padrao_proficiencia_leitura`: escala única da ANA com média 0 e desvio 1 na população de referência; `erro_padrao_proficiencia_escrita`: escala única da ANA com média 0 e desvio 1 na população de referência; `erro_padrao_proficiencia_matematica`: escala única da ANA com média 0 e desvio 1 na população de referência; `media_leitura`: pontos na escala da ANA; `media_escrita`: pontos na escala da ANA; `media_matematica`: pontos na escala da ANA; `indicador_adequacao_formacao_docente`: percentual; `percentual_participacao_lingua_portuguesa`: percentual; `percentual_estudantes_nivel_1_leitura`: percentual; `percentual_estudantes_nivel_2_leitura`: percentual; `percentual_estudantes_nivel_3_leitura`: percentual; `percentual_estudantes_nivel_4_leitura`: percentual; `percentual_estudantes_escolas_similares_nivel_1_leitura`: percentual; `percentual_estudantes_escolas_similares_nivel_2_leitura`: percentual; `percentual_estudantes_escolas_similares_nivel_3_leitura`: percentual; `percentual_estudantes_escolas_similares_nivel_4_leitura`: percentual; `percentual_estudantes_nivel_1_escrita`: percentual; `percentual_estudantes_nivel_2_escrita`: percentual; `percentual_estudantes_nivel_3_escrita`: percentual; `percentual_estudantes_nivel_4_escrita`: percentual; `percentual_estudantes_nivel_5_escrita`: percentual; `percentual_estudantes_escolas_similares_nivel_1_escrita`: percentual; `percentual_estudantes_escolas_similares_nivel_2_escrita`: percentual; `percentual_estudantes_escolas_similares_nivel_3_escrita`: percentual; `percentual_estudantes_escolas_similares_nivel_4_escrita`: percentual; `percentual_estudantes_escolas_similares_nivel_5_escrita`: percentual; `percentual_participacao_matematica`: percentual; `percentual_estudantes_nivel_1_matematica`: percentual; `percentual_estudantes_nivel_2_matematica`: percentual; `percentual_estudantes_nivel_3_matematica`: percentual; `percentual_estudantes_nivel_4_matematica`: percentual; `percentual_estudantes_escolas_similares_nivel_1_matematica`: percentual; `percentual_estudantes_escolas_similares_nivel_2_matematica`: percentual; `percentual_estudantes_escolas_similares_nivel_3_matematica`: percentual; `percentual_estudantes_escolas_similares_nivel_4_matematica`: percentual; `quantidade_matriculados_censo`: alunos; `quantidade_presentes_lingua_portuguesa`: alunos; `quantidade_validos_lingua_portuguesa`: alunos; `quantidade_presentes_matematica`: alunos; `quantidade_validos_matematica`: alunos; `parametro_discriminacao`: parâmetro do item na Teoria de Resposta ao Item (a: discriminação, b: dificuldade, c: acerto ao acaso); `parametro_dificuldade`: parâmetro do item na Teoria de Resposta ao Item (a: discriminação, b: dificuldade, c: acerto ao acaso); `parametro_acerto_acaso`: parâmetro do item na Teoria de Resposta ao Item (a: discriminação, b: dificuldade, c: acerto ao acaso) |
| Dados pessoais | `codigo_aluno` (código do aluno na ANA (identificador de estudante; sem nome ou CPF)); `sala_separada_lingua_portuguesa` (atendimento em sala exclusiva para aluno com necessidade especial); `sala_separada_matematica` (atendimento em sala exclusiva para aluno com necessidade especial); `recurso_escola_auxilio_leitura` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_auxilio_transcricao` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_interprete_libras` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_guia_interprete` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_nenhum` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_aparelho_cd` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_aparelho_dvd` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_computador` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_maquina_escrever_perkins` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_monitor_televisao` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_puncao` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_reglete` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_sorabam` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_escola_software_tela` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_auxilio_leitura` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_auxilio_transcricao` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_interprete_libras` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_leitor_labial` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_guia_interprete` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_nenhum` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_aplicador_extra` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_prova_adaptada_surdos` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_prova_ampliada` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_prova_superampliada` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `recurso_inep_prova_braille` (recursos de acessibilidade solicitados (indicam necessidade especial do aluno)); `respostas_teste_lingua_portuguesa` (desempenho individual do aluno); `respostas_teste_matematica` (desempenho individual do aluno); `conceito_escrita_questao_1` (desempenho individual do aluno); `conceito_escrita_questao_2` (desempenho individual do aluno); `conceito_escrita_questao_3_ortografia` (desempenho individual do aluno); `conceito_escrita_questao_3_coesao` (desempenho individual do aluno); `conceito_escrita_questao_3_segmentacao` (desempenho individual do aluno); `conceito_escrita_questao_3_pontuacao` (desempenho individual do aluno); `conceito_escrita_questao_3_progressao_tematica` (desempenho individual do aluno); `conceito_escrita_questao_3_elementos_narrativa` (desempenho individual do aluno); `nivel_proficiencia_leitura` (desempenho individual do aluno); `proficiencia_leitura` (desempenho individual do aluno); `desvio_padrao_proficiencia_leitura` (desempenho individual do aluno); `proficiencia_leitura_escala_ana` (desempenho individual do aluno); `desvio_padrao_proficiencia_leitura_escala_ana` (desempenho individual do aluno); `nivel_proficiencia_escrita` (desempenho individual do aluno); `proficiencia_escrita` (desempenho individual do aluno); `desvio_padrao_proficiencia_escrita` (desempenho individual do aluno); `proficiencia_escrita_escala_ana` (desempenho individual do aluno); `desvio_padrao_proficiencia_escrita_escala_ana` (desempenho individual do aluno); `nivel_proficiencia_matematica` (desempenho individual do aluno); `proficiencia_matematica` (desempenho individual do aluno); `desvio_padrao_proficiencia_matematica` (desempenho individual do aluno); `proficiencia_matematica_escala_ana` (desempenho individual do aluno); `desvio_padrao_proficiencia_matematica_escala_ana` (desempenho individual do aluno); `erro_padrao_proficiencia_leitura` (desempenho individual do aluno); `erro_padrao_proficiencia_leitura_escala_ana` (desempenho individual do aluno); `erro_padrao_proficiencia_escrita` (desempenho individual do aluno); `erro_padrao_proficiencia_escrita_escala_ana` (desempenho individual do aluno); `erro_padrao_proficiencia_matematica` (desempenho individual do aluno); `erro_padrao_proficiencia_matematica_escala_ana` (desempenho individual do aluno) |
| Eras | 2016: TS_ALUNO separa leitura e escrita de língua portuguesa (cadernos e pesos próprios) e traz situação de presença, sala separada e recursos de acessibilidade; "desvio padrão" da proficiência passa a "erro padrão"; os códigos de CO_QUESITO mudam (9 a 14 em 2014; 16 a 21 em 2016); TS_ITEM ganha IN_ITEM_ADAPTADO e TP_ADAPTACAO |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/microdados_ana_<ano>.zip` para 2014 e 2016, as duas edições listadas na página oficial dos microdados da ANA (conferido em 2026-11-15).
- A ANA foi criada em 2013 como edição piloto e a segunda edição foi a de 2014 (Leia-me da edição 2014); não há microdados do piloto de 2013 na página oficial.
- Cada ZIP tem as pastas `DADOS`, `DICIONÁRIO`, `INPUTS`, `LEIA-ME` (em 2014, `LEIA-ME E DOCUMENTOS TÉCNICOS`) e `PLANILHAS DE RESULTADOS`. O conversor lê só os CSV de `DADOS`; as planilhas de resultados por município, UF, região e Brasil (xlsx e ods) não viram arquivos do lake.
- Tamanhos descompactados no índice dos ZIP: `TS_ALUNO.csv` com 639 MB em 2014 e 804 MB em 2016; `TS_ESCOLA.csv` com 10,5 MB e 10,3 MB; `TS_ITEM.csv` com 14,9 KB e 17,2 KB.
- Os Leia-me das duas edições levam a data de junho de 2023 e já descrevem o modelo de microdados da LGPD (ver Cuidados de uso).

## Conteúdo

- **`ts_aluno`:** uma linha por aluno do 3º ano. Traz localização e escola (com códigos mascarados), indicadores de presença e de preenchimento, caderno de prova, respostas aos testes objetivos (`respostas_teste_lingua_portuguesa`, `respostas_teste_matematica`), conceitos obtidos nas questões de escrita de palavras e de produção textual, pesos de expansão, nível e proficiência em leitura (`lpo`), escrita (`lpd`) e matemática (`mt`). Em 2014 a leitura e a escrita compartilham caderno e peso (`_lp`).
- **`ts_escola`:** uma linha por escola. Traz o nível socioeconômico, a adequação da formação docente, o número de matriculados no Censo Escolar, presentes e válidos, a taxa de participação, a média de cada área e o percentual de alunos em cada nível de proficiência, inclusive o do "Perfil de Escola Similar" (`esc_sim_*`).
- **`ts_item`:** uma linha por item e gabarito. Traz disciplina, bloco, posição, código do item, descritor, tipo, modelo de resposta ao item e os parâmetros `parametro_discriminacao`, `parametro_dificuldade` e `parametro_acerto_acaso`. Itens de escrita têm mais de uma linha por item, uma por categoria de resposta (por exemplo, gabaritos `B/A` e `A` com parâmetro `parametro_dificuldade` diferente).
- As notas das áreas têm duas escalas: a proficiência "bruta" (média 0 e desvio 1 na população de referência) e a transformada `_ana` (média 500 e desvio 100). Os níveis de proficiência de leitura e matemática vão de 1 a 4 e os de escrita, de 1 a 5.
- A ANA é censitária para o público-alvo: estudantes do 3º ano de escolas públicas com ao menos 10 matriculados (Censo Escolar até o fim de julho de cada edição).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2014 | `ts_aluno` (45); `ts_escola` (46); `ts_item` (14) |
| 2016 | `ts_aluno` (76); `ts_escola` (46); `ts_item` (16) |

## Variáveis

As descrições e os códigos vêm dos dicionários de variáveis (xlsx) de cada edição; vale a edição mais recente que traz a variável (2016). O tipo de cada coluna no lake vem do contrato de colunas (os dicionários declaram só `Num` ou `Char`).
Os dicionários descrevem `ID_DEPENDENCIA_ADM` em `TS_ESCOLA` (2014 e 2016) e em `TS_ALUNO` (2014), mas os CSV trazem `IN_PUBLICA` (0 = privada, 1 = pública), como o Leia-me diz. A coluna `id_turno` também consta no dicionário de 2014 e não nos dados.
A coluna *Arquivos* indica em quais arquivos do lake a coluna aparece (o nome do arquivo sem o ano).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `ID_EXAME_ANA` | inteiro | Ano da edição da ANA (Avaliação Nacional da Alfabetização); é também a partição `ano` do lake. | — | — |
| `codigo_regiao` | `ID_REGIAO` | texto | Código da Região (1 = Norte; 2 = Nordeste; 3 = Sudeste; 4 = Sul; 5 = Centro-Oeste). Códigos: 1 - Norte. | — | 2014 a 2016 |
| `codigo_uf` | `ID_UF` | texto | Código da Unidade da Federação (código IBGE da UF, de 11 = RO a 53 = DF). Códigos: 11-RO. | — | 2014 a 2016 |
| `codigo_municipio_ibge` | `ID_MUNICIPIO` | texto | Código do Município. | — | 2014 a 2016 |
| `codigo_capital_interior` | `ID_AREA` | texto | Área (1 = capital; 2 = interior). Códigos: 1 - Capital. | — | 2014 a 2016 |
| `codigo_escola` | `ID_ESCOLA` | texto | Código da Escola. | — | 2014 a 2016 |
| `escola_publica` | `IN_PUBLICA` | lógico | Dependência administrativa reduzida a indicador de escola pública (0 = privada; 1 = pública), em lugar da dependência detalhada (Leia-me). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2014 a 2016 |
| `codigo_localizacao` | `ID_LOCALIZACAO` | texto | Localização (1 = urbana; 2 = rural). Códigos: 1 - Urbana. | — | 2014 a 2016 |
| `codigo_turma` | `ID_TURMA` | texto | Código da turma na ANA. | — | 2014 a 2016 |
| `codigo_serie` | `ID_SERIE` | texto | Série (3 = 3º ano do ensino fundamental). Códigos: 3 - 3º ano do Ensino Fundamental. | — | 2014 a 2016 |
| `codigo_aluno` | `ID_ALUNO` | texto | Código do aluno na ANA. | — | 2014 a 2016 |
| `consistente_com_censo_escolar` | `IN_SITUACAO_CENSO` | lógico | Indicador de consistência com o Censo Escolar do ano da edição (0 = não consistente; 1 = consistente). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2014 a 2016 |
| `presente_teste_lingua_portuguesa` | `IN_PRESENCA_LP` | lógico | Indicador de presença no dia dos testes de Língua Portuguesa (Leitura e Escrita) (0 = aluno ausente; 1 = aluno presente). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2014 a 2016 |
| `presente_teste_matematica` | `IN_PRESENCA_MT` | lógico | Indicador de presença no dia dos testes de Matemática (0 = aluno ausente; 1 = aluno presente). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2014 a 2016 |
| `prova_lingua_portuguesa_preenchida` | `IN_PREENCHIMENTO_LP` | lógico | Indicador de preenchimento dos testes de Língua Portuguesa (Leitura e Escrita) (0 = prova não preenchida; 1 = prova preenchida). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2014 a 2016 |
| `prova_matematica_preenchida` | `IN_PREENCHIMENTO_MT` | lógico | Indicador de preenchimento dos testes de Matemática (0 = prova não preenchida; 1 = prova preenchida). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2014 a 2016 |
| `codigo_caderno_prova_lingua_portuguesa` | `CO_CADERNO_PROVA_LP` | texto | Código do Caderno de Provas do Teste de Língua Portuguesa (Leitura e Escrita) (0 = caderno não identificado; 1 a 16 = prova regular; 17 = macrotipo). | — | 2014 |
| `codigo_caderno_prova_matematica` | `CO_CADERNO_PROVA_MT` | texto | Código do Caderno de Provas do Teste de Matemática (0 = caderno não identificado; 1 a 16 = prova regular; 17 = macrotipo; 18 = surdos e 19 = ledor ou braille, só em 2016). | — | 2014 a 2016 |
| `respostas_teste_lingua_portuguesa` | `TX_RESPOSTA_LP` | texto | Resposta do Aluno ao Teste de Leitura em Língua Portuguesa (A, B, C, D; `.` = em branco; `*` = nulo). | — | 2014 a 2016 |
| `respostas_teste_matematica` | `TX_RESPOSTA_MT` | texto | Resposta do Aluno ao Teste de Matemática (A, B, C, D; `.` = em branco; `*` = nulo). | — | 2014 a 2016 |
| `conceito_escrita_questao_1` | `CONCEITO_Q1` | texto | Conceito obtido na questão 1 do teste de Escrita em Língua portuguesa (escrita de palavras) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu). | — | 2014 a 2016 |
| `conceito_escrita_questao_2` | `CONCEITO_Q2` | texto | Conceito obtido na questão 2 do teste de Escrita em Língua portuguesa (escrita de palavras) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu). | — | 2014 a 2016 |
| `conceito_escrita_questao_3_ortografia` | `CONCEITO_Q3_ORTOGRAFIA` | texto | Conceito obtido para ortografia na questão 3 do teste de Escrita em Língua portuguesa (produção de textos) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu; TI = texto incipiente). | — | 2014 a 2016 |
| `conceito_escrita_questao_3_coesao` | `CONCEITO_Q3_COESAO` | texto | Conceito obtido para coesão na questão 3 do teste de Escrita em Língua portuguesa (produção de textos) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu; TI = texto incipiente). Códigos: A - Produz texto articulando as ideias por meio do uso de conexões, substituições ou marcas linguísticas; que constroem a compreensão do texto. | — | 2014 a 2016 |
| `conceito_escrita_questao_3_segmentacao` | `CONCEITO_Q3_SEGMENTACAO` | texto | Conceito obtido para segmentação na questão 3 do teste de Escrita em Língua portuguesa (produção de textos) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu; TI = texto incipiente). | — | 2014 a 2016 |
| `conceito_escrita_questao_3_pontuacao` | `CONCEITO_Q3_PONTUACAO` | texto | Conceito obtido para pontuação na questão 3 do teste de Escrita em Língua portuguesa (produção de textos) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu; TI = texto incipiente). | — | 2014 a 2016 |
| `conceito_escrita_questao_3_progressao_tematica` | `CONCEITO_Q3_PROGRESSAO_TEMATICA` | texto | Conceito obtido para progressão temática na questão 3 do teste de Escrita em Língua portuguesa (produção de textos) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu; TI = texto incipiente). Códigos: A - O texto narra uma sequência de fatos (linear ou não linear) em que há uma situação central e uma; situação final. | — | 2014 a 2016 |
| `conceito_escrita_questao_3_elementos_narrativa` | `CONCEITO_Q3_ELEMENTOS_NARRATIVA` | texto | Conceito obtido para elementos da narrativa na questão 3 do teste de Escrita em Língua portuguesa (produção de textos) (A, B ou C; BR = em branco; NL = nulo; NR = não respondeu; TI = texto incipiente). | — | 2014 a 2016 |
| `peso_aluno_lingua_portuguesa` | `PESO_ALUNO_LP` | número | Peso do Aluno em Língua Portuguesa (Leitura e Escrita). | — | 2014 |
| `nivel_proficiencia_leitura` | `NIVEL_LPO` | inteiro | Posicionamento do aluno na escala de proficiência em Leitura em Língua Portuguesa (1 a 4). 1 - Nível 1. | — | 2014 a 2016 |
| `proficiencia_leitura` | `PROFICIENCIA_LPO` | número | Proficiência do aluno em Leitura em Língua Portuguesa calculada na escala única da ANA, com média = 0 e desvio = 1 na população de referência. | — | 2014 a 2016 |
| `desvio_padrao_proficiencia_leitura` | `DESVIO_PADRAO_LPO` | número | Desvio padrão da proficiência em Leitura em Língua Portuguesa. | — | 2014 |
| `proficiencia_leitura_escala_ana` | `PROFICIENCIA_LPO_ANA` | número | Proficiência em Leitura em Língua Portuguesa transformada na escala única da ANA, com média = 500, desvio = 100. | pontos na escala da ANA | 2014 a 2016 |
| `desvio_padrao_proficiencia_leitura_escala_ana` | `DESVIO_PADRAO_LPO_ANA` | número | Desvio padrão da proficiência transformada em Leitura em Língua Portuguesa. | — | 2014 |
| `nivel_proficiencia_escrita` | `NIVEL_LPD` | inteiro | Posicionamento do aluno na escala de proficiência em Escrita em Língua Portuguesa (1 a 5). 1 - Nível 1. | — | 2014 a 2016 |
| `proficiencia_escrita` | `PROFICIENCIA_LPD` | número | Proficiência do aluno em Escrita em Língua Portuguesa calculada na escala única da ANA, com média = 0 e desvio = 1 na população de referência. | — | 2014 a 2016 |
| `desvio_padrao_proficiencia_escrita` | `DESVIO_PADRAO_LPD` | número | Desvio padrão da proficiência em Escrita em Língua Portuguesa. | — | 2014 |
| `proficiencia_escrita_escala_ana` | `PROFICIENCIA_LPD_ANA` | número | Proficiência em Escrita em Língua Portuguesa transformada na escala única da ANA, com média = 500, desvio = 100. | pontos na escala da ANA | 2014 a 2016 |
| `desvio_padrao_proficiencia_escrita_escala_ana` | `DESVIO_PADRAO_LPD_ANA` | número | Desvio padrão da proficiência transformada em Escrita em Língua Portuguesa. | — | 2014 |
| `peso_aluno_matematica` | `PESO_ALUNO_MT` | número | Peso do Aluno em Matemática. | — | 2014 a 2016 |
| `nivel_proficiencia_matematica` | `NIVEL_MT` | inteiro | Posicionamento do aluno na escala de proficiência em Matemática (1 a 4). 1 - Nível 1. | — | 2014 a 2016 |
| `proficiencia_matematica` | `PROFICIENCIA_MT` | número | Proficiência do aluno em Matemática calculada na escala única da ANA, com média = 0 e desvio = 1 na população de referência. | — | 2014 a 2016 |
| `desvio_padrao_proficiencia_matematica` | `DESVIO_PADRAO_MT` | número | Desvio padrão da proficiência em Matemática. | — | 2014 |
| `proficiencia_matematica_escala_ana` | `PROFICIENCIA_MT_ANA` | número | Proficiência do aluno em Matemática transformada na escala única da ANA, com média = 500, desvio = 100. | pontos na escala da ANA | 2014 a 2016 |
| `desvio_padrao_proficiencia_matematica_escala_ana` | `DESVIO_PADRAO_MT_ANA` | número | Desvio padrão da proficiência transformada em Matemática. | — | 2014 |
| `indicador_adequacao_formacao_docente` | `PC_FORMACAO_DOCENTE` | número | Indicador de Adequação da Formação Docente (Informação referente ao Grupo 1, para os Anos Iniciais do EF). | % | 2014 a 2016 |
| `nivel_socioeconomico` | `NIVEL_SOCIO_ECONOMICO` | inteiro | Nível socioecônomico da escola (2014: 8 = muito baixo a 14 = muito alto; 2016: 15 = muito baixo a 21 = muito alto). 15- Muito Baixo. | — | 2014 a 2016 |
| `quantidade_matriculados_censo` | `NU_MATRICULADOS_CENSO` | inteiro | Número de alunos matriculados no 3º ano do ensino fundamental de 9 anos no censo 2016. | — | 2014 a 2016 |
| `quantidade_presentes_lingua_portuguesa` | `NU_PRESENTES_LP` | inteiro | Número de alunos, que estavam presentes no dia da aplicação dos testes de Língua Portuguesa (Leitura e Escrita) da ANA. | — | 2014 a 2016 |
| `quantidade_validos_lingua_portuguesa` | `NU_VALIDOS_LP` | inteiro | Número de alunos do no 3º ano, que responderam a três ou mais questões dos testes de Língua Portuguesa (Leitura) da ANA. | — | 2014 a 2016 |
| `percentual_participacao_lingua_portuguesa` | `TAXA_PARTICIPACAO_LP` | número | Taxa de participação nos testes de Língua Portuguesa: alunos presentes (`nu_presentes_lp`) sobre matriculados no 3º ano pelo Censo Escolar (`nu_matriculados_censo`); o dicionário diz "Matemática" por engano. | % | 2014 a 2016 |
| `media_leitura` | `MEDIA_LPO` | número | Média em Leitura em Língua Portuguesa. | pontos | 2014 a 2016 |
| `percentual_estudantes_nivel_1_leitura` | `NIVEL_1_LPO` | número | Percentual de estudantes com proficiência menor ou igual a 425 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_2_leitura` | `NIVEL_2_LPO` | número | Percentual de estudantes com proficiencia maior que 425 e menor ou igual a 525 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_3_leitura` | `NIVEL_3_LPO` | número | Percentual de estudantes com proficiencia maior que 525 e menor ou igual a 625 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_4_leitura` | `NIVEL_4_LPO` | número | Percentual de estudantes com proficiencia maior que 625 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_1_leitura` | `ESC_SIM_N1_LPO` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência menor ou igual a 425 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_2_leitura` | `ESC_SIM_N2_LPO` | número | Percentual de estudantes do Perfil de Escola Similar com proficiencia maior que 425 e menor ou igual a 525 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_3_leitura` | `ESC_SIM_N3_LPO` | número | Percentual de estudantes do Perfil de Escola Similar com proficiencia maior que 525 e menor ou igual a 625 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_4_leitura` | `ESC_SIM_N4_LPO` | número | Percentual de estudantes do Perfil de Escola Similar com proficiencia maior que 625 pontos. | % | 2014 a 2016 |
| `media_escrita` | `MEDIA_LPD` | número | Média em Escrita em Língua Portuguesa. | pontos | 2014 a 2016 |
| `percentual_estudantes_nivel_1_escrita` | `NIVEL_1_LPD` | número | Percentual de estudantes com proficiência menor que 350 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_2_escrita` | `NIVEL_2_LPD` | número | Percentual de estudantes com proficiência maior ou igual a 350 e menor que 450 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_3_escrita` | `NIVEL_3_LPD` | número | Percentual de estudantes com proficiência maior ou igual a 450 e menor que 500 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_4_escrita` | `NIVEL_4_LPD` | número | Percentual de estudantes com proficiência maior ou igual a 500 e menor que 600 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_5_escrita` | `NIVEL_5_LPD` | número | Percentual de estudantes com proficiência maior ou igual a 600 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_1_escrita` | `ESC_SIM_N1_LPD` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência menor que 350 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_2_escrita` | `ESC_SIM_N2_LPD` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior ou igual a 350 e menor que 450 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_3_escrita` | `ESC_SIM_N3_LPD` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior ou igual a 450 e menor que 500 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_4_escrita` | `ESC_SIM_N4_LPD` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior ou igual a 500 e menor que 600 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_5_escrita` | `ESC_SIM_N5_LPD` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior ou igual a 600 pontos. | % | 2014 a 2016 |
| `quantidade_presentes_matematica` | `NU_PRESENTES_MT` | inteiro | Número de alunos do no 3º ano, que estavam presentes no dia da aplicação dos testes de Matemática da ANA. | — | 2014 a 2016 |
| `quantidade_validos_matematica` | `NU_VALIDOS_MT` | inteiro | Número de alunos do no 3º ano, que responderam a três ou mais questões dos testes de Matemática da ANA. | — | 2014 a 2016 |
| `percentual_participacao_matematica` | `TAXA_PARTICIPACAO_MT` | número | Taxa de participação nos testes de Matemática calculada pela razão entre o total de alunos presentes na ANA (QT_ALUNO_PRESENTE_MT) e o total de alunos cadastrados no Censo Escolar que são público alvo da ANA (NU_MATRICULADOS_CENSO). | % | 2014 a 2016 |
| `media_matematica` | `MEDIA_MT` | número | Média em Matemática. | pontos | 2014 a 2016 |
| `percentual_estudantes_nivel_1_matematica` | `NIVEL_1_MT` | número | Percentual de estudantes com proficiência menor ou igual a 425 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_2_matematica` | `NIVEL_2_MT` | número | Percentual de estudantes com proficiência maior que 425 e menor ou igual a 525 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_3_matematica` | `NIVEL_3_MT` | número | Percentual de estudantes com proficiência maior que 525 e menor ou igual a 575 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_nivel_4_matematica` | `NIVEL_4_MT` | número | Percentual de estudantes com proficiência maior que 575 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_1_matematica` | `ESC_SIM_N1_MT` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência menor ou igual a 425 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_2_matematica` | `ESC_SIM_N2_MT` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior que 425 e menor ou igual a 525 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_3_matematica` | `ESC_SIM_N3_MT` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior que 525 e menor ou igual a 575 pontos. | % | 2014 a 2016 |
| `percentual_estudantes_escolas_similares_nivel_4_matematica` | `ESC_SIM_N4_MT` | número | Percentual de estudantes do Perfil de Escola Similar com proficiência maior que 575 pontos. | % | 2014 a 2016 |
| `area_conhecimento_item` | `DISCIPLINA` | texto | Área de conhecimento do item (LC = Linguagens e Códigos; MT = Matemática). | — | 2014 a 2016 |
| `bloco_item` | `BLOCO` | inteiro | Identificador do bloco. | — | 2014 a 2016 |
| `posicao_item_bloco` | `POSICAO` | inteiro | Identificador da posição do item no bloco. | — | 2014 a 2016 |
| `codigo_item` | `ID_ITEM` | texto | Código do item. | — | 2014 a 2016 |
| `codigo_quesito` | `CO_QUESITO` | texto | Quesito avaliado no item de produção textual (2014: 9 = ortografia, 10 = coesão, 11 = segmentação, 12 = pontuação, 13 = sequência narrativa, 14 = elementos da narrativa; 2016: 16 a 21, na mesma ordem). Códigos: 16 - Ortografica; 17 - Coesão; 18 - Segmentação; 19 - Pontuação; 20 - Sequencia Narrativa; 21 - Elementos da Narrativa. | — | 2014 a 2016 |
| `codigo_descritor_habilidade` | `NU_DESCRITOR_HABILIDADE` | texto | Identificador do descritor do item. | — | 2014 a 2016 |
| `gabarito_item` | `GABARITO` | texto | Gabarito do item (A a D; X = anulado) ou conceito dos itens de escrita de palavras e de produção textual; itens com acerto parcial trazem a sequência dos conceitos (por exemplo `B/A`). Códigos: A, B, C, D; X - Item anulado; B/A, C/B/A, FT/TI/C/B/A - Item permite resposta de acerto total e acerto parcial. | — | 2014 a 2016 |
| `tipo_resposta_item` | `TIPO_ITEM` | texto | Tipo de resposta esperada para o item (Escrita de Palavras, Produção Textual ou Resposta Objetiva); o texto acentuado sai corrompido no lake. Códigos: Escrita de Palavras; Produção Textual; Resposta Objetiva. | — | 2014 a 2016 |
| `modelo_resposta_item` | `ITEM_MODELO` | texto | Modelo da Teoria de Resposta ao Item (M3PL = logístico de 3 parâmetros; MRG = resposta gradual). Códigos: M3PL - Modelo Logístico de 3 parâmetros; MRG - Modelo de resposta gradual; A = Parâmetro de discriminação: é o poder de discriminação do item para diferenciar os participantes que dominam dos participantes que não dominam a habilidade avaliada.; B = Parâmetro de dificuldade: associado à dificuldade do item, sendo que quanto maior seu valor, mais difícil é o item.; demais códigos no dicionário da fonte. | — | 2014 a 2016 |
| `parametro_discriminacao` | `A` | número | Parâmetro de discriminação do item: poder do item de diferenciar quem domina de quem não domina a habilidade avaliada. | — | 2014 a 2016 |
| `parametro_dificuldade` | `B` | número | Parâmetro de dificuldade do item: quanto maior, mais difícil o item. | — | 2014 a 2016 |
| `parametro_acerto_acaso` | `C` | número | Parâmetro de acerto ao acaso: probabilidade de acertar sem dominar a habilidade (vazio nos itens de modelo gradual `MRG`). | — | 2014 a 2016 |
| `codigo_situacao_presenca_lingua_portuguesa` | `TP_SITUACAO_PRESENCA_LP` | texto | Tipo da situação de presença na aplicação dos testes de Língua Portuguesa (Leitura e Escrita). Informação contida na Lista de Presença. (0 = aluno regular; 1 = inserido; 2 = transferido; 3 = instrumento não retornou). Códigos: 0 - Aluno regular. | — | 2016 |
| `codigo_situacao_presenca_matematica` | `TP_SITUACAO_PRESENCA_MT` | texto | Tipo da situação de presença na aplicação do teste de Matemática (Leitura e Escrita). Informação contida na Lista de Presença. (0 = aluno regular; 1 = inserido; 2 = transferido; 3 = instrumento não retornou). Códigos: 0 - Aluno regular. | — | 2016 |
| `sala_separada_lingua_portuguesa` | `IN_SALA_SEPARADA_LP` | lógico | Indicador de atendimento em sala exclusiva para candidatos com necessidades especiais que realizaram testes de Língua Portuguesa (Leitura e Escrita) (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `sala_separada_matematica` | `IN_SALA_SEPARADA_MT` | lógico | Indicador de atendimento em sala exclusiva para candidatos com necessidades especiais que realizaram testes de Matemática (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_auxilio_leitura` | `IN_REC_ESC1` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Auxílio para leitura (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_auxilio_transcricao` | `IN_REC_ESC2` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Auxílio para transcrição (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_interprete_libras` | `IN_REC_ESC3` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Intérprete de libras (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_guia_interprete` | `IN_REC_ESC5` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Guia intérprete (para surdocegueira) (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_nenhum` | `IN_REC_ESC6` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Nenhum (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_aparelho_cd` | `IN_REC_ESC12` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA:Aparelho de CD (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_aparelho_dvd` | `IN_REC_ESC13` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA:Aparelho de DVD (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_computador` | `IN_REC_ESC14` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA:Computador (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_maquina_escrever_perkins` | `IN_REC_ESC15` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Máquina de escrever (perkins) (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_monitor_televisao` | `IN_REC_ESC16` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Monitor/televisão (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_puncao` | `IN_REC_ESC17` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA: Punção (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_reglete` | `IN_REC_ESC18` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA:Reglete (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_sorabam` | `IN_REC_ESC19` | lógico | Indicador de solicitação de recurso - ESCOLA: Sorabam (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_escola_software_tela` | `IN_REC_ESC20` | lógico | Indicador de solicitação de recurso disponibilizado pela ESCOLA:Software de tela (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_auxilio_leitura` | `IN_REC_INEP1` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Auxílio para leitura (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_auxilio_transcricao` | `IN_REC_INEP2` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Auxílio para transcrição (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_interprete_libras` | `IN_REC_INEP3` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Intérprete de libras (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_leitor_labial` | `IN_REC_INEP4` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Leitor labial (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_guia_interprete` | `IN_REC_INEP5` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Guia intérprete (para surdocegueira) (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_nenhum` | `IN_REC_INEP6` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Nenhum (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_aplicador_extra` | `IN_REC_INEP7` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Aplicador extra (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_prova_adaptada_surdos` | `IN_REC_INEP8` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Prova adaptada para surdos (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_prova_ampliada` | `IN_REC_INEP9` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Prova ampliada (fonte 18) (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_prova_superampliada` | `IN_REC_INEP10` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Prova superampliada (fonte 24) (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `recurso_inep_prova_braille` | `IN_REC_INEP11` | lógico | Indicador de solicitação de recurso disponibilizado pelo Inep: Prova em braille (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `codigo_caderno_prova_leitura` | `CO_CADERNO_PROVA_LPO` | texto | Código do Caderno de Provas do Teste de Língua Portuguesa (Leitura) (0 = caderno não identificado; 1 a 16 = prova regular; 17 = macrotipo; 18 = surdos e 19 = ledor ou braille, só em 2016). | — | 2016 |
| `codigo_caderno_prova_escrita` | `CO_CADERNO_PROVA_LPD` | texto | Código do Caderno de Provas do Teste de Língua Portuguesa (Escrita) (1 a 4). | — | 2016 |
| `peso_aluno_leitura` | `PESO_ALUNO_LPO` | número | Peso do Aluno em Língua Portuguesa (Leitura). | — | 2016 |
| `erro_padrao_proficiencia_leitura` | `ERRO_PADRAO_LPO` | número | Erro padrão da proficiência em Leitura em Língua Portuguesa. | — | 2016 |
| `erro_padrao_proficiencia_leitura_escala_ana` | `ERRO_PADRAO_LPO_ANA` | número | Erro padrão da proficiência transformada em Leitura em Língua Portuguesa. | — | 2016 |
| `peso_aluno_escrita` | `PESO_ALUNO_LPD` | número | Peso do Aluno em Língua Portuguesa (Escrita). | — | 2016 |
| `erro_padrao_proficiencia_escrita` | `ERRO_PADRAO_LPD` | número | Erro padrão da proficiência em Escrita em Língua Portuguesa. | — | 2016 |
| `erro_padrao_proficiencia_escrita_escala_ana` | `ERRO_PADRAO_LPD_ANA` | número | Erro padrão da proficiência transformada em Escrita em Língua Portuguesa. | — | 2016 |
| `erro_padrao_proficiencia_matematica` | `ERRO_PADRAO_MT` | número | Erro padrão da proficiência em Matemática. | — | 2016 |
| `erro_padrao_proficiencia_matematica_escala_ana` | `ERRO_PADRAO_MT_ANA` | número | Erro padrão da proficiência transformada em Matemática. | — | 2016 |
| `item_adaptado_acessibilidade` | `IN_ITEM_ADAPTADO` | lógico | Indicador de adaptação do item para acessibilidade (0 = não; 1 = sim). Verdadeiro quando o valor na fonte é 1 (sim) e falso quando é 0 (não). | — | 2016 |
| `publico_adaptacao_item` | `TP_ADAPTACAO` | texto | Público para o qual o item foi adaptado (nos dados de 2016: LP-SURDOS ou MT-SURDOS). | — | 2016 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/ana`, particionado por `ano`; um Parquet por CSV de `DADOS`, no padrão `ana-microdados_<ano>__ts_aluno.parquet` (também `ts_escola` e `ts_item`).
- Os tipos vêm do contrato de colunas: proficiências, médias, pesos e percentuais são `double`; níveis e contagens, inteiros; os indicadores 0/1 são lógicos; códigos, conceitos e vetores de resposta ficam como texto.
- A coluna `ano` é a edição, tirada do nome do arquivo; `ano` é o ano dentro do dado.
- Campos vazios no CSV (por exemplo, proficiência de aluno ausente) ficam vazios no Parquet.

## Cuidados de uso

- **Os arquivos não se juntam por chave sem cuidado.** `ts_aluno`, `ts_escola` e `ts_item` são entidades diferentes. Aluno e escola se ligam por `codigo_escola` (código mascarado, igual em todas as bases da edição, segundo o Leia-me) e por `ano`.
- **Esquema muda entre as edições.** Em 2014 `ts_aluno` tem 45 colunas de dados e em 2016, 76; as colunas de leitura e escrita passam a ter caderno e peso separados e `desvio_padrao_*` vira `erro_padrao_*`. Confira a coluna *Período*.
- **Códigos mudam entre as edições.** Em `ts_item`, `codigo_quesito` usa 9 a 14 em 2014 e 16 a 21 em 2016 para os mesmos seis quesitos da produção textual (ortografia, coesão, segmentação, pontuação, sequência narrativa e elementos da narrativa).
- **O código do nível socioeconômico da escola muda de faixa.** `nivel_socioeconomico` usa 8 (muito baixo) a 14 (muito alto) em 2014 e 15 a 21 em 2016, segundo os dicionários; o valor 12 de 2014 e o 19 de 2016 são o mesmo nível (médio alto).
- **Separador do gabarito.** Em `ts_item.gabarito`, itens com acerto parcial vêm como `B,A` e `TI,C,B,A` em 2014 e como `B/A` e `FT/TI/C/B/A` em 2016 (nos dados; o dicionário de 2014 diz `B/A`).
- **Formato numérico de `ts_item` em 2014.** Os parâmetros `parametro_discriminacao`, `parametro_dificuldade` e `parametro_acerto_acaso` vêm com vírgula decimal (`0,79479`) e `codigo_item` vem com sufixo `.0` (`64396.0`); em 2016 usam ponto e inteiro. Troque a vírgula e converta antes de calcular.
- **Acentuação em `ts_item.tipo_item`.** O CSV da fonte é UTF-8 (os `ts_aluno` e `ts_escola`, só com ASCII). Um lake construído até a versão 0.13.1 o lê como latin-1, e o valor "Produção Textual" aparece como `ProduÃ§Ã£o Textual` (filtre por `LIKE 'Produ%'` ou corrija o texto ao ler); depois dela o conversor reconhece o UTF-8 pelo conteúdo e o texto sai certo, e a reconversão (revisão 2 da conversão) regrava o arquivo sozinha.
- **Proteção de dados (LGPD).** Os códigos de escola e de município são máscaras (códigos fictícios iniciados em 6, os mesmos em todas as bases) e a dependência administrativa foi trocada por `escola_publica`. Não há nome, CPF ou data de nascimento; ainda assim o aluno tem código próprio na ANA e há indicadores de necessidade especial.
- **Peso de expansão.** Para estimar resultados da população use `peso_aluno_*` e considere só alunos com proficiência calculada; sem peso ficam alunos inconsistentes com o Censo Escolar, com menos de três questões respondidas, sem caderno identificado ou em escola que não atingiu o mínimo para validar a aplicação (Leia-me).
- **Divulgação mínima.** O Leia-me diz que a divulgação oficial dos resultados de uma escola exige ao menos 10 presentes e 80% de participação (em 2016, também 4 respondentes válidos) e a de um município, 10 presentes e 50% de participação; esses critérios foram usados no mascaramento dos dados, e o Leia-me não informa quais escolas ficam de fora.
- **Taxa de participação de língua portuguesa.** O dicionário descreve `percentual_participacao_lingua_portuguesa` como taxa dos "testes de Matemática"; pela conferência (`quantidade_presentes_lingua_portuguesa` dividido por `quantidade_matriculados_censo`) a taxa é a de língua portuguesa.

## Exemplos

Média da proficiência em matemática por região na edição 2016, ponderada pelos alunos válidos (arquivo `ts_escola`, texto convertido para número):

```python
import duckdb

duckdb.sql("""
    SELECT codigo_regiao,
           count(*) AS escolas,
           round(sum(try_cast(media_matematica AS DOUBLE) * try_cast(quantidade_validos_matematica AS DOUBLE))
                 / sum(try_cast(quantidade_validos_matematica AS DOUBLE)), 1) AS media_matematica
    FROM read_parquet('lake/inep/ana/ano=2016/*ts_escola.parquet')
    GROUP BY ALL
    ORDER BY codigo_regiao
""").show()
```

## Referências

- Microdados da ANA: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/ana
- Leia-me e dicionário de variáveis de cada edição, dentro de cada ZIP em https://download.inep.gov.br/microdados/
