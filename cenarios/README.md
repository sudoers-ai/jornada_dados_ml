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
`chamados` do DW, e os runs, no experimento `antifraude` com a tag `etapa=j2`, `p2` ou `p3` (a trilha
procura só etapas numéricas).

## As regras

* **Nenhum atalho resolve.** O `make gabarito`, o `make carregar` e o `make recomecar` não fecham
  chamado: o defeito fica numa peça que o chamado cria (`chamados/` e o schema `chamados`).
* **Só vale com o chamado aberto:** o `conferir` recebe a hora em que o chamado abriu (o `j2`, o `p2` e
  o `p3` só aceitam runs gravados depois dela).
* **A conferência refaz a conta:** o `j1` treina o modelo certo e compara as notas, o `j2` valida o
  modelo e o baseline, o `j3` treina o arquivo do aluno duas vezes, o `p1` chama a `fila()` do aluno
  com dois lotes que ele não viu, o `p2` valida os dois modelos divisão a divisão, e o `p3` treina o
  campeão e mede o erro por estado nas notas do aluno.
* **Onde há número de modelo, há folga:** o treino pode variar entre computadores, então a conferência
  compara com a conta que ela mesma refaz na máquina do aluno, com tolerância.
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

## Os três do Pleno

Duas horas cada. O chamado diz o sintoma, e a causa fica para o aluno achar.

| | A causa escondida | O que o `abrir()` faz | Resolvido quando |
|---|---|---|---|
| `p1` | uma promoção mudou os pedidos da semana, as notas subiram, e o corte fixo não acompanha | copia os pedidos da semana para `chamados.pedidos_semana`, com o valor em dobro e metade no crédito | a fila cabe em 10% nesta semana e em dois lotes que a conferência inventa, e pega quase todas as fraudes que essa equipe pegaria |
| `p2` | o ganho do desafiante foi medido num pedaço só do tempo: divisão a divisão, ele vence em 2 de 5 | nada no banco: o aluno grava `p2_campeao` e `p2_desafiante` no MLflow | o AP de cada divisão está gravado, igual ao da régua, e a decisão bate com a comparação divisão a divisão |
| `p3` | em MG, desde 20/07, os pedidos chegam sem aparelho, e o modelo lê o nulo como sinal de fraude | copia os pedidos de julho e agosto, com os rótulos, para `chamados.pedidos_p3`, sem aparelho em MG desde 20/07 | MG barra tantos bons quanto RJ e SP, a fila ainda pega as fraudes de MG, e o erro por estado está no MLflow |

E reprova quem resolve estragando: trocar o modelo, mexer nos pedidos ou ajustar o corte a uma semana só
(`p1`); medir com outras divisões ou decidir pelo AP agregado (`p2`); mexer em pedidos sem o defeito, como
tirar o sinal do nulo de todos os estados, ou consertar só uma das colunas (`p3`).

## Testar

```bash
make testar-cenarios            # abre, reprova, roda o arquivo como veio, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e roda PASTA/<c>.py como chamados/<c>.py e confere que passa
```

Com `s=PASTA`, cada `PASTA/<c>.errada*.py` roda antes da solução, e a conferência tem que recusá-la:
é a prova de que uma solução errada ou pela metade não fecha o chamado. O teste guarda e devolve o
estado do aluno, e falha se algo fora do schema `chamados` mudar.
