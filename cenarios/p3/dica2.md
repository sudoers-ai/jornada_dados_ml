**Dica 2: o que está errado.** Olhe as colunas de aparelho (`dispositivo_modelo` e
`dispositivo_sistema`) por estado e por dia. E lembre da etapa 2 e do comentário em
`carga/analytics/03_ml_pedidos.sql`: para este modelo, aparelho nulo não é acaso, é sinal de fraude.
Quando o nulo vem de uma falha do sistema, e não do fraudador, o modelo não tem como saber.
