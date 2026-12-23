# 4️⃣ Codificação: OHE e TE-OOF

> ⬅️ Anterior: [3. Feature engineering](../03_feature_engineering/README.md) · [README principal](../../README.md) · Etapa 4 de 14

| | |
|---|---|
| **Notebook** | `notebooks/04_codificacao.ipynb` |
| **Você constrói** | o target encoding sem vazamento |
| **A prova** | `make conferir e=4` |
| **Tempo** | 50 minutos |

## 🎯 Por que esta etapa existe

Modelo faz conta, e conta não aceita texto. Com poucas categorias, *one-hot encoding* (OHE). Com
centenas, *target encoding* (TE) — que, feito do jeito óbvio, entrega a resposta ao modelo.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 15 - Codificação](https://www.youtube.com/watch?v=HVCHbuFFGH8)
- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)
- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `04_codificacao.ipynb`.
2. Veja quantas categorias tem cada coluna, e quantos pedidos por categoria.
3. Seção **4.1**: o OHE e o `handle_unknown="ignore"`.
4. Seção **4.2**: a tabela dos aparelhos com **um pedido só**. É a prova visual do vazamento: pare nela até entender.
5. Leia o código do `TargetEncodingTemporal`.
6. Seção **4.3**: o mesmo modelo, quatro formas. Compare o AP no próprio treino com o AP fora da amostra.
7. Seção **4.4**, **✍️ Sua vez:** falta a quinta forma, a da disciplina. Crie o codificador; a célula
   seguinte valida e grava o run `codificacao`.
8. Rode a **4.5**, a prova.

## ✅ A prova

```bash
make conferir e=4
```

```text
  ✅ run 'codificacao_te_ingenuo': cv_ap = 0,359, como esperado
  ✅ run 'codificacao_te_oof': cv_ap = 0,515, como esperado
  ✅ run 'codificacao': cv_ap = …, como esperado

✅ Etapa 4 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Grave o run `codificacao` usando o `TargetEncodingIngenuo` e rode `conferir(4)`. A conferência reconhece o erro? Depois rode o notebook de novo para consertar.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| O `cv_ap` do run `codificacao` saiu muito baixo | É a marca do TE ingênuo: a taxa de cada pedido viu o próprio rótulo. Volte à tabela da 4.2 |
| `Found unknown categories` | Faltou `handle_unknown="ignore"` no OHE |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei quando usar OHE e quando usar TE
* [ ] Sei explicar o vazamento do TE ingênuo com um aparelho de um pedido só
* [ ] Sei a diferença entre OOF sorteado e OOF temporal
* [ ] Sei para que serve a suavização
* [ ] `make conferir e=4` deu ✅

---

# ➡️ Continue em [trilha/05_escala/README.md](../05_escala/README.md)
