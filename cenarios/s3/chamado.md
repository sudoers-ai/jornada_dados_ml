# Só conseguimos analisar 5 pedidos por dia

**De:** Marta, da Prevenção a Fraude

> A equipe agora analisa 5 pedidos por dia, todo dia. A fila que a API monta não respeita isso: tem dia
> em que vêm 2 pedidos e a equipe fica parada, tem dia em que vêm mais do que dá tempo, e eles vêm na
> ordem de chegada, então o mais suspeito às vezes fica para o fim e ninguém chega nele. No fim do dia,
> mandamos os pedidos do dia para a rota `/fila`; na segunda, vão sábado, domingo e segunda juntos. O
> Diego começou a rota em `chamados/s3.py`. Arrume, para ela ir para o ar.

**Está resolvido quando:** a rota `POST /fila` devolve, para cada dia do lote, os `k` pedidos mais suspeitos desse dia (5, se ninguém disser outro número), do mais para o menos suspeito, com a nota do `@champion`, e o `/predict` continua igual.

## Como resolver

1. Veja a fila da última semana: `make rodar f=chamados/s3.py`
2. Compare com as notas de cada dia (no JupyterLab: `pedidos_novos()`, de `liga.dados`, e o modelo `@champion`).
3. Corrija a rota no `chamados/s3.py` e rode de novo.
4. Confira: `make conferir c=s3` (ele pluga o seu router na API e manda outros lotes)

Pede a trilha até a etapa 10, inclusive as extras 9 e 10 (o `@champion` no MLflow). Não mexa no `/predict`: o checkout o usa pedido a pedido. Mantenha o `router`, a rota e o formato da resposta.
