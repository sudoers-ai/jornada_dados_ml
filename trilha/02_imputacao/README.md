# 2️⃣ Imputação

> ⬅️ Anterior: [1. O problema e a régua](../01_o_problema_e_a_regua/README.md) · [README principal](../../README.md) · Etapa 2 de 14

| | |
|---|---|
| **Notebook** | `notebooks/02_imputacao.ipynb` |
| **Você constrói** | o bloco de imputação do pipeline |
| **A prova** | `make conferir e=2` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

Quase nenhum modelo aceita nulo. Mas preencher é a **segunda** pergunta. A primeira é: *por que
falta?* Um nulo pode ser acaso (MCAR), consequência de outra coluna (MAR) ou o próprio sinal (MNAR).

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 12 - Imputação](https://www.youtube.com/watch?v=xj4fYhWtxAk)
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg)
- [Aula 03 - A importância de saber usar os tipos de dados](https://www.youtube.com/watch?v=TOvULYGOGes)
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `02_imputacao.ipynb`.
2. Seção **2.1**: leia a tabela de nulos. Antes de ler a explicação, tente adivinhar por que cada coluna falta.
3. Seção **2.2**: entenda por que o imputer fica **dentro** do `Pipeline`.
4. Seção **2.3**: compare as quatro estratégias. A diferença entre elas é menor que o ±; por isso a célula seguinte compara **divisão a divisão**.
5. Seção **2.4**, **✍️ Sua vez:** preencha a imputação das numéricas e das categóricas. A célula
   seguinte mede a sua escolha e grava o run `imputacao`.
6. Rode a **2.5**, a prova.

## ✅ A prova

```bash
make conferir e=2
```

```text
  ✅ run 'imputacao_moda': cv_ap = 0,495, como esperado
  ✅ run 'imputacao': cv_ap = …, como esperado

✅ Etapa 2 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Faça a imputação **fora** do pipeline (preencha `X` inteiro com a mediana antes de validar). O número quase não muda — e mesmo assim está errado. Por quê?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `Input X contains NaN` | Uma coluna com nulo ficou fora do bloco com imputer |
| `cv_ap` diferente do esperado | Volte à 2.1: o que a falta diz em cada coluna? E o indicador de nulo ficou ligado nas numéricas? |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei a diferença entre MCAR, MAR e MNAR, com um exemplo da tabela
* [ ] Sei por que a moda apaga o sinal do aparelho
* [ ] Sei por que o imputer fica dentro do pipeline
* [ ] `make conferir e=2` deu ✅

---

# ➡️ Continue em [trilha/03_feature_engineering/README.md](../03_feature_engineering/README.md)
