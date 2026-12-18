# 🧪 Desafios da Jornada — Machine Learning

> ⬅️ Anterior: [11. Monitoramento e retreino](../trilha/11_monitoramento/README.md) · [README principal](../README.md) · Etapa 12 de 12

Aqui não há passo a passo: há o problema, as evidências e o que entregar. Guarde o seu trabalho em uma
pasta `entregas/` na raiz e use **outro experimento** no MLflow, para não misturar com a trilha.

- [Nível Júnior](#-nível-júnior) · [Nível Pleno](#-nível-pleno) · [Nível Sênior](#-nível-sênior)

## 🔹 Nível Júnior

1. Conclua as 11 etapas que contam (1 a 8 e 12 a 14) **sem** `make gabarito`.
2. Faça o "Experimente errar" de três etapas e explique cada resultado em um parágrafo.
3. Escreva, para uma pessoa do negócio, o que o modelo faz, quantas fraudes pega e o que **não** faz.

**Evidências:** `make progresso` com 11 de 11 que contam; prints do MLflow; as três explicações.

## 🔸 Nível Pleno

1. **Enxugar.** Ache o menor conjunto de features que não perde AP de forma consistente entre divisões.
2. **Buscar.** Faça uma busca de hiperparâmetros (`RandomizedSearchCV` com `TimeSeriesSplit`), com cada
   tentativa em um run. Ganhou mais que o ruído?
3. **Reamostrar.** Compare `class_weight="balanced"` e SMOTE (dentro do pipeline). Meça AP **e** calibração.
4. **Recompra.** Construa o modelo de `comprou_mes_seguinte`, com a tabela `ds_cliente_mes` de
   [`jornada_dados_modelagem_ds`](https://github.com/sudoers-ai/jornada_dados_modelagem_ds).

**Evidências:** tabela divisão a divisão; runs comparados; conclusão que cita o ±.

## 🔺 Nível Sênior

1. **Maturação do rótulo.** A fraude leva até 4 dias para ser confirmada. Refaça a validação com um
   intervalo (`gap`) entre treino e validação. O que muda?
2. **Fila por capacidade.** Crie na API uma rota que recebe os pedidos do dia e devolve os **k** de maior
   nota, resolvendo o problema do threshold da etapa 9.
3. **Atraso de entrega.** Um segundo modelo, do zero ao registry, com a tabela `ds_entrega`.
4. **Gatilho de retreino.** Defina a regra por escrito (PSI, volume, AP com intervalo) e automatize-a.
5. **Testes de contrato.** Escreva testes `pytest` da API: entrada inválida, nulos, categoria nova, rollback.

**Evidências:** código, runs, e uma página com a decisão e o que a faria mudar.
