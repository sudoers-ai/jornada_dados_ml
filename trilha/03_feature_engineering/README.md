# 3️⃣ Feature engineering

> ⬅️ Anterior: [2. Imputação](../02_imputacao/README.md) · [README principal](../../README.md) · Etapa 3 de 14

| | |
|---|---|
| **Notebook** | `notebooks/03_feature_engineering.ipynb` |
| **Você constrói** | oito features e uma ablação |
| **A prova** | `make conferir e=3` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

O modelo só conhece o que você conta. Uma hipótese do negócio ("cartão clonado é usado de
madrugada") vira uma coluna, e a régua da etapa 1 diz se ela ajudou.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Feature Store está mudando o jogo no Machine Learning](https://www.youtube.com/shorts/jC7NVm31doc) — corte rápido
- [Aula 13 - Feature Engineering](https://www.youtube.com/watch?v=vG9AvjKCO5w)
- [Aula 06 - Analise de Dados](https://www.youtube.com/watch?v=xxafVAQxHro)
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA)
- [Aula 09 - Fazendo EDA no Tintanic (Classificação)](https://www.youtube.com/watch?v=YSgRP76UBq8)
- [Aula 14 - Fazendo EDA Avançado no Tintanic (Classificação)](https://www.youtube.com/watch?v=gNVmpx-tSvg)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `03_feature_engineering.ipynb`.
2. Seção **3.1**: o gráfico confirma ou desmente a equipe de risco?
3. Seção **3.2**: leia o código de `criar_features`. Ele mora em `liga/features.py` porque a API vai usar o mesmo.
4. Seção **3.3**: o modelo sem as features. **✍️ Sua vez:** diga quais colunas entram no modelo com as
   oito; a célula seguinte valida e grava o run `features`.
5. Seção **3.4**: a ablação. Compare o ganho de `is_madrugada` **sozinha** com o ganho das oito **juntas**.
6. Rode a **3.5**, a prova.

## ✅ A prova

```bash
make conferir e=3
```

```text
  ✅ run 'features' gravado no MLflow
  ✅ run 'features': cv_ap = …, como esperado

✅ Etapa 3 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Crie no notebook uma feature com a **taxa de fraude do cliente** calculada em `X` inteiro e valide. O número sobe? Explique por que ele mente.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `KeyError: 'dt_venda'` | `CriarFeatures()` tem que ser o **primeiro** passo do pipeline |
| Mudei `liga/features.py` e nada mudou | Reinicie o kernel: **Kernel → Restart** |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei por que a hora vira seno e cosseno
* [ ] Sei o que é uma interação e por que a logística precisa dela pronta
* [ ] Sei por que mais features não é sempre melhor
* [ ] `make conferir e=3` deu ✅

---

# ➡️ Continue em [trilha/04_codificacao/README.md](../04_codificacao/README.md)
