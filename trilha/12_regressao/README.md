# 1️⃣2️⃣ Regressão: prever o valor do pedido

> ⬅️ Anterior: [11. Monitoramento e retreino](../11_monitoramento/README.md) · [README principal](../../README.md) · Etapa 12 de 14

| | |
|---|---|
| **Notebook** | `notebooks/12_regressao.ipynb` |
| **Você constrói** | uma regressão temporal e o run `regressao` no MLflow |
| **A prova** | `make conferir e=12` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

A trilha inteira previu um **sim ou não**: é fraude? Mas muito problema de negócio é um **número** —
quanto vai custar o pedido, quantos dias até entregar, qual a demanda da semana. Isso é
**regressão**, e a primeira coisa que muda é a **régua**: não existe "acertou" ou "errou" um número,
existe **de quanto foi o erro**. Esta etapa mostra a régua da regressão (MAE, RMSE, R²) reusando a
mesma validação temporal da etapa 1.

## ▶️ Passo a passo

1. Abra **http://localhost:8898** e, na pasta `notebooks`, o `12_regressao.ipynb`.
2. Rode cada célula com `Shift + Enter`, **lendo o texto antes**.
3. Seção **12.1**: veja que agora `y` é o valor do pedido, em reais, e quais entradas entram (nada derivado do próprio valor).
4. Seção **12.2**: a régua. Entenda por que o R² de "chutar a média" é 0, e o que MAE e RMSE respondem.
5. Seção **12.3**: a regressão linear no pipeline, validada no tempo. Olhe o gráfico previsto × real.
6. Seção **12.4**, **✍️ Sua vez:** calcule o R² na mão, com `numpy`. A célula seguinte grava o run
   `regressao`. Abra o MLflow e veja `reg_r2`, `reg_mae` e `reg_rmse`.
7. Rode a **12.5** (a conferência).

## ✅ A prova

```bash
make conferir e=12
```

```text
  ✅ run 'regressao' gravado no MLflow
  ✅ run 'regressao': reg_r2 = …, como esperado

✅ Etapa 12 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Na 12.3, troque `montar_regressao()` por `montar_regressao(DummyRegressor(strategy="mean"))` (importe de `sklearn.dummy`). O R² vai a zero: é o modelo que só chuta a média. É esse o chão que qualquer regressão precisa superar.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `ml.pedidos está vazia` | Rode `make carregar` no terminal |
| `reg_r2` diferente do esperado | Confira a conta: só os pedidos avaliados (`aval`), e a média do valor real desses mesmos pedidos |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=12` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei por que acurácia e AP não servem para um número
* [ ] Sei o que MAE, RMSE e R² respondem, e qual a unidade de cada um
* [ ] Sei por que o R² de "chutar a média" é 0
* [ ] Vi o run `regressao` no MLflow
* [ ] `make conferir e=12` deu ✅

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Regressão Linear: o modelo mais simples de todos](https://www.youtube.com/shorts/Xr8maR6dN74) — corte rápido
- [Aula 01 - Modelagem Supervisionada - Regressão](https://www.youtube.com/watch?v=eKaOJot51bM)
<!-- videos:fim -->

---

# ➡️ Continue em [trilha/13_agrupamento/README.md](../13_agrupamento/README.md)
