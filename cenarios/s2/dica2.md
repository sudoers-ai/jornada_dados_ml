**Dica 2: o que está errado.** Na `divisoes(X)`, o treino vai até o pedido imediatamente anterior ao
bloco de validação, como se o rótulo chegasse na hora. A fraude leva dias para ser confirmada, e o
retreino de segunda não teria esses rótulos. O `gap` do `TimeSeriesSplit` parece a saída, mas ele
conta **linhas**, e não dias: imprima a data do último pedido do treino e a do primeiro da validação,
em cada divisão.
