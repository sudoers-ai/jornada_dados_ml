# 6️⃣ Regularização

> ⬅️ Anterior: [5. Normalização e padronização](../05_escala/README.md) · [README principal](../../README.md) · Etapa 6 de 14

| | |
|---|---|
| **Notebook** | `notebooks/06_regularizacao.ipynb` |
| **Você constrói** | a curva de regularização e a escolha do C |
| **A prova** | `make conferir e=6` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Regularizar é cobrar um preço pela complexidade. Sem preço, o modelo decora o treino
(*overfitting*); caro demais, não aprende nada (*underfitting*).

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 10 - Regularização (L1/L2)](https://www.youtube.com/watch?v=xO8PKn6Qidk)
- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
- [Aula 09 - O que é Undefitting?](https://www.youtube.com/watch?v=phKYA4R_j88)
- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `06_regularizacao.ipynb`.
2. Seção **6.1**: a tabela e o gráfico. Aponte no gráfico onde há *overfitting* e onde há *underfitting*.
3. Seção **6.2**: o mesmo fenômeno nas árvores. Compare o AP no treino com o de fora.
4. Seção **6.3**: as colunas que o L1 manteve. Fazem sentido para o negócio?
5. Seção **6.4**, **✍️ Sua vez:** volte à tabela da 6.1 e escolha a penalidade e o `C`. A célula
   seguinte valida a sua escolha e grava o run `regularizacao`.
6. Rode a **6.5**.

## ✅ A prova

```bash
make conferir e=6
```

```text
  ✅ run 'regularizacao': cv_ap = …, como esperado
  ✅ run 'boosting_sem_freio': cv_ap = 0,531, como esperado
  ✅ run 'boosting_com_freio': cv_ap = 0,587, como esperado

✅ Etapa 6 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Escolha o `C` de maior AP **no próprio treino**, e veja quanto isso custa fora da amostra.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| A conferência recusa o `C` ou a penalidade | A linha foi escolhida por outra coluna: use o AP fora da amostra (`ap`) |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei a diferença entre L1 e L2
* [ ] Sei por que `C` pequeno é penalidade forte
* [ ] Sei ler *overfitting* e *underfitting* na curva
* [ ] `make conferir e=6` deu ✅

---

# ➡️ Continue em [trilha/07_modelos/README.md](../07_modelos/README.md)
