# Vale trocar de modelo por esse ganho?

**De:** Rafael, do time de Dados

> Testei um modelo novo, um ExtraTrees, contra o campeão (a random forest da trilha). Treinei os
> dois com o passado e medi nas últimas semanas: o meu ganha 0,047 de AP! Já gravei no MLflow,
> com a decisão de trocar. A troca dá trabalho (retreino, sombra, deploy), e a Renata pediu uma
> segunda opinião antes de aprovar. O script está em `chamados/p2.py`.

**Está resolvido quando:** o MLflow tem, com a tag `etapa=p2`, um run `p2_campeao` e um `p2_desafiante`, cada um com o AP de cada divisão da régua da trilha (`ap_divisao_1` a `ap_divisao_5`), e o `p2_desafiante` traz a decisão certa na tag `decisao` (`trocar` ou `manter`).

## Como resolver

1. Rode o script do Rafael: `make rodar f=chamados/p2.py`
2. Investigue o número: o ganho é real?
3. Mude o `chamados/p2.py` para comparar do jeito certo e gravar os dois runs, com a sua decisão.
4. Veja os dois lado a lado no MLflow (http://localhost:5050) e confira: `make conferir c=p2`

Não troque os modelos: a pergunta é se **este** desafiante vale a troca.
