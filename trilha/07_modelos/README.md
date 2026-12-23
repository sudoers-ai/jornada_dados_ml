# 7️⃣ Modelagem: três famílias

> ⬅️ Anterior: [6. Regularização](../06_regularizacao/README.md) · [README principal](../../README.md) · Etapa 7 de 14

| | |
|---|---|
| **Notebook** | `notebooks/07_modelos.ipynb` |
| **Você constrói** | a comparação e a escolha do campeão |
| **A prova** | `make conferir e=7` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Com o preparo pronto, trocar o modelo é trocar uma linha. O difícil é outra coisa: saber se a
diferença entre eles é **real**.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A Importância do Contexto nos Negócios e Modelos Simples](https://www.youtube.com/shorts/SzYp7v8MonU) — corte rápido
- [Aula 17 - Modelos para Classificação](https://www.youtube.com/watch?v=yz82wIKvYn4)
- [Aula 04 - O que são modelos ensemble?](https://www.youtube.com/watch?v=jPF8I0gDteY)
- [Aula 02 - Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw)
- [Aula 11 - Interpretabilidade](https://www.youtube.com/watch?v=lQ6IwXyVeA4)
- [Aula 12 - Interpretabilidade Hands-on](https://www.youtube.com/watch?v=P6CL2bVlg98)
- [Aula 05 - Modelos baseados em regras](https://www.youtube.com/watch?v=_OwnSEzR_6M)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `07_modelos.ipynb`.
2. Leia `candidatos()`: três famílias, mesmo preparo.
3. Seção **7.1**: a comparação.
4. Seção **7.2**: divisão a divisão. O campeão vence em todas?
5. Seção **7.3**: o que o campeão olha — e a diferença entre **usar** e **precisar** de uma coluna.
6. Seção **7.4**, **✍️ Sua vez:** grave um run para cada família. No MLflow, marque os três runs e
   clique em **Compare**.
7. Rode a **7.5**.

## ✅ A prova

```bash
make conferir e=7
```

```text
  ✅ run 'logistica_l1': cv_ap = …, como esperado
  ✅ run 'random_forest': cv_ap = …, como esperado
  ✅ run 'boosting': cv_ap = …, como esperado

✅ Etapa 7 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Dê ao boosting 2.000 árvores (`max_iter=2000`) e valide. O que aconteceu com as duas pontas da linha?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `random_forest` diferente por pouco | Confira as versões: o ambiente fixa o scikit-learn. Rode dentro do JupyterLab da disciplina |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei em que cada família é forte
* [ ] Sei comparar modelos divisão a divisão
* [ ] Sei por que guardo um campeão **e** um desafiante
* [ ] `make conferir e=7` deu ✅

---

# ➡️ Continue em [trilha/08_threshold/README.md](../08_threshold/README.md)
