**Dica 2: o que está errado.** A rota `/fila` escolhe pelo `threshold` da versão e devolve na ordem
de chegada, e ignora o `k`. Quem decide o tamanho da fila é a capacidade da equipe, e ela é **por
dia**: o dia é o da compra (`dt_venda`), um lote pode trazer mais de um dia, e os pedidos podem chegar
fora de ordem.
