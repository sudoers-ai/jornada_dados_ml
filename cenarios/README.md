# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo do aluno, com o defeito: o `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`, que devolve `[(ok, texto)]` |

O motor é `liga/cenarios.py` (Python, no container do Jupyter), o mesmo desenho do
`jornada_dados_modelagem_ds`. Um pré-requisito que falta vira `Recusa("o que fazer")`. O estado fica
em `.cenarios.json` e `chamados/`, os dois fora do git. As tabelas dos chamados ficam no schema
`chamados` do DW, e os runs, no experimento `antifraude` com a tag `etapa=j2` (a trilha procura só
etapas numéricas).

## As regras

* **Nenhum atalho resolve.** O `make gabarito` e o `make carregar` não fecham chamado.
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu (o `j2` só aceita
  runs gravados depois dela).
* **A conferência refaz a conta:** o `j1` treina o modelo certo e compara as notas, o `j2` valida o
  modelo e o baseline, o `j3` treina o arquivo do aluno duas vezes.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio, o preço das dicas e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os três do Júnior

| | O defeito | O que o `abrir()` faz |
|---|---|---|
| `j1` | `OneHotEncoder` sem `handle_unknown` | copia os pedidos da semana para `chamados.pedidos_parceiro`, com `pix_parcelado` nos ids terminados em 0 |
| `j2` | acurácia medida no treino, sem baseline | nada no banco: o aluno grava `j2_modelo` e `j2_baseline` no MLflow |
| `j3` | `train_test_split` e floresta sem `random_state` | nada: a conferência roda `treinar()` duas vezes, em processos separados |

A conferência reprova também quem resolve estragando: tirar a coluna ou trocar o valor dos pedidos
(`j1`), trocar o modelo (`j2`), trocar o modelo ou os dados (`j3`).

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema `chamados` mudar.
