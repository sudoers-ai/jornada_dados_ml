**Dica 3: como resolver.** Na rota, ponha as notas num DataFrame com o dia da compra, ordene cada dia
da maior para a menor nota e fique com as `k` primeiras de cada dia (ou com todas, se o dia teve menos
que `k` pedidos). A `posicao` recomeça em 1 em cada dia. O threshold não entra na fila (ele continua
valendo no `/predict`). Rode `make rodar f=chamados/s3.py` e `make conferir c=s3`.
