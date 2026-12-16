**Dica 2: o que está errado.** O `train_test_split` embaralha os pedidos antes de dividir, e a
`RandomForestClassifier` sorteia linhas e colunas para cada árvore. Sem uma **semente**, cada execução
sorteia diferente. A semente é o `random_state`: com ela, o sorteio é sempre o mesmo.
