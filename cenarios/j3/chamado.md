# Treinamos igual e deu diferente

**De:** Bianca, de Dados & BI

> Rodei o treino do modelo de manhã e deu um número. Rodei de novo, sem mudar nada, e
> deu outro. Como eu vou comparar duas ideias se o mesmo código dá resultados
> diferentes? O treino está em `chamados/j3.py`. Faça ele dar sempre o mesmo número.

**Está resolvido quando:** dois treinos seguidos do `chamados/j3.py` dão exatamente o mesmo resultado.

## Como resolver

1. Rode duas vezes e compare: `make rodar f=chamados/j3.py`
2. Corrija o `chamados/j3.py`.
3. Confira: `make conferir c=j3` (ele treina duas vezes; leva um minutinho)

Não troque o modelo nem os dados: o problema não é o modelo.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->
