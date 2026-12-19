---
dataset:
  id: enem
  fonte: inep
  titulo: Enem — microdados
  resumo: 'Microdados do Exame Nacional do Ensino Médio: participantes, questionário socioeconômico, notas e itens das provas, de 1998 em diante.'
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; uma edição por ano, publicada depois da aplicação
  cobertura:
    inicio: '1998'
    fim: '2025'
  unidade: um participante do Enem numa edição (arquivos de participantes e resultados); um item de prova (arquivo de itens)
  granularidade:
    espacial: participante, com escola e UF de aplicação conforme a edição; sem município de residência desde 2024
    temporal: ano da edição
  formato_bruto: ZIP anual com pastas DADOS, DICIONÁRIO, INPUTS e documentos; os dados vêm em CSV com ponto e vírgula (latin-1); o ZIP de 2025 usa compressão Deflate64
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 793
  unidades_de_medida:
    nota_ciencias_humanas: pontos
    nota_ciencias_natureza: pontos
    nota_linguagens_codigos: pontos
    nota_matematica: pontos
    nota_prova_objetiva: pontos
    percentual_competencia_1: '%'
    percentual_competencia_2: '%'
    percentual_competencia_3: '%'
    percentual_competencia_4: '%'
    percentual_competencia_5: '%'
    nota_competencia_1: pontos
    nota_competencia_2: pontos
    nota_competencia_3: pontos
    nota_competencia_4: pontos
    nota_competencia_5: pontos
    nota_redacao: pontos
  dados_pessoais:
  - coluna: codigo_inscricao
    categoria: identificador do participante (a fonte o substitui por uma máscara sequencial)
  - coluna: sexo
    categoria: sexo do participante
  - coluna: codigo_cor_raca
    categoria: cor ou raça declarada
  - coluna: codigo_estado_civil
    categoria: estado civil
  - coluna: codigo_faixa_etaria
    categoria: idade ou faixa etária
  - coluna: codigo_municipio_ibge_residencia
    categoria: local de nascimento ou residência
  - coluna: nome_municipio_residencia
    categoria: local de nascimento ou residência
  - coluna: codigo_uf_residencia
    categoria: local de nascimento ou residência
  - coluna: sigla_uf_residencia
    categoria: local de nascimento ou residência
  eras:
  - desde: '2009'
    mudanca: 'reformulação do exame: 180 questões objetivas em quatro áreas e redação, em dois dias; surge o arquivo de itens da prova'
  - desde: '2020'
    mudanca: 'modelo simplificado de microdados (LGPD): saem variáveis que facilitavam a identificação do participante'
  - desde: '2024'
    mudanca: o ZIP passa a ter PARTICIPANTES e RESULTADOS, sem chave em comum; NU_IDADE vira TP_FAIXA_ETARIA; saem os municípios de nascimento e de residência; volta o código da escola de conclusão
  revisado_em: '2026-11-15'
  versao_fetcher: 0.7.1
---

# Enem — microdados

## Resumo

Microdados anuais do Exame Nacional do Ensino Médio (Enem), publicados pelo Inep. Cada edição traz, por participante, as características informadas na inscrição, as respostas ao questionário socioeconômico e as notas das provas objetivas e da redação; a partir de 2009 traz também um arquivo com os itens das provas. O Inep os descreve como o menor nível de desagregação dos dados do exame.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/enem` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; uma edição por ano, publicada depois da aplicação |
| Cobertura | 1998 a 2025 |
| Unidade (uma linha) | um participante do Enem numa edição (arquivos de participantes e resultados); um item de prova (arquivo de itens) |
| Granularidade | espacial: participante, com escola e UF de aplicação conforme a edição; sem município de residência desde 2024; temporal: ano da edição |
| Formato bruto | ZIP anual com pastas DADOS, DICIONÁRIO, INPUTS e documentos; os dados vêm em CSV com ponto e vírgula (latin-1); o ZIP de 2025 usa compressão Deflate64 |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 771 |
| Unidades de medida | `nota_ciencias_humanas`: pontos; `nota_ciencias_natureza`: pontos; `nota_linguagens_codigos`: pontos; `nota_matematica`: pontos; `nota_prova_objetiva`: pontos; `percentual_competencia_1`: %; `percentual_competencia_2`: %; `percentual_competencia_3`: %; `percentual_competencia_4`: %; `percentual_competencia_5`: %; `nota_competencia_1`: pontos; `nota_competencia_2`: pontos; `nota_competencia_3`: pontos; `nota_competencia_4`: pontos; `nota_competencia_5`: pontos; `nota_redacao`: pontos |
| Dados pessoais | `codigo_inscricao` (identificador do participante (a fonte o substitui por uma máscara sequencial)); `sexo` (sexo do participante); `codigo_cor_raca` (cor ou raça declarada); `codigo_estado_civil` (estado civil); `codigo_faixa_etaria` (idade ou faixa etária); `codigo_municipio_ibge_residencia` (local de nascimento ou residência); `nome_municipio_residencia` (local de nascimento ou residência); `codigo_uf_residencia` (local de nascimento ou residência); `sigla_uf_residencia` (local de nascimento ou residência) |
| Eras | 2009: reformulação do exame: 180 questões objetivas em quatro áreas e redação, em dois dias; surge o arquivo de itens da prova; 2020: modelo simplificado de microdados (LGPD): saem variáveis que facilitavam a identificação do participante; 2024: o ZIP passa a ter PARTICIPANTES e RESULTADOS, sem chave em comum; NU_IDADE vira TP_FAIXA_ETARIA; saem os municípios de nascimento e de residência; volta o código da escola de conclusão |
| Revisado em | 2026-11-15 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O fetcher baixa `https://download.inep.gov.br/microdados/microdados_enem_<ano>.zip` para os anos de 1998 a 2025 (padrão de URL sem exceções no catálogo).
- No bruto, o arquivo se chama `enem/enem-microdados_<ano>@AAAAMMDD.zip`, em que o sufixo é a data de modificação na fonte.
- Cada ZIP tem as pastas `DADOS` (CSV), `DICIONÁRIO` (xlsx e ods), `INPUTS` (leitura em SAS, SPSS e R), `LEIA-ME E DOCUMENTOS TÉCNICOS` e, desde as edições recentes, `PROVAS E GABARITOS`. O conversor lê só o que está em `DADOS`; as provas em texto para leitor de tela ficam de fora.
- O ZIP de 2023 tem `MICRODADOS_ENEM_2023.csv` com 1,78 GB descompactado; o de 2025, `RESULTADOS_2025.csv` com 2,1 GB e `PARTICIPANTES_2025.csv` com 513 MB (tamanhos lidos no índice do ZIP em 2026-11-15).

## Conteúdo

- **Até 2008:** um arquivo por edição (`microdados_enem_<ano>`), com a prova única de 63 questões interdisciplinares e o questionário socioeconômico.
- **2009 a 2023:** `microdados_enem_<ano>` (participante, questionário, escola, notas) e `itens_prova_<ano>` (um item por linha, com área, posição, gabarito e parâmetros). Em 2022 o ZIP traz também `quest_hab_estudo`, um questionário de hábitos de estudo.
- **2024 e 2025:** três arquivos: `participantes` (caracterização e questionário socioeconômico), `resultados` (escola de conclusão, provas, gabaritos e notas) e `itens_prova`. O Inep informa que `participantes` e `resultados` não têm chave de ligação em comum, de propósito, para preservar o anonimato.
- As notas das provas objetivas vêm da Teoria de Resposta ao Item (TRI); o Inep publica os procedimentos de cálculo nos documentos técnicos de cada edição.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas que a edição traz na fonte) |
|---|---|
| 1998 | `microdados_enem` (163) |
| 1999 | `microdados_enem` (156) |
| 2000 | `microdados_enem` (154) |
| 2001 | `microdados_enem` (276) |
| 2002 | `microdados_enem` (252) |
| 2003 | `microdados_enem` (222) |
| 2004 | `microdados_enem` (239) |
| 2005 | `microdados_enem` (257) |
| 2006 | `microdados_enem` (258) |
| 2007 | `microdados_enem` (258) |
| 2008 | `microdados_enem` (258) |
| 2009 | `itens_prova` (12); `microdados_enem` (339) |
| 2010 | `itens_prova` (13); `microdados_enem` (105) |
| 2011 | `itens_prova` (13); `microdados_enem` (128) |
| 2012 | `itens_prova` (13); `microdados_enem` (115) |
| 2013 | `itens_prova` (14); `microdados_enem` (130) |
| 2014 | `itens_prova` (14); `microdados_enem` (130) |
| 2015 | `itens_prova` (14); `microdados_enem` (105) |
| 2016 | `itens_prova` (14); `microdados_enem` (105) |
| 2017 | `itens_prova` (14); `microdados_enem` (78) |
| 2018 | `itens_prova` (14); `microdados_enem` (78) |
| 2019 | `itens_prova` (14); `microdados_enem` (76) |
| 2020 | `itens_prova` (15); `microdados_enem` (76) |
| 2021 | `itens_prova` (14); `microdados_enem` (76) |
| 2022 | `itens_prova` (14); `microdados_enem` (76); `quest_hab_estudo` (86) |
| 2023 | `itens_prova` (14); `microdados_enem` (76) |
| 2024 | `itens_prova` (14); `participantes` (38); `resultados` (42) |
| 2025 | `itens_prova` (14); `participantes` (38); `resultados` (70) |

## Variáveis

As descrições e os códigos vêm do dicionário de variáveis (xlsx) que cada ZIP traz; vale a edição mais recente que traz a variável.
A coluna *Arquivos* indica em quais arquivos do lake a coluna aparece (o nome do arquivo sem o ano). Como o conjunto muda entre edições, veja também a coluna *Período*.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano_realizacao` | `NU_ANO` | inteiro | Ano da edição do Enem, como gravado em cada arquivo de dados (a tabela de itens da prova e o questionário de hábitos de estudo de 2022 não trazem a coluna); a partição `ano` do lake traz o ano em todos os arquivos. | — | 1998 a 2025 |
| `codigo_inscricao` | `NU_INSCRICAO` | texto | Número de inscrição do participante (identificador, não um número para cálculo). | — | 1998 a 2025 |
| `codigo_faixa_etaria` | `TP_FAIXA_ETARIA` | texto | Faixa etária. Códigos: 1 = Menor de 17 anos; 2 = 17 anos; 3 = 18 anos; 4 = 19 anos; 5 = 20 anos; 6 = 21 anos; 7 = 22 anos; 8 = 23 anos; 9 = 24 anos; 10 = 25 anos; 11 = Entre 26 e 30 anos; 12 = Entre 31 e 35 anos; 13 = Entre 36 e 40 anos; 14 = Entre 41 e 45 anos; … (lista completa no dicionário da fonte). | — | 1998 a 2025 |
| `sexo` | `TP_SEXO` | texto | Sexo do participante: M = masculino; F = feminino (em algumas edições antigas a fonte grava 1 e 0). | — | 1998 a 2025 |
| `codigo_estado_civil` | `TP_ESTADO_CIVIL` | texto | Estado Civil. Códigos: 0 = Não informado; 1 = Solteiro(a); 2 = Casado(a)/Em união estável/Mora com companheiro(a); 3 = Divorciado(a)/Desquitado(a)/Separado(a); 4 = Viúvo(a). | — | 2010 a 2025 |
| `codigo_cor_raca` | `TP_COR_RACA` | texto | Cor/raça. Códigos: 0 = Não declarado; 1 = Branca; 2 = Preta; 3 = Parda; 4 = Amarela; 5 = Indígena. | — | 2010 a 2025 |
| `codigo_nacionalidade` | `TP_NACIONALIDADE` | texto | Nacionalidade. Códigos: 0 = Não informado; 1 = Brasileiro(a); 2 = Brasileiro(a) Naturalizado(a); 3 = Estrangeiro(a); 4 = Brasileiro(a) Nato(a), nascido(a) no exterior. | — | 2013 a 2025 |
| `codigo_tipo_situacao_conclusao_ensino_medio` | `TP_ST_CONCLUSAO` | texto | Situação de conclusão do Ensino Médio. Códigos: 1 = Já concluí o Ensino Médio; 2 = Estou cursando e concluirei o Ensino Médio em 2025; 3 = Estou cursando e concluirei o Ensino Médio após 2025; 4 = Não concluí e não estou cursando o Ensino Médio. | — | 1999 a 2025 |
| `codigo_tipo_ano_conclusao_ensino_medio` | `TP_ANO_CONCLUIU` | texto | Ano de Conclusão do Ensino Médio. Códigos: 0 = Não informado; 1 = 2024; 2 = 2023; 3 = 2022; 4 = 2021; 5 = 2020; 6 = 2019; 7 = 2018; 8 = 2017; 9 = 2016; 10 = 2015; 11 = 2014; 12 = 2013; 13 = 2012; 14 = 2011; 15 = 2010; 16 = 2009; 17 = 2008; 18 = 2007; 19 = Antes de 2007. | — | 2011 a 2025 |
| `ano_conclusao_ensino_medio` | `ANO_CONCLUIU` | inteiro | Ano de Conclusão do Ensino Médio. | — | 2013 |
| `codigo_tipo_ensino` | `TP_ENSINO` | texto | Tipo de instituição que concluiu ou concluirá o Ensino Médio. Códigos: 1 = Ensino Regular; 2 = Educação Especial - Modalidade Substitutiva. | — | 2006 a 2025 |
| `codigo_tipo_escola` | `TP_ESCOLA` | texto | Tipo de escola do Ensino Médio. Códigos: 1 = Não Respondeu; 2 = Pública; 3 = Privada. | — | 2011 a 2023 |
| `participou_como_treineiro` | `IN_TREINEIRO` | lógico | Indica se o inscrito fez a prova com intuito de apenas treinar seus conhecimentos. Códigos: 0 = Não; 1 = Sim. | — | 2015 a 2025 |
| `solicitou_certificacao_ensino_medio` | `IN_CERTIFICADO` | lógico | Indicador de solicitação de certificação no Ensino Médio. Códigos: 1 = Sim; 0 = Não. | — | 2009 a 2016 |
| `nome_entidade_certificadora` | `NO_ENTIDADE_CERTIFICACAO` | texto | Nome da Entidade Certificadora. | — | 2011 a 2016 |
| `codigo_uf_entidade_certificadora` | `CO_UF_ENTIDADE_CERTIFICACAO` | texto | Código da Unidade da Federação da Entidade Certificadora. | — | 2011 a 2016 |
| `sigla_uf_entidade_certificadora` | `SG_UF_ENTIDADE_CERTIFICACAO` | texto | Sigla da Unidade da Federação da Entidade Certificadora. | — | 2011 a 2016 |
| `codigo_municipio_ibge_residencia` | `CO_MUNICIPIO_RESIDENCIA` | texto | Código IBGE (7 dígitos) do município em que o inscrito mora. | — | 1998 a 2007 |
| `codigo_uf_residencia` | `CO_UF_RESIDENCIA` | texto | Código da Unidade da Federação da residência do inscrito. | — | 1998 a 2007 |
| `nome_municipio_residencia` | `NO_MUNICIPIO_RESIDENCIA` | texto | Nome do município em que o inscrito mora. | — | 1998 a 2007 |
| `sigla_uf_residencia` | `SG_UF_RESIDENCIA` | texto | Sigla da Unidade da Federação da residência do inscrito. | — | 1998 a 2007 |
| `codigo_escola` | `CO_ESCOLA` | texto | Código da Escola de conclusão do ensino médio. | — | 2024 a 2025 |
| `codigo_municipio_ibge_escola` | `CO_MUNICIPIO_ESC` | texto | Código do município da escola. | — | 2001 a 2025 |
| `codigo_tipo_dependencia_administrativa_escola` | `TP_DEPENDENCIA_ADM_ESC` | texto | Dependência administrativa (Escola). Códigos: 1 = Federal; 2 = Estadual; 3 = Municipal; 4 = Privada. | — | 2001 a 2025 |
| `codigo_tipo_localizacao_escola` | `TP_LOCALIZACAO_ESC` | texto | Localização (Escola). Códigos: 1 = Urbana; 2 = Rural. | — | 2001 a 2025 |
| `codigo_tipo_situacao_funcionamento_escola` | `TP_SIT_FUNC_ESC` | texto | Situação de funcionamento (Escola). Códigos: 1 = Em atividade; 2 = Paralisada; 3 = Extinta; 4 = Escola extinta em anos anteriores. | — | 2001 a 2025 |
| `codigo_uf_escola` | `CO_UF_ESC` | texto | Código da Unidade da Federação da escola. Códigos: 11 = Rondônia; 12 = Acre; 13 = Amazonas; 14 = Roraima; 15 = Pará; 16 = Amapá; 17 = Tocantins; 21 = Maranhão; 22 = Piauí; 23 = Ceará; 24 = Rio Grande do Norte; 25 = Paraíba; 26 = Pernambuco; 27 = Alagoas; 28 = Sergipe; 29 = Bahia; 31 = Minas Gerais; … (lista completa no dicionário da fonte). | — | 2001 a 2025 |
| `nome_municipio_escola` | `NO_MUNICIPIO_ESC` | texto | Nome do município da escola. | — | 2001 a 2025 |
| `sigla_uf_escola` | `SG_UF_ESC` | texto | Sigla da Unidade da Federação da escola. Códigos: AC = Acre; AL = Alagoas; AM = Amazonas; AP = Amapá; BA = Bahia; CE = Ceará; DF = Distrito Federal; ES = Espírito Santo; GO = Goiás; MA = Maranhão; MG = Minas Gerais; MS = Mato Grosso do Sul; MT = Mato Grosso; PA = Pará; PB = Paraíba; PE = Pernambuco; … (lista completa no dicionário da fonte). | — | 2001 a 2025 |
| `codigo_municipio_ibge_prova` | `CO_MUNICIPIO_PROVA` | texto | Código do município da aplicação da prova. | — | 2008 a 2025 |
| `codigo_prova` | `CO_PROVA` | texto | Código identificador da prova. | — | 1998 a 2025 |
| `codigo_uf_prova` | `CO_UF_PROVA` | texto | Código da Unidade da Federação da aplicação da prova. Códigos: 11 = Rondônia; 12 = Acre; 13 = Amazonas; 14 = Roraima; 15 = Pará; 16 = Amapá; 17 = Tocantins; 21 = Maranhão; 22 = Piauí; 23 = Ceará; 24 = Rio Grande do Norte; 25 = Paraíba; 26 = Pernambuco; 27 = Alagoas; 28 = Sergipe; 29 = Bahia; 31 = Minas Gerais; … (lista completa no dicionário da fonte). | — | 2008 a 2025 |
| `cor_prova` | `TX_COR` | texto | Cor da prova. | — | 2009 a 2025 |
| `nome_municipio_prova` | `NO_MUNICIPIO_PROVA` | texto | Nome do município da aplicação da prova. | — | 2008 a 2025 |
| `posicao_item_prova` | `CO_POSICAO` | inteiro | Posição do item na prova. | — | 2009 a 2025 |
| `sigla_uf_prova` | `SG_UF_PROVA` | texto | Sigla da Unidade da Federação da aplicação da prova. Códigos: RO = Rondônia; AC = Acre; AM = Amazonas; RR = Roraima; PA = Pará; AP = Amapá; TO = Tocantins; MA = Maranhão; PI = Piauí; CE = Ceará; RN = Rio Grande do Norte; PB = Paraíba; PE = Pernambuco; AL = Alagoas; SE = Sergipe; BA = Bahia; MG = Minas Gerais; … (lista completa no dicionário da fonte). | — | 2008 a 2025 |
| `codigo_lingua_estrangeira` | `TP_LINGUA` | texto | Língua Estrangeira. Códigos: 0 = Inglês; 1 = Espanhol. | — | 2010 a 2025 |
| `codigo_tipo_presenca_ciencias_humanas` | `TP_PRESENCA_CH` | texto | Presença na prova objetiva de Ciências Humanas. Códigos: 0 = Faltou à prova; 1 = Presente na prova; 2 = Eliminado na prova. | — | 2009 a 2025 |
| `codigo_tipo_presenca_ciencias_natureza` | `TP_PRESENCA_CN` | texto | Presença na prova objetiva de Ciências da Natureza. Códigos: 0 = Faltou à prova; 1 = Presente na prova; 2 = Eliminado na prova. | — | 2009 a 2025 |
| `codigo_tipo_presenca_linguagens_codigos` | `TP_PRESENCA_LC` | texto | Presença na prova objetiva de Linguagens e Códigos. Códigos: 0 = Faltou à prova; 1 = Presente na prova; 2 = Eliminado na prova. | — | 2009 a 2025 |
| `codigo_tipo_presenca_matematica` | `TP_PRESENCA_MT` | texto | Presença na prova objetiva de Matemática. Códigos: 0 = Faltou à prova; 1 = Presente na prova; 2 = Eliminado na prova. | — | 2009 a 2025 |
| `codigo_tipo_presenca_prova_objetiva` | `TP_PRESENCA` | texto | Presença a prova objetiva. Códigos: 0 = Faltou à prova; 1 = Presente à prova. | — | 1998 a 2008 |
| `codigo_prova_ciencias_humanas` | `CO_PROVA_CH` | texto | Código do tipo de prova de Ciências Humanas. Códigos: 1447 = Azul; 1448 = Amarela; 1449 = Branca; 1450 = Verde; 1451 = Laranja - Ampliada; 1452 = Laranja - Superampliada; 1454 = Laranja - Adaptada Ledor; 1455 = Roxo - Videoprova - Libras; 1495 = Laranja - Atendimento Especializado; 1539 = Azul (Reaplicação); … (lista completa no dicionário da fonte). | — | 2009 a 2025 |
| `codigo_prova_ciencias_natureza` | `CO_PROVA_CN` | texto | Código do tipo de prova de Ciências da Natureza. Códigos: 1483 = Azul; 1484 = Amarela; 1485 = Verde; 1486 = Cinza; 1487 = Laranja - Ampliada; 1488 = Laranja - Superampliada; 1490 = Laranja - Adaptada Ledor; 1491 = Roxo - Videoprova - Libras; 1498 = Laranja - Atendimento Especializado; 1569 = Azul (Reaplicação); … (lista completa no dicionário da fonte). | — | 2009 a 2025 |
| `codigo_prova_linguagens_codigos` | `CO_PROVA_LC` | texto | Código do tipo de prova de Linguagens e Códigos. Códigos: 1459 = Azul; 1460 = Amarela; 1461 = Verde; 1462 = Branca; 1463 = Laranja - Ampliada; 1464 = Laranja - Superampliada; 1466 = Laranja - Adaptada Ledor; 1467 = Roxo - Videoprova - Libras; 1496 = Laranja - Atendimento Especializado; 1549 = Azul (Reaplicação); … (lista completa no dicionário da fonte). | — | 2009 a 2025 |
| `codigo_prova_matematica` | `CO_PROVA_MT` | texto | Código do tipo de prova de Matemática. Códigos: 1471 = Azul; 1472 = Amarela; 1473 = Verde; 1474 = Cinza; 1475 = Laranja - Ampliada; 1476 = Laranja - Superampliada; 1478 = Laranja - Adaptada Ledor; 1479 = Roxo - Videoprova - Libras; 1497 = Laranja - Atendimento Especializado; 1559 = Azul (Reaplicação); … (lista completa no dicionário da fonte). | — | 2009 a 2025 |
| `nota_ciencias_humanas` | `NU_NOTA_CH` | número | Nota da prova de Ciências Humanas. | pontos | 2009 a 2025 |
| `nota_ciencias_natureza` | `NU_NOTA_CN` | número | Nota da prova de Ciências da Natureza. | pontos | 2009 a 2025 |
| `nota_linguagens_codigos` | `NU_NOTA_LC` | número | Nota da prova de Linguagens e Códigos. | pontos | 2009 a 2025 |
| `nota_matematica` | `NU_NOTA_MT` | número | Nota da prova de Matemática. | pontos | 2009 a 2025 |
| `nota_prova_objetiva` | `NU_NOTA_OBJETIVA` | número | Nota da prova objetiva. | pontos | 1998 a 2008 |
| `vetor_gabarito_prova_ciencias_humanas` | `TX_GABARITO_CH` | texto | Vetor com o gabarito da parte objetiva da prova de Ciências Humanas. | — | 2009 a 2025 |
| `vetor_gabarito_prova_ciencias_natureza` | `TX_GABARITO_CN` | texto | Vetor com o gabarito da parte objetiva da prova de Ciências da Natureza. | — | 2009 a 2025 |
| `vetor_gabarito_prova_linguagens_codigos` | `TX_GABARITO_LC` | texto | Vetor com o gabarito da parte objetiva da prova de Linguagens e Códigos. | — | 2009 a 2025 |
| `vetor_gabarito_prova_matematica` | `TX_GABARITO_MT` | texto | Vetor com o gabarito da parte objetiva da prova de Matemática. | — | 2009 a 2025 |
| `vetor_gabarito_prova_objetiva` | `TX_GABARITO_OBJETIVA` | texto | Vetor com o gabarito da parte objetiva da prova. | — | 1998 a 2008 |
| `vetor_respostas_prova_ciencias_humanas` | `TX_RESPOSTAS_CH` | texto | Vetor com as respostas da parte objetiva da prova de Ciências Humanas. | — | 2009 a 2025 |
| `vetor_respostas_prova_ciencias_natureza` | `TX_RESPOSTAS_CN` | texto | Vetor com as respostas da parte objetiva da prova de Ciências da Natureza. | — | 2009 a 2025 |
| `vetor_respostas_prova_linguagens_codigos` | `TX_RESPOSTAS_LC` | texto | Vetor com as respostas da parte objetiva da prova de Linguagens e Códigos. | — | 2009 a 2025 |
| `vetor_respostas_prova_matematica` | `TX_RESPOSTAS_MT` | texto | Vetor com as respostas da parte objetiva da prova de Matemática. | — | 2009 a 2025 |
| `vetor_respostas_prova_objetiva` | `TX_RESPOSTAS_OBJETIVA` | texto | Vetor com as respostas da parte objetiva da prova. | — | 1998 a 2008 |
| `percentual_competencia_1` | `VL_PERC_COMP1` | número | Nota da competência 1 da prova objetiva, em percentual (de 0 a 100); a fonte a chama de nota da competência. | % | 1998 a 2008 |
| `percentual_competencia_2` | `VL_PERC_COMP2` | número | Nota da competência 2 da prova objetiva, em percentual (de 0 a 100); a fonte a chama de nota da competência. | % | 1998 a 2008 |
| `percentual_competencia_3` | `VL_PERC_COMP3` | número | Nota da competência 3 da prova objetiva, em percentual (de 0 a 100); a fonte a chama de nota da competência. | % | 1998 a 2008 |
| `percentual_competencia_4` | `VL_PERC_COMP4` | número | Nota da competência 4 da prova objetiva, em percentual (de 0 a 100); a fonte a chama de nota da competência. | % | 1998 a 2008 |
| `percentual_competencia_5` | `VL_PERC_COMP5` | número | Nota da competência 5 da prova objetiva, em percentual (de 0 a 100); a fonte a chama de nota da competência. | % | 1998 a 2008 |
| `codigo_tipo_status_redacao` | `TP_STATUS_REDACAO` | texto | Situação da redação do participante. Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 1998 a 2025 |
| `nota_competencia_1` | `NU_NOTA_COMP1` | número | Nota média da competência 1 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) – Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | pontos | 1998 a 2025 |
| `nota_competencia_2` | `NU_NOTA_COMP2` | número | Nota média da competência 2 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | pontos | 1998 a 2025 |
| `nota_competencia_3` | `NU_NOTA_COMP3` | número | Nota média da competência 3 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | pontos | 1998 a 2025 |
| `nota_competencia_4` | `NU_NOTA_COMP4` | número | Nota média da competência 4 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | pontos | 1998 a 2025 |
| `nota_competencia_5` | `NU_NOTA_COMP5` | número | Nota média da competência 5 obtida a partir dos avaliadores considerados válidos para o cálculo (conforme regras do edital) - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | pontos | 1998 a 2025 |
| `nota_redacao` | `NU_NOTA_REDACAO` | número | Nota final da prova de redação. | pontos | 1998 a 2025 |
| `codigo_tipo_status_redacao_avaliador_1` | `TP_STATUS_REDACAO_AV1` | texto | Situação da redação do participante atribuída pelo avaliador 1. Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2025 |
| `codigo_tipo_status_redacao_avaliador_2` | `TP_STATUS_REDACAO_AV2` | texto | Situação da redação do participante atribuída pelo avaliador 2. Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2025 |
| `codigo_tipo_status_redacao_avaliador_3` | `TP_STATUS_REDACAO_AV3` | texto | Situação da redação do participante atribuída pelo avaliador 3 (se convocado). Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2025 |
| `codigo_tipo_status_redacao_avaliador_4` | `TP_STATUS_REDACAO_AV4` | texto | Situação da redação do participante atribuída por banca composta por 3 avaliadores (se convocada). Códigos: 1 = Sem problemas; 2 = Anulada; 3 = Cópia Texto Motivador; 4 = Em Branco; 6 = Fuga ao tema; 7 = Não atendimento ao tipo textual; 8 = Texto insuficiente; 9 = Parte desconectada. | — | 2025 |
| `nota_competencia_1_avaliador_1` | `NU_NOTA_COMP1_AV1` | número | Nota da competência 1 atribuída pelo avaliador 1 - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2025 |
| `nota_competencia_1_avaliador_2` | `NU_NOTA_COMP1_AV2` | número | Nota da competência 1 atribuída pelo avaliador 2 - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2025 |
| `nota_competencia_1_avaliador_3` | `NU_NOTA_COMP1_AV3` | número | Nota da competência 1 atribuída pelo avaliador 3 (se convocado) - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2025 |
| `nota_competencia_1_avaliador_4` | `NU_NOTA_COMP1_AV4` | número | Nota da competência 1 atribuída por banca composta por 3 avaliadores (se convocada) - Demonstrar domínio da modalidade escrita formal da Língua Portuguesa. | — | 2025 |
| `nota_competencia_2_avaliador_1` | `NU_NOTA_COMP2_AV1` | número | Nota da competência 2 atribuída pelo avaliador 1 - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2025 |
| `nota_competencia_2_avaliador_2` | `NU_NOTA_COMP2_AV2` | número | Nota da competência 2 atribuída pelo avaliador 2 - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2025 |
| `nota_competencia_2_avaliador_3` | `NU_NOTA_COMP2_AV3` | número | Nota da competência 2 atribuída pelo avaliador 3 (se convocado) - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2025 |
| `nota_competencia_2_avaliador_4` | `NU_NOTA_COMP2_AV4` | número | Nota da competência 2 por banca composta por 3 avaliadores (se convocada) - Compreender a proposta de redação e aplicar conceitos das várias áreas de conhecimento para desenvolver o tema, dentro dos limites estruturais do texto dissertativo-argumentativo em prosa. | — | 2025 |
| `nota_competencia_3_avaliador_1` | `NU_NOTA_COMP3_AV1` | número | Nota da competência 3 atribuída pelo avaliador 1 - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2025 |
| `nota_competencia_3_avaliador_2` | `NU_NOTA_COMP3_AV2` | número | Nota da competência 3 atribuída pelo avaliador 2 - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2025 |
| `nota_competencia_3_avaliador_3` | `NU_NOTA_COMP3_AV3` | número | Nota da competência 3 atribuída pelo avaliador 3 (se convocado) - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2025 |
| `nota_competencia_3_avaliador_4` | `NU_NOTA_COMP3_AV4` | número | Nota da competência 3 por banca composta por 3 avaliadores (se convocada) - Selecionar, relacionar, organizar e interpretar informações, fatos, opiniões e argumentos em defesa de um ponto de vista. | — | 2025 |
| `nota_competencia_4_avaliador_1` | `NU_NOTA_COMP4_AV1` | número | Nota da competência 4 atribuída pelo avaliador 1 - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2025 |
| `nota_competencia_4_avaliador_2` | `NU_NOTA_COMP4_AV2` | número | Nota da competência 4 atribuída pelo avaliador 2 - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2025 |
| `nota_competencia_4_avaliador_3` | `NU_NOTA_COMP4_AV3` | número | Nota da competência 4 atribuída pelo avaliador 3 (se convocado) - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2025 |
| `nota_competencia_4_avaliador_4` | `NU_NOTA_COMP4_AV4` | número | Nota da competência 4 por banca composta por 3 avaliadores (se convocada) - Demonstrar conhecimento dos mecanismos linguísticos necessários para a construção da argumentação. | — | 2025 |
| `nota_competencia_5_avaliador_1` | `NU_NOTA_COMP5_AV1` | número | Nota da competência 5 atribuída pelo avaliador 1 - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2025 |
| `nota_competencia_5_avaliador_2` | `NU_NOTA_COMP5_AV2` | número | Nota da competência 5 atribuída pelo avaliador 2 - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2025 |
| `nota_competencia_5_avaliador_3` | `NU_NOTA_COMP5_AV3` | número | Nota da competência 5 atribuída pelo avaliador 3 (se convocado) - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2025 |
| `nota_competencia_5_avaliador_4` | `NU_NOTA_COMP5_AV4` | número | Nota da competência 5 por banca composta por 3 avaliadores (se convocada) - Elaborar proposta de intervenção para o problema abordado, respeitando os direitos humanos. | — | 2025 |
| `nota_redacao_avaliador_1` | `NU_NOTA_AV1` | número | Nota da prova de redação atribuída pelo avaliador 1. | — | 2025 |
| `nota_redacao_avaliador_2` | `NU_NOTA_AV2` | número | Nota da prova de redação atribuída pelo avaliador 2. | — | 2025 |
| `nota_redacao_avaliador_3` | `NU_NOTA_AV3` | número | Nota da prova de redação atribuída pelo avaliador 3 (se convocado). | — | 2025 |
| `nota_redacao_avaliador_4` | `NU_NOTA_AV4` | número | Nota da prova de redação atribuída por banca composta por 3 avaliadores (se convocada). | — | 2025 |
| `respondeu_questionario_socioeconomico` | `IN_QSE` | lógico | Resposta ao Questionário Socioeconômico. Códigos: 1 = Respondeu o questionário socioecômico; 0 = Não respondeu o questionário socioecômico. | — | 1998 a 2009 |
| `resposta_questao_001` | `Q001` | texto | Até que série seu pai, ou o homem responsável por você, estudou? Códigos: A = Nunca estudou; B = Não completou a 4ª série/5º ano do Ensino Fundamental; C = Completou a 4ª série/5º ano, mas não completou a 8ª série/9º ano do Ensino Fundamental; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_002` | `Q002` | texto | Até que série sua mãe, ou a mulher responsável por você, estudou? Códigos: A = Nunca estudou; B = Não completou a 4ª série/5º ano do Ensino Fundamental; C = Completou a 4ª série/5º ano, mas não completou a 8ª série/9º ano do Ensino Fundamental; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_003` | `Q003` | texto | A partir da apresentação de algumas ocupações divididas em grupos ordenados, indique o grupo que contempla a ocupação mais próxima da ocupação do seu pai ou do homem responsável por você. (Se ele não estiver trabalhando, escolha uma ocupação pensando no último trabalho dele). Códigos: A = Grupo 1: Lavrador, agricultor sem empregados, bóia fria, criador de animais (gado, porcos, galinhas, ovelhas, cavalos etc.), apicultor, pescador, lenhador, seringueiro, extrativista; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_004` | `Q004` | texto | A partir da apresentação de algumas ocupações divididas em grupos ordenados, indique o grupo que contempla a ocupação mais próxima da ocupação da sua mãe ou da mulher responsável por você. (Se ela não estiver trabalhando, escolha uma ocupação pensando no último trabalho dela). Códigos: A = Grupo 1: Lavradora, agricultora sem empregados, bóia fria, criadora de animais (gado, porcos, galinhas, ovelhas, cavalos etc.), apicultora, pescadora, lenhadora, seringueira, extrativista; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_005` | `Q005` | texto | Incluindo você, quantas pessoas moram atualmente em sua residência? Códigos: 1 = 1, pois moro sozinho(a); 2 = 2 pessoas; 3 = 3 pessoas; 4 = 4 pessoas; 5 = 5 pessoas; 6 = 6 pessoas; 7 = 7 pessoas; 8 = 8 pessoas; 9 = 9 pessoas; 10 = 10 pessoas; 11 = 11 pessoas; 12 = 12 pessoas; 13 = 13 pessoas; 14 = 14 pessoas; 15 = 15 pessoas; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_006` | `Q006` | texto | Você possui renda? Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_007` | `Q007` | texto | Qual é a renda mensal de sua família? (Considere a sua renda com a das pessoas que moram com você). Códigos: A = Nenhuma renda; B = Até R$ 1.518,00; C = De R$ 1.518,01 até R$ 2.277,00; D = De R$ 2.277,01 até R$ 3.036,00; E = De R$ 3.036,01 até R$ 3.795,00; F = De R$ 3.795,01 até R$ 4.554,00; G = De R$ 4.554,01 até R$ 6.072,00; H = De R$ 6.072,01 até R$ 7.590,00; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_008` | `Q008` | texto | Em sua casa, você ou a pessoa responsável pela sua família costuma contratar os serviços de um(a) empregado(a) doméstico(a)? Códigos: A = Não; B = Sim, um ou dois dias por semana; C = Sim, três ou quatro dias por semana; D = Sim, pelo menos cinco dias por semana. | — | 2011 a 2025 |
| `resposta_questao_009` | `Q009` | texto | Em sua casa, existe banheiro? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três ou mais. | — | 2011 a 2025 |
| `resposta_questao_010` | `Q010` | texto | Em sua casa, existe quarto para dormir? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três ou mais. | — | 2011 a 2025 |
| `resposta_questao_011` | `Q011` | texto | Incluindo você, as pessoas com quem você mora têm carro? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três ou mais. | — | 2011 a 2025 |
| `resposta_questao_012` | `Q012` | texto | Incluindo você, as pessoas com quem você mora têm motocicleta? Códigos: A = Não; B = Sim, uma; C = Sim, duas; D = Sim, três ou mais. | — | 2011 a 2025 |
| `resposta_questao_013` | `Q013` | texto | Em sua casa, existe geladeira? Códigos: A = Não; B = Sim, uma; C = Sim, duas; D = Sim, três ou mais. | — | 2011 a 2025 |
| `resposta_questao_014` | `Q014` | texto | Em sua casa, existe freezer independente (vertical ou horizontal)? (Não considere a segunda porta da geladeira.). Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_015` | `Q015` | texto | Em sua casa, existe máquina de lavar roupa? (Não considere o tanquinho). Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_016` | `Q016` | texto | Em sua casa, existe micro-ondas? Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_017` | `Q017` | texto | Em sua casa, existe aspirador de pó? Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_018` | `Q018` | texto | Em sua casa, existe aparelho de TV? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três ou mais. | — | 2011 a 2025 |
| `resposta_questao_019` | `Q019` | texto | Em sua casa, existe TV por assinatura? Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_020` | `Q020` | texto | Em sua casa, existe acesso à internet por rede wi-fi? Códigos: A = Não; B = Sim. | — | 2011 a 2025 |
| `resposta_questao_021` | `Q021` | texto | Em sua casa, existe computador/notebook? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três; E = Sim, quatro ou mais. | — | 2011 a 2025 |
| `resposta_questao_022` | `Q022` | texto | Incluindo você, as pessoas com quem você mora têm telefone celular? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três; E = Sim, quatro ou mais. | — | 2011 a 2025 |
| `resposta_questao_023` | `Q023` | texto | Em que tipo de escola você frequentou ou frequenta o Ensino Médio? Códigos: A = Somente em escola pública; B = Parte em escola pública e parte em escola privada sem bolsa de estudo integral; C = Parte em escola pública e parte em escola privada com bolsa de estudo integral; D = Somente em escola privada sem bolsa de estudo integral; … (lista completa no dicionário da fonte). | — | 2011 a 2025 |
| `resposta_questao_024` | `Q024` | texto | Na sua residência tem computador? Códigos: A = Não; B = Sim, um; C = Sim, dois; D = Sim, três; E = Sim, quatro ou mais. | — | 2011 a 2023 |
| `resposta_questao_025` | `Q025` | texto | Na sua residência tem acesso à Internet? Códigos: A = Não; B = Sim. | — | 2011 a 2023 |
| `resposta_questao_025a` | `Q025A` | texto | Qual meio você MAIS utilizou para estudar ou para manter-se informado(a)? Aparelho de rádio. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_025b` | `Q025B` | texto | Qual meio você MAIS utilizou para estudar ou para manter-se informado(a)? Computador/notebook. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_025c` | `Q025C` | texto | Qual meio você MAIS utilizou para estudar ou para manter-se informado(a)? Livros/apostilas/materiais impressos. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_025d` | `Q025D` | texto | Qual meio você MAIS utilizou para estudar ou para manter-se informado(a)? Tablet. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_025e` | `Q025E` | texto | Qual meio você MAIS utilizou para estudar ou para manter-se informado(a)? Telefone celular. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_025f` | `Q025F` | texto | Qual meio você MAIS utilizou para estudar ou para manter-se informado(a)? Televisão. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026` | `Q026` | texto | Você já concluiu ou está concluindo o Ensino Médio? Códigos: A = Já concluí o Ensino Médio; B = Estou cursando e concluirei o Ensino Médio em 2018; C = Estou cursando e concluirei o Ensino Médio após 2018; D = Não concluí e não estou cursando o Ensino Médio. | — | 2011 a 2018 |
| `resposta_questao_026a` | `Q026A` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Audioaula/podcast avulsos. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026b` | `Q026B` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Audioaula/podcast em plataforma de educação a distância. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026c` | `Q026C` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Grupos de Whatsapp, Facebook, Telegram e similares. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026d` | `Q026D` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Livros/apostilas/materiais digitais. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026e` | `Q026E` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Programa de rádio. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026f` | `Q026F` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Programa de TV. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026g` | `Q026G` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Videoaula avulsa. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_026h` | `Q026H` | texto | Qual ou quais tipo(s) de acesso remoto você MAIS utilizou para estudar ou para manter-se informado(a)? Videoaula em plataforma de educação a distância. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_027` | `Q027` | texto | Você vivenciou problemas em sua rotina para estudar ou manter-se informado(a) durante a pandemia? Códigos: A = Sim; B = Não. | — | 2011 a 2022 |
| `resposta_questao_028` | `Q028` | texto | Quantas horas semanais você trabalha ou trabalhava aproximadamente? (Considere a atividade remunerada mais recente.). Códigos: A = Até 10 horas semanais; B = De 11 a 20 horas semanais; C = De 21 a 30 horas semanais; D = De 31 a 40 horas semanais; E = Mais de 40 horas semanais. | — | 2011 a 2016 |
| `resposta_questao_028a` | `Q028A` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: eu me senti desestimulado(a) por não ter colegas com quem interagir sobre o que eu estava estudando. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028b` | `Q028B` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: tive dificuldade de compreender os conteúdos por falta de explicações de um professor em tempo real. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028c` | `Q028C` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: fiquei por muito tempo diante das telas, sem pequenos intervalos para descansar. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028d` | `Q028D` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: reduzi a prática de atividades físicas. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028e` | `Q028E` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: dormi por menos tempo. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028f` | `Q028F` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: tive episódios de insônia. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028g` | `Q028G` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: senti dificuldade em manter a motivação para estudar por minha conta. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028h` | `Q028H` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: senti dificuldade em me motivar a cumprir meu cronograma. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028i` | `Q028I` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: senti medo de não conseguir aprender os conteúdos. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028j` | `Q028J` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: senti ansiedade devido ao isolamento social e ao receio de contágio da doença. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028k` | `Q028K` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: dediquei tempo para ajudar algum familiar a estudar em casa. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028l` | `Q028L` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: precisei ficar em repouso porque tive Covid com sintomas. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028m` | `Q028M` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: precisei ficar em repouso porque tive outra doença. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028n` | `Q028N` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: precisei cuidar de algum familiar que teve Covid com sintomas. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028o` | `Q028O` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: precisei cuidar de algum familiar que teve outra doença. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028p` | `Q028P` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: tive que cuidar do(s) meu(s) irmão(s) menor(es) para meus pais trabalharem. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028q` | `Q028Q` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: tive que começar a trabalhar em casa para obter renda. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_028r` | `Q028R` | texto | Assinale a alternativa que complementa a oração: “Em 2021, eu não consegui me dedicar aos estudos ou manter-me informado(a) porque”: tive que trabalhar em serviço considerado essencial durante a pandemia. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_029` | `Q029` | texto | Durante a pandemia, há relatos de pessoas que tiveram dificuldade para criar condições para estudar ou manterem-se informadas em casa, por exemplo, dificuldades com a falta de internet, equipamentos, espaço ou materiais. Você teve dificuldades de infraestrutura para estudar ou manter-se informado(a) durante 2021? Códigos: A = Sim; B = Não. | — | 2011 a 2022 |
| `resposta_questao_030` | `Q030` | texto | Indique a importância de cada um dos motivos abaixo na sua decisão de trabalhar: Sustentar minha família (esposo/a, filhos/as etc.). Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_030a` | `Q030A` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Equipamento (computador pessoal ou notebook) pouco disponível por ser compartilhado com outros familiares. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_030b` | `Q030B` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Conexão ruim ou limitada com a internet. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_030c` | `Q030C` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Equipamento (computador pessoal ou notebook) com configuração insuficiente para estudar ou acessar materiais. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_030d` | `Q030D` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Material pedagógico insuficiente para estudar, faltando livros, apostilas, textos, vídeos. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_030e` | `Q030E` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Local de estudos faltando boa iluminação, higiene, ventilação e silêncio. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_030f` | `Q030F` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Local de estudos sem mobília para guardar e para dispor os materiais de estudo. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_030g` | `Q030G` | texto | Assinale a alternativa que corresponde com as PRINCIPAIS dificuldades de infraestrutura que você teve para estudar ou manter-se informado(a) durante 2021: Recursos insuficientes para alimentação. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_031` | `Q031` | texto | Você precisou da ajuda de alguém para estudar ou manter-se informado(a) em 2021? Códigos: A = Sim; B = Não; C = Precisei de ajuda para estudar, mas não tive ninguém para me auxiliar. | — | 2011 a 2022 |
| `resposta_questao_032` | `Q032` | texto | Indique a importância de cada um dos motivos abaixo na sua decisão de trabalhar: Adquirir experiência. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_032a` | `Q032A` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Amigo(s)/colega(s)/conhecido(s). Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_032b` | `Q032B` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Filho(s)/sobrinho(s). Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_032c` | `Q032C` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Irmão(s)/primo(s). Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_032d` | `Q032D` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Namorado(a)/cônjuge/companheiro(a). Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_032e` | `Q032E` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Pai/mãe. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_032f` | `Q032F` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Professor(a) / orientador(a). Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_032g` | `Q032G` | texto | Quem ajudou você com mais frequência a estudar ou manter-se informado(a) em 2021? Tio(s)/Avô,avó. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033` | `Q033` | texto | Indique a importância de cada um dos motivos abaixo na sua decisão de trabalhar: Custear/pagar meus estudos. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_033a` | `Q033A` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Com a alimentação. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033b` | `Q033B` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Para acessar à internet. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033c` | `Q033C` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Financeira para comprar livros/apostilas ou fazer cópias. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033d` | `Q033D` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Financeira para comprar cursos online. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033e` | `Q033E` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Financeira para me inscrever em provas ou no Enem. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033f` | `Q033F` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Para elaborar um cronograma de estudos. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033g` | `Q033G` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Para pesquisar materiais na internet. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033h` | `Q033H` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Para preencher formulários de inscrição. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033i` | `Q033I` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Por meio de empréstimo de algum equipamento (celular, computador, notebook, tablet) para eu estudar. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_033j` | `Q033J` | texto | Que tipo de ajuda você recebeu com mais frequência para estudar ou manter-se informado(a) em 2021? Por meio de explicação de conteúdos que eu não havia entendido. Códigos: A = Sim; B = Não. | — | 2022 |
| `resposta_questao_034` | `Q034` | texto | A partir da sua experiência de estudos em 2021, o quanto você se sente preparado(a) para conduzir o seu processo de aprendizagem? Códigos: A = Nada preparado(a); B = Um pouco preparado(a); C = Bem preparado(a); D = Muito preparado(a); E = Totalmente preparado(a). | — | 2011 a 2022 |
| `resposta_questao_035` | `Q035` | texto | Indique os motivos que levaram você a participar do ENEM: Ingressar na Educação Superior pública. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_036` | `Q036` | texto | Indique os motivos que levaram você a participar do ENEM: Ingressar na Educação Superior privada. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_037` | `Q037` | texto | Indique os motivos que levaram você a participar do ENEM: Conseguir uma bolsa de estudos (ProUni, outras). Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_038` | `Q038` | texto | Indique os motivos que levaram você a participar do ENEM: Participar do Programa de Financiamento Estudantil - FIES. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_039` | `Q039` | texto | Indique os motivos que levaram você a participar do ENEM: Participar do Programa Ciências Sem Fronteiras. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_040` | `Q040` | texto | Indique os motivos que levaram você a participar do ENEM: Aumentar a possibilidade de conseguir um emprego. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_041` | `Q041` | texto | Indique os motivos que levaram você a participar do ENEM: Progredir no meu emprego atual. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2011 a 2016 |
| `resposta_questao_042` | `Q042` | texto | Em que tipo de escola você frequentou o Ensino Fundamental? Códigos: A = Somente em escola pública; B = A maior parte em escola pública; C = Somente em escola particular; D = A maior parte em escola particular; E = Somente em escola indígena; F = A maior parte em escola indígena; … (lista completa no dicionário da fonte). | — | 2011 a 2016 |
| `resposta_questao_043` | `Q043` | texto | Marque entre as opções abaixo aquela que melhor descreve a modalidade de Ensino Fundamental que você frequentou. Códigos: A = Cursei o Ensino Fundamental somente na modalidade regular; B = Cursei o Ensino Fundamental parte na modalidade regular e parte na modalidade EJA (Educação de Jovens e Adultos); … (lista completa no dicionário da fonte). | — | 2011 a 2016 |
| `resposta_questao_044` | `Q044` | texto | Em que turno você frequentou o Ensino Fundamental? Códigos: A = Somente no diurno; B = Parte no diurno e parte no noturno; C = Somente no noturno. | — | 2011 a 2016 |
| `resposta_questao_045` | `Q045` | texto | Durante o Ensino Fundamental, você abandonou os estudos por algum tempo e/ou foi reprovado? Códigos: A = Não abandonei, nem fui reprovado; B = Não abandonei, mas fui reprovado; C = Abandonei, mas não fui reprovado; D = Abandonei e fui reprovado. | — | 2011 a 2016 |
| `resposta_questao_046` | `Q046` | texto | Você já concluiu ou está concluindo o Ensino Médio? Códigos: A = Já concluí o Ensino Médio; B = Estou cursando e concluirei o Ensino Médio em 2016; C = Estou cursando e concluirei o Ensino Médio após 2016; D = Não concluí e não estou cursando o Ensino Médio. | — | 2011 a 2016 |
| `resposta_questao_047` | `Q047` | texto | Em que tipo de escola você frequentou o Ensino Médio? Códigos: A = Somente em escola pública; B = Parte em escola pública e parte em escola privada sem bolsa de estudo integral; C = Parte em escola pública e parte em escola privada com bolsa de estudo integral; … (lista completa no dicionário da fonte). | — | 2011 a 2016 |
| `resposta_questao_048` | `Q048` | texto | Marque entre as opções abaixo aquela que melhor descreve a modalidade de Ensino Médio que você frequentou. Códigos: A = Cursei o Ensino Médio somente na modalidade regular; B = Cursei o Ensino Médio parte na modalidade regular e parte na modalidade EJA (Educação de Jovens e Adultos); C = Cursei o Ensino Médio somente na modalidade EJA (Educação de Jovens e Adultos); … (lista completa no dicionário da fonte). | — | 2011 a 2016 |
| `resposta_questao_049` | `Q049` | texto | Em que turno você frequentou o Ensino Médio? Códigos: A = Somente no diurno; B = Parte no diurno e parte no noturno; C = Somente no noturno. | — | 2011 a 2016 |
| `resposta_questao_050` | `Q050` | texto | Durante o Ensino Médio, você abandonou os estudos por algum tempo e/ou foi reprovado? Códigos: A = Não abandonei, nem fui reprovado; B = Não abandonei, mas fui reprovado; C = Abandonei, mas não fui reprovado; D = Abandonei e fui reprovado. | — | 2011 a 2016 |
| `resposta_questao_051` | `Q051` | texto | Indique os cursos que você frequenta ou frequentou: Curso de computação ou informática. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_052` | `Q052` | texto | Indique os cursos que você frequenta ou frequentou: Curso preparatório para concursos públicos. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_053` | `Q053` | texto | Indique os cursos que você frequenta ou frequentou: Outro curso. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_054` | `Q054` | texto | Você cursa ou já cursou a Educação de Jovens e Adultos – EJA? Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_055` | `Q055` | texto | Como é ou era o principal curso de EJA que você frequenta ou frequentou? Códigos: A = Curso presencial em escola pública; B = Curso presencial em escola privada; C = Curso presencial na empresa em que trabalhei, instituição filantrópica ou religiosa; D = Curso a distância (via rádio, televisão, internet, correio, com apostilas); … (lista completa no dicionário da fonte). | — | 2011 a 2014 |
| `resposta_questao_056` | `Q056` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Trabalhava, não tinha tempo de estudar. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_057` | `Q057` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Estudava no curso da empresa e foi interrompido. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_058` | `Q058` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Ocorreram problemas de saúde ou acidentes comigo ou familiares. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_059` | `Q059` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Mudei de bairro, cidade ou município. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_060` | `Q060` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Por motivos pessoais, casamento, filhos etc. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_061` | `Q061` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Faltava-me interesse, desisti. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_062` | `Q062` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Senti-me discriminado(a). Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_063` | `Q063` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Temi/Sofri violência. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_064` | `Q064` | texto | Você já frequentou o ensino regular? Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_065` | `Q065` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de vaga em escola pública. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_066` | `Q066` | texto | Indique o que levou você a deixar de cursar o ensino regular: Ausência de escola perto de casa. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_067` | `Q067` | texto | Indique o que levou você a deixar de cursar o ensino regular: Dificuldades após reprovação. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_068` | `Q068` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de interesse em estudar. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_069` | `Q069` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de condições adequadas na escola. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_070` | `Q070` | texto | Indique o que levou você a deixar de cursar o ensino regular: Trabalho, falta de tempo para estudar. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_071` | `Q071` | texto | Indique o que levou você a deixar de cursar o ensino regular: Motivos pessoais, casamento/filhos etc. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_072` | `Q072` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de apoio familiar. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_073` | `Q073` | texto | Indique o que levou você a deixar de cursar o ensino regular: Problemas de saúde ou acidente comigo ou familiares. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_074` | `Q074` | texto | Indique o que levou você a deixar de cursar o ensino regular: Discriminação/Preconceitos (sexo, raça, idade, classe etc.). Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_075` | `Q075` | texto | Indique o que levou você a deixar de cursar o ensino regular: Medo de sofrer violência. Códigos: A = Sim; B = Não. | — | 2011 a 2014 |
| `resposta_questao_076` | `Q076` | texto | Quantos anos você tinha quando deixou de frequentar o ensino regular? Códigos: A = Menos de 10 anos; B = Entre 10 e 14 anos; C = Entre 15 e 18 anos; D = Entre 19 e 24 anos; E = Entre 25 e 30 anos; F = Mais de 30 anos; G = Não deixei de frequentar. | — | 2013 a 2014 |
| `resposta_questao_2001_50_1` | `Q50_1` | texto | Avaliação sobre a escola quanto a liberdade de expressar a idéias. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_2` | `Q50_2` | texto | Avaliação sobre a escola em realação entre alunos e professores. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_3` | `Q50_3` | texto | Avaliação sobre a escola quanto o respeito aos alunos. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_4` | `Q50_4` | texto | Avaliação sobre a escola quanto a amizade e respeito entre alunos(as) e funcionários(as). Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_5` | `Q50_5` | texto | Avaliação sobre a escola quanto a levar em conta suas opiniões. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_6` | `Q50_6` | texto | Avaliação sobre a escola quanto a discussão dos problemas da atualidade nas aulas. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_7` | `Q50_7` | texto | Avaliação sobre a escola quanto a convivência entre alunos. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_8` | `Q50_8` | texto | Avaliação sobre a escola quanto ao uso de drogas entre os alunos. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_9` | `Q50_9` | texto | Avaliação sobre a escola quanto a organização para apoiar a resolução de problemas de relacionamento entre alunos. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_10` | `Q50_10` | texto | Avaliação sobre a escola quanto a iniciativa para apoiar a resolução de problemas de relacionamento entre alunos e professores. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_11` | `Q50_11` | texto | Avaliação sobre a escola quanto a levar em conta seus problemas pessoais e familiares. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_12` | `Q50_12` | texto | Avaliação sobre a escola quanto a realização de Programas e Palestras contra drogas. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_13` | `Q50_13` | texto | Avaliação sobre a escola quanto a capacidade relacionar os conteúdos das matérias com o cotidiano. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_50_14` | `Q50_14` | texto | Avaliação sobre a escola quanto a capacidade de a escola avaliar conhecimento, o que aprendeu. Códigos: 1 = Nota. | — | 2001 |
| `resposta_questao_2001_56_1` | `Q56_1` | texto | O candidato já procurou pela família para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_2` | `Q56_2` | texto | O candidato já procurou cartomante para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_3` | `Q56_3` | texto | O candidato já consultou o jogo de búzios para resolver os seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_4` | `Q56_4` | texto | O candidato foi à Igreja/procurou padre/pastor para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_5` | `Q56_5` | texto | O candidato buscou ajuda profissional (psicólogo, médico,etc) para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_6` | `Q56_6` | texto | O candidato consultou horóscopo para resolver os seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_7` | `Q56_7` | texto | O candidato já procurou pelos amigos para resolver. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_56_8` | `Q56_8` | texto | O candidato buscou orientação em livros e revistas para resolver dados pessoais. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_59_3` | `Q59_3` | texto | Participa de um Grupo de bairro ou associação comunitária. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_59_4` | `Q59_4` | texto | Participa de uma Igreja ou grupo religioso. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_59_5` | `Q59_5` | texto | Participa de um partido político. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_59_6` | `Q59_6` | texto | Participa de uma Ong ou movimento social. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_59_7` | `Q59_7` | texto | Participa de um clube recreativo ou associação esportiva. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_60_3` | `Q60_3` | texto | O quanto você se interessa pela economia nacional, a questão da inflação, o plano real. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_4` | `Q60_4` | texto | O quanto você se interessa a política da sua cidade, o prefeito, os vereadores. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_5` | `Q60_5` | texto | O quanto você se interessa por esportes. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_6` | `Q60_6` | texto | O quanto você se interessa pelas questões sobre o meio ambiente, poluição, etc. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_7` | `Q60_7` | texto | O quanto você se interessa pelas questões sociais como a desigualdade, a pobreza, o desemprego, a miséria. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_8` | `Q60_8` | texto | O quanto você se interessa pelas questões sobre artes, teatro, cinema. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_9` | `Q60_9` | texto | O quanto você se interessa sobre a questão das drogas e suas conseqüências. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_60_10` | `Q60_10` | texto | O quanto você se interessa sobre assuntos sobre seu ídolo (cantor/a, artista, ou conjunto musical). Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2001 |
| `resposta_questao_2001_65_4` | `Q65_4` | texto | Importância dada pelo candidato do ENEM com relação a conviver com a família. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_5` | `Q65_5` | texto | Importância dada pelo candidato do ENEM com relação a ter um envolvimento amoroso, namorar. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_6` | `Q65_6` | texto | Importância dada pelo candidato do ENEM com relação a realizar programas culturais, ir ao teatro, ao cinema, etc. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_7` | `Q65_7` | texto | Importância dada pelo candidato do ENEM com relação escutar rádio, assistir a programas de TV. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_8` | `Q65_8` | texto | Importância dada pelo candidato do ENEM com relação ler obras de ficção, romances. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_9` | `Q65_9` | texto | Importância dada pelo candidato do ENEM com relação a fazer algum trabalho vonluntário para a comunidade, ajudar as pessoas. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_10` | `Q65_10` | texto | Importância dada pelo candidato do ENEM com relação a praticar esportes, fazer ginástica, cuidar do físico. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_11` | `Q65_11` | texto | Importância dada pelo candidato do ENEM com relação a ter uma atividade política, participar de Ongs, sindicatos, grêmio estudantil. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_65_12` | `Q65_12` | texto | Importância dada pelo candidato do ENEM com relação ir a Igreja, participar de atividades por ela promovidas. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_66_1` | `Q66_1` | texto | O ensino médio contriu para obtenção de um certificado de conclusão de curso/ obtenção de um diploma. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_66_2` | `Q66_2` | texto | O ensino médio contriu para formação básica necessária para obter um emprego melhor. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_66_3` | `Q66_3` | texto | O ensino médio contriu para condições de melhorar minha posição no emprego atual. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_66_4` | `Q66_4` | texto | O ensino médio contriu para obtenção de cultura geral/ampliação de minha formação pessoal. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_66_5` | `Q66_5` | texto | O ensino médio contriu para formação básica necessária para continuar os estudos em uma universidade/faculdade. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_66_6` | `Q66_6` | texto | O ensino médio contriu para fazer muitos amigos/conhecer várias pessoas. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_66_7` | `Q66_7` | texto | O ensino médio contriu para atender à expectativa de meus pais sobre meus estudos. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_70_1` | `Q70_1` | texto | Meus pais ajudaram a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_2` | `Q70_2` | texto | A escola ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_3` | `Q70_3` | texto | Meus amigos ajudaram a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_4` | `Q70_4` | texto | Informações gerais, revistas, jornais, TV ajudaram a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_5` | `Q70_5` | texto | Meu trabalho ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_6` | `Q70_6` | texto | Estímulo financeiro ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_7` | `Q70_7` | texto | Facilidade de obter emprego ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_70_8` | `Q70_8` | texto | Minha identificação com a profissão me ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 = Classificação. | — | 2001 |
| `resposta_questao_2001_74_1` | `Q74_1` | texto | Concluiu curso profissionalizante. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_74_2` | `Q74_2` | texto | Concluiu curso preparatório para vestibular, mas não ingressei no curso superior. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_74_3` | `Q74_3` | texto | Concluiu curso superior. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_74_4` | `Q74_4` | texto | Fiz curso superior mas não me formei. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_74_5` | `Q74_5` | texto | Concluiu curso de língua estrangeira. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_74_6` | `Q74_6` | texto | Concluiu curso de computação ou informática. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_74_7` | `Q74_7` | texto | Concluiu outro curso. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_75_1` | `Q75_1` | texto | O curso profissionalizante fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_75_2` | `Q75_2` | texto | O curso preparatório para vestibular fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_75_3` | `Q75_3` | texto | O curso superior fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_75_4` | `Q75_4` | texto | O curso de língua estrangeira fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_75_5` | `Q75_5` | texto | O curso de computação ou informática fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_75_6` | `Q75_6` | texto | Outro curso fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 |
| `resposta_questao_2001_2002_16_10` | `Q16_10` | texto | Telefone fixo. Códigos: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_30_1` | `Q30_1` | texto | Os conhecimentos no ensino médio foram adequados ao que o mercado de trabalho solicita. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_30_2` | `Q30_2` | texto | Os conhecimentos no ensino médio tiveram relação com a profissão que escolheu / que exerce. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_30_3` | `Q30_3` | texto | Os conhecimentos no ensino médio foram bem desenvolvidos, com aulas práticas, laboratórios, etc. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_30_4` | `Q30_4` | texto | Os conhecimentos no ensino médio proporcionaram cultura e conhecimento. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_1` | `Q33_1` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha o horário flexível. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_2` | `Q33_2` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha menor carga de trabalho ou de tarefas extraclasse. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_3` | `Q33_3` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha programa de recuperação de notas. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_4` | `Q33_4` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha abono de faltas. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_5` | `Q33_5` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha aulas mais dinâmicas, com didática diferenciada. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_6` | `Q33_6` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha aulas de revisão da matéria aos interessados. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_33_7` | `Q33_7` | texto | Como prova de consideração por parte da escola em consideração pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha fornecimento de refeição aos alunos. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_1` | `Q34_1` | texto | A escola deve oferecer horário flexível para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_2` | `Q34_2` | texto | A escola deve oferecer menor carga de trabalho ou de tarefas extraclasse para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_3` | `Q34_3` | texto | A escola deve oferecer programa de recuperação de notas para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_4` | `Q34_4` | texto | A escola deve oferecer abono de faltas para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_5` | `Q34_5` | texto | A escola deve oferecer aulas mais dinâmicas, com didática diferenciada para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_6` | `Q34_6` | texto | A escola deve oferecer aulas de revisão da matéria aos alunos que interessados que trabalham. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_34_7` | `Q34_7` | texto | A escola deve oferecer fornecimento de refeição para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_42_1` | `Q42_1` | texto | Fez curso de língua estrangeira fora da escola durante o ensino médio (2º grau). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_42_2` | `Q42_2` | texto | Fez curso de computação ou informática fora da escola durante o ensino médio (2º grau). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_42_3` | `Q42_3` | texto | Fez curso preparatório para o vestibular (cursinho) fora da escola durante o ensino médio (2º grau). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_42_4` | `Q42_4` | texto | Fez artes plásticas ou atividades artísticas em geral fora da escola durante o ensino médio (2º grau). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_42_5` | `Q42_5` | texto | Fez esportes, atividades físicas fora da escola durante o ensino médio (2º grau). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_43_1` | `Q43_1` | texto | Com que freqüência lê jornais. Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_43_2` | `Q43_2` | texto | Com que freqüência lê revistas de informação geral (Veja, Isto é, Época, etc). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_43_3` | `Q43_3` | texto | Com que freqüência lê revistas de humor / quadrinhos. Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_43_4` | `Q43_4` | texto | Com que freqüência lê revistas de divulgação científica (Ciência Hoje, Galileu, etc). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_43_5` | `Q43_5` | texto | Com que freqüência lê romances, livros de ficção. Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_1` | `Q44_1` | texto | Avaliação da escola que fez o ensino médio quanto o conhecimento que os(as) professores(as) têm das matérias e a maneira de transmiti-lo. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_2` | `Q44_2` | texto | Avaliação da escola que fez o ensino médio quanto a dedicação dos professores para preparar aulas e atender aos alunos. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_3` | `Q44_3` | texto | Avaliação da escola que fez o ensino médio quanto as iniciativas da escola para realizar excursões, estudos do meio. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_4` | `Q44_4` | texto | Avaliação da escola que fez o ensino médio quanto a biblioteca da escola. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_5` | `Q44_5` | texto | Avaliação da escola que fez o ensino médio quanto as condições das salas de aula. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_6` | `Q44_6` | texto | Avaliação da escola que fez o ensino médio quanto as condições dos laboratórios. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_7` | `Q44_7` | texto | Avaliação da escola que fez o ensino médio quanto o acesso a computadores e outros recursos de informática. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_8` | `Q44_8` | texto | Avaliação da escola que fez o ensino médio quanto o ensino de língua estrangeira. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_9` | `Q44_9` | texto | Avaliação da escola que fez o ensino médio quanto o interesse dos alunos. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_10` | `Q44_10` | texto | Avaliação da escola que fez o ensino médio quanto o trabalho de grupo. Códigos: 1 2 3 4 5 6 7 8 9 10 = Notas. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_11` | `Q44_11` | texto | Avaliação da escola que fez o ensino médio quanto a práticas de esportes. Códigos: 1 2 3 4 5 6 7 8 9 10 = Notas. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_12` | `Q44_12` | texto | Avaliação da escola que fez o ensino médio quanto a atenção e o respeito dos funcionários. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_13` | `Q44_13` | texto | Avaliação da escola que fez o ensino médio quanto a direção dela. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_14` | `Q44_14` | texto | Avaliação da escola que fez o ensino médio quanto a organização dos horários de aulas. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_15` | `Q44_15` | texto | Avaliação da escola que fez o ensino médio quanto a localização dela. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_44_16` | `Q44_16` | texto | Avaliação da escola que fez o ensino médio quanto a segurança (iluminação, policiamento, etc). Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_1` | `Q45_1` | texto | A escola em que estuda ou estudou realiza palestras / debates. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_2` | `Q45_2` | texto | A escola em que estuda ou estudou realiza jogos / esportes / campeonatos. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_3` | `Q45_3` | texto | A escola em que estuda ou estudou realiza teatro. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_4` | `Q45_4` | texto | A escola em que estuda ou estudou realiza coral. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_5` | `Q45_5` | texto | A escola em que estuda ou estudou realiza dança / música. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_6` | `Q45_6` | texto | A escola em que estuda ou estudou realiza estudos do meio / passeios. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_7` | `Q45_7` | texto | A escola em que estuda ou estudou realiza feira de ciências / feira cultural. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_45_8` | `Q45_8` | texto | A escola em que estuda ou estudou realiza festas / gincanas. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_1` | `Q47_1` | texto | Sua reação é de amizade. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_2` | `Q47_2` | texto | Os(as) professores(as) têm autoridade, firmeza. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_3` | `Q47_3` | texto | Os(as) professores(as) são distantes, têm pouco envolvimento. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_4` | `Q47_4` | texto | Os(as) professores(as) têm respeito. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_5` | `Q47_5` | texto | Os(as) professores(as) são indiferentes, ignoram sua existência. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_6` | `Q47_6` | texto | Os(as) professores(as) são preocupados(as) e dedicados(as). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_47_7` | `Q47_7` | texto | Os(as) professores(as) são autoritários(as), rígidos(as), abusam do poder. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_48_1` | `Q48_1` | texto | Avaliação sobre a escola quanto a liberdade de expressar a idéias. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_48_2` | `Q48_2` | texto | Avaliação sobre a escola quanto o respeito aos alunos. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_48_3` | `Q48_3` | texto | Avaliação sobre a escola quanto a amizade e respeito entre alunos(as) e funcionários(as). Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_48_4` | `Q48_4` | texto | Avaliação sobre a escola quanto a levar em conta suas opiniões. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_59_1` | `Q59_1` | texto | Qual dos pontos o candidato valoriza em 1º lugar no momento. Códigos: A = Amizade; B = Sinceridade; C = Honestidade; D = Igualdade; E = Solidariedade. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_59_2` | `Q59_2` | texto | Qual dos pontos o candidato valoriza em 2º lugar no momento. Códigos: A = Amizade; B = Sinceridade; C = Honestidade; D = Igualdade; E = Solidariedade. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_60_1` | `Q60_1` | texto | Qual dos pontos o candidato valoriza em 1º lugar no momento. Códigos: A = Lealdade; B = Ética; C = Liberdade; D = Independência; E = Justiça; F = Deus/minha religião. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_60_2` | `Q60_2` | texto | Qual dos pontos o candidato valoriza em 2º lugar no momento. Códigos: A = Lealdade; B = Ética; C = Liberdade; D = Independência; E = Justiça; F = Deus/minha religião. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_61_1` | `Q61_1` | texto | Qual dos pontos o candidato valoriza em 1º lugar no momento. Códigos: A = Trabalho / profissão; B = Família; C = Estudos / aprender coisas novas / ter cultura; D = Diversão / tempo livre; E = Namorado(a) / companheiro(a); F = Dinheiro; G = Segurança material. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_61_2` | `Q61_2` | texto | Qual dos pontos o candidato valoriza em 2º lugar no momento. Códigos: A = Trabalho / profissão; B = Família; C = Estudos / aprender coisas novas / ter cultura; D = Diversão / tempo livre; E = Namorado(a) / companheiro(a); F = Dinheiro; G = Segurança material. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_62_1` | `Q62_1` | texto | O que mais preocupa o candidato em 1º lugar no momento. Códigos: A = Conseguir trabalho / emprego; B = Meu futuro em geral; C = Terminar meus estudos / os exames / provas; D = Dinheiro; E = Estar bem com meus amigos; F = Conseguir entrar na faculdade / universidade; G = A falta de liberdade, a dependência de minha família; … (lista completa no dicionário da fonte). | — | 2001 a 2002 |
| `resposta_questao_2001_2002_62_2` | `Q62_2` | texto | O que mais preocupa o candidato em 2º lugar no momento. Códigos: A = Conseguir trabalho / emprego; B = Meu futuro em geral; C = Terminar meus estudos / os exames / provas; D = Dinheiro; E = Estar bem com meus amigos; F = Conseguir entrar na faculdade / universidade; G = A falta de liberdade, a dependência de minha família; … (lista completa no dicionário da fonte). | — | 2001 a 2002 |
| `resposta_questao_2001_2002_63_1` | `Q63_1` | texto | O que mais preocupa o candidato em 1º lugar no momento. Códigos: A = O meio ambiente; B = A Aids e as doenças perigosas e sem cura; C = O racismo e o desrespeito às pessoas de outra raça ou religião; D = A pobreza, as favelas, os meninos de rua; E = As drogas e a violência; F = A situação do país. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_63_2` | `Q63_2` | texto | O que mais preocupa o candidato em 2º lugar no momento. Códigos: A = O meio ambiente; B = A Aids e as doenças perigosas e sem cura; C = O racismo e o desrespeito às pessoas de outra raça ou religião; D = A pobreza, as favelas, os meninos de rua; E = As drogas e a violência; F = A situação do país. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_1` | `Q64_1` | texto | Para se conseguir alguma coisa na vida é preciso ter sorte. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_2` | `Q64_2` | texto | É importante ser honesto e trabalhador, mas não se consegue nada na vida. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_3` | `Q64_3` | texto | Só se realiza quem cursa uma faculdade e consegue um diploma superior. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_4` | `Q64_4` | texto | Quando se é perseverante se consegue tudo. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_5` | `Q64_5` | texto | È bom ter amigos influentes, pois está cada vez mais difícil conseguir o que se quer. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_6` | `Q64_6` | texto | O sucesso só vale a pena se for obtido com honestidade e trabalho. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_7` | `Q64_7` | texto | È a competência de cada um que leva ao sucesso profissional. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_8` | `Q64_8` | texto | É preciso ter fé para conseguir as coisas. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_9` | `Q64_9` | texto | Não tem nada de mais fumar maconha. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_10` | `Q64_10` | texto | Cada vez mais a sociedade valoriza quem estuda. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_11` | `Q64_11` | texto | Existe pobreza e miséria no país porque não há vontade de trabalhar. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_12` | `Q64_12` | texto | Vale tudo para conseguir meus objetivos. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_64_13` | `Q64_13` | texto | O uso de drogas e do álcool são duas das piores coisas do mundo de hoje. Códigos: A = Concorda; B = Discorda. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_65_1` | `Q65_1` | texto | É a primeira mais importante contribuição que obteve ao realizar o ensino médio(2º grau). Códigos: A = Obtenção de um certificado de conclusão de curso/ obtenção de um diploma; B = Formação básica necessária para obter um emprego melhor; C = Condições de melhorar minha posição no emprego atual; … (lista completa no dicionário da fonte). | — | 2001 a 2002 |
| `resposta_questao_2001_2002_65_2` | `Q65_2` | texto | É a segunda mais importante contribuição que obteve ao realizar o ensino médio(2º grau). Códigos: A = Obtenção de um certificado de conclusão de curso/ obtenção de um diploma; B = Formação básica necessária para obter um emprego melhor; C = Condições de melhorar minha posição no emprego atual; … (lista completa no dicionário da fonte). | — | 2001 a 2002 |
| `resposta_questao_2001_2002_65_3` | `Q65_3` | texto | É a terceira mais importante contribuição que obteve ao realizar o ensino médio(2º grau). Códigos: A = Obtenção de um certificado de conclusão de curso/ obtenção de um diploma; B = Formação básica necessária para obter um emprego melhor; C = Condições de melhorar minha posição no emprego atual; … (lista completa no dicionário da fonte). | — | 2001 a 2002 |
| `resposta_questao_2001_2002_71_1` | `Q71_1` | texto | Está freqüentando um curso profissionalizante. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_71_2` | `Q71_2` | texto | Está freqüentando um curso preparatório para vestibular. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_71_3` | `Q71_3` | texto | Está freqüentando um curso superior. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_71_4` | `Q71_4` | texto | Está freqüentando um curso de língua estrangeira. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_73_1` | `Q73_1` | texto | O curso profissionalizante fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_73_2` | `Q73_2` | texto | O curso preparatório para vestibular fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_73_3` | `Q73_3` | texto | O curso superior fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_73_4` | `Q73_4` | texto | O curso de língua estrangeira fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_73_5` | `Q73_5` | texto | O curso de computação ou informática fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_73_6` | `Q73_6` | texto | Outro curso fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_1` | `Q6_1` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_1 da fonte): Mora sozinho(a). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_2` | `Q6_2` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_2 da fonte): Mora com o pai. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_3` | `Q6_3` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_3 da fonte): Mora com a mãe. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_4` | `Q6_4` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_4 da fonte): Mora com esposa / marido / companheiro(a). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_5` | `Q6_5` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_5 da fonte): Mora com filhos (2001) e Mora com filho(s) (2002). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_6` | `Q6_6` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_6 da fonte): Mora com irmãos (2001) e Mora com irmão(s) (2002). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_7` | `Q6_7` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_7 da fonte): Mora com outros parentes (2001) e Mora com outro(s) parente(s) (2002). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_6_8` | `Q6_8` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q6_8 da fonte): Mora com amigos ou colegas (2001) e Mora com amigo(s) ou colega(s) (2002). Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_1` | `Q16_1` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_1 da fonte): Tem TV em cores e quantas. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_2` | `Q16_2` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_2 da fonte): Tem Videocassete e/ou DVD e quantos. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_3` | `Q16_3` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_3 da fonte): Tem Rádio e quantos. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_4` | `Q16_4` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_4 da fonte): Tem Microcomputador e quantos. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_5` | `Q16_5` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_5 da fonte): Tem Automóvel e quantos. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_6` | `Q16_6` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_6 da fonte): Tem Máquina de lavar roupa e quantos. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_7` | `Q16_7` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_7 da fonte): Aspirador de pó. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_8` | `Q16_8` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_8 da fonte): Geladeira. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_16_9` | `Q16_9` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q16_9 da fonte): Freezer. Códigos em 2001: 0 = Não há; 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5 ou +; códigos em 2002: A = 1; B = 2; C = 3; D = 4; E = 5 ou +; F = Não há. O dicionário de 2001 lista duas vezes Q16_9 (Freezer e Telefone fixo); a ordem das colunas do arquivo e o dicionário de 2002 dão Q16_9 = Freezer e Q16_10 = Telefone fixo. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_17_1` | `Q17_1` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q17_1 da fonte): Tem casa própria. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_17_2` | `Q17_2` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q17_2 da fonte): Se a casa é em rua calçada ou asfaltada. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_17_3` | `Q17_3` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q17_3 da fonte): Se a casa tem água corrente de torneira. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_17_4` | `Q17_4` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q17_4 da fonte): Se a casa tem eletricidade. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2001_2002_17_5` | `Q17_5` | texto | Item do questionário socioeconômico das edições de 2001 e 2002 (coluna Q17_5 da fonte): Tem empregada doméstica. Códigos: A = Sim; B = Não. | — | 2001 a 2002 |
| `resposta_questao_2002_48_5` | `Q48_5` | texto | Avaliação sobre a escola quanto a discussão dos problemas da atualidade nas aulas. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_6` | `Q48_6` | texto | Avaliação sobre a escola quanto a convivência entre alunos. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_7` | `Q48_7` | texto | Avaliação sobre a escola quanto a organização para apoiar a resolução de problemas de relacionamento entre alunos. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_8` | `Q48_8` | texto | Avaliação sobre a escola quanto a iniciativa para apoiar a resolução de problemas de relacionamento entre alunos e professores. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_9` | `Q48_9` | texto | Avaliação sobre a escola quanto a levar em conta seus problemas pessoais e familiares. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_10` | `Q48_10` | texto | Avaliação sobre a escola quanto a realização de Programas e Palestras contra drogas. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_11` | `Q48_11` | texto | Avaliação sobre a escola quanto a capacidade relacionar os conteúdos das matérias com o cotidiano. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_48_12` | `Q48_12` | texto | Avaliação sobre a escola quanto a capacidade de a escola avaliar conhecimento, o que aprendeu. Códigos: 1 2 3 4 5 6 7 8 9 10 = Nota. | — | 2002 |
| `resposta_questao_2002_54_1` | `Q54_1` | texto | O candidato já procurou pela família para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_2` | `Q54_2` | texto | O candidato já procurou cartomante para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_3` | `Q54_3` | texto | O candidato já consultou o jogo de búzios para resolver os seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_4` | `Q54_4` | texto | O candidato foi à Igreja/procurou padre/pastor para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_5` | `Q54_5` | texto | O candidato buscou ajuda profissional (psicólogo, médico,etc) para resolver seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_6` | `Q54_6` | texto | O candidato consultou horóscopo para resolver os seus problemas pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_7` | `Q54_7` | texto | O candidato já procurou pelos amigos para resolver. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_54_8` | `Q54_8` | texto | O candidato buscou orientação em livros e revistas para resolver dados pessoais. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_1` | `Q57_1` | texto | Participa de um Grêmio estudantil. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_2` | `Q57_2` | texto | Participa de um Sindicato ou Associação Profissional. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_3` | `Q57_3` | texto | Participa de um Grupo de bairro ou associação comunitária. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_4` | `Q57_4` | texto | Participa de uma Igreja ou grupo religioso. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_5` | `Q57_5` | texto | Participa de um partido político. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_6` | `Q57_6` | texto | Participa de uma Ong ou movimento social. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_57_7` | `Q57_7` | texto | Participa de um clube recreativo ou associação esportiva. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_58_1` | `Q58_1` | texto | O quanto você se interessa pela política nacional, o papel dos(as) deputados(as) e senadores(as), o Presidente da República, etc. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_2` | `Q58_2` | texto | O quanto você se interessa pela política dos outros países. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_3` | `Q58_3` | texto | O quanto você se interessa pela economia nacional, a questão da inflação, o plano real. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_4` | `Q58_4` | texto | O quanto você se interessa a política da sua cidade, o prefeito, os vereadores. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_5` | `Q58_5` | texto | O quanto você se interessa por esportes. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_6` | `Q58_6` | texto | O quanto você se interessa pelas questões sobre o meio ambiente, poluição, etc. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_7` | `Q58_7` | texto | O quanto você se interessa pelas questões sociais como a desigualdade, a pobreza, o desemprego, a miséria. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_8` | `Q58_8` | texto | O quanto você se interessa pelas questões sobre artes, teatro, cinema. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_9` | `Q58_9` | texto | O quanto você se interessa sobre a questão das drogas e suas conseqüências. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_58_10` | `Q58_10` | texto | O quanto você se interessa sobre assuntos sobre seu ídolo (cantor/a, artista, ou conjunto musical). Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2002 |
| `resposta_questao_2002_69_1` | `Q69_1` | texto | Meus pais ajudaram a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_2` | `Q69_2` | texto | A escola ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_3` | `Q69_3` | texto | Meus amigos ajudaram a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_4` | `Q69_4` | texto | Informações gerais, revistas, jornais, TV ajudaram a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_5` | `Q69_5` | texto | Meu trabalho ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_6` | `Q69_6` | texto | Estímulo financeiro ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_7` | `Q69_7` | texto | Facilidade de obter emprego ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_69_8` | `Q69_8` | texto | Minha identificação com a profissão me ajudou a tomar minha decisão sobre minha profissão. Códigos: 1 2 3 4 5 6 7 8 = Classificação. | — | 2002 |
| `resposta_questao_2002_71_5` | `Q71_5` | texto | Está freqüentando um curso de computação ou informática. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_71_6` | `Q71_6` | texto | Está freqüentando outro curso. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_1` | `Q72_1` | texto | Concluiu curso profissionalizante. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_2` | `Q72_2` | texto | Concluiu curso preparatório para vestibular, mas não ingressei no curso superior. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_3` | `Q72_3` | texto | Concluiu curso superior. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_4` | `Q72_4` | texto | Fiz curso superior mas não me formei. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_5` | `Q72_5` | texto | Concluiu curso de língua estrangeira. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_6` | `Q72_6` | texto | Concluiu curso de computação ou informática. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2002_72_7` | `Q72_7` | texto | Concluiu outro curso. Códigos: A = Sim; B = Não. | — | 2002 |
| `resposta_questao_2010_01` | `Q01` | texto | Quantas pessoas moram com você? (incluindo filhos, irmãos, parentes e amigos). Códigos: A = Uma a três; B = Quatro a sete; C = Oito a dez; D = Mais de dez; E = Moro sozinho. | — | 2010 |
| `resposta_questao_2010_02` | `Q02` | texto | Qual é o nível de escolaridade do seu pai? Códigos: A = Da 1ª à 4ª série do Ensino Fundamental (antigo primário); B = Da 5ª à 8ª série do Ensino Fundamental (antigo ginásio); C = Ensino Médio (antigo 2º grau); D = Ensino Superior; E = Especialização; F = Mestrado; G = Doutorado; H = Não estudou; I = Não sei. | — | 2010 |
| `resposta_questao_2010_03` | `Q03` | texto | Qual é o nível de escolaridade da sua mãe? Códigos: A = Da 1ª à 4ª série do Ensino Fundamental (antigo primário); B = Da 5ª à 8ª série do Ensino Fundamental (antigo ginásio); C = Ensino Médio (antigo 2º grau); D = Ensino Superior; E = Especialização; F = Mestrado; G = Doutorado; H = Não estudou; I = Não sei. | — | 2010 |
| `resposta_questao_2010_04` | `Q04` | texto | Somando a sua renda com a renda das pessoas que moram com você, quanto é, aproximadamente, a renda familiar mensal? Códigos: A = Até 1 salário mínimo (até R$ 510,00); B = De 1 a 3 salários mínimos (de R$ 510,00 até R$ 1.530,00); C = De 3 a 6 salários mínimos (de R$ 1.530,00 até R$ 3.060,00); D = De 6 a 9 salários mínimos (de R$ 3.060,00 até R$ 4.590,00); … (lista completa no dicionário da fonte). | — | 2010 |
| `resposta_questao_2010_05` | `Q05` | texto | Qual a sua renda mensal, aproximadamente? Códigos: A = Até 1 salário mínimo (até R$ 510,00); B = De 1 a 3 salários mínimos (de R$ 510,00 até R$ 1.530,00); C = De 3 a 6 salários mínimos (de R$ 1.530,00 até R$ 3.060,00); D = De 6 a 9 salários mínimos (de R$ 3.060,00 até R$ 4.590,00); … (lista completa no dicionário da fonte). | — | 2010 |
| `resposta_questao_2010_06` | `Q06` | texto | A casa onde você mora é? Códigos: A = Própria; B = Alugada; C = Cedida. | — | 2010 |
| `resposta_questao_2010_07` | `Q07` | texto | Sua casa está localizada em? Códigos: A = Zona rural; B = Zona urbana; C = Comunidade indígena; D = Comunidade quilombola. | — | 2010 |
| `resposta_questao_2010_08` | `Q08` | texto | Você trabalha ou já trabalhou? Códigos: A = Sim; B = Não. | — | 2010 |
| `resposta_questao_2010_09` | `Q09` | texto | Grau de importância quanto a sua decisão de trabalhar para ajudar meus pais nas despesas com a casa. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 2010 |
| `resposta_questao_ate_2010_001` | `Q1` | texto | Até quando seu pai estudou? Códigos: A = Não estudou;; B = Da 1ª à 4ª série do Ensino Fundamental (antigo primário);; C = Da 5ª à 8ª série do Ensino Fundamental (antigo ginásio);; D = Ensino Médio (antigo 2º grau) incompleto;; E = Ensino Médio (antigo 2º grau);; F = Ensino Superior incompleto;; … (lista completa no dicionário da fonte). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_002` | `Q2` | texto | Até quando sua mãe estudou? Códigos: A = Não estudou;; B = Da 1ª à 4ª série do Ensino Fundamental (antigo primário);; C = Da 5ª à 8ª série do Ensino Fundamental (antigo ginásio);; D = Ensino Médio (antigo 2º grau) incompleto;; E = Ensino Médio (antigo 2º grau);; F = Ensino Superior incompleto;; … (lista completa no dicionário da fonte). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_003` | `Q3` | texto | Qual é a renda mensal de sua família? (Some a sua renda com a dos seus familiares.). Códigos: A = Nenhuma renda;; B = Até um salário mínimo (até R$622,00);; C = Mais de 1 até 1,5 (de R$ 622,01 até R$ 933,00); D = Mais de 1,5 até 2 (de R$ 933,01 até R$ 1244,00); E = Mais de 2 até 2,5 (de R$ 1244,01 até R$ 1555,00); … (lista completa no dicionário da fonte). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_004` | `Q4` | texto | Quantas pessoas moram em sua casa (incluindo você)? Códigos: 1 = 1; 2 = 2; 3 = 3; 4 = 4; 5 = 5; 6 = 6; 7 = 7; 8 = 8; 9 = 9; 10 = 10; 11 = 11; 12 = 12; 13 = 13; 14 = 14; 15 = 15; 16 = 16; 17 = 17; 18 = 18; 19 = 19; 20 = 20 ou mais. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_005` | `Q5` | texto | A residência de sua família é? Códigos: A = Própria e quitada; B = Própria e em pagamento (financiada); C = Alugada; D = Cedida; E = Outra situação (loteamento não regularizado, ocupação, etc). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_006` | `Q6` | texto | A residência de sua família está localizada em? Códigos: A = Zona rural; B = Zona urbana; C = Comunidade indígena; D = Comunidade quilombola. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_007` | `Q7` | texto | Você tem em sua casa? TV em cores. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_008` | `Q8` | texto | Você tem em sua casa? Videocassete e/ou DVD. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_009` | `Q9` | texto | Você tem em sua casa? Rádio. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_010` | `Q10` | texto | Você tem em sua casa? Microcomputador. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_011` | `Q11` | texto | Você tem em sua casa? Automóvel. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_012` | `Q12` | texto | Você tem em sua casa? Máquina de lavar roupa. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_013` | `Q13` | texto | Você tem em sua casa? Geladeira. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_014` | `Q14` | texto | Você tem em sua casa? Freezer (aparelho independente ou parte da geladeira duplex). Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_015` | `Q15` | texto | Você tem em sua casa? Telefone fixo. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_016` | `Q16` | texto | Você tem em sua casa? Telefone celular. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_017` | `Q17` | texto | Você tem em sua casa? Acesso à Internet. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_018` | `Q18` | texto | Você tem em sua casa? TV por assinatura. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_019` | `Q19` | texto | Você tem em sua casa? Aspirador de pó. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_020` | `Q20` | texto | Você tem em sua casa? Empregada mensalista. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_021` | `Q21` | texto | Você tem em sua casa? Banheiro. Códigos: A = 1; B = 2; C = 3 ou mais; D = Não tenho. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_022` | `Q22` | texto | Você exerce ou já exerceu atividade remunerada? Códigos: A = Sim, estou trabalhando; B = Sim, já trabalhei, mas não estou trabalhando; C = Não, nunca trabalhei. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_023` | `Q23` | texto | Indique os motivos que levaram você a participar do ENEM: Testar meus conhecimentos. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_024` | `Q24` | texto | Indique os motivos que levaram você a participar do ENEM: Aumentar a possibilidade de conseguir um emprego. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_025` | `Q25` | texto | Indique os motivos que levaram você a participar do ENEM: Progredir no meu emprego atual. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_026` | `Q26` | texto | Indique os motivos que levaram você a participar do ENEM: Ingressar na Educação Superior Pública. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_027` | `Q27` | texto | Indique os motivos que levaram você a participar do ENEM: Ingressar na Educação Superior Privada. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_028` | `Q28` | texto | Indique os motivos que levaram você a participar do ENEM: Conseguir uma bolsa de estudos (ProUni, outras). Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_029` | `Q29` | texto | Indique os motivos que levaram você a participar do ENEM: Participar do Programa de Financiamento Estudantil - FIES. Códigos: 0 = 0 indica o fator menos relevante e 5 o fator mais relevante. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_030` | `Q30` | texto | Quantos anos você levou para concluir o Ensino Fundamental? Códigos: A = Menos de 8 anos; B = 8 anos; C = 9 anos; D = 10 anos; E = 11 anos; F = Mais de 11 anos; G = Não conclui; H = Não cursei. (Passe para a pergunta 33). | — | 1998 a 2010 |
| `resposta_questao_ate_2010_031` | `Q31` | texto | Você deixou de estudar durante o Ensino Fundamental? Códigos: A = Não; B = Sim, por um ano; C = Sim, por dois anos; D = Sim, por três anos; E = Sim, por quatro anos ou mais. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_032` | `Q32` | texto | Em que tipo de escola você cursou o Ensino Fundamental? Códigos: A = Somente em escola pública;; B = Maior parte em escola pública;; C = Somente em escola particular;; D = Maior parte em escola particular;; E = Somente em escola indígena;; F = Maior parte em escola indígena;; … (lista completa no dicionário da fonte). | — | 1998 a 2010 |
| `resposta_questao_ate_2010_033` | `Q33` | texto | Quantos anos você levou para concluir o Ensino Médio? Códigos: A = Menos de 3 anos; B = 3 anos; C = 4 anos; D = 5 anos; E = 6 anos ou mais; F = Não conclui; G = Não cursei. (Passe para a pergunta 36). | — | 1998 a 2010 |
| `resposta_questao_ate_2010_034` | `Q34` | texto | Você deixou de estudar durante o Ensino Médio? Códigos: A = Não; B = Sim, por um ano; C = Sim, por dois anos; D = Sim, por três anos; E = Sim, por quatro anos ou mais. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_035` | `Q35` | texto | Em que tipo de escola você cursou o Ensino Médio? Códigos: A = Somente em escola pública;; B = Maior parte em escola pública;; C = Somente em escola particular;; D = Maior parte em escola particular;; E = Somente em escola indígena;; F = Maior parte em escola indígena;; … (lista completa no dicionário da fonte). | — | 1998 a 2010 |
| `resposta_questao_ate_2010_036` | `Q36` | texto | Caso você ingresse no Ensino Superior privado pretende recorrer aos auxílios abaixo para custeio das mensalidades? Pró-Uni (Programa Universidade para Todos). Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_037` | `Q37` | texto | Caso você ingresse no Ensino Superior privado pretende recorrer aos auxílios abaixo para custeio das mensalidades? Bolsa de estudos da própria Instituição de Ensino Superior. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_038` | `Q38` | texto | Caso você ingresse no Ensino Superior privado pretende recorrer aos auxílios abaixo para custeio das mensalidades? Bolsa de estudos da empresa onde trabalho. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_039` | `Q39` | texto | Caso você ingresse no Ensino Superior privado pretende recorrer aos auxílios abaixo para custeio das mensalidades? Auxílio do Programa de Financiamento Estudantil - FIES. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_040` | `Q40` | texto | Você cursa ou já cursou a Educação de Jovens e Adultos – EJA? Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_041` | `Q41` | texto | Como é ou era o principal curso de EJA que você frequenta ou frequentou? Códigos: A = Curso presencial em escola pública; B = Curso presencial em escola privada; C = Curso presencial na empresa em que trabalhei, instituição filantrópica ou religiosa; D = Curso a distância (via rádio, televisão, internet, correio, com apostilas); … (lista completa no dicionário da fonte). | — | 1998 a 2010 |
| `resposta_questao_ate_2010_042` | `Q42` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Trabalhava, não tinha tempo de estudar. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_043` | `Q43` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Estudava no curso da empresa e foi interrompido. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_044` | `Q44` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Ocorreram problemas de saúde ou acidentes comigo ou familiares. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_045` | `Q45` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Mudei de bairro, cidade ou município. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_046` | `Q46` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Por motivos pessoais, casamento, filhos, etc. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_047` | `Q47` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Faltava-me interesse, desisti. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_048` | `Q48` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Senti-me discriminado(a). Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_049` | `Q49` | texto | Indique o que levou você a deixar de cursar a EJA (Se você não deixou de cursar a EJA, vá para a questão...): Temi/Sofri violência. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_050` | `Q50` | texto | Você já frequentou o ensino regular? Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_051` | `Q51` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de vaga em escola pública. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_052` | `Q52` | texto | Indique o que levou você a deixar de cursar o ensino regular: Ausência de escola perto de casa. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_053` | `Q53` | texto | Indique o que levou você a deixar de cursar o ensino regular: Dificuldades após reprovação. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_054` | `Q54` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de interesse em estudar. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_055` | `Q55` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de condições adequadas na escola. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_056` | `Q56` | texto | Indique o que levou você a deixar de cursar o ensino regular: Trabalho, falta de tempo para estudar. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_057` | `Q57` | texto | Indique o que levou você a deixar de cursar o ensino regular: Motivos pessoais, casamento / filhos, etc. Códigos: A = Sim; B = Não. | — | 1998 a 2010 |
| `resposta_questao_ate_2010_058` | `Q58` | texto | Indique o que levou você a deixar de cursar o ensino regular: Falta de apoio familiar. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_059` | `Q59` | texto | Indique o que levou você a deixar de cursar o ensino regular: Problemas de saúde ou acidente comigo ou familiares. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_060` | `Q60` | texto | Indique o que levou você a deixar de cursar o ensino regular: Discriminação / Preconceitos (sexo, raça, idade, classe etc.). Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_061` | `Q61` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, Indique o que levou você a deixar de cursar o ensino regular: Medo de sofrer violência. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_062` | `Q62` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, Quantos anos você tinha quando deixou de frequentar o ensino regular? Códigos: A = Menos de 10 anos; B = Entre 10 e 14 anos; C = Entre 15 e 18 anos; D = Entre 19 e 24 anos; E = Entre 25 e 30 anos; F = Mais de 30 anos; G = Não deixei de frequentar. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_063` | `Q63` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, Como prova de consideração por parte da escola pelo aluno trabalhar e estudar ao mesmo tempo, a escola tinha fornecimento de refeição aos (às) alunos(as). Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_064` | `Q64` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, A escola deve oferecer horário flexível para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_065` | `Q65` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, A escola deve oferecer menor carga de trabalho ou de tarefas extraclasse para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_066` | `Q66` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, A escola deve oferecer programa de recuperação de notas para o aluno que trabalha. Códigos: A = Sim; B = Não; na edição de 2002 (coluna Q66 da fonte), A principal decisão que vai tomar quando concluir o ensino médio (2º grau). Códigos: A = Já conclui o ensino médio (2º Grau); B = Prestar vestibular e continuar os estudos no ensino superior; C = Procurar um emprego; D = Prestar vestibular e continuar a trabalhar; E = Fazer curso(s) profissionalizante(s) e me preparar para o trabalho; F = Trabalhar por conta própria / trabalhar em negócio da família; G = Ainda não decidiu; H = Outro plano. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_067` | `Q67` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, A escola deve oferecer abono de faltas para o aluno que trabalha. Códigos: A = Sim; B = Não; na edição de 2001 (coluna Q67 da fonte), A principal decisão que vai tomar quando concluir o ensino médio (2º grau). Códigos: A = Já conclui o ensino médio (2º Grau); B = Prestar vestibular e continuar os estudos no ensino superior; C = Procurar um emprego; D = Prestar vestibular e continuar a trabalhar; E = Fazer curso(s) profissionalizante(s) e me preparar para o trabalho; F = Trabalhar por conta própria / trabalhar em negócio da família; G = Outro plano; H = Ainda não decidiu; na edição de 2002 (coluna Q67 da fonte), E a médio prazo, daqui a uns 4 ou 5 anos já planejou o que gostaria que acontecesse. Códigos: A = Gostaria de ter um diploma universitário para conseguir um bom emprego; B = Gostaria de prestar um concurso e trabalhar no setor público; C = Gostaria de ganhar dinheiro em meu próprio negócio; D = Gostaria de ter um emprego; E = Não planejei; F = Outro plano. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_068` | `Q68` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 1998 a 2009, A escola deve oferecer aulas mais dinâmicas, com didática diferenciada para o aluno que trabalha. Códigos: A = Sim; B = Não; na edição de 2001 (coluna Q68 da fonte), E a médio prazo, daqui a uns 4 ou 5 anos já planejou o que gostaria que acontecesse. Códigos: A = Gostaria de ter um diploma universitário para conseguir um bom emprego; B = Gostaria de prestar um concurso e trabalhar no setor público; C = Gostaria de ganhar dinheiro em meu próprio negócio; D = Gostaria de ter um emprego; E = Outro plano; F = Não planejei; na edição de 2002 (coluna Q68 da fonte), Que profissão escolheu seguir. Códigos: A = Ainda não escolhi; B = Profissão ligada às Engenharias / Ciências Tecnológicas; C = Profissão ligada às Ciências Humanas; D = Profissão ligada às Artes; E = Profissão ligadas às Ciências Biológicas e de Saúde; F = Professor(a) de Ensino Fundamental e Médio (1º e 2º graus); G = Não vou seguir nenhuma profissão. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_069` | `Q69` | texto | A escola deve oferecer aulas de revisão da matéria aos alunos interessados que trabalham. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_070` | `Q70` | texto | A escola deve oferecer atendimento extraclasse aos alunos que trabalham. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_071` | `Q71` | texto | A escola deve oferecer fornecimento de refeição para o aluno que trabalha. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_072` | `Q72` | texto | Anos que levou para concluir o ensino fundamental (1º grau). Códigos: A = Menos de 8 anos; B = 8 anos; C = 9 anos; D = 10 anos; E = 11 anos; F = Mais de 11 anos; G = Não cursei. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_073` | `Q73` | texto | Em que tipo de escola cursou o ensino fundamental (1ª grau). Códigos: A = Somente em escola pública; B = Parte em escola pública e parte em escola particular; C = Somente em escola particular; D = Somente em escola indígena ou em escola situada em comunidade quilombola; … (lista completa no dicionário da fonte). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_074` | `Q74` | texto | Em que ano concluiu ou concluirá o ensino médio (2º grau). Códigos: A = Vai concluir após 2009; B = Vai concluir no segundo semestre de 2009; C = No primeiro semestre de 2009; D = Em 2008; E = Em 2007; F = Em 2006; G = Em 2005; H = Em 2004; I = Entre 2003 e 2002; J = Antes de 2002; K = Não cursei o ensino médio. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_075` | `Q75` | texto | Quantos anos levou para cursar o ensino médio (2º grau). Códigos: A = Menos de 3 anos; B = 3 anos; C = 4 anos; D = 5 anos; E = 6 anos; F = Mais de 6 anos. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_076` | `Q76` | texto | Em que turno cursou ou esta cursando o ensino médio. Códigos: A = Somente no turno diurno; B = Maior parte no turno diurno; C = Somente no turno noturno; D = Maior parte no turno noturno. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_077` | `Q77` | texto | Em que tipo de escola cursou ou está cursando o ensino médio (2º grau). Códigos: A = Somente em escola pública; B = Maior parte em escola pública; C = Somente em escola particular; D = Maior parte em escola particular; E = Somente em escola indígena; F = Maior parte em escola não-indígena; … (lista completa no dicionário da fonte). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_078` | `Q78` | texto | Em que modalidade de ensino concluiu ou vai concluir o ensino médio (2º grau). Códigos: A = Ensino regular; B = Educação para jovens e adultos (antigo supletivo); C = Ensino técnico / ensino profissional. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_079` | `Q79` | texto | Fez curso de língua estrangeira. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_080` | `Q80` | texto | Fez curso de computação ou informática. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_081` | `Q81` | texto | Fez curso preparatório para o vestibular (cursinho). Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_082` | `Q82` | texto | Fez outros cursos. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_083` | `Q83` | texto | Com que frequência lê jornais. Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_084` | `Q84` | texto | Com que frequência lê revistas de informação geral (Carta Capital, Veja, Istoé, Época, Exame, Caros Amigos, Piauí, Forum, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_085` | `Q85` | texto | Com que frequência lê revistas de divulgação científica, tecnológica, filosófica ou artística (Ciência Hoje, Geo, Galileu, Mente & Cérebro, Linux Magazine, PC Magazine, Filosofia, Cult, Nossa História, História Viva, Entrelivros, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_086` | `Q86` | texto | Com que frequência lê revistas de humor, quadrinhos ou jogos (Casseta & Planeta, Turma da Mônica, PC Gamer, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_087` | `Q87` | texto | Com que frequência lê revistas para adolescentes ou sobre TV, cinema, música, celebridades (Viração, TPM, Set, Rolling Stones, Capricho, Contigo, Caras, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_088` | `Q88` | texto | Com que frequência lê revistas sobre comportamento, moda, estilo e decoração (Cláudia, Maire Claire, Pais & Filhos, Casa & Jardim, Bons Fluidos, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_089` | `Q89` | texto | Com que frequência lê revistas sobre automóveis, esporte e lazer (Quatro Rodas, Duas Rodas, Placar, Pesca & Cia, Náutica, Revista do Volei, Viagem & Turismo, Terra, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_090` | `Q90` | texto | Com que frequência lê revistas sobre saúde (Boa Saúde, Saúde, Vida Simples, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_091` | `Q91` | texto | Com que frequência lê revistas sobre religião (Sophia, Revista das Religiões, Missões, Gospel, Orixás, Delfos, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_092` | `Q92` | texto | Com que frequência lê revistas sobre educação e estudos (Educação, Guia do Estudante, Almanaque Abril, Sociologia, Lígua Portuguesa, Speak up, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_093` | `Q93` | texto | Com que frequência lê livros de ficção (romances, contos, poesias, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_094` | `Q94` | texto | Com que frequência lê livros de não ficção e biografias (reportagens, livros científicos, filosóficos, históricos, documentários, etc.). Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_095` | `Q95` | texto | Com que frequência lê dicionários, enciclopédias e manuais. Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_096` | `Q96` | texto | Com que frequência lê sites e matérias na Internet. Códigos: A = Frequentemente (todo dia ou quase todo dia); B = Às vezes; C = Nunca. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_097` | `Q97` | texto | Avaliação da escola em que fez o ensino médio quanto ao conhecimento que os(as) professores(as) têm das matérias e a maneira de transmiti-lo. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_098` | `Q98` | texto | Avaliação da escola em que fez o ensino médio quanto à dedicação dos(as) professores(as) para preparar aulas e atender aos alunos. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_099` | `Q99` | texto | Avaliação da escola em que fez o ensino médio quanto às iniciativas da escola para realizar excursões, passeios culturais, estudos do meio ambiente. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_100` | `Q100` | texto | Avaliação da escola em que fez o ensino médio quanto à biblioteca. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_101` | `Q101` | texto | Avaliação da escola em que fez o ensino médio quanto às condições das salas de aula. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_102` | `Q102` | texto | Avaliação da escola em que fez o ensino médio quanto às condições dos laboratórios. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_103` | `Q103` | texto | Avaliação da escola em que fez o ensino médio quanto ao acesso a computadores e outros recursos de informática. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_104` | `Q104` | texto | Avaliação da escola em que fez o ensino médio quanto ao ensino de língua estrangeira. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_105` | `Q105` | texto | Avaliação da escola em que fez o ensino médio quanto ao interesse dos(as) alunos(as). Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_106` | `Q106` | texto | Avaliação da escola em que fez o ensino médio quanto ao trabalho de grupo. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_107` | `Q107` | texto | Avaliação da escola em que fez o ensino médio quanto às práticas de esportes. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_108` | `Q108` | texto | Avaliação da escola em que fez o ensino médio quanto à atenção e respeito dos(as) funcionários(as) e dos(as) professores(as). Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_109` | `Q109` | texto | Avaliação da escola em que fez o ensino médio quanto à direção. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_110` | `Q110` | texto | Avaliação da escola em que fez o ensino médio quanto à organização dos horários de aulas. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_111` | `Q111` | texto | Avaliação da escola em que fez o ensino médio quanto à localização. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_112` | `Q112` | texto | Avaliação da escola em que fez o ensino médio quanto à segurança (iluminação, policiamento, etc.). Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_113` | `Q113` | texto | Avaliação da escola em que fez o ensino médio quanto ao respeito à diversidade. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_114` | `Q114` | texto | Avaliação da escola em que fez o ensino médio quanto a acessibilidade física e os recursos e os materiais para estudantes com deficiência (rampas, corrimãos, lupas, etc.). Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_115` | `Q115` | texto | Avaliação da escola em que fez o ensino médio quanto a atenção às questões ambientais. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_116` | `Q116` | texto | A escola em que estuda ou estudou realiza palestras / debates. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_117` | `Q117` | texto | A escola em que estuda ou estudou realiza jogos / esportes / campeonatos. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_118` | `Q118` | texto | A escola em que estuda ou estudou realiza dança/música/coral/teatro. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_119` | `Q119` | texto | A escola em que estuda ou estudou realiza estudos do meio ambiente / passeios. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_120` | `Q120` | texto | A escola em que estuda ou estudou realiza feira de ciências / feira cultural. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_121` | `Q121` | texto | A escola em que estuda ou estudou realiza festas/gincanas. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_122` | `Q122` | texto | Atendimento educacional extraclasse. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_123` | `Q123` | texto | De acordo com os ensinamentos no ensino médio, como considera o preparo para conseguir um emprego, exercer alguma atividade profissional. Códigos: A = Eu me considero preparado(a) para entrar no mercado de trabalho; B = Apesar de ter frequentado uma boa escola, eu me considero despreparado(a), pois não aprendi o suficiente para conseguir um emprego; … (lista completa no dicionário da fonte). | — | 1998 a 2009 |
| `resposta_questao_ate_2010_124` | `Q124` | texto | Os(as) professores(as) têm autoridade, firmeza. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_125` | `Q125` | texto | Os(as) professores(as) são distantes, têm pouco envolvimento. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_126` | `Q126` | texto | Os(as) professores(as) têm respeito pelos estudantes. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_127` | `Q127` | texto | Os(as) professores(as) são indiferentes, ignoram sua existência. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_128` | `Q128` | texto | Os(as) professores(as) são preocupados(as) e dedicados(as). Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_129` | `Q129` | texto | Os(as) professores(as) são autoritários(as), rígidos(as), abusam do poder. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_130` | `Q130` | texto | Os(as) professores(as) valorizam as diferenças e ensinam a respeitá-las. Códigos: A = Sim; B = Não. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_131` | `Q131` | texto | Avaliação sobre a escola quanto à liberdade de expressar as ideias. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_132` | `Q132` | texto | Avaliação sobre a escola quanto ao respeito aos estudantes, sem discriminá-los. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_133` | `Q133` | texto | Avaliação sobre a escola quanto à amizade e respeito entre alunos(as) e trabalhadores da escola (funcionários(as), professores(as)). Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_134` | `Q134` | texto | Avaliação sobre a escola quanto a levar em conta suas opiniões. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_135` | `Q135` | texto | Avaliação sobre a escola quanto à discussão dos problemas da atualidade nas aulas. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_136` | `Q136` | texto | Avaliação sobre a escola quanto à convivência entre estudantes. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_137` | `Q137` | texto | Avaliação sobre a escola quanto à organização para apoiar a resolução de problemas de relacionamento entre estudantes. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 1998 a 2009 |
| `resposta_questao_ate_2010_138` | `Q138` | texto | Avaliação sobre a escola quanto à iniciativa para apoiar a resolução de problemas de relacionamento entre estudantes e professores(as). Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_139` | `Q139` | texto | Avaliação sobre a escola quanto à levar em conta seus problemas pessoais e familiares. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_140` | `Q140` | texto | Avaliação sobre a escola quanto à realização de Projetos e Palestras contra drogas. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_141` | `Q141` | texto | Avaliação sobre a escola quanto à realização de projetos e palestras sobre promoção da saúde e prevenção a Aids e a doenças sexualmente transmissíveis. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_142` | `Q142` | texto | Avaliação da escola quanto à realização de projetos e palestras sobre direitos humanos e violência. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_143` | `Q143` | texto | Avaliação da escola quanto à adoção de medidas para garantir a acessibilidade a estudantes com deficiências físicas ou mentais. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_144` | `Q144` | texto | Avaliação sobre a escola quanto à capacidade de relacionar os conteúdos das matérias com o cotidiano. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_145` | `Q145` | texto | Avaliação sobre a escola quanto ao reconhecimento e valorização da identidade étnica dos estudantes. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_146` | `Q146` | texto | Avaliação da escola quanto à levar em conta a opinião/participação dos pais. Códigos: A = Insuficiente a regular; B = Regular a bom; C = Bom a excelente. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_147` | `Q147` | texto | Nota para a formação que obteve no ensino médio. Códigos: A = 0; B = 1; C = 2; D = 3; E = 4; F = 5; G = 6; H = 7; I = 8; J = 9; K = 10; L = Não sei; M = Não cursei. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_148` | `Q148` | texto | Considera-se racista. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_149` | `Q149` | texto | Parentes racistas. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_150` | `Q150` | texto | Amigos(as) ou colegas de escola e/ou trabalho racistas. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_151` | `Q151` | texto | Vizinhos e/ou conhecidos racistas. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_152` | `Q152` | texto | Professores(as) ou funcionários da escola. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_153` | `Q153` | texto | Pessoas em geral (nas ruas, nos ambientes públicos, etc.). Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_154` | `Q154` | texto | Acredita possuir algum preconceito contra pessoas mais pobres / participantes de programas sociais do governo (Bolsa família, etc.). Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_155` | `Q155` | texto | Acredita possuir algum preconceito contra negros(as), indígenas, orientais, ciganos(as), ou de outras etnias. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_156` | `Q156` | texto | Acredita possuir algum preconceito contra mulheres. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_157` | `Q157` | texto | Acredita possuir algum preconceito contra homossexuais ou gays, lésbicas, bissexuais, travestis, transexuais. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_158` | `Q158` | texto | Acredita possuir algum preconceito contra pessoas muito religiosas. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_159` | `Q159` | texto | Acredita possuir algum preconceito contra pessoas de outra religião. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_160` | `Q160` | texto | Acredita possuir algum preconceito contra pessoas sem religião. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_161` | `Q161` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra pessoas de outras cidades, do interior, da zona rural ou de outras regiões do país ou do exterior. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_162` | `Q162` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra pessoas idosas. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_163` | `Q163` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra pessoas com deficiência física ou mental. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_164` | `Q164` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra pessoas muito gordas ou muito magras. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_165` | `Q165` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra moradores(as) de favela ou de periferia. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_166` | `Q166` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra meninos(as) em situação de rua. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_167` | `Q167` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra jovens infratores(as) / jovens em conflito com a lei. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_168` | `Q168` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Acredita possuir algum preconceito contra usuários(as) de drogas. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_169` | `Q169` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Já sofreu discriminação econômica. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_170` | `Q170` | texto | Já sofreu discriminação étnica, racial ou de cor. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_171` | `Q171` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Já sofreu discriminação de gênero (ou por ser mulher ou por ser homem). Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_172` | `Q172` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Já sofreu discriminação por ser ou ter sido identificado como homossexual (gay, lésbica, bissexual, travesti ou transexual. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_173` | `Q173` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Já sofreu discriminação religiosa. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_174` | `Q174` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Já sofreu discriminação por não ter religião. Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_175` | `Q175` | texto | Item do questionário socioeconômico; o enunciado muda entre as edições. Nas edições de 2003 a 2009, Já sofreu discriminação por causa do local de seu nascimento (em outra cidade, no interior, em outra região, no exterior, etc.). Códigos: A = Sim; B = Não. | — | 2001 a 2009 |
| `resposta_questao_ate_2010_176` | `Q176` | texto | Já sofreu discriminação por causa da idade. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_177` | `Q177` | texto | Já sofreu discriminação por ser pessoa com deficiência física ou mental. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_178` | `Q178` | texto | Já sofreu discriminação por causa de sua aparência física (gordo/a, magro/a, alto/a, baixo/a, etc.). Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_179` | `Q179` | texto | Já sofreu discriminação por causa do lugar de sua moradia. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_180` | `Q180` | texto | Já presenciou discriminação econômica. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_181` | `Q181` | texto | Já presenciou discriminação étnica, racial ou de cor. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_182` | `Q182` | texto | Já presenciou discriminação contra mulheres. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_183` | `Q183` | texto | Já presenciou discriminação contra homossexuais (gay, lésbica, bissexual, travesti ou transexual). Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_184` | `Q184` | texto | Já presenciou discriminação religiosa. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_185` | `Q185` | texto | Já presenciou discriminação por causa do local de seu nascimento (em outra cidade, no interior, em outra região, no exterior, etc.). Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_186` | `Q186` | texto | Já presenciou discriminação contra jovens menores de 18 anos. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_187` | `Q187` | texto | Já presenciou discriminação contra pessoas idosas. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_188` | `Q188` | texto | Já presenciou discriminação por ser pessoa com deficiência. Códigos: A = Sim; B = Não. | — | 2003 a 2009 |
| `resposta_questao_ate_2010_189` | `Q189` | texto | Já presenciou discriminação por causa de sua aparência física. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_190` | `Q190` | texto | Já presenciou discriminação por causa do lugar de sua moradia. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_191` | `Q191` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa de outra classe social. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_192` | `Q192` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa de outra cor ou etnia. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_193` | `Q193` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa de outra religião. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_194` | `Q194` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa com posições políticas diferentes da sua. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_195` | `Q195` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa de outra origem geográfica. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_196` | `Q196` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa homossexual (gay, lésbica, bissexual, travesti ou transexual). Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_197` | `Q197` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa muito mais nova ou mais velha. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_198` | `Q198` | texto | Se incomodaria se tivesse como parente ou colega de escola uma pessoa com deficiência física ou mental. Códigos: A = Sim; B = Não. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_199` | `Q199` | texto | O quanto você se interessa pela política. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_200` | `Q200` | texto | O quanto você se interessa pela globalização. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_201` | `Q201` | texto | O quanto você se interessa por esportes. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_202` | `Q202` | texto | O quanto você se interessa por religião. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_203` | `Q203` | texto | O quanto você se interessa pelas questões do meio ambiente, poluição. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_204` | `Q204` | texto | O quanto você se interessa pelas questões sobre desigualdade social, pobreza, desemprego, miséria. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_205` | `Q205` | texto | O quanto você se interessa pelas questões sobre artes, teatro, cinema. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2004 a 2009 |
| `resposta_questao_ate_2010_206` | `Q206` | texto | O quanto você se interessa sobre a questão das drogas. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_207` | `Q207` | texto | O quanto você se interessa sobre a questão do acesso e qualidade dos serviços públicos de saúde e educação. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_208` | `Q208` | texto | O quanto você se interessa pelas questões sobre sexualidade (prazer, sexo seguro, gravidez, doenças sexualmente transmissíveis, etc.). Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_209` | `Q209` | texto | O quanto você se interessa pelas questões sobre racismo contra negros, indígenas, orientais, ciganos, judeus, etc. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_210` | `Q210` | texto | O quanto você se interessa pelas questões sobre discriminação e violência contra mulheres. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_211` | `Q211` | texto | O quanto você se interessa pelas questões sobre discriminação e violência contra homossexuais (gay, lésbica, bissexual, travesti ou transexual). Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_212` | `Q212` | texto | O quanto você se interessa pelas questões sobre discriminação e violência contra crianças e adolescentes. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_213` | `Q213` | texto | O quanto você se interessa pelas questões sobre discriminação e violência contra pessoas idosas. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_214` | `Q214` | texto | O quanto você se interessa pelas questões sobre discriminação e violência contra pessoas com deficiência. Códigos: A = Muito; B = Pouco; C = Não me interesso. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_215` | `Q215` | texto | A primeira contribuição para a sua vida pessoal que obteve ao realizar o Ensino Médio foi. Códigos: A = Obtenção de um certificado de conclusão de curso / obtenção de um diploma; B = Formação básica necessária para obter um emprego melhor; C = Condições de melhorar minha posição no emprego atual; … (lista completa no dicionário da fonte). | — | 2005 a 2009 |
| `resposta_questao_ate_2010_216` | `Q216` | texto | A segunda contribuição para a sua vida pessoal que obteve ao realizar o Ensino Médio foi. Códigos: A = Obtenção de um certificado de conclusão de curso / obtenção de um diploma; B = Formação básica necessária para obter um emprego melhor; C = Condições de melhorar minha posição no emprego atual; … (lista completa no dicionário da fonte). | — | 2005 a 2009 |
| `resposta_questao_ate_2010_217` | `Q217` | texto | A terceira contribuição para a sua vida pessoal que obteve ao realizar o Ensino Médio foi. Códigos: A = Obtenção de um certificado de conclusão de curso / obtenção de um diploma; B = Formação básica necessária para obter um emprego melhor; C = Condições de melhorar minha posição no emprego atual; … (lista completa no dicionário da fonte). | — | 2005 a 2009 |
| `resposta_questao_ate_2010_218` | `Q218` | texto | A principal decisão que vai tomar quando concluir ou obter a certificação do ensino médio (2º grau). Códigos: A = Já conclui o ensino médio; B = Prestar vestibular e continuar os estudos no ensino superior; C = Procurar um emprego; D = Prestar vestibular e continuar a trabalhar; E = Fazer curso(s) profissionalizante(s) e me preparar para o trabalho; … (lista completa no dicionário da fonte). | — | 2005 a 2009 |
| `resposta_questao_ate_2010_219` | `Q219` | texto | E a médio prazo, daqui a uns 4 ou 5 anos já planejou o que gostaria que acontecesse. Códigos: A = Gostaria de ter um diploma universitário para conseguir um bom emprego; B = Gostaria de prestar um concurso e trabalhar no setor público; C = Gostaria de ganhar dinheiro em meu próprio negócio; … (lista completa no dicionário da fonte). | — | 2005 a 2009 |
| `resposta_questao_ate_2010_220` | `Q220` | texto | Que profissão escolheu seguir. Códigos: A = Ainda não escolhi; B = Profissão ligada às Engenharias / Ciências Tecnológicas / Matemáticas; C = Profissão ligada às Ciências Humanas; D = Profissão ligada às Artes; E = Profissão ligadas às Ciências Biológicas e de Saúde; … (lista completa no dicionário da fonte). | — | 2005 a 2009 |
| `resposta_questao_ate_2010_221` | `Q221` | texto | Meus pais ajudaram a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_222` | `Q222` | texto | A escola ajudou a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_223` | `Q223` | texto | Meus amigos ajudaram a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2005 a 2009 |
| `resposta_questao_ate_2010_224` | `Q224` | texto | Informações gerais, revistas, jornais, TV ajudaram a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2009 |
| `resposta_questao_ate_2010_225` | `Q225` | texto | Meu trabalho ajudou a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2009 |
| `resposta_questao_ate_2010_226` | `Q226` | texto | Estímulo financeiro ajudou a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2009 |
| `resposta_questao_ate_2010_227` | `Q227` | texto | Facilidade de obter emprego ajudou a tomar minha decisão sobre minha profissão. Códigos: A = Ajudou muito; B = Ajudou pouco; C = Não ajudou. | — | 2009 |
| `resposta_questao_ate_2010_228` | `Q228` | texto | Continuou os estudos depois de ter concluído o ensino médio (2º grau). Códigos: A = Sim, estou estudando no momento atual; B = Sim, mas não estou estudando no momento atual; C = Não. | — | 2009 |
| `resposta_questao_ate_2010_229` | `Q229` | texto | Frequentou ou está frequentando um curso profissionalizante. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_230` | `Q230` | texto | Frequentou ou está frequentando um curso preparatório para vestibular. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_231` | `Q231` | texto | Frequentou ou está frequentando um curso superior. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_232` | `Q232` | texto | Frequentou ou está frequentando um curso de língua estrangeira. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_233` | `Q233` | texto | Frequentou ou está frequentando um curso de computação ou informática. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_234` | `Q234` | texto | Frequentou ou está frequentando um curso preparatório para outros concursos públicos. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_235` | `Q235` | texto | Frequentou ou está frequentando outro curso. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_236` | `Q236` | texto | O curso profissionalizante fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_237` | `Q237` | texto | O curso preparatório para vestibular fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_238` | `Q238` | texto | O curso superior fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_239` | `Q239` | texto | O curso de língua estrangeira fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_240` | `Q240` | texto | O curso de computação ou informática fez mais falta para minha vida, depois que terminei o ensino médio. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_241` | `Q241` | texto | Como realiza ou realizou o Curso de Educação de Jovens e Adultos - EJA. Códigos: A = Frequenta curso presencial em escola pública; B = Frequenta curso presencial em escola particular; C = Frequenta curso presencial na empresa em que trabalha; D = Frequenta tele-sala; E = Frequenta curso promovido por instituição religiosa ou filantrópica; … (lista completa no dicionário da fonte). | — | 2009 |
| `resposta_questao_ate_2010_242` | `Q242` | texto | Período em que cursa a EJA. Códigos: A = Diurno; B = Noturno; C = A distância; D = Não curso. | — | 2009 |
| `resposta_questao_ate_2010_243` | `Q243` | texto | Já havia cursado antes a EJA e depois parou. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_244` | `Q244` | texto | Parou de frequentar a EJA porque o horário de trabalho era difícil/não tinha tempo de estudar. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_245` | `Q245` | texto | Parou de frequentar a EJA porque estudava no curso da empresa e fui demitido. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_246` | `Q246` | texto | Parou de frequentar a EJA porque teve problemas ligados à saúde ou acidentes ou pessoas da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_247` | `Q247` | texto | Parou de frequentar a EJA porque mudou de cidade. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_248` | `Q248` | texto | Parou de frequentar a EJA porque casou/teve filhos. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_249` | `Q249` | texto | Parou de frequentar a EJA porque não tinha interesse/desistiu. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_250` | `Q250` | texto | Parou de frequentar a EJA porque sentiu-se discriminado/sofreu agressão. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_251` | `Q251` | texto | Não frequentou. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_252` | `Q252` | texto | Frequentou alguma vez escola regular. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_253` | `Q253` | texto | Se já frequentou escola regular, em que série ou ano escolar deixou a escola. Códigos: A = 1ª série do Ensino Fundamental; B = 2ª série do Ensino Fundamental; C = 3ª série do Ensino Fundamental; D = 4ª série do Ensino Fundamental; E = 5ª série do Ensino Fundamental; F = 6ª série do Ensino Fundamental; G = 7ª série do Ensino Fundamental; … (lista completa no dicionário da fonte). | — | 2009 |
| `resposta_questao_ate_2010_254` | `Q254` | texto | Quanto tempo levou para cursar a 1ª Série do Ensino Médio. Códigos: A = Não cursou/não frequentou; B = 1 ano; C = 2 ano; D = Mais de 2 anos. | — | 2009 |
| `resposta_questao_ate_2010_255` | `Q255` | texto | Quanto tempo levou para cursar a 2ª Série do Ensino Médio. Códigos: A = Não cursou/não frequentou; B = 3 ano; C = 4 ano; D = Mais de 2 anos. | — | 2009 |
| `resposta_questao_ate_2010_256` | `Q256` | texto | Quanto tempo levou para cursar a 3ª Série do Ensino Médio. Códigos: A = Não cursou/não frequentou; B = 5 ano; C = 6 ano; D = Mais de 2 anos. | — | 2009 |
| `resposta_questao_ate_2010_257` | `Q257` | texto | Em que tipo de escola cursou a 1ª Série do Ensino Médio. Códigos: A = Escola da Prefeitura (Municipal); B = Escola estadual ou federal; C = Escola particular; D = Escola de igreja ou instituição filantrópica; E = Não cursou. | — | 2009 |
| `resposta_questao_ate_2010_258` | `Q258` | texto | Em que tipo de escola cursou a 2ª Série do Ensino Médio. Códigos: A = Escola da Prefeitura (Municipal); B = Escola estadual ou federal; C = Escola particular; D = Escola de igreja ou instituição filantrópica; E = Não cursou. | — | 2009 |
| `resposta_questao_ate_2010_259` | `Q259` | texto | Em que tipo de escola cursou a 3ª Série do Ensino Médio. Códigos: A = Escola da Prefeitura (Municipal); B = Escola estadual ou federal; C = Escola particular; D = Escola de igreja ou instituição filantrópica; E = Não cursou. | — | 2009 |
| `resposta_questao_ate_2010_260` | `Q260` | texto | Quantos anos tinha quando deixou de frequentar a escola regular. Códigos: A = Menos de 10 anos; B = Entre 10 e 14 anos (inclusive); C = Entre 15 e 18 anos (inclusive); D = Entre 19 e 24 anos (inclusive); E = Entre 25 e 30 anos (inclusive); F = Mais de 30 anos; G = Nunca frequentei. | — | 2009 |
| `resposta_questao_ate_2010_261` | `Q261` | texto | Nunca frequentou uma escola regular porque não conseguiu vaga em escola pública / a família não tinha condições de pagar os estudos. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_262` | `Q262` | texto | Nunca frequentou uma escola regular porque não havia escola perto de casa. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_263` | `Q263` | texto | Nunca frequentou uma escola regular porque não gostava de estudar / não tinha interesse. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_264` | `Q264` | texto | Nunca frequentou uma escola regular por motivos ligados ao trabalho: horário de trabalho era difícil / não tinha tempo de estudar. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_265` | `Q265` | texto | Nunca frequentou uma escola regular porque parou de estudar porque casou / teve filhos / teve que cuidar da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_266` | `Q266` | texto | Nunca frequentou uma escola regular porque não tinha apoio da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_267` | `Q267` | texto | Nunca frequentou uma escola regular por problemas ligados à saúde: sofreu acidente/ficou doente/aconteceu algum acidente com pessoas da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_268` | `Q268` | texto | Nunca frequentou uma escola regular porque sofreu discriminação. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_269` | `Q269` | texto | Deixou de frequentar uma escola regular porque foi reprovado. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_270` | `Q270` | texto | Deixou de frequentar uma escola regular porque não conseguiu vaga em escola pública / a família não tinha condições de pagar os estudos. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_271` | `Q271` | texto | Deixou de frequentar uma escola regular porque não havia escola perto de casa. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_272` | `Q272` | texto | Deixou de frequentar uma escola regular porque a escola a escola que frequentava era muito ruim (tinha muita bagunça, não tinha professores, as aulas não eram boas, etc.). Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_273` | `Q273` | texto | Deixou de frequentar uma escola regular porque não gostava de estudar / não tinha interesse. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_274` | `Q274` | texto | Deixou de frequentar uma escola regular por motivos ligados ao trabalho: horário de trabalho era difícil / não tinha tempo de estudar. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_275` | `Q275` | texto | Deixou de frequentar uma escola regular porque parou de estudar porque casou / teve filhos / teve que cuidar da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_276` | `Q276` | texto | Deixou de frequentar uma escola regular porque não tinha apoio da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_277` | `Q277` | texto | Deixou de frequentar uma escola regular por problemas ligados à saúde: sofreu acidente/ficou doente/aconteceu algum acidente com pessoas da família. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_278` | `Q278` | texto | Deixou de frequentar uma escola regular porque sofreu discriminação na escola. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_279` | `Q279` | texto | Deixou de frequentar uma escola regular porque sofreu agressão (física ou verbal) na escola. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_280` | `Q280` | texto | Não voltou a estudar na EJA. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_281` | `Q281` | texto | Voltou a estudar ou a cursar a EJA para conseguir o primeiro emprego. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_282` | `Q282` | texto | Voltou a estudar ou a cursar a EJA para conseguir um emprego melhor. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_283` | `Q283` | texto | Voltou a estudar ou a cursar a EJA para melhorar de posição no emprego atual. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_284` | `Q284` | texto | Voltou a estudar ou a cursar a EJA para prestar vestibular e fazer uma faculdade. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_285` | `Q285` | texto | Voltou a estudar ou a cursar a EJA para fazer algum curso profissionalizante. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_286` | `Q286` | texto | Voltou a estudar ou a cursar a EJA para adquirir mais conhecimento, ficar atualizado. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_287` | `Q287` | texto | Voltou a estudar ou a cursar a EJA para ser alguém na vida, ter mais chances. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_288` | `Q288` | texto | Depois que voltou ou começou a estudar aumentou seus conhecimentos, adquiriu mais informações, tem mais preparo. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_289` | `Q289` | texto | Depois que voltou ou começou a estudar melhorou sua autoestima, sua satisfação pessoal. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_290` | `Q290` | texto | Depois que voltou ou começou a estudar teve reconhecimento no trabalho. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_291` | `Q291` | texto | Depois que voltou ou começou a estudar surgiram novas oportunidades de trabalho. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_292` | `Q292` | texto | Depois que voltou ou começou a estudar sua vida ficou pior, mais cansativa, mais corrida. Códigos: A = Sim; B = Não. | — | 2009 |
| `resposta_questao_ate_2010_293` | `Q293` | texto | Não mudou nada depois que voltou ou começou a estudar. Códigos: A = Sim; B = Não. | — | 2009 |
| `sigla_area_conhecimento` | `SG_AREA` | texto | Sigla da área de conhecimento do item. Códigos: CH = Ciências Humanas; CN = Ciências da Natureza; LC = Linguagens e Códigos; MT = Matemática. | — | 2009 a 2025 |
| `codigo_item` | `CO_ITEM` | texto | Código do item. | — | 2009 a 2025 |
| `gabarito_item` | `TX_GABARITO` | texto | Gabarito do item. | — | 2009 a 2025 |
| `codigo_habilidade` | `CO_HABILIDADE` | texto | Habilidade do item. | — | 2009 a 2025 |
| `item_e_adaptado` | `IN_ITEM_ADAPTADO` | lógico | Item pertencente à prova adaptada. Códigos: 0 = Não; 1 = Sim. | — | 2013 a 2025 |
| `item_foi_abandonado` | `IN_ITEM_ABAN` | lógico | Indicador de item abandonado. Códigos: 0 = Não; 1 = Sim. | — | 2009 a 2025 |
| `motivo_abandono_item` | `TX_MOTIVO_ABAN` | texto | Motivo para o abandono do item. | — | 2009 a 2025 |
| `parametro_acerto_acaso` | `NU_PARAM_C` | número | Parâmetro de acerto ao acaso: é a probabilidade de um participante acertar o item não dominando a habilidade exigida. | — | 2009 a 2025 |
| `parametro_dificuldade` | `NU_PARAM_B` | número | Parâmetro de dificuldade: associado à dificuldade do item, sendo que quanto maior seu valor, mais difícil é o item. | — | 2009 a 2025 |
| `parametro_discriminacao` | `NU_PARAM_A` | número | Parâmetro de discriminação: é o poder de discriminação do item para diferenciar os participantes que dominam dos participantes que não dominam a habilidade avaliada. | — | 2009 a 2025 |
| `codigo_tipo_versao_digital` | `TP_VERSAO_DIGITAL` | texto | Provas de LC do ENEM digital com mesmo código mas que apresentam itens ordenados de maneiras distintas conforme a opção de língua estrangeira do participante. Códigos: 0 = Inglês; 1 = Espanhol. | — | 2020 |
| `codigo_tipo_resposta_questionario` | `TP_RESPOSTA` | texto | Tipo de opção de resposta ao questionário. Códigos: 0 = Não (Participante optou por não responder o questionário); 1 = Sim (Participante optou por responder o questionário); 2 = Responder Depois. | — | 2022 |
| `codigo_sequencial_resultado` | `NU_SEQUENCIAL` | texto | Número sequencial da linha de resultados. | — | 2024 a 2025 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- **Todas as colunas em todos os arquivos.** Cada Parquet do dataset tem as 771 colunas do contrato, na mesma ordem e com os mesmos tipos; a variável que a edição ou o arquivo não traz fica nula. As contagens por arquivo da seção *Conteúdo* são das colunas que a fonte traz.
- Dataset `inep/enem`, particionado por `ano`; um Parquet por CSV de `DADOS`, no padrão `enem-microdados_<ano>__<arquivo>.parquet`.
- Tipos por coluna (contrato de colunas): códigos, identificadores, vetores de gabarito e de respostas e respostas do questionário socioeconômico (`resposta_questao_*`) são texto (`string`); `ano_realizacao`, `ano_conclusao_ensino_medio` e `posicao_item_prova` são inteiros (`int32`); notas, percentuais de competência e parâmetros dos itens são `float64`, com ponto decimal em todas as edições; os indicadores 0/1 (`respondeu_questionario_socioeconomico`, `solicitou_certificacao_ensino_medio`, `participou_como_treineiro`, `item_foi_abandonado` e `item_e_adaptado`) são lógicos (`bool`). Campo vazio vira nulo; o valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão do arquivo.
- **Nomes das perguntas do questionário.** `resposta_questao_ate_2010_NNN` são as perguntas numeradas de 1 a 293 das edições de 1998 a 2010 (a numeração é por edição e o enunciado muda: veja a descrição e a coluna *Período*); `resposta_questao_2010_NN` são as nove perguntas de 2010 com numeração própria; `resposta_questao_NNN` (`001`, `002`, ..., com letra nas perguntas de múltipla marcação, como `resposta_questao_005a`) são as perguntas de 2011 a 2025; e `resposta_questao_2001_2002_N_M` e semelhantes são as subperguntas `Q<N>_<M>` que só os arquivos de 2001 e 2002 trazem.
- A coluna `ano` é a edição, tirada do nome do arquivo; `ano_realizacao` (do dicionário) é o ano dentro do dado.
- Arquivos de checksum e documentos dentro de `DADOS` são ignorados.

## Cuidados de uso

- **O conjunto de colunas muda a cada era.** Em 2009 há 339 colunas, em 2017 e 2018 há 78, em 2019 a 2023 há 76 e em 2024 as colunas se dividem entre `participantes` (38) e `resultados` (42 em 2024, 70 em 2025). Junte edições pelo nome da coluna e confira a coluna *Período*.
- **Mesma pergunta, nomes diferentes entre eras, e o contrário.** Os arquivos de 2001 e 2002 trazem cabeçalhos que só diferem na pontuação de outros da série (`Q6_7` em 2001 e 2002 e `Q67` de 1998 a 2009; `Q16_1` e `Q161`; `Q17_1` e `Q171`), e as duas grafias chegam no mesmo arquivo (`Q6_7` e `Q67`, por exemplo, nos dois arquivos). São perguntas diferentes, e o contrato as mantém em colunas separadas, pelo cabeçalho exato: `Q6_1` a `Q6_8`, `Q16_1` a `Q16_9` e `Q17_1` a `Q17_5` são as colunas `resposta_questao_2001_2002_6_*`, `resposta_questao_2001_2002_16_*` e `resposta_questao_2001_2002_17_*`; `Q61` a `Q68`, `Q161` a `Q169` e `Q171` a `Q175` seguem em `resposta_questao_ate_2010_*`. O enunciado de cada edição está na descrição da coluna (em 2001 e 2002, `Q66` a `Q68` também mudam de pergunta). Os códigos de resposta de `Q16_*` diferem entre as duas edições (2001: 0 a 5; 2002: `A` a `F`).
- **Os códigos mudam.** Uma mesma variável pode ter listas de categorias diferentes entre edições (por exemplo, a classificação de renda e de escolaridade dos pais); consulte o dicionário da edição.
- **Participantes e resultados de 2024 e 2025 não se ligam por chave.** Não dá para cruzar o perfil do participante com a nota; a ligação com a escola está só em `resultados`.
- **Anonimização.** O número de inscrição é uma máscara sequencial e, em 2025, o código da escola é mascarado quando a escola tem menos de 10 participantes. O Inep não recomenda usar o código da escola para montar rankings.
- **Registros excluídos.** O Inep retira da base os participantes de provas com muito poucos casos (a edição 2025 lista as provas excluídas no Leia-me).
- **Sem conferência de duplicidade.** O lake guarda o que o CSV traz; nesta documentação a unicidade de `codigo_inscricao` por edição foi conferida só em amostra.

## Exemplos

Média da nota de matemática por sexo na edição 2023 (arquivo `microdados_enem`; `nota_matematica` já é `float64`):

```python
import duckdb

duckdb.sql("""
    SELECT sexo, count(*) AS participantes,
           round(avg(nota_matematica), 1) AS media_mt
    FROM read_parquet('lake/inep/enem/ano=2023/*microdados_enem*.parquet', union_by_name = true)
    GROUP BY ALL
    ORDER BY sexo
""").show()
```

## Referências

- Microdados do Enem: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enem
- Leia-me e dicionário de variáveis, dentro de cada ZIP em https://download.inep.gov.br/microdados/
