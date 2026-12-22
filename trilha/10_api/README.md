# 🔟 A API

> ⬅️ Anterior: [9. Prova final e registro](../09_registro/README.md) · [README principal](../../README.md) · Etapa 10 de 14

> ➕ **extra, opcional** — MLOps, ponte para a disciplina seguinte.

| | |
|---|---|
| **Notebook** | `notebooks/10_api.ipynb` |
| **Você constrói** | chamadas reais ao modelo, promoção e rollback |
| **A prova** | `make conferir e=10` |
| **Tempo** | 45 minutos |

## 🎯 Por que esta etapa existe

Modelo que ninguém consegue chamar não existe. A API recebe um pedido e devolve nota e decisão,
com o **mesmo** pipeline do treino.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 10 - Fluxo de Trabalho do Data Science](https://www.youtube.com/watch?v=TaaVzt0zuqM)
- [Aula 09 - Papel da Equipe de Dados](https://www.youtube.com/watch?v=WaRAl1ix00U)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Leia `api/app.py` inteiro: são poucas linhas, e as três ideias estão no topo.
2. Abra **http://localhost:8100/docs**. É a documentação interativa.
3. Abra `10_api.ipynb` e rode a **10.1**: a API lê o registry.
4. No `/docs`, abra **POST /predict** → **Try it out**, cole o conteúdo de `api/pedido_exemplo.json` e clique em **Execute**.
5. No terminal, faça o mesmo com `make prever`.
6. Seções **10.2 a 10.4**: notas, um pedido suspeito e o contrato de entrada.
7. Seção **10.5**: o desafiante em sombra.
8. Seção **10.6**: promova e volte atrás. Quantas linhas da API mudaram?
9. Seções **10.7 e 10.8**: o tempo de resposta e o run `api`, que guarda o que a API respondeu.
10. Rode a **10.9**.

## ✅ A prova

```bash
make conferir e=10
```

```text
  ✅ a API serve a versão 1, a mesma do @champion no registry
  ✅ /predict: 25 pedidos, mesma probabilidade do modelo carregado do registry
  ✅ /predict: a decisão 'revisar' usa o threshold da versão (0,178)
  ✅ pedido inválido é recusado com 422 (o contrato de entrada funciona)
  ✅ run 'api': a versão 2 foi promovida e o rollback devolveu a 1

✅ Etapa 10 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Em `api/app.py`, troque `arrumar(...)` por nada (`X = quadro.reindex(columns=COLUNAS)`), salve e rode `make conferir e=10`. Depois desfaça com `git checkout api/app.py`.

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `503` e *nenhuma versão tem o alias* | Faça a etapa 9 e chame `POST /recarregar` |
| A API serve a versão antiga | Ela lê o registry ao subir: chame `POST /recarregar` |
| A API não responde | Erro de digitação no `api/app.py`? Veja `make logs s=api` |
| Falta o run `api` | Rode a seção 10.8 do notebook |
| A promoção e o rollback não fecham | Rode a 10.5, a 10.6 e a 10.8, nesta ordem |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=10` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei por que a API conhece um alias, e não um arquivo
* [ ] Sei o que é um contrato de entrada
* [ ] Promovi e fiz rollback sem mudar código
* [ ] `make conferir e=10` deu ✅

---

# ➡️ Continue em [trilha/11_monitoramento/README.md](../11_monitoramento/README.md)
