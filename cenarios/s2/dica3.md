**Dica 3: como resolver.** Mantenha os 5 blocos de validação do `TimeSeriesSplit` e, em cada divisão,
tire do treino os pedidos que estão a menos de N dias do começo da validação, pela data
(`X["dt_venda"]`). N é o maior atraso de confirmação, arredondado para cima: menos que isso deixa rótulo
que ainda não se saberia; bem mais que isso joga fora treino que o retreino de segunda teria. Rode,
compare os dois números no MLflow e `make conferir c=s2`.
