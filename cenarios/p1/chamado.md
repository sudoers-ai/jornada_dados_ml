# A fila de análise de fraude triplicou

**De:** Marina, da equipe antifraude

> Esta semana a fila de revisão explodiu: eram uns 25 pedidos por semana, e agora são 77. A
> equipe é a mesma e só dá conta de 10% dos pedidos. Ninguém mexeu no modelo, e não parece
> que a fraude tenha triplicado. O script que monta a fila é o `chamados/p1.py`, e os
> pedidos da semana estão em `chamados.pedidos_semana`. Descubra o que aconteceu e arrume a
> fila, sem deixar de pegar fraude.

**Está resolvido quando:** a fila cabe na equipe (no máximo 10% dos pedidos) nesta semana e em qualquer outra, com ou sem novidade nos pedidos, e pega as fraudes que dá para pegar com essa equipe.

## Como resolver

1. Rode e veja o tamanho da fila: `make rodar f=chamados/p1.py`
2. Investigue o que mudou (no JupyterLab ou com `make psql`). Os rótulos da semana já chegaram: `rotulos_que_chegaram(ids)`, de `liga.dados`.
3. Corrija o `chamados/p1.py` e rode de novo.
4. Confira: `make conferir c=p1` (ele também chama a sua `fila()` com outras semanas)

Não troque o modelo nem mexa nos pedidos: eles chegam assim. Mantenha as funções `treinar()` e `fila(modelo, pedidos)`.
