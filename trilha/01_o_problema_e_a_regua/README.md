# 1️⃣ O problema e a régua

> ⬅️ [README principal](../../README.md) · Etapa 1 de 14

| | |
|---|---|
| **Notebook** | `notebooks/01_o_problema_e_a_regua.ipynb` |
| **Você constrói** | a validação temporal e os dois primeiros runs no MLflow |
| **A prova** | `make conferir e=1` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Antes de treinar qualquer coisa é preciso decidir **o que prever**, **com que dado** e **como
medir**. Com 7% de fraude, um modelo que nunca acusa ninguém acerta 93% — e não serve para nada.
Esta etapa constrói a régua que vai medir todas as outras.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Falso Positivo x Falso Negativo: entenda a diferença](https://www.youtube.com/shorts/R64VmSkL-jg) — corte rápido
- [Aula 11 - Introdução ao pipeline de Machine Learning](https://www.youtube.com/watch?v=h1tiPPxNIj4)
- [Aula 16 - Validação Cruzada](https://www.youtube.com/watch?v=5AKkCUHwn64)
- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU)
- [Aula 08 - Ciclo de Vida do Data Science](https://www.youtube.com/watch?v=blE14BGlMhk)
- [Aula 02 - Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw)
- [Aula 03 - Matrix de Confusão para Classificaçãoconfusao](https://www.youtube.com/watch?v=3Ssae0I67YA)
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw)
- [Aula 05 - Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88)
- [Aula 13 - Validação Cruzada](https://www.youtube.com/watch?v=_0CxkzVyFBM)
- [Aula 10 - Um exemplo de como usar  Machine Learning](https://www.youtube.com/watch?v=60SCiVw-p8s)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra **http://localhost:8898** e, na pasta `notebooks`, o `01_o_problema_e_a_regua.ipynb`.
2. Rode cada célula com `Shift + Enter`, **lendo o texto antes**.
3. Seção **1.1**: veja as três partições. Repare que `sem_rotulo` não tem fraude contada: ainda ninguém sabe.
4. Seção **1.2**: o modelo preguiçoso. Anote a acurácia e quantas fraudes ele achou.
5. Seção **1.3**: compare o sorteio com a divisão no tempo. Olhe o **±**, e não só a média.
6. Seção **1.4**: o primeiro run vem escrito à mão: entenda as quatro chamadas. **✍️ Sua vez:** meça o
   `modelo1` com a validação temporal e grave você o run `primeiro_modelo`. Sem ele, a etapa não passa.
7. Abra **http://localhost:5050** → **Experiments** → **antifraude**. Clique em `primeiro_modelo` e veja métricas, parâmetros e o artefato `pipeline.txt`.
8. Rode a **1.5** (a conferência).

## ✅ A prova

```bash
make conferir e=1
```

```text
  ✅ run 'dummy' gravado no MLflow
  ✅ run 'dummy': cv_ap = 0,065, como esperado
  ✅ run 'primeiro_modelo' gravado no MLflow
  ✅ run 'primeiro_modelo': cv_ap = …, como esperado

✅ Etapa 1 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Troque `TimeSeriesSplit(5)` por `TimeSeriesSplit(3)` na 1.3. O que acontece com a média e com o ±? Por quê?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `ml.pedidos está vazia` | Rode `make carregar` no terminal |
| `Connection refused` ao gravar o run | O MLflow não está no ar: `make status` e, se preciso, `make consertar` |
| O experimento não aparece no MLflow | Atualize a página (F5) e confira que está em **Experiments**, e não em **Models** |

## ✅ Antes de seguir

* [ ] Sei por que acurácia não serve aqui
* [ ] Sei o que AP, AUC e `pegas_10` respondem
* [ ] Sei por que a divisão é no tempo
* [ ] Vi os dois runs no MLflow
* [ ] `make conferir e=1` deu ✅

---

# ➡️ Continue em [trilha/02_imputacao/README.md](../02_imputacao/README.md)
