# Quem se candidata e quem se elege: gênero, cor/raça e autodeclaração nas candidaturas a vereador do RJ (2016, 2020 e 2024)

MVP da sprint **Análise de Dados e Boas Práticas**, pós-graduação em Ciência de Dados e Analytics da PUC-Rio.

**Autor:** Leonardo Pires Helal

**Notebook no Colab:** https://colab.research.google.com/github/leonardohelal/mvp-adbp-candidaturas-rj/blob/main/MVP_ADBP_candidaturas_RJ.ipynb

## Objetivo

Comparar o perfil de quem se candidata a vereador com o de quem se elege, por gênero e cor/raça, nas eleições municipais de 2016, 2020 e 2024 no estado do Rio de Janeiro, e acompanhar como esse perfil muda no tempo. A análise é descritiva. O notebook também deixa uma base dividida em treino e teste, sem vazamento, para a sprint de Machine Learning (alvo: `eleito`).

## Hipóteses

- **H1:** a participação de mulheres e de pessoas negras é menor entre os eleitos do que entre as candidaturas, e essa distância diminui de 2016 para 2024.
- **H2:** a taxa de eleição depende da combinação de gênero e cor/raça, e mulheres negras têm a menor taxa nos três anos.
- **H3:** a maioria das listas cumpre a cota mínima de 30% de candidaturas de cada gênero, mas uma parte fica abaixo do mínimo, e essa parte diminui ao longo do tempo.
- **H4:** uma parte relevante das pessoas que concorreram em duas eleições seguidas muda a cor/raça declarada, e de 2016 para 2020 as mudanças de branca para parda ou preta superam as mudanças no sentido contrário.

## Principais resultados

As candidaturas a vereador no RJ ficaram mais diversas entre 2016 e 2024: a participação de pessoas pretas e pardas e a de candidaturas com ensino superior cresceram, e a de mulheres aumentou de forma tímida.

Essa diversidade, porém, não chega aos eleitos na mesma proporção. Mulheres e pessoas negras continuam sub-representadas entre os eleitos, a distância em relação às candidaturas aumentou (H1 não se confirma), e mulheres negras têm a menor taxa de eleição nos três anos (H2 se confirma).

## Conteúdo do repositório

| Arquivo | O que é |
|---|---|
| `MVP_ADBP_candidaturas_RJ.ipynb` | Notebook do MVP, executado do início ao fim |
| `data/candidaturas_rj_2016.csv` | Candidaturas do RJ em 2016 (22.419 linhas, 64 colunas) |
| `data/candidaturas_rj_2020.csv` | Candidaturas do RJ em 2020 (26.619 linhas, 44 colunas) |
| `data/candidaturas_rj_2024.csv` | Candidaturas do RJ em 2024 (17.612 linhas, 44 colunas) |
| `preparar_base.py` | Script que gerou os arquivos de `data/` a partir dos arquivos originais do TSE, removendo os dados pessoais |
| `README.md` | Este arquivo |

Os arquivos de `data/` estão em UTF-8, separados por vírgula. Eles trazem todas as linhas do arquivo original de cada ano, de todos os cargos. O recorte (vereador, eleições ordinárias) e a escolha das colunas são feitos no notebook.

## Como executar

1. Abra o notebook pelo link do Colab acima.
2. Use **Ambiente de execução > Executar tudo**.

O notebook lê os três arquivos direto deste repositório, pelo link raw do GitHub, e não precisa de chave, login ou upload. Usa apenas bibliotecas que já vêm no Colab: pandas, NumPy, Matplotlib, seaborn e scikit-learn. A execução completa leva menos de 1 minuto.

## Origem dos dados

**Fonte:** Tribunal Superior Eleitoral (TSE), Portal de Dados Abertos, conjunto "Candidatos" de [2016](https://dadosabertos.tse.jus.br/dataset/candidatos-2016), [2020](https://dadosabertos.tse.jus.br/dataset/candidatos-2020) e [2024](https://dadosabertos.tse.jus.br/dataset/candidatos-2024). Licença Creative Commons Atribuição (CC BY). Os dados foram pseudonimizados por este projeto, como descrito abaixo.

De cada `consulta_cand_AAAA.zip`, em `https://cdn.tse.jus.br/estatistica/sead/odsele/consulta_cand/`, foi usado o arquivo `consulta_cand_AAAA_RJ.csv`, baixado em 18/12/2026. O TSE atualiza esses arquivos de tempos em tempos, por isso a versão usada fica registrada abaixo.

| Ano | Data de geração (DT_GERACAO) | SHA-256 do CSV original do TSE |
|---|---|---|
| 2016 | 13/03/2023 15:28:45 | `a3cb52622938c80e110eda6f97c735f602bc91eeb8c6e8fcd113f2709d953880` |
| 2020 | 06/01/2026 16:44:45 | `5546b2ad207aa5ef8882263e226bc69420dc2fa7446e5cfe23e45aca617c385a` |
| 2024 | 18/12/2026 02:15:58 | `c5681c6c08af16696e25536027304d1503525c60bcf114a6000cf8c1ae800cdb` |

| Arquivo gerado | SHA-256 |
|---|---|
| `data/candidaturas_rj_2016.csv` | `2a43189a2c1b526bb362494acff2075a3c9a699311749c73a03f922926210b31` |
| `data/candidaturas_rj_2020.csv` | `dbe0384fbb13e64a5c2a73ebfdfe279498754e4c7f09ec62d6b4e26c4c0dc706` |
| `data/candidaturas_rj_2024.csv` | `4724faa083498cc0c8a4d926b56a1f9b29f56802d6708db711508e75217c6ce5` |

### Dados pessoais

Os arquivos do TSE trazem nome, CPF, título eleitoral, e-mail e data de nascimento de cada candidato. Para publicar os dados sem expor ninguém (LGPD, Lei 13.709/2018), o script `preparar_base.py`:

- remove nomes, CPF, e-mail, número de urna, CNPJ de campanha, números de processo e município de nascimento;
- troca o código da candidatura (`SQ_CANDIDATO`) por `id_candidatura` e o título eleitoral por `id_pessoa`, códigos sequenciais sem significado; a mesma pessoa recebe o mesmo `id_pessoa` nos três anos, o que permite a H4;
- troca a data de nascimento pela idade, em anos completos, no dia da eleição (`idade_eleicao`).

Nenhuma linha é removida e nenhuma outra coluna é alterada.

### Como reproduzir os arquivos de `data/`

```bash
# 1. Baixe os três zips do TSE e extraia consulta_cand_AAAA_RJ.csv de cada um numa mesma pasta
# 2. Confira o SHA-256 de cada CSV com a tabela acima
# 3. Gere os arquivos pseudonimizados
python preparar_base.py <pasta com os CSV do TSE> data/
```

O script imprime o SHA-256 de cada arquivo lido e gerado. Se o TSE tiver publicado uma versão nova, os valores serão diferentes dos da tabela.

## Estrutura do notebook

1. Problema e perguntas (contexto, hipóteses H1 a H4, premissas e limites)
2. Fonte e significado dos dados (proveniência e dicionário das variáveis)
3. Ambiente e carregamento
4. Análise exploratória (qualidade dos dados, estatísticas descritivas e 7 figuras)
5. Pré-processamento e decisões (D1 a D3 com comparação de alternativas e base final para modelagem)
6. Respostas e conclusão (respostas às hipóteses, próximos passos, referências e declaração de uso de IA)
7. Checklist de entrega
