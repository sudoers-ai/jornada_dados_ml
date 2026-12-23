# 8️⃣ Threshold

> ⬅️ Anterior: [7. Modelagem: três famílias](../07_modelos/README.md) · [README principal](../../README.md) · Etapa 8 de 14

| | |
|---|---|
| **Notebook** | `notebooks/08_threshold.ipynb` |
| **Você constrói** | a decisão de negócio |
| **A prova** | `make conferir e=8` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

O modelo dá uma nota; a empresa precisa de um sim ou não. O ponto de corte (*threshold*) é uma
decisão de **negócio**, e não um parâmetro do modelo.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Recall: a métrica que não deixa caso escapar](https://www.youtube.com/shorts/VbYEnyKhR5g) — corte rápido
- [Aula 18 - Threshold](https://www.youtube.com/watch?v=wfpKvMMDjvQ)
- [Aula 03 - Matrix de Confusão para Classificaçãoconfusao](https://www.youtube.com/watch?v=3Ssae0I67YA)
- [Aula 05 - Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `08_threshold.ipynb`.
2. Seção **8.1**: por que se usam as notas **fora da amostra**.
3. Seção **8.2**: os critérios. Para cada um, responda: quem, na empresa, defenderia este? O quarto, o
   da capacidade, é seu.
4. Veja o gráfico: subir o corte melhora uma linha e piora a outra.
5. Seção **8.3**: a nota é uma probabilidade?
6. Seção **8.4**, **✍️ Sua vez:** calcule o corte em que a equipe revisa só 10% dos pedidos. A célula
   seguinte mostra o que ele entrega e grava o run `threshold`.
7. Rode a **8.5**, a prova.

## ✅ A prova

```bash
make conferir e=8
```

```text
  ✅ run 'threshold' gravado no MLflow
  ✅ run 'threshold': threshold = …, como esperado

✅ Etapa 8 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Calcule o threshold com as notas do **próprio treino** (`modelo.fit(X, y).predict_proba(X)`). Quão diferente ele fica? O que aconteceria em produção?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `threshold` diferente do esperado | Use as notas fora da amostra (`p`, sem os nulos) e confira: quantos por cento dos pedidos ficam acima do seu corte? |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei por que 0,5 quase nunca é a resposta
* [ ] Sei o que cada critério pressupõe
* [ ] Sei o que é calibração e quando ela importa
* [ ] `make conferir e=8` deu ✅

---

# ➡️ Continue em [9. Prova final e registro](../09_registro/README.md) (➕ extra, MLOps) ou vá direto para a [12. Regressão](../12_regressao/README.md) (✅ conta)
