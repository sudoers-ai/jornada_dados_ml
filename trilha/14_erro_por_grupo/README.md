# 1️⃣4️⃣ Erro por grupo: a média esconde o pior caso

> ⬅️ Anterior: [13. Agrupamento](../13_agrupamento/README.md) · [README principal](../../README.md) · Etapa 14 de 14

| | |
|---|---|
| **Notebook** | `notebooks/14_erro_por_grupo.ipynb` |
| **Você constrói** | a quebra do erro por grupo e o run `erro_por_grupo` no MLflow |
| **A prova** | `make conferir e=14` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Um modelo pode ter um erro médio ótimo e, mesmo assim, ser **pior para um grupo** de clientes ou
produtos. A média geral esconde isso, porque o grupo grande puxa o número para baixo. A única forma
de saber é **quebrar o erro por grupo** e olhar. Aqui você vai medir o tamanho dessa diferença, e só
dá para dizer se ela é pequena ou grande **depois de conferir**; em outros modelos e outros dados, o
buraco pode ser bem maior. Este passo vale para qualquer modelo,
de regressão ou de classificação.

## ▶️ Passo a passo

1. Abra **http://localhost:8898** e, na pasta `notebooks`, o `14_erro_por_grupo.ipynb`.
2. Rode cada célula com `Shift + Enter`, **lendo o texto antes**.
3. Seção **14.1**: o erro de cada pedido vem do `.oof` da regressão da etapa 12 (fora da amostra).
4. Seção **14.2**: o mesmo erro, quebrado por categoria. Veja por que grupos pequenos ficam de fora.
5. Ainda na 14.2, **✍️ Sua vez:** calcule quantas vezes o erro do pior grupo é maior que o geral. Na
   **14.3**, o que fazer com isso.
6. Seção **14.4**: grave o run `erro_por_grupo`. Rode a **14.5** (a conferência).

## ✅ A prova

```bash
make conferir e=14
```

```text
  ✅ run 'erro_por_grupo' gravado no MLflow
  ✅ run 'erro_por_grupo': razao = …, como esperado

✅ Etapa 14 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Na 14.2, troque a coluna do recorte: use `X["uf_compra"]` no lugar de `X["categoria_principal"]`. A razão cai para perto de 1,0 — entre estados o modelo erra quase igual. **O recorte que você escolhe muda a resposta.** A pergunta certa não é "tem grupo pior?", e sim "qual recorte importa para o meu negócio?".

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `ml.pedidos está vazia` | Rode `make carregar` no terminal |
| `razao` diferente do esperado | É o erro médio do pior grupo comparado com o erro médio geral. Se a conta está certa, rode o notebook inteiro: Kernel → Restart and Run All |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=14` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei por que uma média de erro pode esconder um grupo mal atendido
* [ ] Sei por que grupos pequenos ficam de fora da conta
* [ ] Sei o que fazer quando um grupo erra muito mais que a média
* [ ] `make conferir e=14` deu ✅

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk) — corte rápido
<!-- videos:fim -->

---

# ➡️ Continue em [desafios/desafios.md](../../desafios/desafios.md)
