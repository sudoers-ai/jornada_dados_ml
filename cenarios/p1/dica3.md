**Dica 3: como resolver.** O que é fixo é a capacidade da equipe, e não o corte: releia a terceira
pergunta da etapa 9. Mude a `fila()` para escolher os pedidos de cada lote pela capacidade (10% dos
pedidos que chegaram), a partir das notas desse lote, sem mexer nos pedidos nem no modelo. Rode
`make rodar f=chamados/p1.py`, veja quantas fraudes a fila pega, e `make conferir c=p1`.
