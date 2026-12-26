# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Corrigido

- A limpeza de CSVs de indicadores em UTF-8 com BOM agora reconhece títulos entre aspas que contêm o separador, sem confundi-los com o cabeçalho.

## [0.16.0] - 2026-12-25

### Adicionado

- **Catálogo: tudo o que o `discover` achou na fonte em 25/12/2026, menos o `.zip` do TALIS 2018.** Edições novas de datasets que já existiam: `saeb` 2025 (`microdados_saeb_2025.zip`, 692 MB); `enade_licenciaturas` 2024; `enamed` 2026 (segunda edição, com sete áreas de acertos e reaplicação); `encceja` exterior 2024 e 2025 (`microdados_encceja_exterior_<ano>.zip`, arquivo à parte do nacional, mesmo dataset e mesma partição `ano`); `docentes_pos_graduacao` 2025; `indicadores_fluxo_educacao_superior` 2010-2025 (três arquivos); `indicadores_trajetoria_educacao_superior` 2016-2025 a 2021-2025 (seis arquivos); `indicadores_qualidade_educacao_superior` com o Conceito Enamed 2026 (`conceito_enamed_2026.xlsx`, Medicina, 352 linhas) e a planilha de divulgação do Conceito Enade de bacharelados e tecnólogos 2025 (8.711 linhas), que entram no dataset `qualidade-educacao-superior` (que passa de 79 para 81 arquivos e de 113 para 115 colunas; veja "Alterado"). Tabela nova: o grupo `competencias_redacao_enem` (apelido `redacao`, 2019 a 2024) e o dataset `competencias-redacao-enem` do lake, com contrato de colunas de 37 colunas (nomes e descrições do `enem`), página e esquema de referência. A aba `2010` de `taxas_nao_resposta` não traz arquivo novo (repete os de 2011, que o catálogo já tem). As edições antigas de fluxo (2010-2024) e de trajetória (2016-2024 a 2020-2024) seguem no catálogo (as URLs respondem 200 e o lake as tem). Não entra o `.zip` do TALIS 2018 (404; o catálogo usa o `.rar` de propósito desde a 0.14.0).
- **Contratos de colunas cobrem as edições novas sem mudar as antigas** (só acréscimo de colunas e de sinônimos de `nome_na_fonte`, sem subir `contract_version`): `enamed` (`quantidade_acertos_saude_coletiva`, `quantidade_acertos_saude_mental`, `realizou_prova_na_reaplicacao`; a vírgula decimal da tabela de parâmetros de 2026 passa a `separador_decimal = "ambos"` nas quatro colunas decimais, e o ponto de 2025 sai igual); `enade-licenciaturas` (`codigo_tipo_inscricao`, `numero_item_prova_6` a `10`, `numero_item_bloco`, `parametro_discriminacao`, `parametro_acerto_casual`, e `NA` como ausência nas notas, na proficiência e nos números de item); `encceja` (cidade, país, continente e entidade de aplicação, `numero_sequencial`, `resposta_questao_07_a` a `d` e as notas de redação dos avaliadores 1 a 3, do exterior); `docentes-pos-graduacao` (o cabeçalho `Formato de Oferta (Modalidade de Ensino)` de 2025 cai em `modalidade_ensino`); `saeb` (200 colunas dos questionários de 2025 e 51 das planilhas de resultados: erro padrão e coeficiente de variação das médias, médias e níveis de Ciências Humanas e da Natureza no 5º ano). `qualidade-educacao-superior` (duas colunas e um sinônimo) também só acrescenta, mas reconverte o dataset (veja "Alterado"). Prova com os arquivos reais, em lake de ensaio: linhas do bruto iguais às do Parquet em todos os arquivos, nenhuma coluna inteira nula com valor no bruto, segunda execução sem reconversão.
- **Testes** (`tests/test_lake_edicoes_novas.py`): recortes dos arquivos reais (cabeçalho completo e 8 a 19 linhas) de `competencias-redacao-enem` 2019 e 2024, `enamed` 2026, `enade-licenciaturas` 2024, `encceja` exterior 2024 e `saeb` 2025; mais os testes de catálogo e do `discover` (aba repetida, arquivo novo em aba já catalogada, grupo que divide página).
- **`quantilica inep discover [--json] [--fail-on-change]`** (`inep_fetcher.discover.discover()`): descoberta só de leitura, para rodar de forma agendada. Não baixa dado, não altera o catálogo e não grava nada. O INEP não tem índice de diretório em `download.inep.gov.br`, então lê as páginas do gov.br: a página-índice dos microdados e as 16 dos grupos (links `zip`, `rar` e `7z`), e a página-índice dos indicadores e as 17 com abas por ano. Relata `new_files` (link de download que o catálogo não conhece: edição nova, arquivo de outro tipo, nome fora do padrão), `unlisted` (entrada não pendente do catálogo que a página já não lista; o `sync` daria 404), `behind_groups` (grupo cuja fonte tem ano além do último do catálogo; informativo), `new_pages` e `new_indicator_pages` (página de grupo nova no índice), `new_tabs` (aba de ano ou período de indicador que o catálogo não tem) e `removed_tabs` (informativo). `has_changes` ignora `behind_groups` e `removed_tabs`; `known` é o número de links da fonte que o catálogo já tem (quem agenda o comando deve tratar `known` = 0 como falha). Os três grupos anuais dinâmicos (`enem`, `censo_escolar`, `censo_educacao_superior`) entram na comparação: um nome novo para a edição do ano corrente aparece como arquivo novo, e o nome alternativo do Censo da Educação Superior vale como a mesma edição. Falha de leitura nunca vira "sem novidades": fonte fora do ar, bloqueio (401, 403, 429), 404 e página sem o conteúdo esperado levantam `DiscoverError` com `kind` (`indisponivel`, `bloqueado`, `nao_encontrada`, `layout`), e o comando sai 2 com a causa. O conteúdo de cada aba de indicador só carrega por fragmento AJAX (o `data-url` da aba): o comando lê o fragmento das abas novas e das `tabs_recentes` (3) mais recentes de cada indicador e relata `new_tab_files` (arquivo que o catálogo não tem, dentro de uma aba nova ou de uma já catalogada) e `alias_tabs` (aba nova cujos arquivos o catálogo já tem inteiros; informativo e fora de `has_changes`); `--todas-as-abas` (ou `tabs_recentes=None`) lê todas (cerca de 250 requisições). O grupo `competencias_redacao_enem` não tem página própria: divide a do Enem (`PAGINAS_COMPARTILHADAS`), e os links dele não contam como atraso nem achado do `enem`.

### Alterado

- **Mudança de contrato: `qualidade-educacao-superior` ganha duas colunas e um sinônimo, e o dataset inteiro é reconvertido.** `numero_concluintes_igual_acima_padrao` (`int32`) e `proporcao_concluintes_igual_acima_padrao` (`float64`, proporção de 0 a 1) vêm do Conceito Enamed 2026, e o cabeçalho `Nota Bruta (Média da Nota Geral)` da planilha do Enade de bacharelados e tecnólogos 2025 passa a cair em `nota_bruta_geral`; o dataset vai a 115 colunas. Os 79 arquivos que o dataset já tinha no lake (`.xlsx`, `.xls` e `.csv` soltos, pequenos) são reconvertidos na primeira rodada depois desta versão, porque o pulo dos arquivos soltos confere o SHA-256 do contrato, e qualquer mudança no contrato o altera (medido em lake de ensaio: 2 de 2 reconvertidos). Os dois arquivos novos foram convertidos por inteiro, com as linhas do Parquet iguais às do bruto (352 e 8.711, sem as duas notas de rodapé de cada planilha). Dataset a reconverter: `qualidade-educacao-superior`.
- **Nenhum outro arquivo já no lake precisa ser reconvertido** pelas mudanças de contrato acima, desde que o lake dos datasets `enamed`, `enade-licenciaturas`, `encceja`, `docentes-pos-graduacao` e `saeb` venha só de ZIP (é o caso do acervo): o pulo dos arquivos compactados confere a versão do contrato (`contract_version`, inalterada), não o SHA-256 do conteúdo. Medido em 25/12/2026 num lake de ensaio: com um sinônimo a mais no contrato, o `encceja` pulou os 8 Parquets; já o `qualidade-educacao-superior`, de arquivos soltos, reconverteu os 2.
- `quantilica.contract.sha256` dos Parquets antigos desses cinco datasets fica diferente do contrato novo (só colunas e sinônimos a mais); confira se a auditoria do lake trata isso como divergência.
- `fluxo-educacao-superior` e `trajetoria-educacao-superior`: a edição nova cai na mesma partição `ano` da antiga (2010 e 2016 a 2020) e repete as linhas dela; o lake passa a ter as duas. Isso está documentado em cada página, mas quem lê `ano=<n>/*.parquet` sem filtrar por arquivo vê as linhas duplicadas.

## [0.15.1] - 2026-12-23

### Corrigido

- **Censo Escolar e Censo da Educação Superior passam a vir até o ano corrente**, como o ENEM, em vez de terminar em 2025. A edição que o calendário ainda não espera (a do ano anterior até junho, no Censo Escolar, e até dezembro, no Censo da Educação Superior; a do ano corrente sempre) leva `pending_publication`: o 404 nela é "ainda não publicado" e não derruba a coleta. Passado o mês de corte, o 404 volta a ser erro, para que uma troca de nome do arquivo não passe despercebida. Os nomes das edições novas seguem o último padrão conhecido (Censo Escolar `microdados_censo_escolar_AAAA.zip`; Censo da Educação Superior `microdados_censo_educacao_superior_AAAA.zip`). Um teste passa a recusar ano final literal nos módulos `catalog*.py`.

## [0.15.0] - 2026-12-22

### Adicionado

- **Contrato de colunas por dataset** (`src/inep_fetcher/contratos/<dataset_id>.columns.toml`, empacotado com o fetcher e lido por `inep_fetcher.lake.contrato()`): nome descritivo, nomes que a fonte usa em cada edição (`nome_na_fonte`), tipo, formato, sentinelas, descrição e unidade de cada coluna dos 34 datasets (microdados e indicadores educacionais). A tabela *Variáveis* e o `schema.json` das páginas em `docs/datasets/` passam a derivar do contrato.

### Alterado

- **BREAKING (para quem lê o lake): o Parquet passa a ser tipado e os nomes das colunas mudam** (`contract_version` 2, `quantilica.schema_version` 2, revisão da conversão 3). Os prefixos do Inep viram palavras (`co_` em `codigo_`, `no_` em `nome_`, `sg_` em `sigla_`, `qt_` em `quantidade_`, `nt_` em `nota_`, `tp_` em `codigo_tipo_`, `dt_` em `data_`); `NU_ANO_CENSO`, `NU_ANO` e equivalentes viram a partição `ano`; `CO_ENTIDADE` vira `codigo_escola`, `CO_MUNICIPIO` vira `codigo_municipio_ibge`, `SG_UF` vira `sigla_uf`, `NU_INSCRICAO` vira `codigo_inscricao`, `NU_NOTA_*` viram `nota_*`; as `IN_*` de domínio 0/1 viram colunas lógicas com nome de predicado (o código 9, "não informado", vira nulo onde o dicionário o documenta). Códigos e identificadores seguem como texto (zeros à esquerda preservados); contagens são `int32`; notas, proficiências e percentuais são `double`; datas completas são `date`. O mapa completo antigo para novo de cada coluna fica na coluna *Na fonte* da tabela *Variáveis* de cada página. Um lake gerado por versões anteriores é reconvertido, arquivo a arquivo, na primeira rodada (o Parquet sem contrato não conta como em dia); a mudança de nomes exige reconstruir a fonte, não reconverter por cima.
- **Uma coluna por conceito entre as edições.** Onde o cabeçalho muda entre as eras (`UF`, `Unidade da Federação`, `SG_UF`...), o lake tem uma só coluna, com todos os cabeçalhos em `nome_na_fonte`. O mesmo arquivo com dois cabeçalhos do mesmo conceito falha na conversão, nomeando os dois.
- Uma coluna da fonte que o contrato não declara faz a conversão do arquivo falhar, com o nome da coluna na mensagem (antes era gravada como texto); o mesmo vale para um valor que não converte acima de 0,1% das linhas. A mensagem de erro de conversão de um arquivo passa a ter todas as linhas do erro do motor.
- Decisões de tipo que o dado impôs: campos de data truncados na fonte (`censo-educacao-superior` de 1995 a 1999: `texto_data_*`) ficam como texto; as três colunas de 2007 do `censo-escolar` em que `IN_*` traz contagens ficam `int32`; `TP_*`, respostas de questionário e vetores de resposta ficam como texto; os decimais com vírgula do `enade` (2025), do `enade-licenciaturas` e do `pnd` e os com ponto (`enade` 2010 a 2023, `talis` 2018) são lidos com o separador declarado; contagens com ponto de milhar (`1.268`, `censo-educacao-superior` 2025) são lidas como inteiro.
- Os leiautes de largura fixa do `saeb` (1995 a 2005) entregam o campo numérico sem casas decimais como texto quando o dataset tem contrato: o contrato decide entre código e inteiro, sem perder zeros à esquerda.
- O extra `analysis` passa a depender de um `quantilica-analytics` (e de um `quantilica-core`) com contrato de colunas tipado (`DataContract.from_toml`, `write_polars(contract=)`, `SCHEMA_VERSION`); os pisos de versão são fixados na release.
- **Cabeçalhos que só diferem na pontuação, no mesmo arquivo, são colunas distintas.** O casamento prefere o cabeçalho de nome exato, então `Q6_7` e `Q67` (ou `Q1_1` e `Q11`) no mesmo arquivo deixam de ser recusados. No `enem`, `Q6_1` a `Q6_8`, `Q16_1` a `Q16_9` e `Q17_1` a `Q17_5` (2001 e 2002, perguntas sobre moradia e bens da casa) ficam em `resposta_questao_2001_2002_6_*`, `resposta_questao_2001_2002_16_*` e `resposta_questao_2001_2002_17_*`, separadas de `Q61` a `Q68`, `Q161` a `Q169` e `Q171` a `Q175` (`resposta_questao_ate_2010_*`, que deixam de receber os dados de 2001 e 2002 e passam a ter só o próprio cabeçalho); os arquivos de 2001 e 2002 do Enem convertem, e as descrições trazem o enunciado e os códigos de cada edição (em 2001 e 2002, `Q66` a `Q68` também são outras perguntas). No `saeb`, os 49 itens `Q1_1` a `Q7_5` do questionário da escola de 2005 viram `resposta_questionario_2005_escola_q<N>_<M>`, e os itens sem sublinhado (`Q11` a `Q75`, de diretor e professor, e os da escola em numeração contínua) ficam em `resposta_questionario_2005_q<N><M>`; `ESCOLA_05.TXT`, que não convertia, converte. `contract_version` 4 em `enem` (veja Corrigido) e 3 em `saeb` e `qualidade-educacao-superior`.
- **`saeb`: horas e instantes com tipo.** `horario_inicio_funcionamento_turma` e `horario_fim_funcionamento_turma` viram `hora_inicio_funcionamento_turma` e `hora_fim_funcionamento_turma` (`time`, formatos `hhmm` e `hh`: 2001 grava `0730` e `14  `, 2003 também; em 2003 21 horas de término (0,24%) não são hora, como `**` e `30`, ficam nulas e a coluna tolera até 0,3% de falhas). `momento_preenchimento_questionario_professor` e `_diretor` viram `data_hora_preenchimento_questionario_professor` e `_diretor` (`timestamp`, formato `sas2` com `pivo_ano = 50`: `16NOV21:09:17:16`). Seguem em texto o dia e mês de nascimento do professor (`DDMM`, sem ano) e as datas truncadas do `censo-educacao-superior` de 1995 a 1999.
- **`qualidade-educacao-superior`: as respostas de 2007 e 2008 sobre plano de ensino e equipamentos são número, e as duas planilhas voltam a converter.** `percentual_avaliam_bem_plano_ensino_texto` e `percentual_equipamentos_suficientes_texto` (que eram `string`, mas a planilha traz fração, e o contrato anterior recusava as planilhas de 2007 e 2008) entram em `proporcao_avaliam_bem_plano_ensino` e `proporcao_avaliam_infraestrutura_adequada` (`float64`, proporção de 0 a 1), com os dados de 2009 a 2011. O conversor continua lendo só a planilha da publicação (o CSV, que escreve percentual com `%` na escala de 0 a 100, fica sem Parquet), então o sinal de `%` não é removido da coluna.

### Corrigido

- **CSV de microdados: campo entre aspas com o separador dentro não é mais partido.** O conversor deixava o DuckDB detectar as aspas, e o detector só olha as primeiras linhas: se nelas nenhum campo tem aspas, um `"S;N"` que aparece depois é partido no `;`, a linha desloca uma coluna e as seguintes viram lixo (no `censo-escolar` de 2009, a escola 17003261 ficava com `numero_endereco` `"S`, `complemento_endereco` `N"` e `cep` `CENTRO`). As aspas (`"`, com `""` para a aspa dentro do campo) passam a ser declaradas na leitura de todo CSV de microdados. Conferido nos brutos de `censo-escolar`, `censo-educacao-superior` e `enem` (CSV e TXT de dados, linha por linha): só o `censo-escolar` de 2007 (138 linhas, 106 delas com `;` dentro das aspas) e de 2009 (1 linha) saíam diferentes; nas demais edições com aspas (`censo-escolar` 2004 e 2008, `censo-educacao-superior` de 1995 a 2025) o detector já via as aspas, e as linhas do `enem` não têm aspas. Nenhum contrato muda, mas o `censo-escolar` de 2007 e de 2009 precisa ser reconvertido.
- **`enem`: as perguntas de 2001 e 2002 que chegam sob o mesmo cabeçalho com enunciado e códigos diferentes têm a descrição das duas edições.** Os dois arquivos trazem o mesmo cabeçalho para perguntas diferentes (o questionário de 2001 está deslocado em relação ao de 2002: `Q60_1` é o interesse pela política nacional em 2001 e o primeiro valor mais importante em 2002), e a coluna do lake guarda os dois. A descrição só trazia o enunciado e os códigos de 2002. Nas 27 colunas `resposta_questao_2001_2002_*` que mudam (`Q48_1` a `Q48_4`, `Q59_1` a `Q63_2`, `Q65_1` a `Q65_3`, `Q71_1` a `Q71_4` e `Q73_1` a `Q73_6`) e em `resposta_questao_ate_2010_069`, `_070` e `_072` (2001 e 2002 também dividem coluna com a série de 1998 a 2009) a descrição traz o enunciado e os códigos de cada edição e onde a mesma pergunta está na outra (`Q60_1` de 2001 é `Q58_1` de 2002). Nos arquivos reais são 23,9 milhões de valores de 2001 e 22,3 milhões de 2002 nas 27 colunas, dos quais 8,9 milhões de 2001 têm código que a lista de 2002 não tem. As colunas seguem juntas (o contrato casa por cabeçalho, e os dois arquivos chegam com o mesmo): para separar as duas edições, filtre por `ano`. `contract_version` 4.

## [0.14.0] - 2026-12-15

### Adicionado

- **Catálogo: ENADE 2025 (bacharelados e cursos superiores de tecnologia).** A página de microdados do Enade lista `microdados_enade_bacharelado_CST_2025.zip` (ZIP de 48,9 MB), que não estava no catálogo. Entra como a edição 2025 do dataset `enade` (id `enade-microdados-2025`, `year=2025`): o Inep publicou o Enade 2025 em dois pacotes, e as licenciaturas seguem no grupo `enade_licenciaturas`. O `enade` passa a cobrir 2004-2023 (sem 2020) e 2025 (a fonte não publica microdados de 2024). Conversão conferida com o pacote completo, sem erro: 25 `.txt` (498.792 linhas cada, de 3 a 27 colunas, todas texto, como nas edições anteriores) e as 9 abas da planilha `Mapa de rotação dos itens por caderno.xlsx` (um Parquet por aba, de 75 linhas e 7 colunas, que é novidade do pacote). O layout muda: `arq3` ganha as colunas `co_caderno`, `ds_vt_gab_obj`, `ds_vt_esc_obj`, `ds_vt_ace_obj`, `tp_sit_disc`, `nt_obj`, `nt_dis` e `qt_acertos` (e perde as de formação geral e componente específico), o Questionário do Estudante é outro e o decimal das notas vem com vírgula (`10,287`, ponto nas edições anteriores), e por isso as notas `nt_*` do `enade` passam a ser gravadas como número em todas as edições (ver "Alterado"). A página do dataset e o esquema (175 colunas) descrevem a edição.
- **Catálogo: ENADE 2004 a 2009 e IDD 2014 a 2019.** As seis edições do ENADE existem na fonte, só com o sufixo `_LGPD` (`microdados_enade_2004_LGPD.zip` a `microdados_enade_2009_LGPD.zip`); o nome sem ele responde 404, e foi isso que as fez passar por removidas. O IDD de 2014 a 2019 está em `microdados_IDD_<ano>.7z` (ZIP responde 404). O `enade` passa a cobrir 2004-2023 (sem 2020) e o `idd`, 2014-2019 e 2021-2023.
- **Documentação conferida contra o bruto, sem mudança no conversor.** (1) `pnd` e `enade-licenciaturas`: a tabela de parâmetros dos itens (`microdados2025_parametros_itens.xlsx`, o mesmo arquivo nos dois) tem duas abas, aplicação e reaplicação; desde a 0.11.0 cada aba vira um Parquet (`..._parametros_itens_pnd_2025_aplicacao` e `..._reaplicacao`), e as páginas e os esquemas passam a descrever as duas (a coluna `NU_ITEM_PROVA_5` entra). Novo teste com a tabela de duas abas. (2) `saeb` 1999: as colunas `gab_bl1` a `gab_bl3` dos arquivos da 3ª série saem nulas porque a fonte não traz o dado (o INPUT as declara depois do fim dos registros de 237 caracteres; o conversor lê o campo como ausente, como o SAS com `MISSOVER`), e não por falha do leitor. Novo teste. (3) `censo-escolar` (1996 a 2006) e `censo-educacao-superior` (1998 a 2008): a coluna `ANO` dos CSV não aparece no Parquet porque vale o ano da edição em todas as linhas, e o valor já está na partição `ano`; o escritor do lake a grava como `ano_dado` se uma linha difere. Novo teste das duas pontas.

### Alterado

- **Mudança de contrato: nomes de coluna e texto de `ana`, `enamed` e `censo-educacao-superior` 2025.** O conversor deixa de ler todo CSV/TXT como latin-1: reconhece o UTF-8 (BOM, ou arquivo inteiro UTF-8 válido com acentos) e o lê como UTF-8; só ASCII e o que não é UTF-8 seguem latin-1, sem mudança na saída (um arquivo com BOM e bytes que não são UTF-8 é lido como latin-1 sem o BOM, com aviso). Mudam a coluna `NU_ANO` dos 36 TXT do `enamed`, que saía como `inu_ano` (o BOM, três bytes, colado ao nome) e passa a `nu_ano`; a `NU_ANO_CENSO` dos sete CSV do `censo-educacao-superior` 2025, que saía `inu_ano_censo` e passa a `nu_ano_censo`; e o texto de `ts_item.tipo_item` no `ana` (2014 e 2016) e no `saeb` (2019 e 2021), que saía `ProduÃ§Ã£o Textual` e passa a `Produção Textual`. A revisão da conversão sobe para 2 (`CONVERSAO_REVISAO`): a primeira conversão depois desta versão relê e regrava os ZIP, RAR e planilhas do lake uma vez, e assim nenhuma partição fica com o esquema velho ao lado de uma nova. Datasets a reconverter por causa do texto: `enamed`, `ana`, `censo-educacao-superior` (a edição 2025) e `saeb` (os `ts_item` de 2019 e 2021).
- **Mudança de contrato: colunas decimais de `talis`, `enade-licenciaturas` e `pnd` saem como número.** Os TXT dessas fontes trazem decimais com vírgula (`-2,46117`, `304,64572547`; o SAS também grava `,6`), apesar de o manual mandar ponto, e o TALIS 2018 traz ponto (`299.26258`); o lake guardava tudo como texto. Agora, nesses três datasets, uma **lista fixa de colunas, por nome e igual em todas as edições**, é gravada como `DOUBLE` (a vírgula e o ponto valem como separador decimal): `proficiencia`, `nt_obj`, `nt_dis` e `nt_ger` (`enade-licenciaturas` e `pnd`) e, no `talis`, os pesos (`*wgt*`, inclusive os 100 de replicação) e as escalas e razões `t3...`/`t4...`, 267 colunas na edição de 2024. `version` (código do arquivo), as variáveis derivadas de código (`t4tagegr`), os itens do questionário e `ieadate` seguem texto. A decisão não olha o conteúdo do arquivo: a mesma coluna tem o mesmo tipo em 2018 e em 2024, e uma coluna só de inteiros ou de ausentes continua `DOUBLE`. A ausência (`NA`, `.`, o espaço do Enade das Licenciaturas) vira nulo sem aviso; um valor que não é número numa coluna que tem números vira nulo, com um aviso por arquivo e a contagem por coluna, e o tipo não muda; uma coluna da lista que só tem texto (layout mudado) é um erro do membro no resultado da conversão, e nada é gravado dele (o aviso e o erro vêm de uma passada do DuckDB só sobre as colunas da lista, feita quando o arquivo vai ser gravado). Todo Parquet desses datasets (CSV, com ou sem coluna decimal, planilha e TXT de largura fixa) grava a versão do contrato (2), e o pulo a confere: o compactado não é reaberto a cada build. Os códigos de ausência numéricos do `talis` (998, 9998) continuam valores nas colunas `double`. A revisão da conversão (2, acima) regrava o que já estava no lake. Datasets a reconverter: `talis`, `enade-licenciaturas`, `pnd`.

- **Mudança de contrato: as notas `nt_*` do `enade` saem como número (`double`) em todas as edições.** Até aqui o dataset guardava tudo como texto; o decimal vem com ponto de 2010 a 2023 e com vírgula em 2025 (`10,287`), e `try_cast(nt_ger AS DOUBLE)` dava `NULL` nos valores de 2025 ao empilhar as edições. O `enade` entra em `COLUNAS_DECIMAIS` com uma lista fixa por nome, igual em todas as edições (a vírgula e o ponto valem como separador; ausência, valor que não é número e coluna só de texto seguem as regras do `talis`, do `pnd` e do `enade-licenciaturas`): `nt_ger`, `nt_fg`, `nt_obj_fg`, `nt_dis_fg`, `nt_fg_d1`, `nt_fg_d2`, `nt_fg_d1_pt`, `nt_fg_d1_ct`, `nt_fg_d2_pt`, `nt_fg_d2_ct`, `nt_ce`, `nt_obj_ce`, `nt_dis_ce`, `nt_ce_d1`, `nt_ce_d2`, `nt_ce_d3`, `nt_obj` e `nt_dis` (18 colunas, todas em `arq3`). Conferido contra os microdados de 2010 a 2023 (sem 2022, RAR) e contra o de 2025: todo valor não vazio é número. Contagens (`nu_item_*`, `qt_acertos`), `nu_idade`, anos, códigos e vetores de resposta seguem texto. Sem `--force` e sem subir a versão do contrato: o Parquet do `enade` gravado antes não traz a versão do contrato no rodapé, e o pulo (`is_current`, `origin_complete`) a confere, então a primeira conversão depois desta versão relê e regrava todos os ZIP, RAR e a planilha do `enade` no lake, uma vez, e nenhuma partição fica com a nota em texto ao lado de outra em `double`. A versão do contrato segue 2, e nenhum outro dataset é reaberto. Dataset a reconverter: `enade`. As páginas e o esquema (`enade.md`, `enade.schema.json`) passam a descrever as colunas como `double` e tiram o cuidado do `try_cast` com `NULL` em 2025.

### Corrigido

- **Pisos do extra `analysis` que a suíte não aguentava.** `polars>=1.0.0` sobe para `>=1.30.0` e `duckdb>=1.0.0` para `>=1.4.2`. Com o polars 1.0 a leitura de planilha (`read_excel(has_header=...)`) falha: a suíte tinha 99 testes quebrados em `--resolution lowest-direct` numa instalação isolada (um ambiente com polars mais novo escondia o problema); o menor polars que passa tudo é o 1.30.0 (1.29 ainda falha 65 testes). O `duckdb` 1.4.2 é o primeiro com roda para o Python 3.14. A suíte inteira passa em `lowest-direct` e na resolução normal, no Python 3.12 e no 3.14.
- **`talis`: o catálogo pedia a URL errada da edição 2018.** A página da fonte aponta para `microdados_talis_2018.zip`, que responde 404; o arquivo publicado é `microdados_talis_2018.rar`. A verificação de frescor tratava o 404 como arquivo indisponível, sem erro, e a edição nunca foi coletada. A entrada passa a apontar para o `.rar` (`ext="rar"`).

## [0.13.1] - 2026-12-09

### Corrigido

- **`pnd`: o catálogo pedia a URL errada.** A Prova Nacional Docente 2025 está em `microdados_pnd_2025.rar`; o catálogo pedia `microdados_pnd_2025.zip`, que responde 404. A verificação de frescor tratava o 404 como arquivo indisponível, sem erro, e a coleta nunca baixou o dataset. A entrada passa a apontar para o `.rar` (`ext="rar"`). A página do dataset registra o histórico.

## [0.13.0] - 2026-12-05

### Adicionado

- **Censo da Educação Superior 2025.** O catálogo passa a cobrir 1995-2025. A edição 2025 usa `microdados_censo_educacao_superior_2025.zip` (sem "da" no nome), então o padrão de URL é escolhido por ano; `censo_superior_urls_candidatas(ano)` devolve os dois nomes possíveis, o do padrão do ano primeiro.

## [0.12.1] - 2026-12-04

### Corrigido

- **Conversão: a poda apagava o Parquet recém-gravado de um ZIP de largura fixa** (`pesquisa-discriminacao`, SAEB 1995 a 2005). Depois de converter o arquivo, a poda lia as saídas declaradas nos rodapés (`origin_outputs`), que voltam vazias com `force` ou quando a declaração não é reconhecida; com o conjunto vazio de chaves vigentes, o Parquet acabado de gravar virava candidato e saía do lake (`saída antiga de X apagada`), com a conversão informando sucesso. A poda agora usa as chaves que o próprio escritor de largura fixa gravou (`_convert_fixed_width` as devolve). Testes de regressão: o Parquet gravado nunca é candidato à poda, com e sem `force`, e a saída realmente antiga continua sendo podada.

## [0.12.0] - 2026-12-04

### Alterado

- **Mudança de esquema: nomes de coluna mudam; reconstrua o lake.** Em `fluxo-educacao-superior` (`Cor-Raça - Sem Declaração 1` passa a `Cor-Raça - Sem Declaração`; `Preto/Pardo/Indígena (PPI) - Não 1` a `... - Não`), em `media-alunos-por-turma` (`... Turmas Unificadas 1` perde o `1`) e em `qualidade-educacao-superior` (espaço nas pontas, `*`, `**`, `***`, `¹` e `²` no fim do nome saem: ` Código da IES`, `Sigla da UF** `, `Nome da IES*`, `Categoria Administrativa ²` viram `Código da IES`, `Sigla da UF`, `Nome da IES`, `Categoria Administrativa`). A coluna ` Ano` (com espaço) das planilhas de qualidade passa a `ano_dado`, como a `Ano` dos outros arquivos do dataset. Quem lê essas colunas pelo nome antigo precisa atualizar. **Requer reconstrução do lake** (`saeb`, `fluxo-educacao-superior`, `media-alunos-por-turma` e `qualidade-educacao-superior`; com o item abaixo, o conversor também regrava sozinho, uma vez, o que foi gravado por outra revisão da conversão).
- O `saeb` ganha Parquets novos (as planilhas de resultados, abaixo): um lake já construído não os tem até a próxima conversão.

### Adicionado

- **SAEB: as planilhas de resultados entram no lake.** O filtro de `DADOS/` descartava a pasta `PLANILHAS DE RESULTADOS/` dos ZIP: 28 planilhas (`MEDIA_BRASIL`, `MEDIA_UF`, `MEDIA_REGIOES` e `MEDIA_MUNICIPIOS` em 2007 e 2009; `TS_BRASIL`, `TS_REGIAO`, `TS_UF` e `TS_MUNICIPIO` de 2013 a 2021), com as médias de proficiência por rede, localização e capital. Agora o `saeb` lê, além de `DADOS/`, as planilhas `.xlsx`/`.xls` de pastas `PLANILHAS*` ou `RESULTADOS*` (só nesse dataset: no ENCCEJA 2014, `PLANILHAS/` guarda a tabela de itens, que não é resultado), e elas passam pelo detector de cabeçalho dos indicadores, de modo que o título deixa de virar nome de coluna (2013 e 2015) e os níveis do cabeçalho viram um nome só (`MÉDIAS DE PROFICIÊNCIA - ANOS INICIAIS - 5º ANO - LÍNGUA PORTUGUESA`). Ficam no mesmo dataset `saeb`, um Parquet por planilha (`saeb-microdados_2015__ts_brasil.parquet`), porque o lake já guarda um Parquet por arquivo, cada um com o seu esquema, e a origem, o ZIP, é a mesma; o esquema é outro que o dos microdados, e quem lê o dataset por glob escolhe pelo nome (`ts_brasil`, `ts_regiao`, `ts_uf`, `ts_municipio`, `media_*`). Os `.ods` gêmeos continuam de fora. O ZIP de 2013 traz as planilhas como `TS_*_2015.xlsx`, mas são da edição de 2013: a partição é `ano=2013` e o `_2015` sai da chave (`saeb-microdados_2013__ts_brasil`); o ano do nome só fica quando é o da edição.
- **Documentação: arquivos do ENADE (2010-2023), do ENADE das Licenciaturas (2025) e do Enamed (2025).** O README e as descrições dos datasets dizem que o Inep embaralha cada arquivo de propósito (LGPD) e que não se deve concatenar nem juntar por posição de linha: só `co_curso` (mais `nu_ano`) agrupa, depois de agregar cada arquivo por curso. O conversor não junta nada.

### Corrigido

- **Conversão: saída antiga que o pulo não limpava.** O pulo decide pela lista de saídas que os Parquets declaram, e a lista gravada por uma versão antiga cita saídas que a atual já não gera (`md5_*.txt` dentro de um ZIP): o Parquet órfão nunca saía, mesmo sem `force`. Agora o rodapé de cada Parquet traz a revisão da conversão (`quantilica.converter`: `inep-fetcher <versão> conversao=<N>`, constante `CONVERSAO_REVISAO`, que só sobe quando a saída do conversor muda). Se o rodapé de um Parquet do arquivo compactado (ou da planilha) tem revisão menor ou nenhuma (o caso de todo lake gravado até a 0.11), o arquivo é reaberto e regravado (`force` só nele) e a varredura apaga o que a versão atual não gera. Versão nova do pacote (de correção ou `0.N`) sem mudança de saída não reabre nada; CSV solto e Parquet sem `quantilica.file_key` não entram na regra. Efeito prático: a primeira conversão depois desta versão relê todo ZIP e planilha do lake, uma vez. Um erro de leitura (`OSError`) nos rodapés do lake vira erro daquele arquivo, e a conversão segue com os demais.
- **Cabeçalho com nota de rodapé** (`fluxo-educacao-superior`, `media-alunos-por-turma`, `qualidade-educacao-superior`): ver "Alterado". Nos dois primeiros o dígito solto no fim do rótulo (`[1-9]`) é sempre nota; nos indicadores de adequação, esforço e complexidade `Nível N` e `Grupo N` continuam parte do nome. Na qualidade, a limpeza vale para a planilha de cabeçalho em linha única (as de vários níveis já saíam limpas). Na qualidade a limpeza também junta espaços duplos e tira espaço no fim do nome (`Nº  de Concluintes` vira `Nº de Concluintes`; `CPC Contínuo ` vira `CPC Contínuo`).

## [0.11.0] - 2026-12-04

### Alterado

- **Requer `quantilica-analytics>=0.17.0`.** A coluna `Ano` das planilhas de indicadores colidia com a partição `ano=`, e o DuckDB trocava o valor da coluna pelo da pasta (`taxas-transicao`: `2007/2008` lido como 2007). O escritor do quantilica-analytics 0.17.0 grava essa coluna como `ano_dado`, com o valor original.
- **Esta versão exige reconstruir o lake do zero: um lake vazio. `force` não basta.** Arquivos mudam de partição ou de nome: os Parquets que ficavam fora de qualquer partição passam a ficar em `ano=`, quatro vão de `ano=2017` para `ano=2016`, planilhas de várias abas passam a gerar um Parquet por aba, e as cópias em formato pior de uma mesma publicação deixam de ter Parquet. O `force` reconverte e sobrescreve o que a versão nova também gera, mas não apaga o que só a versão antiga gerou (a cópia em outra partição, o Parquet de um bruto que mudou de nome); só um lake vazio garante que não sobra Parquet das duas gerações. Daqui em diante, o conversor apaga na mesma partição os Parquets antigos de um bruto que a versão atual não gera (abas ou membros que saíram, ou outro formato, como `X__a`/`X__b` de uma planilha de 2019 contra `X` de um CSV de 2024). A varredura lê só rodapés e roda ao gravar (planilha, CSV, ZIP e TXT de largura fixa) e ao pular um arquivo em dia, então uma remoção que falhou é tentada de novo na rodada seguinte; nunca apaga o Parquet de outro bruto vigente de mesmo nome-base (`X@d.csv` ao lado de `X@d.zip`).

### Corrigido

- **Conversão para o lake: dataset com duas profundidades de partição.** O ano de referência saía de `[-_]AAAA` no nome do arquivo; `cpc2013`, `cpc2014`, `edicao2018` (sem hífen antes do ano) e os nomes sem ano (`conceito_enade_licenciaturas`, `Indicador_INSE_por_Escola`) ficavam sem partição `ano=`, e `resultado-enade2016-...-06-09-2017` e `resultado-idd2016-...-06-09-2017` iam para `ano=2017` pela data de publicação. Agora o ano é o primeiro número de quatro dígitos que não é parte de outro número nem de uma data, mesmo colado em letras; tudo de `@` em diante (o carimbo de versão) é ignorado; num intervalo (`2010-2024`) vale o ano de início; sem ano no nome nem na pasta vale o rótulo de período da edição no catálogo, achada pelo nome-base do arquivo (sem diferença de caixa nem de separador). Os dois arquivos de 2016 passam de `ano=2017` para `ano=2016`.
- **Um dataset, uma profundidade.** Os datasets estáticos (`DATASETS_SEM_ANO`: `financeiros`, `enem-por-escola`) nunca levam `ano=`; nos demais, arquivo cujo ano não se identifica é erro no resultado da conversão (com o nome do arquivo), e não um Parquet fora da partição.
- **`.rar` e `.xls` soltos nunca eram convertidos.** O RAR5 do ENADE 2022 (gravado com a extensão `.rar`) e as planilhas `.xls` dos indicadores de qualidade (2009-2018) ficavam de fora sem erro nem aviso. Agora entram.
- **Cópias da mesma publicação em formatos diferentes.** O catálogo guarda `X.csv` e `X.xls` com ids diferentes (`X` e `X-2`), mas com o mesmo prefixo de URL; os dois viravam Parquets na mesma partição. Agora fica o de melhor formato (xlsx, xls, csv; a planilha traz a precisão cheia e, às vezes, uma coluna a mais) e o conversor declara a outra como `gemeo` em `inventory()`, para a auditoria não esperar um Parquet dela. Fica o melhor formato mesmo que o perdedor tenha carimbo mais novo (o CSV de 2020 contra a planilha de 2013, por exemplo; o CSV de `portal_CPC_edicao2018` tem um milhão de linhas vazias): a conversão só avisa (WARNING) quando o perdedor foi publicado depois da última conversão do vencedor (`quantilica.converted_at` no rodapé do Parquet dele), isto é, uma republicação nova; os demais entram numa linha de resumo (INFO).
- **Só a primeira aba de uma planilha era lida.** No IGC (2008 a 2023) ficavam de fora as abas de centros universitários, faculdades e cursos com CPC; no `conceito-enade-2021` a primeira aba é uma legenda e a tabela real (8 mil linhas) se perdia. Agora cada aba de dado vira um Parquet (`<arquivo>__<aba>.parquet`; num ZIP, `<zip>__<planilha>__<aba>.parquet`). Planilha com uma só aba de dado (mesmo com legenda, dicionário ou controle de atualizações ao lado) mantém o nome de sempre. Não são dado: aba vazia ou de uma linha, aba de até 2 colunas e 50 linhas, e aba de nome de documentação (dicionário, legenda, controle, notas...) de até 200 linhas. Aba oculta conta como as outras. **Aba que copia outra** (a mesma tabela com cabeçalho legível e com nomes técnicos, como a `Plan1` do AFD 2017) não gera Parquet: é cópia a aba cujas colunas todas têm par, com os mesmos valores (`--` e vazio valem o mesmo), numa aba de altura até 20 linhas diferente; se as duas se cobrem, sai a oculta, ou a posterior. A decisão é por conteúdo, não por nome. As planilhas por região, as do IGC e as de `fluxo` ficam inteiras, e uma aba com coluna que a outra não tem também (a `Sheet1` do ENADE 2016 traz `nt_ger`).
- A chave do Parquet de um membro (aba ou arquivo dentro de um ZIP) passa a ter no máximo 60 caracteres de membro; acima disso o trecho é cortado e ganha um hash de 8 caracteres (o caminho relativo ao lake chegava a 169 caracteres, perto do limite do Windows). Chave curta não muda.
- Formato de dado que o conversor não lê (`.ods`, `.xlsm`, `.tar`, `.gz` e afins) passa a ser erro com o nome do arquivo, em vez de sumir da cobertura.
- O dataset de um arquivo solto sem pasta de dataset vem do prefixo mais longo do nome (`enade-licenciaturas...` não vira `enade`).

## [0.10.1] - 2026-12-01

### Alterado

- **Conversão para o lake mais rápida.** O build abre uma única conexão DuckDB por dataset (`LakeWriter.session()` do `quantilica-analytics` 0.16.0), em vez de uma por arquivo ou por membro de arquivo compactado. Os arquivos são processados dataset a dataset (dentro de cada um, na ordem de caminho de antes) e a conexão fecha quando o dataset muda. O resultado no lake é o mesmo; a economia é de 10 a 35 ms por gravação. O piso de `quantilica-analytics` sobe para 0.16.0.

## [0.10.0] - 2026-11-30

### Corrigido

- O download dos microdados do ENEM 2025 não é mais descartado a cada rodada. O ZIP (1 GB) traz `RESULTADOS_2025.csv` em Deflate64, que o `zipfile` do Python não lê, e o `quantilica-core` levantava `NotImplementedError` ao validá-lo. A correção está no `quantilica-core` 0.28.1 (o `check_payload` passa a testar o arquivo pelo 7-Zip quando há membro em método que o Python não lê), agora o mínimo exigido (`quantilica-core>=0.28.1`). Novo teste de ponta a ponta (`tests/test_enem_deflate64_e2e.py`): download simulado de um ZIP no formato do ENEM, validação, extração pelo 7-Zip e conversão para Parquet.
- O catálogo do ENEM deixa de parar em 2025 (`range(1998, 2026)` fixo): vai até o ano corrente, calculado na importação. As edições que o calendário ainda não espera publicadas (o ano corrente e, antes de junho, também o anterior; o mesmo mês de corte do aviso de edição nova, agora `ENEM_MES_DE_CORTE`) levam `pending_publication`: com o `quantilica-cli` 0.30 ou mais, um 404 nelas é "ainda não publicado" (entrada pulada, sem erro e sem efeito no código de saída). Para a edição esperada e as anteriores, 404 segue sendo erro. Em versões mais antigas do `quantilica-cli` a marca é ignorada e o 404 do ano corrente conta como falha do arquivo.

### Alterado

- `DatasetEntry` ganha o campo opcional `pending_publication`.

## [0.9.0] - 2026-11-28

### Adicionado

- Aviso de edição nova possivelmente não catalogada. O catálogo dos microdados é estático (ex.: `range(1998, 2026)` no ENEM) e nada avisava quando a fonte publicava uma edição nova. Para os grupos anuais (`enem`, `censo_escolar`, `censo_educacao_superior`), `list_datasets` passa a emitir um WARNING por execução quando o ano esperado (ano corrente menos 1 depois do mês de corte do grupo, menos 2 antes dele) não está no catálogo, dizendo qual grupo, até onde vai e qual edição é esperada. Meses de corte documentados em `EDICAO_ANUAL_MES_DE_CORTE` (ENEM e Censo Escolar: junho; Censo da Educação Superior: dezembro), estimativas do calendário usual, sem consulta à fonte. `edicoes_possivelmente_novas(hoje)` devolve a mesma lista. Não muda código de saída nem descobre edições: só avisa. Os grupos bienais, de edição única ou com lacunas não entram.

## [0.8.3] - 2026-11-25

### Corrigido

- O extra `analysis` passa a instalar `libarchive-c`, a reserva do leitor de RAR quando o 7-Zip não traz o codec RAR (caso do 7-Zip empacotado em algumas distribuições Linux). Sem ele, o RAR5 dos microdados do ENADE 2022 falhava com `RarUnavailableError` e o ano ficava fora do lake. Requer a biblioteca `libarchive` do sistema.

## [0.8.2] - 2026-11-25

### Corrigido

- O download recusa corpo que não é o arquivo esperado. O servidor do INEP responde HTTP 200 com uma página HTML ("Request Rejected", 243 bytes) quando bloqueia o cliente, e o `.rar` do ENADE 2022 chegou a ser gravado com ela, com carimbo mais novo que o arquivo real. O `quantilica-core` valida o arquivo pela extensão do destino e não conhece `.rar`, então só o `.rar` passava sem conferência. Agora o download vai para um arquivo de preparo ao lado do destino (`.<nome>.<host>-<pid>-<id>.parte.tmp`: extensão neutra, e o `.tmp` o faz ser ignorado por `select_current`, ingestão e auditoria) e só o substitui depois de conferido por `inep_fetcher.integridade.validar_corpo` (HTML, assinatura de `zip`, `xlsx`, `xls`, `rar` e `7z`, tamanho mínimo de 1 KiB) e pelas conferências do core (bloqueio de WAF, integridade do ZIP). O destino que já existia, e o sidecar dele, nunca são tocados por um corpo recusado (antes o core trocava o arquivo antes da conferência do INEP); o frescor segue sendo decidido pelo core sobre o destino (o preparo o espelha por link). Em recusa o preparo não fica no disco, o erro ("download recusado, versão anterior mantida") entra na lista de falhas da execução e a versão anterior segue como a atual. Arquivo que já estava no destino nunca é apagado: só gera aviso no log.
- O IDD 2022 (`microdados_IDD_2022.zip`) é um RAR5 publicado com extensão `.zip`: o core o recusaria como ZIP inválido e a primeira coleta nova dele falharia. O `.zip` agora aceita também a assinatura RAR (sem o teste de ZIP, que não se aplica).
- O preparo (e o sidecar e o `.tmp` parcial do core que ficam ao lado dele) deixado por uma execução morta é apagado no próximo download do mesmo destino. O nome do preparo leva um hash curto do nome do host e o pid dono (`.<nome>.<host>-<pid>-<id>.parte.tmp`). Preparo do próprio host: só o pid decide (morto, apaga; vivo, fica, qualquer que seja a idade do arquivo: o preparo nasce como link físico do destino e herda o `mtime` dele, que pode ter meses). Preparo de outro host (pasta compartilhada) ou dos formatos antigos (`.<nome>.<pid>-<id>.parte.tmp` e `.<nome>.<id>.parte`): só passadas 48 horas, contadas pelo `st_ctime` (a criação do link, não o `mtime` herdado). Nunca toca o destino, o sidecar dele nem o preparo de outro processo vivo.
- A conferência do preparo exige quebra de linha final num `.csv`/`.tsv`/`.txt` quando o servidor não anunciou o tamanho do corpo (sem `Content-Length` nem total em `Content-Range`), como o core faz em seus downloads; com o tamanho anunciado, o arquivo sem quebra final é aceito. O `ETag` com tamanho embutido não conta como tamanho anunciado (o rigor é maior que o do core nesse caso).
- O sidecar do arquivo promovido é regravado com `write_manifest_sidecar` do `quantilica-core` (com o `path` do destino); sem essa função o sidecar do preparo é movido.

## [0.8.1] - 2026-11-19

### Alterado

- Piso de `quantilica-analytics` do extra `analysis` sobe para 0.15.0 (`origin_outputs`, `LakeWriter.origin_complete`).
- CI e infraestrutura alinhados ao template (fetcher-template v0.2.1).

### Corrigido

- `lake`: o build sem mudança não lê mais o bruto. CSV e planilha soltos conferem `is_current` (sha256 do sidecar e rodapé do Parquet) antes de detectar separador, limpar o CSV ou ler a planilha. ZIP/7z/RAR declaram, em cada Parquet, a lista de todas as saídas do arquivo (`origin_outputs`, conhecidas antes da primeira gravação, inclusive no formato SAEB de largura fixa) e só são pulados, sem abrir nem extrair, quando todas existem com o sha256 atual (`origin_complete`). Uma conversão interrompida, um membro que falha (sem separador, TXT sem layout SAS, script inválido ou sem arquivo de dados) deixam a declaração incompleta e o arquivo é reaberto e o erro contado a cada build, como antes. Lake gravado sem a declaração reconverte uma vez e depois pula. As contagens de `converted`/`skipped`, `force` e o bruto novo ou alterado seguem como antes.

## [0.8.0] - 2026-11-16
### Adicionado
- Documentação dos dados em `docs/`, conforme a norma de documentação dos dados: página da fonte e, para cada um dos 34 datasets (16 de microdados e 18 de indicadores educacionais), página e esquema de referência com o dicionário de todas as variáveis. Os esquemas vêm de conversão local de amostras. O teste `tests/test_docs.py` a verifica; `quantilica-core[docs]` entra no grupo `dev`.
- Testes: identidade do registro conferida.

### Corrigido
- CI: o pyproject declara o PyPI antes do índice Quantilica (`[[tool.uv.index]]`), e o workflow perde `--index` e `--index-strategy`. Com a estratégia padrão `first-index`, o `uv sync` só consulta o índice para o que não está no PyPI (`quantilica-analytics`) e deixa de receber o 503 intermitente que o GitHub Pages devolve a caminhos inexistentes.
- `lake`: a detecção de separador de CSV registra em log (`debug`) quando o sniffing falha e cai no padrão `;`, em vez de engolir o erro em silêncio. Sem mudança de comportamento.

## [0.7.1] - 2026-11-14

### Corrigido
- `lake`: arquivos de checksum que acompanham o dado (TXT em que toda linha é `<hash hex de 32, 40, 64 ou 128 dígitos> *nome.ext` e há ao menos uma letra a-f nos hashes (um TXT de largura fixa só de dígitos não é checksum), como o `tx_rend_escolas_2023.txt` de `taxas-rendimento-escolar`; também `.md5`, `.sha1`, `.sha256`, `.sha512`) são ignorados, sem Parquet e sem o erro "separador de colunas não detectado". `.ods` já era ignorado (só `.xlsx`/`.xls`/`.csv`/`.txt` viram dado) e, quando há `.xlsx` e `.xls` com o mesmo nome na mesma pasta, só um é convertido, na ordem de preferência xlsx > xls > csv > txt (antes os dois disputavam o mesmo `file_key`).
- `lake`: o formato do arquivo compactado vem dos bytes mágicos, não da extensão. O IDD 2022 é um RAR v5 com extensão `.zip` e passa a ser lido pelo 7-Zip (`7z`, `7z.exe` ou `%ProgramFiles%\7-Zip`; `QUANTILICA_7Z` aponta outro executável). O código de saída 1 do 7-Zip (aviso, comum em RAR) não é erro; nomes demais para a linha de comando, ou membros que o 7-Zip não acha pelo nome, fazem a extração do arquivo inteiro por ele, numa pasta de preparo dentro do destino (o que já estava no destino não é apagado). O 7-Zip do Fedora não tem codec RAR: nesse caso o `libarchive-c` serve de reserva, se instalado. Sem leitor, o erro diz para instalar o 7-Zip. <!-- hygiene-ok -->
- `lake`: ZIP com membro em Deflate64 (microdados do ENEM 2025, `RESULTADOS_2025.csv`) deixa de falhar com "That compression method is not supported". Os membros que o `zipfile` lê seguem por ele; só os de método não suportado são extraídos pelo 7-Zip, direto para o disco (nada de 2 GB em memória). `QUANTILICA_LAKE_SCRATCH` escolhe o disco do diretório temporário de extração.
- `lake` (indicadores): os CSVs de `qualidade-educacao-superior` (e de qualquer indicador exportado de planilha) deixam de ter o título como nome da 1ª coluna e `column01...` nas demais. As linhas do topo vazias ou só com a 1ª célula preenchida ("Ministério da Educação;;;", "Resultados ENADE 2004;;;", "CONCEITO ENADE - 2012;;;") são puladas (o DuckDB lê o original com `skip=N`, sem reescrever) e o cabeçalho é a primeira linha com duas células ou mais que não seja só de números. Colunas sem nome **e** sem nenhum valor (o `;;;;` no fim das linhas, até 16382 colunas no conceito ENADE 2017) saem (só aí o CSV é reescrito, preservando o texto bruto dos campos, aspas incluídas); coluna sem nome com valor fica como `columnNN` e coluna nomeada e vazia também fica. O separador detectado na 1ª linha só é trocado quando não separa o cabeçalho (menos de duas células) e outro separador o divide em duas ou mais; nesse caso vale o que der mais células. Aspa que abre e não fecha vale como texto passado de 1000 linhas ou 1 MB acumulados, sem perder nenhuma linha. A limpeza é em fluxo (stdlib, memória constante) e só roda nos grupos de indicadores; os microdados não mudam.

## [0.7.0] - 2026-11-14

### Corrigido
- `lake`: as planilhas de todos os indicadores (`taxas-transicao`, `taxas-rendimento-escolar`, `taxas-distorcao-idade-serie`, `taxas-nao-resposta`, `adequacao-formacao-docente`, `esforco-docente`, `media-alunos-por-turma`, `media-horas-aula-diaria`, `complexidade-gestao-escola`, `regularidade-corpo-docente`, `docentes-curso-superior`, `docentes-pos-graduacao`, `remuneracao-docentes`, `trajetoria-educacao-superior`, `nivel-socioeconomico`...) deixam de gerar colunas `__UNNAMED__N`, `coluna_N` e linhas de título, cabeçalho e nota como se fossem dados. O leitor acha o cabeçalho real: pula título e notas acima da tabela, junta 2 a 4 níveis mesclados num nome só (`Taxa de Promoção - Ensino Fundamental - Anos Iniciais`), tira asteriscos e remissões de nota (`Média6`, `docentes1,2`, `(1)`), ignora a linha de nomes técnicos (`NU_ANO_CENSO`) onde há rótulo legível e usa-a onde falta, tira o rodapé (`Fonte:`, `Notas:`), lê `--`, `-`, `...` e `*` como nulo e devolve as colunas numéricas tipadas. O ano no fim do rótulo (`Taxa de Aprovação - 2007`), o título de faixa mesclado sobre as colunas-chave (`Ano`, `Região`...) e o título descritivo longo repetido em todas as colunas não entram no nome, que fica estável entre as edições. Código com zero à esquerda (`04`, `0012`) continua texto, `*`, `**` e `***` valem "sem dado", os decimais voltam com a precisão da planilha (sem corte em 9 casas) e rodapé de duas células, cabeçalho só de anos e primeira linha de dados vazia ou com sigilo `x` não são confundidos com dado ou cabeçalho. O corpo é lido como texto e tipado depois: texto que aparece no meio da coluna (`A123`, `0012`, `.`, `#NAME?`) não é anulado nem convertido, e as linhas vazias do começo da folha (INSE 2015 e por escola) não deslocam mais o cabeçalho. O `x` de sigilo da fonte continua como texto, como as letras de legenda (`a`, `c`, `d`): o lake espelha a fonte. Planilhas que já começam no cabeçalho não mudam.
- `financeiros`: o rótulo da última coluna de um grupo não vale mais para a primeira coluna do grupo vizinho (em `variacao-investimento`, `Ensino Médio` e `Educação Superior` saíam com `De 5ª a 8ª séries`; em `investimento-estudante-duracao-teorica`, `Educação Superior` entrava no nome de uma coluna de outro grupo), e o asterisco de nota sai de `Duração Teórica do Ensino * (anos)`.
- `nivel-socioeconomico` (INSE 2015 e por escola): o título e a nota acima da linha de nomes deixam de entrar como dados e as colunas ganham o nome técnico (`CO_ESCOLA`, `NOME_ESCOLA`...) em vez de `coluna_N`.

## [0.6.1] - 2026-11-14

### Corrigido
- `nivel-socioeconomico` (INSE 2019, estados e municípios): a nota de rodapé que vem *acima* do cabeçalho deixa de virar o nome de uma coluna (as demais ficavam `__UNNAMED__N`). O cabeçalho é a primeira linha com duas células ou mais; as notas saem e o asterisco de remissão dos nomes (`MEDIA_INSE*`) também. Os arquivos de 2021 e 2023 não mudam.

## [0.6.0] - 2026-11-14

### Corrigido
- `financeiros` e `fluxo-educacao-superior`: as planilhas com título e cabeçalho em vários níveis viram colunas com nomes estáveis (níveis unidos por " - ", título e nota de rodapé fora; `--`, `-`, `...` e `*` como nulo; valores numéricos tipados). Antes o título entrava no nome da coluna (acima de 128 caracteres, com quebras de linha). Os demais indicadores continuam lidos como antes.

### Adicionado
- O fetcher declara os fatos da fonte (`FetcherInfo`: id canônico, apelidos, órgão, licença, página e cadência) para o registro de fetchers da Quantilica.

### Alterado
- Requer `quantilica-core>=0.19.0` (e `quantilica-cli>=0.17.0` como host).
- `FetcherInfo.licenca` passa a declarar a licença da fonte: Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016.

## [0.5.6] - 2026-11-07

### Corrigido
- `lake`: CSV separado por `|` passa a ser reconhecido (o separador é o mais frequente na primeira linha, entre `;`, `,`, `|` e tabulação). No SAEB 2021 e 2023, os arquivos da educação infantil, do diretor (2021) e do secretário municipal usam `|` e eram recusados pela verificação de separador da 0.5.5; antes dela, viravam tabelas de uma coluna só.

## [0.5.5] - 2026-11-07

### Adicionado
- `lake`: microdados do SAEB de 1995, 1997, 1999, 2001, 2003 e 2005 (TXT de largura fixa) passam a ser convertidos. O layout vem dos scripts SAS que acompanham os dados (`INPUT_SAS_*.sas`, em 2005 `IMPUT_SAS_*.sas`): cada TXT vira um Parquet com uma coluna por campo, texto sem espaços nas pontas, números tipados (informato `w.d` sem ponto no campo divide por 10^d, como no SAS) e vazio como nulo. O TXT é pareado ao script pelo nome do `INFILE`. Os ZIPs dentro do ZIP de 1999 (`DADOS/ALUNOS.zip` etc.) são extraídos. Script com campos sobrepostos ou além do `LRECL`, TXT sem layout e layout sem TXT são listados em `result.errors` sem interromper os demais arquivos.

### Corrigido
- `lake`: no SAEB 1999, os sete arquivos da 3ª série (`*_03ANO`) declaram no script os campos `GAB_Bl1` a `GAB_Bl3` depois do fim das linhas. Como no SAS com `MISSOVER`, campo que começa depois do fim dos dados vira coluna nula, com aviso no log, em vez de impedir a conversão.
- `lake`: o script do SAEB 1999 de escolas (`escolas_99.txt`) tem campos sobrepostos (`ESTRATO` e `UPA`) e não bate com os dados. Uma correção específica desloca uma coluna os campos a partir de `UPA`, e só é aplicada depois de conferir nos dados (ponto decimal em `PESO_EC`, faixas de `DEP_ADM` e `LOCAL`); se os dados não confirmarem, o arquivo é listado como erro.
- `lake`: TXT de dados sem separador de colunas detectado (largura fixa lida como CSV) deixa de virar tabela de uma coluna só e passa a ser erro. Antes, SAEB 1995, 1997, 2001, 2003 e 2005 gravavam essas tabelas sem aviso e o de 1999 falhava com "nenhum arquivo de dados encontrado".

## [0.5.4] - 2026-11-07

### Corrigido
- `lake`: em ZIPs com pasta `DADOS/` (ENEM, SAEB, censos), só o que está nela é lido como dado. No ENEM 2023, os cadernos de prova em texto para leitor de tela (`PROVAS E GABARITOS/*_DOSVOX_*.txt`) eram lidos como CSV: um virava tabela sem sentido e outro interrompia a conversão com `CSV Error on Line: 626`.
- `lake`: o filtro de documentação compara nomes sem acento, então `DICIONÁRIO/` deixa de entrar no lake como dado.

## [0.5.3] - 2026-11-06

### Corrigido
- O extra `analysis` passa a declarar `fastexcel`, necessário para ler planilhas `.xlsx`/`.xls` na conversão para o lake; sem ele a conversão de indicadores em Excel falhava em instalações limpas.

## [0.5.2] - 2026-11-05

### Corrigido
- Lake: ZIP cujos membros são planilhas (`.xls`/`.xlsx`) deixa de falhar com `Unsupported format: <membro>.xls`. Os membros Excel entram como arquivos de dados e são lidos com `pl.read_excel`, como o `.xlsx` solto, com o ZIP como origem no lake. Afeta os ZIPs só com planilhas (ex.: `docentes-curso-superior-dsu-*`, `media-alunos-por-turma-*`, `adequacao-formacao-docente-*`, 2011 a 2014). Reconverter esses datasets.
- Lake: lock file do Office (`~$<nome>.xlsx`, 165 bytes) esquecido dentro do ZIP deixa de ser lido como planilha e de derrubar o arquivo com `Could not find EOCD` (9 ZIPs de 2016 a 2022 em `adequacao-formacao-docente`, `media-alunos-por-turma`, `taxas-rendimento-escolar` e `taxas-transicao`).
- Lake: o checksum `md5_<nome>.txt` que o INEP põe nos ZIPs de indicadores deixa de virar Parquet como se fosse dado (459 de 1271 arquivos na primeira construção).

## [0.5.1] - 2026-11-04

### Corrigido
- Sem o extra `analysis`, o comando `convert` termina com código 1 e a instrução de instalação (`quantilica install inep --extra analysis`), sem traceback.

### Alterado
- O diretório de saída padrão (`/data/inep`) passa a ser declarado explicitamente no plugin; o valor não muda.

## [0.5.0] - 2026-11-04

### Corrigido
- Política de frescor volta a F2 (`HEAD_FALLBACK_GET`): `REMOTE_ONLY` (F3, para fontes sem validadores) causava re-download diário de fontes com Last-Modified/ETag, porque descartava o Last-Modified e o nome do arquivo caía em `@hoje`.

### Alterado
- Exige `quantilica-core>=0.16.0`.

## [0.4.2] - 2026-10-20

### Removido

- Remoção de certificado raiz RNP local acoplado (`_certs`), utilizando o pool seguro do sistema/certifi.

- Catálogo `enade`: entradas 2004-2009 descontinuadas — os microdados
  `microdados_enade_{2004..2009}.zip` foram removidos do portal do INEP
  (404 confirmado no dry-run agendado em 2026-10-12); o catálogo começa em
  2010 (total do catálogo: 796 → 790, ENADE: 19 → 13).

### Alterado

- `cli.py` protege o import do plugin; sem o host a CLI standalone sai com
  código 1 e orienta `quantilica install <fonte>`.
- `cli.py` ganha o bloco `if __name__ == "__main__": main()` (paridade com
  `bcb-sgs-fetcher`).

## [0.4.1] - 2026-08-31
### Corrigido
- Quitação de dívida de lint (E501) revelada ao preparar a primeira publicação; nenhum comportamento alterado.
### Alterado
- Primeira publicação efetiva do pacote (o repositório GitHub não existia antes de hoje; o tag v0.4.0 antecediu os workflows de CI).

## [0.4.0] - 2026-08-07
### Alterado
- Refatoração arquitetural: Remoção de dependências (`quantilica-cli` e `quantilica-catalog`) e limpeza de imports. Os fetchers agora são pacotes de extração puros, dependendo estritamente do `quantilica-core`.

## [0.1.0] - 2026-07-24

### Adicionado

- Catálogo inicial com 16 grupos de microdados do INEP: `enem` (1998-presente),
  `censo_escolar` (1995-presente), `censo_educacao_superior` (1995-2024),
  `saeb` (bienal, 1995-2023), `enade` (2004-2023, sem 2020), `ana` (2014,
  2016), `encceja` (2013-2025, com lacunas), `censo_magisterio` (2003),
  `enade_licenciaturas` (2025), `enamed` (2025), `pnd` (2025), `pnera`
  (2004), `pesquisa_discriminacao` (2008), `idd` (2021-2023),
  `enem_por_escola` (agregado 2005-2015) e `talis` (2018, 2024).
- Catálogo de 18 grupos de **Indicadores Educacionais** (dados derivados/
  agregados, não microdados brutos): `adequacao_formacao_docente`,
  `complexidade_gestao_escola`, `esforco_docente`,
  `indicadores_fluxo_educacao_superior`,
  `indicadores_qualidade_educacao_superior`,
  `indicadores_trajetoria_educacao_superior`,
  `indicadores_financeiros_educacionais`, `media_alunos_por_turma`,
  `media_horas_aula_diaria`, `nivel_socioeconomico`,
  `docentes_curso_superior`, `docentes_pos_graduacao`,
  `regularidade_corpo_docente`, `remuneracao_docentes`,
  `taxas_distorcao_idade_serie`, `taxas_nao_resposta`,
  `taxas_rendimento_escolar` e `taxas_transicao` — 647 datasets, com
  macro-alias `indicadores_educacionais` para baixar todos de uma vez.
  As URLs reais só ficam disponíveis via um fragmento carregado por AJAX
  por ano/período (não aparecem na página estática), então foram obtidas
  buscando cada fragmento individualmente; a nomenclatura muda de era
  dentro de quase todo indicador (prefixos compactos maiúsculos nos anos
  recentes vs. nomes descritivos com subdiretório extra nos anos antigos).
- CLI standalone (`inep-fetcher`, `argparse`) e plugin Typer/Rich para
  `quantilica-cli` (`quantilica inep`), com os comandos `sync` e `discover`.
- Manifestos de proveniência (`DownloadManifest`) via `quantilica-core` em
  todo download.
- Bundle da cadeia de CA intermediária da RNP/ICPEdu
  (`RNP ICPEdu GR46 OV TLS CA 2025`, emitida sob a raiz pública GlobalSign
  Root R46) para contornar a cadeia TLS incompleta servida por
  `download.inep.gov.br` (o servidor não envia o certificado intermediário
  no handshake).
- Flag `--sleeptime` (padrão 0.3s) em `sync`, aplicando uma pequena pausa
  entre downloads dentro de um grupo.

### Corrigido

- `cli.py` não suprimia os loggers verbosos de terceiros (`quantilica.core`,
  `httpx` via `log_step`) fora do modo `--verbose`, conforme
  `docs/docs/normas/cli-fetchers.md` §2.6 — padronizado com os demais
  fetchers do ecossistema.
