**Dica 3: como resolver.** Na hora da compra, o pedido acabou de ser criado: ainda não tem status
final, nunca foi atualizado e não foi entregue. Só uma das quatro colunas novas existe nesse momento.
Deixe no `montar_modelo()` só o que se sabe na compra (as listas `NOVAS_NUMERICAS` e
`NOVAS_CATEGORICAS`, no topo do arquivo), rode `make rodar f=chamados/s1.py` para validar e gravar o
`s1_modelo`, e `make conferir c=s1`. O número vai cair: é ele que vale em produção.
