# 5️⃣ Normalização e padronização

> ⬅️ Anterior: [4. Codificação: OHE e TE-OOF](../04_codificacao/README.md) · [README principal](../../README.md) · Etapa 5 de 11

| | |
|---|---|
| **Notebook** | `notebooks/05_escala.ipynb` |
| **Você constrói** | a escolha da escala, com prova |
| **A prova** | `make conferir e=5` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

`valor_total` vai a dezenas de milhares; `is_madrugada` vai de 0 a 1. Alguns modelos sofrem com
isso e outros nem percebem. Saber **quais** evita trabalho à toa.

## 📺 Antes de começar (opcional)

- [Escalonamento e Normalização](https://www.youtube.com/watch?v=pQHh4jxFTbs&list=PLG3GQy8QFLFg)
- [Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw&list=PLG3GQy8QFLFg)
- [Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q&list=PLG3GQy8QFLFg)

## ▶️ Passo a passo

1. Abra `05_escala.ipynb`. A partir daqui o pipeline vem de `montar`: leia `liga/pipeline.py`.
2. Seção **5.1**: os quatro histogramas. A forma não muda; só o eixo.
3. Seção **5.2**: três modelos × quatro escalas.
4. Seção **5.3**: por que a logística sem escala vai mal: o número de **passos**.
5. Seção **5.4**: escala e regularização se ajustam **juntas**.
6. Grave os runs e rode a **5.5**.

## ✅ A prova

```bash
make conferir e=5
```

```text
  ✅ run 'escala_sem' gravado no MLflow
  ✅ run 'escala_normalizacao': cv_ap = 0,549, como esperado
  ✅ run 'escala': cv_ap = 0,522, como esperado

✅ Etapa 5 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Multiplique o `valor_total` de **um** pedido por 1.000 e refaça a 5.1. O que acontece com o histograma normalizado?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `ConvergenceWarning` | Aqui é o assunto da seção 5.3, e o notebook o silencia de propósito |
| A 5.2 demora | É normal: são 12 validações (cerca de 10 segundos) |
| Travei | `make gabarito e=5` |

## ✅ Antes de seguir

* [ ] Sei a diferença entre normalizar e padronizar
* [ ] Sei que modelos precisam de escala e por quê
* [ ] Sei por que comparar escalas com um `C` fixo engana
* [ ] `make conferir e=5` deu ✅

---

# ➡️ Continue em [trilha/06_regularizacao/README.md](../06_regularizacao/README.md)
