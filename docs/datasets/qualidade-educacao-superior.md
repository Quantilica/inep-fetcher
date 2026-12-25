---
dataset:
  id: qualidade-educacao-superior
  fonte: inep
  titulo: Indicadores — Qualidade da educação superior (Conceito Enade, CPC, IDD, IGC)
  resumo: 'Resultados dos indicadores de qualidade da educação superior do Inep: Conceito Enade, Conceito Preliminar de Curso (CPC), IDD e IGC, por curso e instituição.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma divulgação por indicador (Conceito Enade, CPC, IDD, IGC)
  cobertura:
    inicio: '2004'
    fim: '2026'
  unidade: um curso (ou uma instituição, no IGC) numa edição, com notas, médias e conceito
  granularidade:
    espacial: curso e instituição (com município e UF)
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 115
  unidades_de_medida:
    media_formacao_geral_ingressantes: pontos (0 a 100)
    media_formacao_geral_concluintes: pontos (0 a 100)
    media_componente_especifico_ingressantes: pontos (0 a 100)
    media_componente_especifico_concluintes: pontos (0 a 100)
    media_geral_ingressantes: pontos (0 a 100)
    media_geral_concluintes: pontos (0 a 100)
    numero_alunos_presentes_enade: estudantes
    numero_ingressantes_participantes: estudantes
    numero_concluintes_participantes: estudantes
    numero_docentes: docentes
    numero_docentes_doutores: docentes
    numero_docentes_regime_parcial_integral: docentes
    nota_bruta_doutores: proporção (0 a 1)
    nota_bruta_regime_trabalho: proporção (0 a 1)
    nota_padronizada_infraestrutura: pontos (0 a 5)
    nota_padronizada_organizacao_didatico_pedagogica: pontos (0 a 5)
    nota_padronizada_regime_trabalho: pontos (0 a 5)
    nota_padronizada_doutores: pontos (0 a 5)
    termo_insumos: pontos
    conceito_enade_continuo: pontos (0 a 5)
    nota_padronizada_idd: pontos (0 a 5)
    cpc_continuo: pontos (0 a 5)
    numero_docentes_mestres: docentes
    nota_bruta_mestres: proporção (0 a 1)
    idd_indice_auxiliar: pontos
    idd_indice: pontos
    nota_padronizada_mestres: pontos (0 a 5)
    nota_enade_ingressantes: pontos (0 a 5)
    numero_cursos_enade_trienio: cursos
    numero_cursos_cpc_trienio: cursos
    igc_continuo: pontos
    numero_alunos_resposta_infraestrutura: estudantes
    proporcao_avaliam_infraestrutura_adequada: proporção (0 a 1)
    numero_alunos_resposta_plano_ensino: estudantes
    proporcao_avaliam_bem_plano_ensino: proporção (0 a 1)
    numero_cursos_unidade: cursos
    numero_concluintes_inscritos: estudantes
    numero_ingressantes_inscritos: estudantes
    numero_ingressantes_participantes_enem: estudantes
    nota_enem_ingressantes: pontos (0 a 100)
    numero_estudantes_inscritos: estudantes
    numero_estudantes_participantes: estudantes
    nota_bruta_formacao_geral: pontos (0 a 100)
    nota_padronizada_formacao_geral: pontos (0 a 5)
    nota_bruta_componente_especifico: pontos (0 a 100)
    nota_padronizada_componente_especifico: pontos (0 a 5)
    nota_bruta_geral: pontos (0 a 100)
    percentual_ingressantes_pais_ensino_superior: '%'
    nota_bruta_idd: pontos
    percentual_infraestrutura: '%'
    percentual_organizacao_didatico_pedagogica: '%'
    percentual_doutores: '%'
    percentual_mestres: '%'
    percentual_regime_trabalho_integral_parcial: '%'
    numero_cursos_avaliados_trienio: cursos
    alfa_proporcao_graduandos: proporção (0 a 1)
    conceito_medio_graduacao: pontos (0 a 5)
    beta_proporcao_mestrandos_equivalente: proporção (0 a 1)
    conceito_medio_mestrado: pontos (0 a 5)
    conceito_medio_doutorado: pontos (0 a 5)
    nota_padronizada_geral: pontos (0 a 5)
    gama_proporcao_doutorandos_equivalente: proporção (0 a 1)
    numero_concluintes_participantes_enem: estudantes
    nota_bruta_organizacao_didatico_pedagogica: pontos
    nota_bruta_infraestrutura: pontos
    nota_bruta_oportunidades_ampliacao_formacao: pontos
    nota_padronizada_oportunidades_ampliacao_formacao: pontos (0 a 5)
    proporcao_concluintes_participantes_enem: proporção (0 a 1)
    idd_continuo: pontos (0 a 5)
    numero_concluintes_acima_padrao: estudantes
    proporcao_concluintes_acima_padrao: proporção (0 a 1)
    numero_concluintes_igual_acima_padrao_1_proficiencia: estudantes
    proporcao_concluintes_igual_acima_padrao_1_proficiencia: proporção (0 a 1)
    numero_matriculas: matrículas
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-12-25'
  versao_fetcher: 0.7.1
---

# Indicadores — Qualidade da educação superior (Conceito Enade, CPC, IDD, IGC)

## Resumo

Resultados publicados pelo Inep dos indicadores de qualidade da educação superior: Conceito Enade, Conceito Preliminar de Curso (CPC), Indicador de Diferença entre os Desempenhos Observado e Esperado (IDD) e Índice Geral de Cursos (IGC), por curso e instituição, com as notas e médias componentes.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/qualidade-educacao-superior` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma divulgação por indicador (Conceito Enade, CPC, IDD, IGC) |
| Cobertura | 2004 a 2025 |
| Unidade (uma linha) | um curso (ou uma instituição, no IGC) numa edição, com notas, médias e conceito |
| Granularidade | espacial: curso e instituição (com município e UF); temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 115 |
| Unidades de medida | `media_formacao_geral_ingressantes`: pontos (0 a 100); `media_formacao_geral_concluintes`: pontos (0 a 100); `media_componente_especifico_ingressantes`: pontos (0 a 100); `media_componente_especifico_concluintes`: pontos (0 a 100); `media_geral_ingressantes`: pontos (0 a 100); `media_geral_concluintes`: pontos (0 a 100); `numero_alunos_presentes_enade`: estudantes; `numero_ingressantes_participantes`: estudantes; `numero_concluintes_participantes`: estudantes; `numero_docentes`: docentes; `numero_docentes_doutores`: docentes; `numero_docentes_regime_parcial_integral`: docentes; `nota_bruta_doutores`: proporção (0 a 1); `nota_bruta_regime_trabalho`: proporção (0 a 1); `nota_padronizada_infraestrutura`: pontos (0 a 5); `nota_padronizada_organizacao_didatico_pedagogica`: pontos (0 a 5); `nota_padronizada_regime_trabalho`: pontos (0 a 5); `nota_padronizada_doutores`: pontos (0 a 5); `termo_insumos`: pontos; `conceito_enade_continuo`: pontos (0 a 5); `nota_padronizada_idd`: pontos (0 a 5); `cpc_continuo`: pontos (0 a 5); `numero_docentes_mestres`: docentes; `nota_bruta_mestres`: proporção (0 a 1); `idd_indice_auxiliar`: pontos; `idd_indice`: pontos; `nota_padronizada_mestres`: pontos (0 a 5); `nota_enade_ingressantes`: pontos (0 a 5); `numero_cursos_enade_trienio`: cursos; `numero_cursos_cpc_trienio`: cursos; `igc_continuo`: pontos; `numero_alunos_resposta_infraestrutura`: estudantes; `proporcao_avaliam_infraestrutura_adequada`: proporção (0 a 1); `numero_alunos_resposta_plano_ensino`: estudantes; `proporcao_avaliam_bem_plano_ensino`: proporção (0 a 1); `numero_cursos_unidade`: cursos; `numero_concluintes_inscritos`: estudantes; `numero_ingressantes_inscritos`: estudantes; `numero_ingressantes_participantes_enem`: estudantes; `nota_enem_ingressantes`: pontos (0 a 100); `numero_estudantes_inscritos`: estudantes; `numero_estudantes_participantes`: estudantes; `nota_bruta_formacao_geral`: pontos (0 a 100); `nota_padronizada_formacao_geral`: pontos (0 a 5); `nota_bruta_componente_especifico`: pontos (0 a 100); `nota_padronizada_componente_especifico`: pontos (0 a 5); `nota_bruta_geral`: pontos (0 a 100); `percentual_ingressantes_pais_ensino_superior`: %; `nota_bruta_idd`: pontos; `percentual_infraestrutura`: %; `percentual_organizacao_didatico_pedagogica`: %; `percentual_doutores`: %; `percentual_mestres`: %; `percentual_regime_trabalho_integral_parcial`: %; `numero_cursos_avaliados_trienio`: cursos; `alfa_proporcao_graduandos`: proporção (0 a 1); `conceito_medio_graduacao`: pontos (0 a 5); `beta_proporcao_mestrandos_equivalente`: proporção (0 a 1); `conceito_medio_mestrado`: pontos (0 a 5); `conceito_medio_doutorado`: pontos (0 a 5); `nota_padronizada_geral`: pontos (0 a 5); `gama_proporcao_doutorandos_equivalente`: proporção (0 a 1); `numero_concluintes_participantes_enem`: estudantes; `nota_bruta_organizacao_didatico_pedagogica`: pontos; `nota_bruta_infraestrutura`: pontos; `nota_bruta_oportunidades_ampliacao_formacao`: pontos; `nota_padronizada_oportunidades_ampliacao_formacao`: pontos (0 a 5); `proporcao_concluintes_participantes_enem`: proporção (0 a 1); `idd_continuo`: pontos (0 a 5); `numero_concluintes_acima_padrao`: estudantes; `proporcao_concluintes_acima_padrao`: proporção (0 a 1); `numero_concluintes_igual_acima_padrao_1_proficiencia`: estudantes; `proporcao_concluintes_igual_acima_padrao_1_proficiencia`: proporção (0 a 1); `numero_matriculas`: matrículas |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 79 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/educacao_superior/indicadores/resultados/2025/conceito_enade_licenciaturas.xlsx`.
- No bruto, cada arquivo se chama `indicadores/qualidade-educacao-superior/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.
- **Edições de dezembro de 2026 (ramo à parte).** `https://download.inep.gov.br/educacao_superior/indicadores/resultados/2026/conceito_enamed_2026.xlsx` (60.907 bytes; última modificação na fonte em 2026-12-16; Conceito Enamed de Medicina, 352 linhas de dado (duas notas de rodapé ficam de fora), com `numero_concluintes_igual_acima_padrao` e `proporcao_concluintes_igual_acima_padrao`) e `.../2025/planilha_de_divulgacao_conceito_enade_bacharelados_e_tecnologos_2025.xlsx` (999.682 bytes; 2026-12-10; 8.711 linhas de dado, também sem as duas notas de rodapé; o cabeçalho `Nota Bruta (Média da Nota Geral)` cai em `nota_bruta_geral`).

## Conteúdo

- O conjunto reúne arquivos de natureza diferente (conceito Enade, CPC, IDD, IGC) em formatos XLSX, XLS e CSV, de 2004 a 2025; cada arquivo tem suas colunas.
- Os cabeçalhos mudam muito entre as edições (minúsculas com sublinhado nos arquivos mais antigos, maiúsculas, acentos e espaços nos recentes, e o mesmo conceito escrito de formas diferentes); o contrato de colunas reúne esses cabeçalhos em cerca de uma centena de colunas, uma por conceito, e as colunas que um arquivo não tem ficam de fora dele.
- O catálogo traz várias tabelas por edição: resultados do Conceito Enade, do CPC (com as notas componentes), do IDD e do IGC (por instituição), além de tabelas de 2004 a 2011 que juntam Enade, CPC e IDD.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2004 | `indicadores-qualidade-educacao-superior-enade` (17) |
| 2005 | `indicadores-qualidade-educacao-superior-enade` (18) |
| 2006 | `indicadores-qualidade-educacao-superior-conceito-enade-29-03` (19) |
| 2007 | `indicadores-qualidade-educacao-superior-cpc-decomposto-23-05` (43) |
| 2008 | `indicadores-qualidade-educacao-superior-enade-cpc-decomposto-23-05` (46); `indicadores-qualidade-educacao-superior-igc-03-04` (10) |
| 2009 | `indicadores-qualidade-educacao-superior-cpc-decomposto` (39) |
| 2010 | `indicadores-qualidade-educacao-superior-tabela-enade-cpc` (40) |
| 2011 | `indicadores-qualidade-educacao-superior-tabela-enade-cpc-retificado-08-02-13` (37) |
| 2012 | `indicadores-qualidade-educacao-superior-conceito-enade-2` (19); `indicadores-qualidade-educacao-superior-conceito-enade` (19); `indicadores-qualidade-educacao-superior-cpc-site-03-14` (37) |
| 2013 | `indicadores-qualidade-educacao-superior-conceito-enade-2` (23); `indicadores-qualidade-educacao-superior-conceito-enade` (22); `indicadores-qualidade-educacao-superior-igc-0902` (17) |
| 2014 | `indicadores-qualidade-educacao-superior-conceito-enade-atualizado-em-0412-2` (19); `indicadores-qualidade-educacao-superior-conceito-enade-atualizado-em-0412` (18); `indicadores-qualidade-educacao-superior-igc` (18) |
| 2015 | `indicadores-qualidade-educacao-superior-conceito-enade-portal-atualizado-03-10` (23); `indicadores-qualidade-educacao-superior-cpc-portal-atualizado-03-10` (37); `indicadores-qualidade-educacao-superior-igc-portal-04-12` (17) |
| 2016 | `indicadores-qualidade-educacao-superior-resultado-cpc-portal-23-02` (37); `indicadores-qualidade-educacao-superior-resultado-igc-1104` (17) |
| 2017 | 11 arquivos, de 15 a 38 colunas |
| 2018 | `indicadores-qualidade-educacao-superior-resultados-conceito-enade-2` (22); `indicadores-qualidade-educacao-superior-resultados-conceito-enade` (21); `indicadores-qualidade-educacao-superior-resultados-idd-2` (21); `indicadores-qualidade-educacao-superior-resultados-idd` (20) |
| 2019 | `indicadores-qualidade-educacao-superior-conceito-enade` (22); `indicadores-qualidade-educacao-superior-idd` (20); `indicadores-qualidade-educacao-superior-igc` (17); `indicadores-qualidade-educacao-superior-resultados-cpc` (39) |
| 2021 | `indicadores-qualidade-educacao-superior-conceito-enade` (2); `indicadores-qualidade-educacao-superior-cpc` (40); `indicadores-qualidade-educacao-superior-idd` (23); `indicadores-qualidade-educacao-superior-igc` (18) |
| 2022 | `indicadores-qualidade-educacao-superior-conceito-enade` (23); `indicadores-qualidade-educacao-superior-cpc` (39); `indicadores-qualidade-educacao-superior-idd` (21); `indicadores-qualidade-educacao-superior-igc` (18) |
| 2023 | `indicadores-qualidade-educacao-superior-conceito-enade` (23); `indicadores-qualidade-educacao-superior-cpc` (39); `indicadores-qualidade-educacao-superior-idd` (21); `indicadores-qualidade-educacao-superior-igc` (17) |
| 2025 | `indicadores-qualidade-educacao-superior-conceito-enade-medicina` (20) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles e da nota técnica de cada indicador. A coluna *Na fonte* traz os cabeçalhos que a fonte usou nas edições (o mesmo conceito aparece com grafias diferentes, e o CSV e a planilha de uma mesma tabela trazem o mesmo cabeçalho em formas diferentes) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_area_enquadramento` | `co_grupo` / `codigo_da_area` / `codigo_area` / `Cód.Área` | texto | Código da área de enquadramento (grupo de cursos) do Enade, como a planilha publica; o esquema de códigos muda entre as edições (por exemplo, 12 é Medicina nas planilhas recentes). | — | 2004 a 2026 |
| `codigo_ies` | `co_ies` / `CÓD. IES` / `codigo_da_ies` / `codigo_ies` | texto | Código da instituição de educação superior no cadastro do Inep (e-MEC), sem zeros à esquerda. | — | 2004 a 2026 |
| `codigo_municipio_ibge` | `co_munic` / `codigo_do_municipio` / `Código do Município do Curso` / `Cód. Município` | texto | Código IBGE (7 dígitos) do município de funcionamento do curso; a planilha traz inteiro, sem zeros à esquerda. | — | 2004 a 2026 |
| `ano_enade` | `ano_enade` | inteiro | Ano do Enade a que o resultado se refere, nas tabelas de 2004 a 2011. | — | 2004 a 2011 |
| `nome_area_enquadramento` | `area` / `area_enquadramento` / `Descrição da Área` / `area_de_enquadramento` / `Área de Avaliação` | texto | Nome da área de enquadramento (área de avaliação) do curso no Enade, como a planilha publica (por exemplo, ADMINISTRAÇÃO, DIREITO, MEDICINA). | — | 2004 a 2026 |
| `nome_ies` | `nome_da_ies` / `IES` / `no_ies` / `Nome da IES¹` | texto | Nome da instituição de educação superior, como a planilha publica. | — | 2004 a 2026 |
| `sigla_ies` | `sigla_ies` / `Sigla` / `sigla_da_ies` / `sg_ies` / `Sigla da IES ¹` | texto | Sigla da instituição de educação superior; em algumas edições o valor 0 aparece no lugar da sigla ausente e é mantido como está. | — | 2004 a 2026 |
| `nome_municipio` | `municipio_funcionamento_do_curso` / `municipio` / `Município do Curso` / `Nome do Município` | texto | Nome do município de funcionamento do curso, como a planilha publica (maiúsculas ou não, com ou sem acento, conforme a edição). | — | 2004 a 2026 |
| `sigla_uf` | `uf` / `sigla_uf` / `UF do Curso` / `sigla_da_uf` | texto | Sigla da unidade da federação do curso. Na tabela de 2009 pode trazer várias siglas separadas por vírgula (curso em mais de uma UF); na tabela de 2010 a fonte troca os cabeçalhos e esta coluna traz o código numérico da UF (a sigla fica em `sigla_uf_cabecalho_codigo_uf`). | — | 2004 a 2026 |
| `media_formacao_geral_ingressantes` | `media_fg_ing` | número | Média das notas de formação geral dos ingressantes no Enade, de 0 a 100, nas tabelas de 2004 a 2010. | pontos (0 a 100) | 2004 a 2010 |
| `media_formacao_geral_concluintes` | `media_fg_conc` | número | Média das notas de formação geral dos concluintes no Enade, de 0 a 100, nas tabelas de 2004 a 2011. | pontos (0 a 100) | 2004 a 2011 |
| `media_componente_especifico_ingressantes` | `media_ce_ing` | número | Média das notas do componente específico dos ingressantes no Enade, de 0 a 100, nas tabelas de 2004 a 2010. | pontos (0 a 100) | 2004 a 2010 |
| `media_componente_especifico_concluintes` | `media_ce_conc` | número | Média das notas do componente específico dos concluintes no Enade, de 0 a 100, nas tabelas de 2004 a 2011. | pontos (0 a 100) | 2004 a 2011 |
| `media_geral_ingressantes` | `media_geral_ing` | número | Média geral (formação geral e componente específico) dos ingressantes no Enade, de 0 a 100, nas tabelas de 2004 a 2008. | pontos (0 a 100) | 2004 a 2008 |
| `media_geral_concluintes` | `media_geral_conc` | número | Média geral (formação geral e componente específico) dos concluintes no Enade, de 0 a 100, nas tabelas de 2004 a 2008. | pontos (0 a 100) | 2004 a 2008 |
| `conceito_enade_faixa` | `conceito_enade` / `conceito_enade_faixa` | texto | Conceito Enade em faixa, de 1 a 5, ou SC (sem conceito). | — | 2004 a 2026 |
| `conceito_idd_faixa` | `conceito_idd` / `IDD (Faixa)` | texto | Conceito do IDD (Indicador de Diferença entre os Desempenhos Observado e Esperado) em faixa, de 1 a 5, ou SC (sem conceito). | — | 2004 a 2023 |
| `nome_subarea` | `sub_area` | texto | Nome da subárea do curso (por exemplo, bacharelado em sistemas de informação), nas tabelas de 2005 a 2009. | — | 2005 a 2009 |
| `observacao` | `observacao` / `Obs:` / `TX_OBS` / `TX_OBS (Observação)` | texto | Observação da fonte sobre a linha (por exemplo, curso sem resultado, divulgado conforme regra, unidade sem curso), em texto livre. | — | 2006 a 2022 |
| `codigo_municipio_inep` | `codmunic_inep` / `codigo_municipio` | texto | Código do município em 12 dígitos usado nas tabelas de 2007, 2008 e 2011: os dois primeiros e os cinco últimos dígitos formam o código IBGE do município. | — | 2007 a 2011 |
| `codigo_uf` | `codigo_uf` / `Código da UF do Curso` | texto | Código IBGE (2 dígitos) da unidade da federação do curso. | — | 2007 a 2012 |
| `codigo_dependencia_administrativa` | `cd_dep` | texto | Código da dependência administrativa da instituição (1 e 2), na tabela de 2007. | — | 2007 |
| `rede` | `rede` | texto | Rede da instituição (Pública ou Privada), na tabela de 2007. | — | 2007 |
| `codigo_categoria_administrativa` | `cd_catad` | texto | Código da categoria administrativa da instituição, nas tabelas de 2007 e 2008. | — | 2007 a 2008 |
| `dependencia_administrativa` | `dep_administrativa` / `Dependência Administrativa` | texto | Dependência administrativa da instituição por extenso (Federal, Estadual, Municipal, Privada), nas tabelas de 2007 a 2009 e no IGC de 2008. | — | 2007 a 2009 |
| `codigo_organizacao_academica` | `cd_orgac` | texto | Código da organização acadêmica da instituição, na tabela de 2007 e 2008. | — | 2007 a 2008 |
| `codigo_regiao_habil` | `co_regiao_habil` | texto | Código da região hábil (coluna `co_regiao_habil` da fonte) nas tabelas de 2007 e 2008; a fonte não publica a legenda. | — | 2007 a 2008 |
| `numero_alunos_presentes_enade` | `n_alunos_presentes_enade` | inteiro | Número de alunos presentes na prova do Enade, nas tabelas de 2007 e 2008. | estudantes | 2007 a 2008 |
| `numero_ingressantes_participantes` | `participantes_ingressantes` / `numero_de_participantes_ingressantes` | inteiro | Número de estudantes ingressantes que participaram do Enade no curso. | estudantes | 2007 a 2010 |
| `numero_concluintes_participantes` | `participantes_concluintes` / `numero_de_participantes_concluintes` / `numero_de_concluintes_participantes` / `numero_concluintes_participantes_no_enade` / `Concluintes Participantes` / `Nº  de Concluintes Participantes` | inteiro | Número de estudantes concluintes que participaram do Enade no curso. | estudantes | 2007 a 2026 |
| `cpc_faixa` | `conceito_preliminar_curso` / `cpc_faixa` | texto | Conceito Preliminar de Curso (CPC) em faixa, de 1 a 5, ou SC (sem conceito). Na tabela de 2012 a fonte escreve nesta coluna também situações por extenso (por exemplo, unidade com cursos não reconhecidos, descredenciada, sob supervisão), mantidas como estão. | — | 2007 a 2023 |
| `numero_docentes` | `numero_de_docentes` / `numero_docentes` / `nr_de_docentes` / `Nº de Docentes` | número | Número de docentes do curso considerados no CPC; em 2009 a fonte traz valores com resíduo de ponto flutuante (por exemplo 19,99999952). | docentes | 2007 a 2017 |
| `numero_docentes_doutores` | `docentes_doutores` | número | Número de docentes doutores do curso, nas tabelas de 2007 e 2008. | docentes | 2007 a 2008 |
| `numero_docentes_regime_parcial_integral` | `docentes_regime_parcial_integral` | inteiro | Número de docentes em regime de trabalho parcial ou integral, nas tabelas de 2007 e 2008. | docentes | 2007 a 2008 |
| `nota_bruta_doutores` | `docentes_doutores_2` / `proporcao_de_docentes_no_minimo_doutores` / `proporcao_docentes_doutores` / `nota_bruta_doutores` / `% Docentes Doutores` | número | Nota bruta do CPC para doutores: proporção de docentes doutores, de 0 a 1. | proporção (0 a 1) | 2007 a 2023 |
| `nota_bruta_regime_trabalho` | `docentes_regime_parcial_integral_2` / `proporcao_de_docentes_regime_parcial_integral` / `proporcao_docentes_parc_integral` / `nota_bruta_regime_de_trabalho` / `% Docentes Regime Parcial/Integral` | número | Nota bruta do CPC para regime de trabalho: proporção de docentes em regime parcial ou integral, de 0 a 1. | proporção (0 a 1) | 2007 a 2023 |
| `nota_padronizada_infraestrutura` | `nota_infra` / `nota_de_infraestrutura` / `nota_padronizada_de_infraestrutura` / `nota_padronizada_infraestrutura_e_instalacoes_fisicas` / `nota_padronizada_infraestrutura` | número | Nota padronizada de infraestrutura e instalações físicas do CPC, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2007 a 2023 |
| `nota_padronizada_organizacao_didatico_pedagogica` | `nota_pedag` / `nota_de_organizacao_pedagogica` / `nota_padronizada_de_organizacao_didatico_pedagogica` / `nota_padronizada_organizacao_didatico_pedagogica` / `nota_padronizada_org_didatico_pedagogica` | número | Nota padronizada de organização didático-pedagógica do CPC, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2007 a 2023 |
| `nota_padronizada_regime_trabalho` | `nota_regime` / `nota_padronizada_de_regime_de_trabalho_integral_parcial` / `nota_padronizada_regime_de_trabalho` / `nota_padronizada_de_regime_de_trabalho` | número | Nota padronizada do CPC para regime de trabalho, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2007 a 2023 |
| `nota_padronizada_doutores` | `nota_doutor` / `nota_doutorado` / `nota_padronizada_de_doutores` / `nota_padronizada_doutores` | número | Nota padronizada do CPC para doutores, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2007 a 2023 |
| `termo_insumos` | `termo_insumos` | número | Termo de insumos do CPC de 2007, como a fonte publica. | pontos | 2007 |
| `conceito_enade_continuo` | `nota_enade` / `nota_enade_concluintes` / `nota_enade_concluintes_conceito_enade_continuo` / `Conceito Enade (Contínuo)` / `nota_de_concluintes` / `Nota Contínua do Enade` | número | Conceito Enade contínuo (nota dos concluintes no Enade), de 0 a 5; as marcas . e - da fonte, que coincidem com a faixa SC, viram nulo. | pontos (0 a 5) | 2007 a 2025 |
| `nota_padronizada_idd` | `nota_idd` / `nota_padronizada_do_idd` / `nota_padronizada_idd` | número | Nota padronizada do IDD, de 0 a 5; as marcas . e - da fonte viram nulo. | pontos (0 a 5) | 2007 a 2023 |
| `cpc_continuo` | `cpc_continuo` | número | Conceito Preliminar de Curso (CPC) contínuo, de 0 a 5; as marcas . e - da fonte, que coincidem com a faixa SC, viram nulo. | pontos (0 a 5) | 2007 a 2023 |
| `organizacao_academica` | `organizacao` / `organizacao_academica` / `Org. Acadêmica` / `no_orgacad` / `Organização Acadêmica ¹` | texto | Organização acadêmica da instituição por extenso (Universidade, Centro Universitário, Faculdade, Instituto Federal etc.). | — | 2008 a 2026 |
| `numero_docentes_mestres` | `docentes_mestres` | número | Número de docentes mestres do curso, na tabela de 2008. | docentes | 2008 |
| `nota_bruta_mestres` | `docentes_mestres_2` / `proporcao_de_docentes_no_minimo_mestres` / `proporcao_docentes_mestres` / `nota_bruta_mestres` / `% Docentes Mestres` | número | Nota bruta do CPC para mestres: proporção de docentes com titulação mínima de mestre, de 0 a 1. | proporção (0 a 1) | 2008 a 2023 |
| `idd_indice_auxiliar` | `idd_indice_auxiliar` | número | Índice auxiliar do IDD da tabela de 2008, como a fonte publica (valores positivos e negativos). | pontos | 2008 |
| `idd_indice` | `idd_indice` | número | Índice do IDD da tabela de 2008, como a fonte publica. | pontos | 2008 |
| `nota_padronizada_mestres` | `nota_mestre` / `nota_mestrado` / `nota_padronizada_de_mestres` / `nota_padronizada_mestres` | número | Nota padronizada do CPC para mestres, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2008 a 2023 |
| `nota_enade_ingressantes` | `nota_enade_ingressantes` | número | Nota dos ingressantes no Enade usada no CPC, de 0 a 5, nas tabelas de 2008 a 2010. | pontos (0 a 5) | 2008 a 2010 |
| `ano_indicador` | `Ano` / `nu_ano` | inteiro | Ano de referência escrito na planilha do indicador; em geral é o ano da edição (partição `ano` do lake), mas em alguns arquivos difere dela. | — | 2008 a 2026 |
| `sigla_uf_ies` | `UF (Sede)` / `UF da IES` / `sg_uf` | texto | Sigla da unidade da federação da sede da instituição, nas tabelas do IGC. | — | 2008 a 2017 |
| `numero_cursos_enade_trienio` | `Nº de cursos que fizeram Enade nos últimos três anos` | inteiro | Número de cursos da instituição que fizeram o Enade nos últimos três anos, no IGC de 2008. | cursos | 2008 |
| `numero_cursos_cpc_trienio` | `Nº de cursos com CPC nos últimos três anos` / `Nr. de Cursos com CPC no Triênio` / `n_cursos_cpc` / `Nº de Cursos com CPC no Triênio` | inteiro | Número de cursos da instituição com CPC no triênio, usado no IGC. | cursos | 2008 a 2023 |
| `igc_continuo` | `IGC - Contínuo` / `igc` | número | Índice Geral de Cursos (IGC) contínuo da instituição. A escala muda: na tabela de 2008 vai de 0 a 500 aproximadamente, e nas demais de 0 a 5. | pontos | 2008 a 2023 |
| `igc_faixa` | `IGC - Faixas` / `IGC (faixa)` / `fx_igc` | texto | Índice Geral de Cursos (IGC) em faixa, de 1 a 5, ou SC (sem conceito). | — | 2008 a 2023 |
| `codigo_ies_antigo` | `codigo_da_ies_antiga` | texto | Código antigo da instituição de educação superior, na tabela de 2009. | — | 2009 |
| `codigo_subarea` | `codigo_da_subarea` | texto | Código da subárea do curso, na tabela de 2009. | — | 2009 |
| `numero_alunos_resposta_infraestrutura` | `numero_de_alunos_que_responderam_a_pergunta_sobre_infraestrutura` | inteiro | Número de alunos que responderam à pergunta do questionário sobre a infraestrutura do curso, nas tabelas de 2009 e 2010. | estudantes | 2009 a 2010 |
| `proporcao_avaliam_infraestrutura_adequada` | `proporcao_que_avalia_que_os_equipamentos_disponiveis_sao_suficientes_resp_a_b` / `proporcao_de_respostas_sobre_infraestrutura` / `equipamentos_disponiveis_sao_suficientes_resp_a_b` / `% equipamentos disponíveis são suficientes (resp. A/B)` | número | Proporção de respostas dos estudantes que avaliam como suficientes os equipamentos e a infraestrutura (respostas A e B), de 0 a 1, nas tabelas de 2007 a 2011. Nas de 2007 e 2008 a planilha traz a fração (o CSV da edição de 2008 a escreve como percentual com o sinal, por exemplo 100,00%, e não é lido porque a planilha gêmea tem prioridade). | proporção (0 a 1) | 2009 a 2011 |
| `numero_alunos_resposta_plano_ensino` | `numero_de_alunos_que_responderam_a_pergunta_sobre_plano_de_ensino` | inteiro | Número de alunos que responderam à pergunta do questionário sobre o plano de ensino, nas tabelas de 2009 e 2010. | estudantes | 2009 a 2010 |
| `proporcao_avaliam_bem_plano_ensino` | `proporcao_que_avalia_bem_o_plano_de_ensino_resp_a` / `proporcao_de_respostas_sobre_plano_ensino` / `avaliam_bem_o_plano_de_ensino_resp_a` / `% avaliam bem o plano de ensino (resp. A)` | número | Proporção de respostas dos estudantes que avaliam bem o plano de ensino (resposta A), de 0 a 1, nas tabelas de 2007 a 2011. Nas de 2007 e 2008 a planilha traz a fração (o CSV da edição de 2008 a escreve como percentual com o sinal, por exemplo 50,00%, e não é lido porque a planilha gêmea tem prioridade). | proporção (0 a 1) | 2009 a 2011 |
| `sigla_uf_cabecalho_codigo_uf` | `codigo_da_uf` | texto | Somente na tabela de 2010: coluna que a fonte rotula como código da UF e que traz a sigla da UF do curso (a coluna rotulada UF traz o código numérico, em `sigla_uf`). Nas demais tabelas essa coluna não existe. | — | 2010 |
| `categoria_administrativa` | `categoria_administrativa` / `Categ. Administrativa` / `no_categad` / `Categoria Administrativa ²` | texto | Categoria administrativa da instituição por extenso (por exemplo, Privada com fins lucrativos, Pública Federal); os rótulos variam entre as edições. | — | 2010 a 2026 |
| `numero_cursos_unidade` | `numero_de_cursos_na_unidade_de_calculo` / `numero_cursos_unidade` / `Número de Cursos na Unidade` / `numero_de_cursos_da_unidade` / `Nr. Cursos da Unidade` | inteiro | Número de cursos da unidade (instituição, área e município) em que o indicador é calculado. | cursos | 2010 a 2013 |
| `numero_concluintes_inscritos` | `numero_de_concluintes_inscritos` / `numero_concluintes_inscritos` / `numero_concluintes_inscritos_no_enade` / `Conluintes Inscritos` / `concluintes_inscritos` / `Nº de Concluintes Inscritos` | inteiro | Número de estudantes concluintes inscritos no Enade no curso. Em dois cursos de 2016 a fonte escreve no lugar do número o aviso de resultado desconsiderado por Transferência Assistida (Portaria MEC nº 24/2016); esse aviso vira nulo. | estudantes | 2010 a 2026 |
| `numero_ingressantes_inscritos` | `numero_de_ingressantes_inscritos` / `numero_ingressantes_inscritos` / `numero_de_ingressantes_inscritos_no_enade` / `ingressantes_inscritos_no_enade` | inteiro | Número de estudantes ingressantes inscritos no Enade no curso. | estudantes | 2010 a 2012 |
| `codigo_area_agrupamento` | `codigo_area_agrupamento` | texto | Código da área de agrupamento do curso no Enade, na tabela de 2011 (coincide com o código da área de enquadramento). | — | 2011 |
| `numero_ingressantes_participantes_enem` | `numero_ingressantes_participantes_no_enem` / `numero_de_ingressantes_participantes_no_enem` / `ingressantes_participantes_no_enem` | inteiro | Número de ingressantes participantes do Enem considerados no cálculo do indicador de entrada do curso. | estudantes | 2011 a 2012 |
| `nota_enem_ingressantes` | `nota_enem_ingressantes` / `nota_dos_ingressantes_no_enem` | número | Nota média dos ingressantes no Enem, de 0 a 100, usada no IDD e no CPC; a marca . da fonte vira nulo. | pontos (0 a 100) | 2011 a 2012 |
| `numero_estudantes_inscritos` | `Número de Estudantes Inscritos` / `Inscritos` | inteiro | Número de estudantes inscritos no Enade no curso (Enade de 2012 e de 2014, quando a planilha não separa ingressantes e concluintes). | estudantes | 2012 a 2014 |
| `numero_estudantes_participantes` | `Número de Estudantes Participantes` / `Participantes` | inteiro | Número de estudantes participantes do Enade no curso (Enade de 2012 e de 2014). | estudantes | 2012 a 2014 |
| `nota_bruta_formacao_geral` | `Nota Bruta do Curso - Formação Geral` / `nota_bruta_de_formacao_geral` / `Nota Bruta - FG` | número | Nota bruta de formação geral do curso no Enade, de 0 a 100; a marca . da fonte vira nulo. | pontos (0 a 100) | 2012 a 2023 |
| `nota_padronizada_formacao_geral` | `Nota padronizada do curso - Formação Geral` / `nota_padronizada_de_formacao_geral` / `Nota Padronizada - FG` | número | Nota padronizada de formação geral do curso no Enade, de 0 a 5; as marcas ., - e #N/D da fonte viram nulo. | pontos (0 a 5) | 2012 a 2023 |
| `nota_bruta_componente_especifico` | `Nota Bruta do Curso - Componente Específico` / `nota_bruta_de_componente_especifico` / `Nota Bruta - CE` | número | Nota bruta do componente específico do curso no Enade, de 0 a 100; a marca . da fonte vira nulo. | pontos (0 a 100) | 2012 a 2023 |
| `nota_padronizada_componente_especifico` | `Nota padronizada do curso - Componente Específico` / `nota_padronizada_de_componente_especifico` / `Nota Padronizada - CE` | número | Nota padronizada do componente específico do curso no Enade, de 0 a 5; as marcas ., - e #N/D da fonte viram nulo. | pontos (0 a 5) | 2012 a 2023 |
| `nota_bruta_geral` | `nota_bruta_geral` / `Nota Bruta (Média da Nota Geral)` | número | Nota bruta geral do curso no Enade (formação geral e componente específico), de 0 a 100; a marca . da fonte vira nulo. | pontos (0 a 100) | 2012 a 2025 |
| `percentual_ingressantes_pais_ensino_superior` | `escolaridade_dos_pais_superior_dos_ingressantes_no_enem` / `de_ingressantes_cujos_pais_tem_ensino_superior` | número | Percentual de ingressantes cujos pais têm ensino superior, de 0 a 100; a marca . da fonte vira nulo. | % | 2012 |
| `nota_bruta_idd` | `nota_bruta_do_idd` / `nota_bruta_idd` | número | Nota bruta do IDD: diferença entre o desempenho observado e o esperado do curso; vai de valores negativos a positivos. A marca . da fonte vira nulo. | pontos | 2012 a 2023 |
| `percentual_infraestrutura` | `de_infraestrutura` | número | Percentual de infraestrutura do curso, de 0 a 100, na tabela de 2012 (cabeçalho original com o sinal de porcentagem); a marca . da fonte vira nulo. | % | 2012 |
| `percentual_organizacao_didatico_pedagogica` | `organizacao_didatico_pedagogica` | número | Percentual de organização didático-pedagógica do curso, de 0 a 100, na tabela de 2012; a marca . da fonte vira nulo. | % | 2012 |
| `percentual_doutores` | `doutores` / `de_doutores` | número | Percentual de docentes doutores do curso, de 0 a 100, na tabela de 2012. | % | 2012 |
| `percentual_mestres` | `de_mestres` | número | Percentual de docentes mestres do curso, de 0 a 100, na tabela de 2012. | % | 2012 |
| `percentual_regime_trabalho_integral_parcial` | `de_regime_de_trabalho_integral_parcial` / `regime_de_trabalho_minimo_parcial` | número | Percentual de docentes em regime de trabalho integral ou parcial (mínimo parcial), de 0 a 100, nas tabelas de 2012. | % | 2012 |
| `nome_regiao` | `Região do Curso` | texto | Nome da grande região do curso (Norte, Nordeste, Sudeste, Sul, Centro-Oeste), na planilha de 2013; a caixa varia entre os arquivos. | — | 2013 |
| `codigo_cursos_unidade` | `Cód. Cursos da Unidade` | texto | Código de identificação dos cursos da unidade de cálculo do indicador, na tabela de 2013. | — | 2013 |
| `numero_cursos_avaliados_trienio` | `Nr. de Cursos Avaliados no Triênio` | inteiro | Número de cursos da instituição avaliados no triênio, usado no IGC. | cursos | 2013 a 2014 |
| `alfa_proporcao_graduandos` | `alfa(Proporção de Graduandos)` / `alfa` / `Alfa (Proporção de Graduação)` | número | Proporção de graduandos da instituição (alfa) usada no IGC, de 0 a 1. | proporção (0 a 1) | 2013 a 2023 |
| `conceito_medio_graduacao` | `Conceito médio da Graduação` / `G_ies` / `Conceito Médio de Graduação` | número | Conceito médio da graduação da instituição, de 0 a 5, usado no IGC. | pontos (0 a 5) | 2013 a 2023 |
| `beta_proporcao_mestrandos_equivalente` | `beta(Proporção de Mestrandos - Equivalente)` / `beta` / `Beta (Proporção de Mestrado - Equivalente)` | número | Proporção de mestrandos equivalentes da instituição (beta) usada no IGC, de 0 a 1. | proporção (0 a 1) | 2013 a 2023 |
| `conceito_medio_mestrado` | `Conceito Médio do Mestrado` / `M` / `Conceito Médio de Mestrado` | número | Conceito médio do mestrado da instituição, de 0 a 5, usado no IGC. | pontos (0 a 5) | 2013 a 2023 |
| `conceito_medio_doutorado` | `Conceito Médio do doutorado` / `D` | número | Conceito médio do doutorado da instituição, de 0 a 5, usado no IGC. | pontos (0 a 5) | 2013 a 2023 |
| `nota_padronizada_geral` | `Nota Padronizada - Geral` | número | Nota padronizada geral do curso no Enade, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2014 a 2015 |
| `gama_proporcao_doutorandos_equivalente` | `gama(Proporção de Doutorandos - Equivalente)` / `gama` | número | Proporção de doutorandos equivalentes da instituição (gama) usada no IGC, de 0 a 1. | proporção (0 a 1) | 2014 a 2023 |
| `codigo_curso` | `codigo_do_curso` | texto | Código do curso no cadastro do Inep (e-MEC), sem zeros à esquerda. | — | 2015 a 2026 |
| `modalidade_ensino` | `modalidade_de_ensino` | texto | Modalidade de ensino do curso por extenso (Educação Presencial, Educação a Distância). | — | 2015 a 2026 |
| `numero_concluintes_participantes_enem` | `concluintes_participantes_com_nota_no_enem` / `Nº de Concluintes Participantes com nota no Enem` | inteiro | Número de concluintes participantes do Enade que têm nota do Enem, usada no cálculo do IDD. | estudantes | 2015 a 2023 |
| `nota_bruta_organizacao_didatico_pedagogica` | `nota_bruta_organizacao_didatico_pedagogica` / `nota_bruta_org_didatico_pedagogica` | número | Nota bruta de organização didático-pedagógica do CPC (resposta dos estudantes), de 0 a 6 aproximadamente; a marca - da fonte vira nulo. | pontos | 2015 a 2023 |
| `nota_bruta_infraestrutura` | `nota_bruta_infraestrutura_e_instalacoes_fisicas` / `nota_bruta_infraestrutura` | número | Nota bruta de infraestrutura e instalações físicas do CPC (resposta dos estudantes), de 0 a 6 aproximadamente; a marca - da fonte vira nulo. | pontos | 2015 a 2023 |
| `nota_bruta_oportunidades_ampliacao_formacao` | `nota_bruta_oportunidades_de_ampliacao_da_formacao` / `Nota Bruta – Oportunidade de Ampliação da Formação` / `nota_bruta_oport_ampliacao` | número | Nota bruta de oportunidades de ampliação da formação do CPC, de 0 a 6 aproximadamente; a marca - da fonte vira nulo. | pontos | 2015 a 2023 |
| `nota_padronizada_oportunidades_ampliacao_formacao` | `nota_padronizada_oportunidades_de_ampliacao_da_formacao` / `Nota Padronizada - Oportunidade de Ampliação da Formação` / `nota_padronizada_oport_ampliacao` | número | Nota padronizada de oportunidades de ampliação da formação do CPC, de 0 a 5; a marca - da fonte vira nulo. | pontos (0 a 5) | 2015 a 2023 |
| `ano_edicao` | `Edição` | inteiro | Ano da edição do indicador (coluna Edição das planilhas de 2017). | — | 2017 |
| `proporcao_concluintes_participantes_enem` | `Proporção de Concluintes participantes com nota no Enem` / `percentual_de_concluintes_participantes_com_nota_no_enem` | número | Proporção de concluintes participantes do Enade que têm nota do Enem, de 0 a 1 (em uma edição de 2022 aparece valor até 1,5, como a fonte publica). | proporção (0 a 1) | 2015 a 2023 |
| `idd_continuo` | `IDD (Contínuo)` | número | IDD contínuo (nota do IDD na escala de 0 a 5). | pontos (0 a 5) | 2017 a 2023 |
| `cebas` | `Entidade Beneficiente de Assistência Social (CEBAS)` / `CEBAS` | texto | Indicação de entidade beneficente de assistência social (CEBAS) da instituição: Sim, Não ou X, com - ou texto explicativo quando não se aplica; mantida como a fonte publica. | — | 2021 a 2026 |
| `coluna_x` | `X` | texto | Coluna da planilha de 2021 com o cabeçalho X e sem nenhum valor. | — | 2021 |
| `grau_academico` | `Grau acadêmico` | texto | Grau acadêmico do curso (Bacharelado, Licenciatura, Tecnológico); as edições escrevem em maiúsculas ou minúsculas de formas diferentes. | — | 2021 a 2026 |
| `numero_concluintes_acima_padrao` | `Total Concluinte Acima do Padrão` | inteiro | Total de concluintes acima do padrão de proficiência, no Enade de Medicina de 2025. | estudantes | 2025 |
| `proporcao_concluintes_acima_padrao` | `Percentual Concluintes Acima do Padrão` | número | Proporção de concluintes acima do padrão de proficiência, de 0 a 1, no Enade de Medicina de 2025 (cabeçalho original: percentual). | proporção (0 a 1) | 2025 |
| `numero_concluintes_igual_acima_padrao_1_proficiencia` | `Total de Concluinte  Igual ou Acima do Padrão 1 de Proficiência` | inteiro | Total de concluintes iguais ou acima do padrão 1 de proficiência, no Enade de licenciaturas. | estudantes | — |
| `proporcao_concluintes_igual_acima_padrao_1_proficiencia` | `Percentual de Concluintes Igual ou Acima do Padrão 1 de Proficiência` | número | Proporção de concluintes iguais ou acima do padrão 1 de proficiência, de 0 a 1, no Enade de licenciaturas (cabeçalho original: percentual). | proporção (0 a 1) | — |
| `numero_concluintes_igual_acima_padrao` | `Total de Concluinte  Igual ou Acima do Padrão` | inteiro | Total de concluintes iguais ou acima do padrão de proficiência, no Conceito Enamed de 2026 (Medicina). | estudantes | 2026 |
| `proporcao_concluintes_igual_acima_padrao` | `Percentual de Concluintes Igual ou Acima do Padrão` | número | Proporção de concluintes iguais ou acima do padrão de proficiência, de 0 a 1, no Conceito Enamed de 2026 (cabeçalho original: percentual). | proporção (0 a 1) | 2026 |
| `numero_matriculas` | `Nr. de Matrículas` | inteiro | Número de matrículas do curso na tabela do CPC de 2014; o CSV escreve milhares com ponto (1.259) e a planilha traz o inteiro. | matrículas | — |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/qualidade-educacao-superior`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha ou do CSV que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`.`, `-`, `#N/D`) viram nulo nas colunas numéricas. O ano que algumas planilhas trazem na coluna `ano_indicador` pode diferir da partição `ano`, que vem do nome do arquivo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou. Algumas junções são aproximações de conceitos equivalentes entre eras (por exemplo, as proporções de docentes mestres e doutores de 2008 a 2011 e a nota bruta de mestres e doutores de 2012 em diante, ambas de 0 a 1); a descrição de cada coluna diz o que ela reúne.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): notas e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos, siglas e conceitos em faixa em texto. Valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Sem conceito (`SC`).** As colunas de conceito em faixa (`conceito_enade_faixa`, `conceito_idd_faixa`, `cpc_faixa`, `igc_faixa`) são texto porque guardam `SC` (sem conceito) junto de 1 a 5; em `cpc_faixa` a tabela de 2012 traz também situações por extenso (curso de unidade não reconhecida, descredenciada). Nas colunas numéricas contínuas, os marcadores `.`, `-` e `#N/D` da fonte, que coincidem com `SC`, viram nulo.
- **Cabeçalhos trocados em 2010.** Na tabela `tabela-enade-cpc-2010` a fonte rotula a coluna da sigla da UF como código da UF e a do código numérico como UF. Como o contrato casa pelo cabeçalho, nessa tabela `sigla_uf` traz o código numérico e a sigla está em `sigla_uf_cabecalho_codigo_uf` (coluna que só existe nela). Na tabela de 2009 `sigla_uf` pode trazer várias siglas separadas por vírgula.
- **Percentual e proporção.** As colunas `proporcao_avaliam_bem_plano_ensino` e `proporcao_avaliam_infraestrutura_adequada` são número (proporção de 0 a 1) em todas as tabelas, de 2007 a 2011: nas tabelas de 2007 e 2008 a planilha traz a fração. Alguns CSV escrevem o percentual com o sinal de `%` e a escala de 0 a 100 (`50,00%` em 2008; `80,0%` na proporção de concluintes com nota do Enem do CPC 2014), e por isso o conversor lê só a planilha da mesma publicação (o CSV é cópia em formato pior e fica sem Parquet); o sinal de `%` não é removido, para que as duas escalas não se misturem na mesma coluna.
- **Escalas que mudam.** `igc_continuo` vai de cerca de 150 a 440 na tabela de 2008 e de 0 a 5 nas seguintes; confira o *Período*. As colunas `ano_indicador` e `ano_edicao` repetem o ano que a planilha escreve, e `ano_indicador` difere da partição `ano` em alguns arquivos.
- **Dois formatos do mesmo dado.** O catálogo traz o mesmo conteúdo em CSV e em XLS(X) para várias edições, e o lake guarda um Parquet para cada um; os dois têm as mesmas colunas, e o CSV pode ter menos precisão (por exemplo, milhares escritos com ponto). Filtre um dos arquivos para não contar duas vezes.
- **Arquivos sem partição `ano`.** Sete arquivos (`cpc2013`, `cpc2014` em CSV e planilha, `portal-cpc-edicao2018` em CSV e planilha, `portal-igc-edicao2018` e `conceito-enade-licenciaturas`) não trazem o ano num formato que o conversor reconheça no nome e ficam na raiz do dataset, sem a partição `ano`; leia a coluna `ano_indicador` ou o nome do arquivo para saber a edição.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata de cada indicador.

## Exemplos

Primeiras linhas do arquivo `indicadores-qualidade-educacao-superior-conceito-enade-medicina-2025.parquet` da edição mais recente do lake (ano 2025):

```python
import duckdb

duckdb.sql("""
    SELECT ano_indicador, codigo_area_enquadramento, nome_area_enquadramento
    FROM read_parquet('lake/inep/qualidade-educacao-superior/ano=2025/indicadores-qualidade-educacao-superior-conceito-enade-medicina-2025.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
