# 1️⃣1️⃣ Monitoramento e retreino

> ⬅️ Anterior: [10. A API](../10_api/README.md) · [README principal](../../README.md) · Etapa 11 de 14

> ➕ **extra, opcional** — MLOps, ponte para a disciplina seguinte.

| | |
|---|---|
| **Notebook** | `notebooks/11_monitoramento.ipynb` |
| **Você constrói** | o relatório de drift e a versão candidata |
| **A prova** | `make conferir e=11` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

O mundo muda e o modelo não percebe sozinho. E a resposta certa (foi fraude?) só chega dias
depois. Esta etapa fecha o ciclo: vigiar, medir com o atraso, retreinar com critério.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Governança de Machine Learning importa!](https://www.youtube.com/shorts/tRqdzuiGugA) — corte rápido
- [Aula 12 - Viés e Responsabilidade do Data Science](https://www.youtube.com/watch?v=kmfpmDpcOuY)
- [Aula 11 - Ética de um Data Science](https://www.youtube.com/watch?v=V9pl4i03O5w)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra `11_monitoramento.ipynb`.
2. Seção **11.1**: o PSI. Separe o que é esperado, o que é acaso e o que é real.
3. Seção **11.2**: a promoção simulada. A fraude não mudou, e a fila cresceu: por quê?
4. Seção **11.3**: os rótulos chegam. Olhe o **intervalo** antes do número.
5. Seção **11.4**: o retreino nasce como `@candidato`. Por que não vira campeão na hora?
6. Rode a **11.5** e, no terminal, `make progresso`.

## ✅ A prova

```bash
make conferir e=11
```

```text
  ✅ run 'monitoramento': novos_ap = 0,582, como esperado
  ✅ o retreino virou a versão 3, com o alias @candidato

✅ Etapa 11 concluída!
```

(A saída acima está resumida nos itens principais.)

## 🧪 Experimente errar

Simule outra mudança: todos os aparelhos chegam nulos (`dispositivo_modelo = None`). Que PSI aparece? Quantos pedidos vão para revisão?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `novos_ap` diferente do esperado | A API está servindo outra versão: refaça a 10.6 até o rollback |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=11` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Sei o que dá para vigiar sem rótulo
* [ ] Sei por que PSI alto nem sempre é problema
* [ ] Sei por que uma semana não basta para trocar o modelo
* [ ] `make conferir e=11` deu ✅

---

# ➡️ Continue em [trilha/12_regressao/README.md](../12_regressao/README.md)
