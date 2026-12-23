# 1️⃣3️⃣ Agrupamento: achar grupos sem rótulo

> ⬅️ Anterior: [12. Regressão](../12_regressao/README.md) · [README principal](../../README.md) · Etapa 13 de 14

| | |
|---|---|
| **Notebook** | `notebooks/13_agrupamento.ipynb` |
| **Você constrói** | um agrupamento (KMeans) e o run `agrupamento` no MLflow |
| **A prova** | `make conferir e=13` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Até aqui sempre havia uma **resposta certa** (fraude, valor) para o modelo mirar. Mas boa parte dos
dados chega **sem rótulo**, e mesmo assim queremos entender a base: que tipos de pedido existem? que
perfis de cliente? Isso é aprendizado **não supervisionado**. Esta etapa usa o **KMeans** para achar
grupos de pedidos parecidos — e mostra como avaliar um agrupamento, já que não há gabarito para
comparar.

## ▶️ Passo a passo

1. Abra **http://localhost:8898** e, na pasta `notebooks`, o `13_agrupamento.ipynb`.
2. Rode cada célula com `Shift + Enter`, **lendo o texto antes**.
3. Seção **13.1**: veja que entram só colunas numéricas de perfil, **sem o rótulo de fraude**.
4. Seção **13.2**: por que escalar antes do KMeans — o mesmo motivo da etapa 5.
5. Seção **13.3**: a silhueta e o maior grupo para cada `k`. **✍️ Sua vez:** escolha o `k` pela regra
   do negócio que está no notebook.
6. Seção **13.4**: o perfil médio de cada grupo. É aqui que o número do grupo vira significado.
7. Seção **13.5**: grave o run `agrupamento`. Rode a **13.6** (a conferência).

## ✅ A prova

```bash
make conferir e=13
```

```text
  ✅ run 'agrupamento' gravado no MLflow
  ✅ run 'agrupamento': silhueta = …, como esperado

✅ Etapa 13 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Na função `montar_agrupamento` (em `liga/agrupamento.py`), apague o `StandardScaler` e rode de novo. Surpresa: a silhueta **sobe** (para cerca de 0,36). Mas olhe o perfil dos grupos — eles viram quase só "pedido barato" contra "pedido caro", porque o `valor_total`, que tem os maiores números, passa a dominar sozinho a distância. É a prova de que **silhueta alta não quer dizer agrupamento melhor**: sem escala, a régua premiou um agrupamento que ignora quase todas as colunas.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `ml.pedidos está vazia` | Rode `make carregar` no terminal |
| `silhueta` diferente do esperado | Confira o `k` pela regra da 13.3 e se o `StandardScaler` está no pipeline; rode o notebook inteiro |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=13` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei o que é aprendizado não supervisionado
* [ ] Sei por que escalar antes do KMeans
* [ ] Sei o que a silhueta mede e por que não basta olhar só ela
* [ ] Sei por que o número do grupo só ganha sentido no perfil médio
* [ ] `make conferir e=13` deu ✅

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 06 - Modelagem não supervisionada](https://www.youtube.com/watch?v=kQ7GWtphJyY)
<!-- videos:fim -->

---

# ➡️ Continue em [trilha/14_erro_por_grupo/README.md](../14_erro_por_grupo/README.md)
