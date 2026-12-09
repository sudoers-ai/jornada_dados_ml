# 7️⃣ Modelagem: três famílias

> ⬅️ Anterior: [6. Regularização](../06_regularizacao/README.md) · [README principal](../../README.md) · Etapa 7 de 11

| | |
|---|---|
| **Notebook** | `notebooks/07_modelos.ipynb` |
| **Você constrói** | a comparação e a escolha do campeão |
| **A prova** | `make conferir e=7` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Com o preparo pronto, trocar o modelo é trocar uma linha. O difícil é outra coisa: saber se a
diferença entre eles é **real**.

## 📺 Antes de começar (opcional)

- [Modelos para Classificação](https://www.youtube.com/watch?v=yz82wIKvYn4&list=PLG3GQy8QFLFg)
- [O que são modelos ensemble?](https://www.youtube.com/watch?v=jPF8I0gDteY&list=PLG3GQy8QFLFg)
- [Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw&list=PLG3GQy8QFLFg)
- [Interpretabilidade](https://www.youtube.com/watch?v=lQ6IwXyVeA4&list=PLG3GQy8QFLFg)
- [Interpretabilidade Hands-on](https://www.youtube.com/watch?v=P6CL2bVlg98&list=PLG3GQy8QFLFg)

## ▶️ Passo a passo

1. Abra `07_modelos.ipynb`.
2. Leia `candidatos()`: três famílias, mesmo preparo.
3. Seção **7.1**: a comparação.
4. Seção **7.2**: divisão a divisão. O campeão vence em todas?
5. Seção **7.3**: o que o campeão olha — e a diferença entre **usar** e **precisar** de uma coluna.
6. Seção **7.4**: grave. No MLflow, marque os três runs e clique em **Compare**.
7. Rode a **7.5**.

## ✅ A prova

```bash
make conferir e=7
```

```text
  ✅ run 'logistica_l1': cv_ap = 0,573, como esperado
  ✅ run 'random_forest': cv_ap = 0,617, como esperado
  ✅ run 'boosting': cv_ap = 0,587, como esperado

✅ Etapa 7 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Dê ao boosting 2.000 árvores (`max_iter=2000`) e valide. O que aconteceu com as duas pontas da linha?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `random_forest` diferente por pouco | Confira as versões: o ambiente fixa o scikit-learn. Rode dentro do JupyterLab da disciplina |
| Travei | `make gabarito e=7` |

## ✅ Antes de seguir

* [ ] Sei em que cada família é forte
* [ ] Sei comparar modelos divisão a divisão
* [ ] Sei por que guardo um campeão **e** um desafiante
* [ ] `make conferir e=7` deu ✅

---

# ➡️ Continue em [trilha/08_threshold/README.md](../08_threshold/README.md)
