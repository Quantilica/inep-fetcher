---
dataset:
  id: fluxo-educacao-superior
  fonte: inep
  titulo: Indicadores — Fluxo da educação superior (graduação)
  resumo: Taxas de evasão, conclusão, retenção e permanência na graduação, por atributos do aluno, para Brasil, regiões e UFs.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; série 2010 a 2025 no arquivo (a edição 2010-2025 aparece na página da fonte no lugar da 2010-2024; as duas estão no catálogo e no lake)
  cobertura:
    inicio: '2010'
    fim: '2025'
  unidade: um ano de fluxo (par de anos subsequentes) por recorte geográfico, com a taxa por atributo do aluno
  granularidade:
    espacial: Brasil, grande região e UF
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 23
  unidades_de_medida:
    periodo_fluxo: ano ou código
    taxa_total: '%'
    taxa_sexo_feminino: '%'
    taxa_sexo_masculino: '%'
    taxa_cor_raca_amarela: '%'
    taxa_cor_raca_branca: '%'
    taxa_cor_raca_indigena: '%'
    taxa_cor_raca_parda: '%'
    taxa_cor_raca_preta: '%'
    taxa_cor_raca_sem_declaracao: '%'
    taxa_idade_ate_19_anos: '%'
    taxa_idade_20_a_22_anos: '%'
    taxa_idade_23_e_24_anos: '%'
    taxa_idade_25_a_29_anos: '%'
    taxa_idade_30_a_39_anos: '%'
    taxa_idade_40_a_49_anos: '%'
    taxa_idade_50_anos_ou_mais: '%'
    taxa_deficiencia_sim: '%'
    taxa_deficiencia_nao: '%'
    taxa_ppi_sim: '%'
    taxa_ppi_nao: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-12-25'
  versao_fetcher: 0.7.1
---

# Indicadores — Fluxo da educação superior (graduação)

## Resumo

Indicadores de fluxo da educação superior do Inep (taxas de evasão, conclusão, retenção e permanência em cursos de graduação), calculados do acompanhamento longitudinal de dois anos subsequentes e organizados por atributos do aluno (sexo, cor/raça, faixa de idade, deficiência).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/fluxo-educacao-superior` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; série 2010 a 2025 no arquivo (a edição 2010-2025 aparece na página da fonte no lugar da 2010-2024; as duas estão no catálogo e no lake) |
| Cobertura | 2010 a 2025 |
| Unidade (uma linha) | um ano de fluxo (par de anos subsequentes) por recorte geográfico, com a taxa por atributo do aluno |
| Granularidade | espacial: Brasil, grande região e UF; temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 23 |
| Unidades de medida | `periodo_fluxo`: ano ou código; `taxa_total`: %; `taxa_sexo_feminino`: %; `taxa_sexo_masculino`: %; `taxa_cor_raca_amarela`: %; `taxa_cor_raca_branca`: %; `taxa_cor_raca_indigena`: %; `taxa_cor_raca_parda`: %; `taxa_cor_raca_preta`: %; `taxa_cor_raca_sem_declaracao`: %; `taxa_idade_ate_19_anos`: %; `taxa_idade_20_a_22_anos`: %; `taxa_idade_23_e_24_anos`: %; `taxa_idade_25_a_29_anos`: %; `taxa_idade_30_a_39_anos`: %; `taxa_idade_40_a_49_anos`: %; `taxa_idade_50_anos_ou_mais`: %; `taxa_deficiencia_sim`: %; `taxa_deficiencia_nao`: %; `taxa_ppi_sim`: %; `taxa_ppi_nao`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 3 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/indicadores_fluxo_UF_2010_2024.zip`.
- No bruto, cada arquivo se chama `indicadores/fluxo-educacao-superior/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.
- **Edição 2010-2025.** `indicadores_fluxo_{uf,brasil,regiao}_2010_2025.zip` em `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/` (315.704, 58.613 e 142.925 bytes; última modificação na fonte em 2026-11-26, lido em 2026-12-25). Cada ZIP traz um xlsx (`INDIC_UF_2010_2025`, `INDIC_BRASIL_2010_2025`, `INDIC_REGIAO_2010_2025`) com as abas `TX_EVASAO`, `TX_CONCLUSAO`, `TX_RETENCAO` e `TX_PERMANENCIA`. A edição anterior (2010-2024) continua baixável e deixou de constar na página. Linhas de dados conferidas no bruto em 2026-12-25 (o Parquet tem as mesmas): Brasil 15 na evasão e 9 nas outras três; regiões, 75 e 45; UFs, 405 e 217.

## Conteúdo

- Planilhas por indicador: `TX_EVASAO`, `TX_CONCLUSAO`, `TX_RETENCAO` e `TX_PERMANENCIA`.
- Título da planilha de evasão: "Taxa de Evasão de Alunos no Sistema de Educação Superior (Graduação)", calculada do acompanhamento longitudinal de dois anos subsequentes, por atributos do aluno.
- Há arquivos para Brasil, regiões e UFs, com período 2010 a 2024 no nome; o lake guarda o primeiro ano do período na partição `ano`.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2010 | `indic_brasil` (19); `indic_regiao` (20); `indic_uf` (16) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `periodo_fluxo` | `Ano Fluxo` | texto | Período de dois anos subsequentes que o fluxo cobre, no formato «2010-2011» (ano de referência e ano seguinte). Nas planilhas de regiões e UFs a fonte só preenche a primeira linha de cada bloco (células mescladas), e as demais ficam vazias. | — | 2010 |
| `taxa_total` | `Total` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para todos os alunos de graduação do recorte. | % | 2010 |
| `taxa_sexo_feminino` | `Sexo - Feminino` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «sexo feminino». | % | 2010 |
| `taxa_sexo_masculino` | `Sexo - Masculino` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «sexo masculino». | % | 2010 |
| `taxa_cor_raca_amarela` | `Cor-Raça - Amarela` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «cor/raça amarela». | % | 2010 |
| `taxa_cor_raca_branca` | `Cor-Raça - Branca` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «cor/raça branca». | % | 2010 |
| `taxa_cor_raca_indigena` | `Cor-Raça - Indígena` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «cor/raça indígena». | % | 2010 |
| `taxa_cor_raca_parda` | `Cor-Raça - Parda` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «cor/raça parda». | % | 2010 |
| `taxa_cor_raca_preta` | `Cor-Raça - Preta` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «cor/raça preta». | % | 2010 |
| `taxa_cor_raca_sem_declaracao` | `Cor-Raça - Sem Declaração 1` / `Cor-Raça - Sem Declaração` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «cor/raça sem declaração». | % | 2010 |
| `taxa_idade_ate_19_anos` | `Faixa de Idade - Até 19 anos` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos com até 19 anos». | % | 2010 |
| `taxa_idade_20_a_22_anos` | `Faixa de Idade - 20 a 22 anos` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos de 20 a 22 anos». | % | 2010 |
| `taxa_idade_23_e_24_anos` | `Faixa de Idade - 23 e 24 anos` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos de 23 e 24 anos». | % | 2010 |
| `taxa_idade_25_a_29_anos` | `Faixa de Idade - 25 a 29 anos` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos de 25 a 29 anos». | % | 2010 |
| `taxa_idade_30_a_39_anos` | `Faixa de Idade - 30 a 39 anos` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos de 30 a 39 anos». | % | 2010 |
| `taxa_idade_40_a_49_anos` | `Faixa de Idade - 40 a 49 anos` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos de 40 a 49 anos». | % | 2010 |
| `taxa_idade_50_anos_ou_mais` | `Faixa de Idade - 50 anos ou mais` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos com 50 anos ou mais». | % | 2010 |
| `taxa_deficiencia_sim` | `Deficiência - Sim` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos com deficiência». | % | 2010 |
| `taxa_deficiencia_nao` | `Deficiência - Não` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos sem deficiência». | % | 2010 |
| `nome_regiao` | `Região Geográfica` | texto | Nome da grande região (Norte, Nordeste, Sudeste, Sul, Centro-Oeste), nas planilhas de regiões. | — | 2010 |
| `nome_uf` | `Unidade da Federação` | texto | Nome da unidade da federação, nas planilhas de UFs. | — | 2010 |
| `taxa_ppi_sim` | `Preto/Pardo/Indígena (PPI) - Sim` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos pretos, pardos ou indígenas (PPI)». | % | 2010 |
| `taxa_ppi_nao` | `Preto/Pardo/Indígena (PPI) - Não 1` / `Preto/Pardo/Indígena (PPI) - Não` | número | Taxa do indicador de fluxo da planilha de origem, em %: evasão, conclusão, retenção ou permanência, conforme o sufixo do arquivo do lake (`_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia`; um Parquet por indicador), para o grupo «alunos que não são pretos, pardos nem indígenas (PPI)». | % | 2010 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/fluxo-educacao-superior`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Um arquivo por indicador, mesmas colunas.** A pasta de trabalho de cada recorte tem uma aba por indicador (`TX_EVASAO`, `TX_CONCLUSAO`, `TX_RETENCAO` e `TX_PERMANENCIA`) e o conversor grava um Parquet por aba, com o sufixo `_tx_evasao`, `_tx_conclusao`, `_tx_retencao` ou `_tx_permanencia` no nome do arquivo; as colunas `taxa_*` têm o mesmo nome nos quatro, e só o arquivo diz qual indicador é. A tabela de arquivos acima mostra o arquivo de evasão. Nos arquivos de regiões e de UFs `periodo_fluxo` só vem preenchido na primeira linha de cada bloco (células mescladas da planilha); nas demais fica vazio.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.
- **As edições 2010-2024 e 2010-2025 convivem na partição `ano=2010`.** A edição nova repete os anos de fluxo de 2010-2011 a 2023-2024 (e pode corrigi-los) e acrescenta 2024-2025. Quem lê `ano=2010/*.parquet` junta as duas e vê cada `periodo_fluxo` duas vezes: fique com os arquivos `..._2010_2025_...` (a edição mais nova) ou deduplique por `periodo_fluxo` e recorte geográfico. Os arquivos de 2010-2024 não foram tocados.

## Exemplos

Primeiras linhas do arquivo `indic_brasil_2010_2024_tx_evasao.parquet` da edição mais recente do lake (ano 2010):

```python
import duckdb

duckdb.sql("""
    SELECT periodo_fluxo, taxa_total, taxa_sexo_feminino
    FROM read_parquet('lake/inep/fluxo-educacao-superior/ano=2010/indicadores-fluxo-educacao-superior-indicadores-fluxo-brasil-2010-2024__indic_brasil_2010_2024_tx_evasao.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
