# 5️⃣ Normalização e padronização

> ⬅️ Anterior: [4. Codificação: OHE e TE-OOF](../04_codificacao/README.md) · [README principal](../../README.md) · Etapa 5 de 14

| | |
|---|---|
| **Notebook** | `notebooks/05_escala.ipynb` |
| **Você constrói** | a escolha da escala, com prova, e um teste de PCA |
| **A prova** | `make conferir e=5` |
| **Tempo** | 50 minutos |

## 🎯 Por que esta etapa existe

`valor_total` vai a dezenas de milhares; `is_madrugada` vai de 0 a 1. Alguns modelos sofrem com
isso e outros nem percebem. Saber **quais** evita trabalho à toa.

Com tudo na mesma escala, dá para fazer a pergunta seguinte: preciso de **todas** estas colunas? O
PCA (redução de dimensionalidade) responde, e mostra um limite que vale levar para a vida toda.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 14 - Escalonamento e Normalização](https://www.youtube.com/watch?v=pQHh4jxFTbs)
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw)
- [Aula 01 - Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `05_escala.ipynb`. A partir daqui o pipeline vem de `montar`: leia `liga/pipeline.py`.
2. Seção **5.1**: os quatro histogramas. A forma não muda; só o eixo.
3. Seção **5.2**: três modelos × quatro escalas.
4. Seção **5.3**: por que a logística sem escala vai mal: o número de **passos**.
5. Seção **5.4**: escala e regularização se ajustam **juntas**. Grave os três runs da escala.
6. Seção **5.5**: o PCA. Quantos componentes guardam 95% da variância, o que o PC1 separa, e o
   PCA dentro do pipeline com `montar(modelo, reducao=...)`. **✍️ Sua vez:** ache na variância
   acumulada o menor número de componentes que guarda 95%; a célula seguinte monta o PCA, valida e
   grava o run `escala_pca`.
7. Rode a **5.6**, a prova.

## ✅ A prova

```bash
make conferir e=5
```

```text
  ✅ run 'escala_sem' gravado no MLflow
  ✅ run 'escala_normalizacao': cv_ap = 0,549, como esperado
  ✅ run 'escala': cv_ap = 0,522, como esperado
  ✅ run 'escala_pca': cv_ap = …, como esperado

✅ Etapa 5 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Multiplique o `valor_total` de **um** pedido por 1.000 e refaça a 5.1. O que acontece com o histograma normalizado?

Na 5.5, troque o `preparo` por `montar(LogisticRegression(), escala=None)[:-1]`. Quantos componentes
guardam 95% da variância agora, e qual coluna manda no PC1?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `ConvergenceWarning` | Aqui é o assunto da seção 5.3, e o notebook o silencia de propósito |
| A 5.2 demora | É normal: são 12 validações (cerca de 10 segundos) |
| `run 'escala_pca'` com o número errado | `n_componentes` é o **menor** número em que a `acumulada` chega a 95%: nem um a mais, nem um a menos |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei a diferença entre normalizar e padronizar
* [ ] Sei que modelos precisam de escala e por quê
* [ ] Sei por que comparar escalas com um `C` fixo engana
* [ ] Sei o que o PCA faz, por que ele vem depois da escala e por que variância não é sinal
* [ ] `make conferir e=5` deu ✅

---

# ➡️ Continue em [trilha/06_regularizacao/README.md](../06_regularizacao/README.md)
