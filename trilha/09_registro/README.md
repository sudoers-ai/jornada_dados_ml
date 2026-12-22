# 9️⃣ Prova final e registro

> ⬅️ Anterior: [8. Threshold](../08_threshold/README.md) · [README principal](../../README.md) · Etapa 9 de 14

> ➕ **extra, opcional** — MLOps, ponte para a disciplina seguinte.

| | |
|---|---|
| **Notebook** | `notebooks/09_registro.ipynb` |
| **Você constrói** | duas versões no Model Registry |
| **A prova** | `make conferir e=9` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Tudo foi decidido sem olhar o teste. Agora ele é aberto **uma vez**. Depois, o modelo deixa de ser
uma variável no notebook e vira uma **versão** com nome, threshold e apelido.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
- [Aula 19 - Pipeline de Machine Learning para Classificação (Titanic)](https://www.youtube.com/watch?v=UDI1iL6KMgQ)
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw)
- [Aula 15 - Conclusão do módulo](https://www.youtube.com/watch?v=8L0hqH0yGOw)
- [Aula 16 - Validação Cruzada](https://www.youtube.com/watch?v=5AKkCUHwn64)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `09_registro.ipynb`.
2. Seção **9.1**: treine campeão e desafiante. Cada um tem o **seu** threshold.
3. Seção **9.2**: a prova final. Responda às três perguntas **antes** de seguir.
4. Seção **9.3**: registre as duas versões, com os aliases `@champion` e `@challenger`.
5. Abra **http://localhost:5050** → **Models** → **antifraude**. Ache as versões, os aliases e a tag `threshold`.
6. Rode a **9.4**.

## ✅ A prova

```bash
make conferir e=9
```

```text
  ✅ modelo 'antifraude' registrado, com 2 versões
  ✅ @champion: threshold 0,178 gravado na versão
  ✅ @challenger: threshold 0,166 gravado na versão
  ✅ run 'prova_final': teste_ap = 0,757, como esperado

✅ Etapa 9 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

No MLflow, mude a tag `threshold` da versão campeã para `0.5` e rode `make conferir e=9`. Depois rode o notebook de novo.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `untrusted types` | O pipeline tem uma classe que não está em `TIPOS_CONFIAVEIS` (`liga/experimento.py`) |
| Rodei duas vezes e há 4 versões | Normal: cada registro cria uma versão. Os aliases apontam para as mais novas |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=9` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei por que o teste só se abre uma vez
* [ ] Sei a diferença entre run, versão e alias
* [ ] Sei por que o threshold vai junto com a versão
* [ ] `make conferir e=9` deu ✅

---

# ➡️ Continue em [trilha/10_api/README.md](../10_api/README.md)
