# Estamos bloqueando gente boa de um estado só

**De:** Carla, do Atendimento

> De umas semanas para cá, o SAC recebe reclamação todo dia: cliente bom, com anos de casa, que
> teve a compra presa na análise de fraude. Quase todas vêm do mesmo estado. Os rótulos de julho e
> agosto já chegaram (a coluna `is_fraude` de `chamados.pedidos_p3`), então dá para medir. As
> notas saem do `chamados/p3.py`. Descubra por que isso acontece e conserte, sem abrir a porta
> para a fraude.

**Está resolvido quando:** o MLflow tem o run `p3_por_estado` (tag `etapa=p3`) com a taxa de pedidos bons barrados de cada estado (`fpr_MG`, `fpr_RJ` e `fpr_SP`, medidas nas notas de `chamados.notas_p3`), o estado que destoava fica no nível dos outros, as fraudes dele continuam sendo pegas e as notas dos pedidos sem o defeito não mudam.

## Como resolver

1. Rode: `make rodar f=chamados/p3.py`
2. Meça o erro por estado e investigue o que o estado que destoa tem de diferente.
3. Corrija o `chamados/p3.py`, rode de novo e grave a medida no MLflow.
4. Confira: `make conferir c=p3`

Barrado é o pedido que vai para a revisão (nota acima do threshold). Não troque o modelo, o threshold nem os pedidos: eles chegam assim.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk) — corte rápido
<!-- videos:fim -->
