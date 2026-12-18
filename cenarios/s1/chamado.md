# O modelo novo acerta tudo!

**De:** Teresa, da Diretoria

> O Diego juntou quatro colunas novas, do sistema de pedidos e da logística, à tabela de treino, e o
> modelo novo dele tem precisão média de 0,99 na validação. Ele quer pôr em produção amanhã. Antes de
> assinar, quero a opinião de alguém sênior: esse número é de verdade? Se não for, me entregue o modelo
> que pode ir para produção e o número honesto dele. A tabela está em `chamados.pedidos_s1`, e o
> script do Diego, em `chamados/s1.py`.

**Está resolvido quando:** o modelo da função `montar_modelo()` do `chamados/s1.py` só usa o que se sabe na hora da compra, sem perder o que o modelo da trilha já sabia, e o MLflow tem o run `s1_modelo` com a precisão média (`cv_ap`) desse modelo, medida com a régua da trilha.

## Como resolver

1. Rode o script do Diego: `make rodar f=chamados/s1.py`
2. Investigue as colunas novas (no JupyterLab ou com `make psql`): o que cada uma diz, e quando ela fica conhecida?
3. Corrija o `chamados/s1.py` e rode de novo.
4. Confira: `make conferir c=s1` (ele treina e valida o seu modelo; leva um minuto)

Não mexa na tabela: em produção, o pedido chega com todas as colunas, e é o modelo que escolhe o que usa. Mantenha a função `montar_modelo()`.
