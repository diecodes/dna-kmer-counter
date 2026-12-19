# DNA K-mer Counter

Ferramenta em Python para contar trechos de tamanho k em sequências
de DNA e identificar os mais frequentes.

## Objetivo

Praticar manipulação de strings, dicionários e testes em Python
por meio de um problema introdutório de bioinformática.

## Funcionalidades

- Contagem de k-mers.
- Consideração de ocorrências sobrepostas.
- Identificação dos trechos mais frequentes e dos empates.
- Normalização de espaços, quebras de linha e letras minúsculas.

## Como funciona

O programa percorre a sequência com uma janela deslizante de tamanho k.

Por exemplo, para ACDACDACD e k = 3:
ACD aparece 3 vezes, CDA aparece 2 vezes e DAC aparece 2 vezes.

## Requisitos

- Python 3, na versão utilizada e testada no projeto.
- Sem dependências externas.

## Como executar

python3 kmercounter.py

## Exemplo

Entrada:
- Sequência: TTTTT
- k: 3

Resultado esperado:
- TTT: 3 ocorrências

As ocorrências sobrepostas são contadas.


## Limitações

- Analisa a sequência fornecida, sem incluir sua fita reversa complementar.
- Não traduz DNA em proteínas.
- Não avalia a relevância biológica dos trechos encontrados.

## Aprendizados

- Fatiamento de strings.
- Janelas deslizantes.
- Contagem com dicionários.
- Validação de entrada.
- Testes automatizados.
- For loops

