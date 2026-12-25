---
dataset:
  id: trajetoria-educacao-superior
  fonte: inep
  titulo: Indicadores — Trajetória dos cursos de graduação
  resumo: Indicadores de trajetória de curso de graduação (permanência, conclusão, desistência) por coorte de ingresso, curso e instituição.
  orgao: Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep)
  pagina_oficial: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
  licenca: Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual; arquivos por período de acompanhamento (por exemplo 2010-2019, 2020-2024, 2021-2025)
  cobertura:
    inicio: '2010'
    fim: '2021'
  unidade: um curso de graduação de uma instituição, numa coorte de ingresso e ano de referência
  granularidade:
    espacial: curso de graduação (com região, UF e município do curso)
    temporal: ano
  formato_bruto: ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 30
  unidades_de_medida:
    prazo_integralizacao_anos: anos
    prazo_acompanhamento_anos: anos
    quantidade_ingressantes: alunos
    quantidade_permanencia: alunos
    quantidade_concluintes: alunos
    quantidade_desistencia: alunos
    quantidade_falecimentos: alunos
    taxa_permanencia: '%'
    taxa_conclusao_acumulada: '%'
    taxa_desistencia_acumulada: '%'
    taxa_conclusao_anual: '%'
    taxa_desistencia_anual: '%'
  dados_pessoais: nenhum
  eras: []
  revisado_em: '2026-12-25'
  versao_fetcher: 0.7.1
---

# Indicadores — Trajetória dos cursos de graduação

## Resumo

Indicadores de trajetória de curso de graduação do Inep: para cada curso e coorte de ingresso, a quantidade de ingressantes, de permanência, de concluintes, de desistência e de falecimentos no ano de referência e os indicadores de trajetória calculados.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `inep/trajetoria-educacao-superior` |
| Órgão | Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (Inep) |
| Página oficial | https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais |
| Licença | Não informada especificamente para este conjunto; o portal do Inep declara que todo o conteúdo do site está sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual; arquivos por período de acompanhamento (por exemplo 2010-2019, 2020-2024, 2021-2025) |
| Cobertura | 2010 a 2021 |
| Unidade (uma linha) | um curso de graduação de uma instituição, numa coorte de ingresso e ano de referência |
| Granularidade | espacial: curso de graduação (com região, UF e município do curso); temporal: ano |
| Formato bruto | ZIP (ou XLSX/XLS/CSV avulso) com planilhas com título, notas e fonte acima e abaixo da tabela; cabeçalho de dois a quatro níveis |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 30 |
| Unidades de medida | `prazo_integralizacao_anos`: anos; `prazo_acompanhamento_anos`: anos; `quantidade_ingressantes`: alunos; `quantidade_permanencia`: alunos; `quantidade_concluintes`: alunos; `quantidade_desistencia`: alunos; `quantidade_falecimentos`: alunos; `taxa_permanencia`: %; `taxa_conclusao_acumulada`: %; `taxa_desistencia_acumulada`: %; `taxa_conclusao_anual`: %; `taxa_desistencia_anual`: % |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-25 |
| Versão do fetcher | 0.7.1 |

## Origem e coleta

- O catálogo do fetcher tem 11 arquivo(s) para este conjunto; exemplo de URL: `https://download.inep.gov.br/informacoes_estatisticas/indicadores_educacionais/indicadores_trajetoria_es_2020_2024.zip`.
- No bruto, cada arquivo se chama `indicadores/trajetoria-educacao-superior/<id do catálogo>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação na fonte.
- Os ZIP trazem uma planilha por recorte (por exemplo Brasil, regiões geográficas e UFs; municípios; escolas) e, às vezes, notas técnicas.
- **Edições 2016-2025 a 2021-2025.** Seis arquivos novos, `indicadores_trajetoria_es_<início>-2025.zip` (52,3 MB a 80,8 MB; última modificação na fonte em 2026-11-26, lido em 2026-12-25), com um xlsx cada (`indicadores_trajetoria_educacao_superior_<início>_2025.xlsx`, de 44 MB a 66 MB descompactado, mais o ods, o dicionário em docx e o md5). Linhas de dados: 2016-2025, 292.440; 2017-2025, 278.118; 2018-2025, 263.112; 2019-2025, 241.290; 2020-2025, 208.980; 2021-2025, 169.310. As edições `<início>-2024` (2016 a 2020) continuam baixáveis e deixaram de constar na página.

## Conteúdo

- Título das planilhas: "Indicadores de Trajetória de Curso de Graduação".
- Cada linha é um curso de graduação de uma instituição, para uma coorte de ingresso e um ano de acompanhamento (`ano_acompanhamento`, o «Ano de Referência» da planilha), com prazo de integralização e de acompanhamento do curso.
- A partição `ano` e a coluna `ano` são o ano de ingresso da coorte (cada arquivo traz uma coorte, acompanhada por vários anos até o fim do período do arquivo, por exemplo 2010 a 2019).
- As quantidades (`quantidade_permanencia`, `quantidade_concluintes`, `quantidade_desistencia`, `quantidade_falecimentos`) são do ano de acompanhamento, e as taxas as relacionam com os ingressantes da coorte: a taxa de permanência, a de conclusão acumulada e a de desistência acumulada somam 100% em cada linha.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2010 | `indicadores_trajetoria_educacao_superior` (30) |
| 2011 | `indicadores_trajetoria_educacao_superior` (30) |
| 2012 | `indicadores_trajetoria_educacao_superior` (30) |
| 2013 | `indicadores_trajetoria_educacao_superior` (30) |
| 2014 | `indicadores_trajetoria_educacao_superior` (30) |
| 2015 | `indicadores_trajetoria_educacao_superior` (30) |
| 2016 | `indicadores_trajetoria_educacao_superior` (30) |
| 2017 | `indicadores_trajetoria_educacao_superior` (30) |
| 2018 | `indicadores_trajetoria_educacao_superior` (30) |
| 2019 | `indicadores_trajetoria_educacao_superior` (30) |
| 2020 | `indicadores_trajetoria_educacao_superior` (30) |

## Variáveis

A fonte não publica dicionário de variáveis para estes indicadores: o significado de cada coluna vem do título da planilha, dos cabeçalhos e das notas de rodapé, e as descrições abaixo foram escritas a partir deles. A coluna *Na fonte* traz o cabeçalho da planilha (todos os que a fonte usou nas edições, quando mudaram) e a coluna *Período* diz em que edições a coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_instituicao` | `Código da Instituição` | texto | Código da instituição de educação superior (código do Censo da Educação Superior). | — | 2010 a 2021 |
| `nome_instituicao` | `Nome da Instituição` | texto | Nome da instituição de educação superior, como a planilha publica. | — | 2010 a 2021 |
| `codigo_categoria_administrativa` | `Categoria Administrativa` | texto | Código da categoria administrativa da instituição, na codificação do Censo da Educação Superior: 1 pública federal, 2 pública estadual, 3 pública municipal, 4 privada com fins lucrativos, 5 privada sem fins lucrativos, 7 especial (a planilha traz só os códigos 1 a 5 e 7). | — | 2010 a 2021 |
| `codigo_organizacao_academica` | `Organização Acadêmica` | texto | Código da organização acadêmica da instituição, na codificação do Censo da Educação Superior: 1 universidade, 2 centro universitário, 3 faculdade, 4 instituto federal de educação, ciência e tecnologia, 5 centro federal de educação tecnológica. | — | 2010 a 2021 |
| `codigo_curso` | `Código do Curso de Graduação` | texto | Código do curso de graduação (código do curso no Censo da Educação Superior; a planilha traz um inteiro, sem zeros à esquerda). | — | 2010 a 2021 |
| `nome_curso` | `Nome do Curso de Graduação` | texto | Nome do curso de graduação, como a planilha publica. | — | 2010 a 2021 |
| `codigo_regiao_geografica` | `Código da Região Geográfica do Curso` | texto | Código IBGE da grande região onde o curso funciona (1 Norte, 2 Nordeste, 3 Sudeste, 4 Sul, 5 Centro-Oeste); vazio nos cursos a distância, que a planilha não localiza. | — | 2010 a 2021 |
| `codigo_uf` | `Código da Unidade Federativa do Curso` | texto | Código IBGE (2 dígitos) da unidade da federação do curso; vazio nos cursos a distância, que a planilha não localiza. | — | 2010 a 2021 |
| `codigo_municipio_ibge` | `Código do Município do Curso` | texto | Código IBGE (7 dígitos) do município do curso; vazio nos cursos a distância, que a planilha não localiza. | — | 2010 a 2021 |
| `codigo_grau_academico` | `Grau Acadêmico` | texto | Código do grau acadêmico do curso, na codificação do Censo da Educação Superior: 1 bacharelado, 2 licenciatura, 3 tecnológico. | — | 2010 a 2021 |
| `codigo_modalidade_ensino` | `Modalidade de Ensino` | texto | Código da modalidade de ensino do curso, na codificação do Censo da Educação Superior: 1 presencial, 2 a distância. | — | 2010 a 2021 |
| `codigo_area_cine_brasil` | `Código da área do Curso segundo a classificação CINE BRASIL` | texto | Código da área do curso segundo a classificação CINE Brasil (código de sete caracteres, como `0413A01`; um dos caracteres pode ser uma letra, por isso é texto). | — | 2010 a 2021 |
| `nome_area_cine_brasil` | `Nome da área do Curso segundo a classificação CINE BRASIL` | texto | Nome da área do curso segundo a classificação CINE Brasil. | — | 2010 a 2021 |
| `codigo_grande_area_cine_brasil` | `Código da Grande Área do Curso segundo a classificação CINE BRASIL` | texto | Código da grande área do curso segundo a classificação CINE Brasil (dois dígitos, de `01` a `10`, com zero à esquerda). | — | 2010 a 2021 |
| `nome_grande_area_cine_brasil` | `Nome da Grande Área do Curso segundo a classificação CINE BRASIL` | texto | Nome da grande área do curso segundo a classificação CINE Brasil. | — | 2010 a 2021 |
| `ano` | `Ano de Ingresso` | inteiro | Ano de ingresso da coorte acompanhada; é igual à partição `ano` do lake. | — | — |
| `ano_acompanhamento` | `Ano de Referência` | inteiro | Ano de referência do acompanhamento: o ano do calendário a que se referem as quantidades de permanência, conclusão, desistência e falecimento da linha (vai do ano de ingresso ao fim do período do arquivo). | — | 2010 a 2021 |
| `prazo_integralizacao_anos` | `Prazo de Integralização em Anos` | inteiro | Prazo de integralização do curso, em anos (tempo previsto para concluir). | anos | 2010 a 2021 |
| `ano_integralizacao_curso` | `Ano de Integralização do Curso` | inteiro | Último ano do prazo de integralização da coorte (ano de ingresso mais o prazo de integralização, menos um). | — | 2010 a 2021 |
| `prazo_acompanhamento_anos` | `Prazo de Acompanhamento do Curso em anos` | inteiro | Prazo de acompanhamento da coorte, em anos contados do ano de ingresso: o prazo de integralização somado a um período adicional que a fonte define por curso. | anos | 2010 a 2021 |
| `ano_maximo_acompanhamento` | `Ano Máximo de Acompanhamento do Curso` | inteiro | Último ano em que a coorte é acompanhada (ano de ingresso mais o prazo de acompanhamento, menos um). | — | 2010 a 2021 |
| `quantidade_ingressantes` | `Quantidade de Ingressantes no Curso` | inteiro | Quantidade de ingressantes da coorte no curso (alunos que ingressaram no ano de ingresso). | alunos | 2010 a 2021 |
| `quantidade_permanencia` | `Quantidade de Permanência no Curso no ano de referência` | inteiro | Quantidade de alunos da coorte que permanecem matriculados no curso no ano de acompanhamento. | alunos | 2010 a 2021 |
| `quantidade_concluintes` | `Quantidade de Concluintes no Curso no ano de referência` | inteiro | Quantidade de alunos da coorte que concluíram o curso no ano de acompanhamento. | alunos | 2010 a 2021 |
| `quantidade_desistencia` | `Quantidade de Desistência no Curso no ano de referência` | inteiro | Quantidade de alunos da coorte que desistiram do curso no ano de acompanhamento. | alunos | 2010 a 2021 |
| `quantidade_falecimentos` | `Quantidade de Falecimentos no Curso no ano de referência` | inteiro | Quantidade de alunos da coorte falecidos no ano de acompanhamento. | alunos | 2010 a 2021 |
| `taxa_permanencia` | `Indicadores de Trajetória - Taxa de Permanência - TAP` | número | Taxa de permanência (TAP): percentual dos ingressantes da coorte que permanecem no curso no ano de acompanhamento. | % | 2010 a 2021 |
| `taxa_conclusao_acumulada` | `Indicadores de Trajetória - Taxa de Conclusão Acumulada - TCA` | número | Taxa de conclusão acumulada (TCA): percentual dos ingressantes da coorte que concluíram o curso até o ano de acompanhamento. | % | 2010 a 2021 |
| `taxa_desistencia_acumulada` | `Indicadores de Trajetória - Taxa de Desistência Acumulada - TODA` / `Indicadores de Trajetória - Taxa de Desistência Acumulada - TDA` | número | Taxa de desistência acumulada: percentual dos ingressantes da coorte que desistiram do curso até o ano de acompanhamento. O arquivo da coorte de 2010 rotula o indicador como TODA; os das coortes de 2011 a 2020, como TDA. | % | 2010 a 2021 |
| `taxa_conclusao_anual` | `Indicadores de Trajetória - Taxa de Conclusão Anual - TCAN` | número | Taxa de conclusão anual (TCAN): percentual dos ingressantes da coorte que concluíram o curso no próprio ano de acompanhamento. | % | 2010 a 2021 |
| `taxa_desistencia_anual` | `Indicadores de Trajetória - Taxa de Desistência Anual - TDAN` / `Indicadores de Trajetória - Taxa de Desistência Anual - TADA` | número | Taxa de desistência anual: percentual dos ingressantes da coorte que desistiram do curso no próprio ano de acompanhamento. Os arquivos das coortes de 2010 a 2015 rotulam o indicador como TDAN; os de 2016 a 2020, como TADA. | % | 2010 a 2021 |

## No lake

- **Parquet tipado, com nomes descritivos.** O conversor grava cada coluna com o tipo do contrato de colunas do dataset (`quantilica.schema_version` 2; texto, inteiros, decimais, datas e lógicos, sem coluna nula) e com o nome descritivo da primeira coluna da tabela *Variáveis*; a coluna *Na fonte* lista os nomes que a fonte usa (e o lake anterior, em texto, gravava em minúsculas). Códigos e identificadores seguem como texto, com os zeros à esquerda.
- Dataset `inep/trajetoria-educacao-superior`, particionado por `ano` (tirado do nome do arquivo de origem)
- Um Parquet por planilha. O conversor acha o cabeçalho real, junta os níveis num nome só (` - `), tira título, notas e rodapé e tipa as colunas (número ou texto).
- Nesta documentação, o esquema de referência vem de conversão local, com o conversor atual, dos arquivos do catálogo.
- Os nomes das colunas são os do contrato de colunas do dataset (descritivos, em minúsculas, sem acento); a coluna *Na fonte* da tabela *Variáveis* lista os cabeçalhos da planilha que alimentam cada uma. Cabeçalhos que a fonte escreveu de forma diferente em edições distintas para o mesmo conceito alimentam uma só coluna. Remissões de nota no fim do cabeçalho (`*`, `¹`) já saem na leitura da planilha, e os marcadores de sem dado (`--`, `-`, `...`, `*`, `***`) viram nulo.

## Cuidados de uso

- **Cursos a distância não têm localização.** Nos cursos a distância (`codigo_modalidade_ensino` igual a `2`) a planilha deixa vazios a região, a UF e o município do curso; `codigo_regiao_geografica`, `codigo_uf` e `codigo_municipio_ibge` ficam nulos nessas linhas.
- **Códigos em texto.** Os códigos de categoria administrativa, organização acadêmica, grau, modalidade e região são inteiros pequenos na planilha, mas ficam em texto no lake, como os demais códigos; o código da área CINE Brasil mistura dígitos e letra (`0413A01`, `0311E01`) e o da grande área tem zero à esquerda (`01` a `10`).
- **Indicadores com dois rótulos.** A planilha da coorte de 2010 rotula a desistência acumulada como «TODA» e as demais, «TDA»; a desistência anual aparece como «TDAN» nas coortes de 2010 a 2015 e como «TADA» nas de 2016 a 2020. O contrato junta cada par numa só coluna (`taxa_desistencia_acumulada`, `taxa_desistencia_anual`); confira a coluna *Período*.
- **Um conceito, um nome.** O contrato junta numa só coluna os cabeçalhos que a fonte escreveu de forma diferente em cada edição; confira a coluna *Período* para saber em que edições a coluna existe e a nota técnica do Inep quando a definição do indicador mudou.
- **Tipos fixos.** Cada coluna tem um só tipo em todos os arquivos (contrato de colunas): percentuais e médias em `float64` (unidade na tabela *Variáveis*), contagens em inteiros, códigos e identificadores em texto. Ausência de dado vira nulo; valor que não converte, acima de 0,1% das linhas do arquivo, derruba a conversão.
- **Colunas de identificação variam por recorte.** Os arquivos de Brasil, regiões e UFs, de municípios e de escolas têm colunas diferentes; as linhas de totais (Brasil, região) convivem com as de UF no mesmo arquivo.
- **Descrições escritas à mão.** A fonte não traz dicionário; as descrições foram escritas a partir do título e dos cabeçalhos da planilha. Consulte a nota técnica do Inep para a definição exata do indicador.
- **As edições `<início>-2024` e `<início>-2025` convivem na mesma partição.** `ano=2016` a `ano=2020` têm um arquivo até 2024 e outro até 2025 (a partição é o ano de ingresso, o primeiro do nome); `ano=2021` só tem o de 2021-2025. Os dois repetem as coortes e prolongam o acompanhamento até 2025: escolha uma antes de juntar por curso e coorte. O nome do Parquet traz o período (`..._2016_2024` ou `..._2016_2025`); `ano_maximo_acompanhamento` é o último ano de acompanhamento de cada curso e varia dentro de um mesmo arquivo, então não serve para separá-las.

## Exemplos

Primeiras linhas do arquivo `indicadores_trajetoria_educacao_superior_2020_2024.parquet` da edição mais recente do lake (ano 2020):

```python
import duckdb

duckdb.sql("""
    SELECT codigo_instituicao, nome_instituicao, codigo_categoria_administrativa
    FROM read_parquet('lake/inep/trajetoria-educacao-superior/ano=2020/indicadores-trajetoria-educacao-superior-indicadores-trajetoria-es-2020-2024__indicadores_trajetoria_educacao_superior_2020_2024.parquet')
    LIMIT 10
""").show()
```

## Referências

- Indicadores Educacionais do Inep: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais
