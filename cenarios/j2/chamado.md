# Acertamos 96%, está ótimo?

**De:** Teresa, da Diretoria

> O estagiário me mostrou o modelo novo: acerta 96% dos pedidos! Antes de pôr em
> produção, quero uma segunda opinião. Esse número é bom mesmo? Grave no MLflow a
> medida que a equipe usa, do jeito certo, e ponha ao lado o que um "modelo" que não
> sabe nada faria. O script do estagiário está em `chamados/j2.py`.

**Está resolvido quando:** o MLflow tem o run `j2_modelo` com a precisão média (`cv_ap`) medida fora da amostra e a acurácia, e ao lado o run `j2_baseline`, com as mesmas duas medidas.

## Como resolver

1. Rode o script do estagiário: `make rodar f=chamados/j2.py`
2. Mude o `chamados/j2.py` para medir do jeito da trilha e gravar os dois runs.
3. Rode de novo e veja os dois lado a lado no MLflow (http://localhost:5050).
4. Confira: `make conferir c=j2`

Não troque o modelo: a pergunta é se **ele** é bom.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Matriz de Confusão: o que a Precisão e o Recall NÃO te contam](https://www.youtube.com/shorts/BJUpDDMw948) — corte rápido
<!-- videos:fim -->
