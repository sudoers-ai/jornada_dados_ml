# A pontuação dos pedidos do parceiro quebrou

**De:** Diego, da Engenharia de Dados

> O parceiro novo mandou os pedidos da semana para pontuar, na tabela
> `chamados.pedidos_parceiro`. O script de pontuação, `chamados/j1.py`, quebra no meio
> com um erro sobre "unknown categories", e nenhum pedido recebe nota. A equipe
> antifraude está parada esperando. Arrume o script.

**Está resolvido quando:** todos os pedidos do parceiro têm nota em `chamados.notas_parceiro`, e as notas dos pedidos que já funcionavam continuam as mesmas.

## Como resolver

1. Rode e leia o erro: `make rodar f=chamados/j1.py`
2. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=j1`

Não mexa nos pedidos do parceiro: eles chegam assim, e é o modelo que precisa aguentar.
