# No teste ele vai melhor que na vida real

**De:** Marina, da equipe antifraude

> Toda segunda-feira o modelo é treinado de novo, com tudo o que se sabe até ali, e passa a semana
> dando nota aos pedidos. Na validação, ele sempre parece um pouco melhor do que a gente vê na fila.
> A Renata vai prometer um número para a diretoria e quer o número de verdade. A validação está em
> `chamados/s2.py`, e as datas em que cada fraude foi confirmada, em `chamados.confirmacoes_s2`.

**Está resolvido quando:** a função `divisoes(X)` do `chamados/s2.py` imita o retreino de segunda (cada bloco de validação só usa, no treino, o que já se saberia quando ele começa, sem jogar fora o que já se sabia), e o MLflow tem o run `s2_validacao` com a precisão média nessa validação (`cv_ap`) ao lado da antiga (`cv_ap_sem_intervalo`).

## Como resolver

1. Rode a validação: `make rodar f=chamados/s2.py`
2. Investigue quanto tempo a fraude leva para ser confirmada (`chamados.confirmacoes_s2`, com `make psql` ou no JupyterLab).
3. Corrija a `divisoes(X)` e rode de novo.
4. Confira: `make conferir c=s2` (ele valida o campeão com as suas divisões; leva um minuto)

Não mexa na régua da trilha (`liga/validacao.py`) nem no modelo: o que muda é a validação deste chamado. Mantenha a função `divisoes(X)`.
