# 🤖 Liga Sudoers — Machine Learning

> 🗺️ **Na Jornada, este curso é «Os 93% que enganam».** Você ensina o sistema a reconhecer a fraude e aprende a não se enganar com um número bonito.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ml) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

![Desafio Engenheiro de Dados](Desafio%20-%20Jornada%20Engenharia%20de%20Dados.png "Desafio Engenheiro de Dados")

> Parte da **Jornada de Dados**. Em
> [`jornada_dados_modelagem_ds`](https://github.com/sudoers-ai/jornada_dados_modelagem_ds), o
> Data Warehouse vira uma tabela de treino honesta, e o modelo é sempre o mesmo. Aqui a tabela já
> está pronta, e o assunto é **o modelo**: do primeiro baseline à API em produção.
>
> Este repositório é **autocontido**: não depende de nenhum outro. Você só precisa de Docker e `make`.

Você é cientista de dados na Liga Sudoers. A equipe antifraude consegue revisar **10% dos pedidos**.
Quais? Você vai construir, medir, registrar, publicar e vigiar o modelo que responde a isso.

---

## 🎯 O que você vai aprender

| Conceito | A pergunta que ele responde |
|---|---|
| **Régua** (AP, validação temporal) | "Este número vale em produção?" |
| **Imputação** | "Por que este valor falta, e o que eu ponho no lugar?" |
| **Feature engineering** | "O que eu sei do negócio que o modelo não sabe?" |
| **Codificação** (OHE, TE-OOF) | "Como uso uma categoria sem entregar a resposta?" |
| **Normalização e padronização** | "Que modelos precisam de escala?" |
| **Redução de dimensionalidade** (PCA) | "Preciso de todas estas colunas?" |
| **Regularização** (L1, L2, árvores) | "O modelo aprendeu ou decorou?" |
| **Modelagem** | "A diferença entre estes modelos é real?" |
| **Threshold** | "A partir de que nota a empresa age?" |
| **MLflow** | "O que eu já tentei, e que versão está valendo?" |
| **API** | "Como outro sistema usa o meu modelo?" |
| **Monitoramento** | "O mundo mudou? O modelo ainda serve?" |
| **Regressão** | "E quando o alvo é um número, não um sim/não?" |
| **Agrupamento** (KMeans) | "Dá para achar grupos sem ter rótulo?" |
| **Erro por grupo** | "A média esconde um grupo mal atendido?" |

---

## 🧭 Como a disciplina funciona

```
 pedido (Data Warehouse)
        │
        ▼
 ┌───────────────── o pipeline (etapas 2 a 7) ─────────────────┐
 │ features → imputação → OHE / TE-OOF → escala → modelo       │
 └──────────────────────────────┬──────────────────────────────┘
        cada tentativa          │            a versão escolhida
        ▼                       ▼                    ▼
 MLflow: experimentos     threshold (8)     MLflow: Model Registry (9)
                                                     │ @champion
                                                     ▼
                              monitoramento (11) ◄── API (10)
```

1. **Cada etapa é um notebook guiado**, com um roteiro passo a passo na pasta `trilha/`. Em cada
   etapa que conta há uma **✍️ Sua vez**: um trecho curto que só você preenche. Sem ele a aula
   roda até o fim, mas a etapa não passa.
2. **Cada tentativa é gravada no MLflow.** Nada se perde, e tudo se compara.
3. **Toda etapa termina com uma prova.** Os dados e as sementes são fixos: o repositório sabe que
   número o pipeline do roteiro dá, e aponta a causa provável quando o seu é diferente.
4. **Um placar mostra o seu avanço**: `make progresso`.
5. 🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

---

## ✅ Pré-requisitos

* [ ] **Docker** e **Docker Compose v2**
* [ ] **`make`**
* [ ] ~3 GB de RAM livres e ~4 GB de disco (as imagens da Liga baixam uma vez só)
* [ ] Um navegador

> **Você não precisa instalar Python, Jupyter, scikit-learn nem MLflow.** Tudo roda em containers.

As ferramentas e os dados vêm fixados em [`liga.versao`](liga.versao) (família de
imagens `2027.1`, momento `v1-padrao-2026-09`): todo aluno, em qualquer máquina,
usa exatamente as mesmas versões e vê os mesmos números. `make instalar` baixa as
imagens uma vez; se um dia aparecer "há versão nova", feche os chamados abertos e
rode `make atualizar`.

### 🪟 Estou no Windows (a maioria da turma)

Siga primeiro o guia **[Preparando o Windows](./docs/windows.md)** e depois continue do passo
[3. Confira o terreno](#3-confira-o-terreno). **Todos os comandos são digitados no terminal do
Ubuntu (WSL)**, nunca no PowerShell.

### 🐧 Estou no Linux ou no Mac

| Sistema | Como instalar o `make` |
|---|---|
| Ubuntu / Debian | `sudo apt update && sudo apt install make` |
| Fedora | `sudo dnf install make` |
| Mac | `xcode-select --install` |

---

## ▶️ Começando em 5 minutos

### 1. Baixe o repositório

Digite uma linha de cada vez:

```bash
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_ml.git
cd jornada_dados_ml
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

### 2. Confira se você tem o `make`

```bash
make --version
```

### 3. Confira o terreno

```bash
make verificar
```

Todas as linhas com ✅. Porta ocupada? O próprio comando diz que linha do `.env` trocar.

### 4. Suba o ambiente

```bash
make instalar   # baixa as ferramentas prontas da Jornada (so na 1a vez; ~2 GB)
make subir
```

Na primeira vez, `make subir` carrega os dados da Liga (cerca de 1 minuto). No fim:

```text
  particao  | pedidos | fraudes | pct_fraude |     de     |    ate
------------+---------+---------+------------+------------+------------
 treino     |    3333 |     235 |        7.1 | 2026-03-05 | 2026-07-02
 teste      |    1481 |     117 |        7.9 | 2026-07-03 | 2026-08-24
 sem_rotulo |     186 |         |            | 2026-08-25 | 2026-09-01

✅ Dados carregados.

  JupyterLab   http://localhost:8898
  MLflow       http://localhost:5050
  API          http://localhost:8100/docs
```

### 5. Abra os três endereços

| Serviço | Endereço | O que você deve ver |
|---|---|---|
| **JupyterLab** | http://localhost:8898 | a pasta `notebooks`, com quatorze notebooks |
| **MLflow** | http://localhost:5050 | a lista de experimentos |
| **API** | http://localhost:8100/docs | a documentação interativa (ainda sem modelo: é normal) |

### 6. Confira o seu placar

```bash
make progresso
```

Tudo "a fazer". Ao longo da trilha ele vai ficando verde.

---

## 🗺️ A trilha

Leia o **roteiro**, depois abra o **notebook**. Siga na ordem: cada etapa usa a anterior.

| # | Conta? | Etapa (roteiro) | Notebook | Você constrói | A prova |
|---|---|---|---|---|---|
| 1 | ✅ conta | [O problema e a régua](./trilha/01_o_problema_e_a_regua/README.md) | `01_o_problema_e_a_regua` | a validação temporal e os dois primeiros runs no MLflow | `make conferir e=1` |
| 2 | ✅ conta | [Imputação](./trilha/02_imputacao/README.md) | `02_imputacao` | o bloco de imputação do pipeline | `make conferir e=2` |
| 3 | ✅ conta | [Feature engineering](./trilha/03_feature_engineering/README.md) | `03_feature_engineering` | oito features e uma ablação | `make conferir e=3` |
| 4 | ✅ conta | [Codificação: OHE e TE-OOF](./trilha/04_codificacao/README.md) | `04_codificacao` | o target encoding sem vazamento | `make conferir e=4` |
| 5 | ✅ conta | [Normalização e padronização](./trilha/05_escala/README.md) | `05_escala` | a escolha da escala, com prova, e um teste de PCA | `make conferir e=5` |
| 6 | ✅ conta | [Regularização](./trilha/06_regularizacao/README.md) | `06_regularizacao` | a curva de regularização e a escolha do C | `make conferir e=6` |
| 7 | ✅ conta | [Modelagem: três famílias](./trilha/07_modelos/README.md) | `07_modelos` | a comparação e a escolha do campeão | `make conferir e=7` |
| 8 | ✅ conta | [Threshold](./trilha/08_threshold/README.md) | `08_threshold` | a decisão de negócio | `make conferir e=8` |
| 9 | ➕ extra | [Prova final e registro](./trilha/09_registro/README.md) | `09_registro` | duas versões no Model Registry | `make conferir e=9` |
| 10 | ➕ extra | [A API](./trilha/10_api/README.md) | `10_api` | chamadas reais ao modelo, promoção e rollback | `make conferir e=10` |
| 11 | ➕ extra | [Monitoramento e retreino](./trilha/11_monitoramento/README.md) | `11_monitoramento` | o relatório de drift e a versão candidata | `make conferir e=11` |
| 12 | ✅ conta | [Regressão](./trilha/12_regressao/README.md) | `12_regressao` | uma regressão temporal e a régua MAE/RMSE/R² | `make conferir e=12` |
| 13 | ✅ conta | [Agrupamento](./trilha/13_agrupamento/README.md) | `13_agrupamento` | um agrupamento (KMeans) e a silhueta | `make conferir e=13` |
| 14 | ✅ conta | [Erro por grupo](./trilha/14_erro_por_grupo/README.md) | `14_erro_por_grupo` | a quebra do erro do modelo por grupo | `make conferir e=14` |
| 15 | — | [Desafios](./desafios/desafios.md) | — | o que você quiser | os seus entregáveis |

> **Conta para a disciplina:** as etapas **1 a 8** e **12 a 14** (11 no total). As etapas
> **9, 10 e 11** são de MLOps e ficam como **extra**: continuam na trilha, são opcionais,
> aprofundam o assunto e fazem a ponte para a disciplina seguinte.

Tempo estimado: de 8 a 10 horas. O ambiente guarda o seu progresso entre uma aula e outra.

---

## 🧭 Onde eu parei? Fiz certo?

```bash
make status          # os containers e o placar: onde eu parei?
make conferir e=4    # a etapa 4, item por item: fiz certo?
make conferir        # todas
```

| O que você fez | `make derruba` | `make recomecar` | `make limpar` |
|---|---|---|---|
| Notebooks que você salvou | ficam | ficam | ficam |
| Runs e versões no MLflow | ficam | **apagados** | **apagados** |
| Data Warehouse | fica | fica | **apagado** (o `make subir` recarrega) |

### 🔄 Atualizar o repositório

```bash
git pull --ff-only
```

Se o Git responder `Your local changes to the following files would be overwritten by merge`, você
salvou um notebook que também mudou aqui. Guarde a sua cópia, volte os originais e atualize:

```bash
mkdir -p entregas
cp -r notebooks "entregas/notebooks_$(date +%F_%H%M)"
git checkout -- notebooks
git pull --ff-only
```

Depois, abra a cópia em `entregas/` e traga o que você escreveu nas células «Sua vez» para o notebook novo.

Já tinha concluído uma etapa antes de ela ganhar a «Sua vez»? Ela continua concluída: o `make conferir`
aceita os runs que você gravou.

A pasta `entregas/` é sua: o Git a ignora. Os runs e as versões ficam no MLflow, e não nos notebooks:
o seu placar não muda, a não ser que a prova de uma etapa tenha mudado. Nesse caso, o `make conferir`
diz o que falta.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_ml ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_ml` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

---

## 🚨 Chamados do dia a dia

Depois da trilha, vem o trabalho de verdade: alguém da empresa abre um chamado, e o
problema aparece **no seu ambiente**. São 9 chamados em três níveis: 🟢 Júnior
(`j1` a `j3`), 🟡 Pleno (`p1` a `p3`) e 🔴 Sênior (`s1` a `s3`). O Júnior e o
Pleno pedem só o ambiente no ar e os dados carregados (`make subir`). O Júnior fica melhor
depois da etapa 1, que ensina a régua.
O Pleno vem depois do Júnior e usa o que a trilha inteira ensina (a comparação da etapa 7,
o threshold das etapas 8 e 9 e o monitoramento da etapa 11): o chamado conta o sintoma, e a causa
fica para você investigar.
O Sênior vem depois do Pleno e pede a trilha até a etapa 10, inclusive as extras 9 e 10 (o `s3` usa o
`@champion` e a API): cada chamado junta uma investigação e uma decisão de projeto.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados: abertos, resolvidos e as dicas vistas |
| `make cenario c=j1` | abre o chamado `j1`: cria o problema e mostra o pedido |
| `make rodar f=chamados/j1.py` | roda o seu arquivo do chamado, no mesmo container dos notebooks |
| `make dica c=j1` | a próxima dica (são 3: onde olhar, o que está errado, como resolver) |
| `make conferir c=j1` | resolveu? sem estragar o resto? |
| `make cenario c=0` | desfaz os chamados abertos (os seus arquivos ficam) |

Cada chamado traz um arquivo `chamados/j1.py`, que você abre no JupyterLab (ou no seu
editor), corrige e roda. Trocar o modelo ou mexer nos dados não resolve, e o
`make conferir` percebe.

> Quem é da Liga Sudoers (Os escolhidos) abre os chamados pela **Jornada**, na tela
> **Meu trabalho**. Lá o chamado tem relógio, cada dica mostra o preço antes de abrir e
> cada chamado resolvido vale tokens de conhecimento da Liga.

Para quem mantém o repositório: [como os chamados são feitos](./cenarios/README.md).

---

## 🗂️ Estrutura do projeto

```text
trilha/        o roteiro passo a passo de cada etapa
notebooks/     um notebook por etapa
liga/          o código da disciplina (dados, validação, features, codificação, pipeline, conferência)
api/           a API (FastAPI) e um pedido de exemplo
carga/         do gerador ao Data Warehouse e à tabela ml.pedidos
gerador/       o universo da Liga Sudoers (o mesmo gerador e a mesma semente dos repositórios NoSQL e de modelagem)
docs/          material de apoio        desafios/  Júnior, Pleno e Sênior
```

---

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre métricas, regressão e vieses em modelos.

**Métricas de classificação**

- [A fórmula do Recall: VP ÷ (VP + FN)](https://www.youtube.com/shorts/R8uMKFJXIh8)
- [A fórmula da Precisão: VP ÷ (VP + FP)](https://www.youtube.com/shorts/lNCa-eJJVy0)
- [Precisão: das previsões positivas, quantas acertam?](https://www.youtube.com/shorts/0dFPqOGJH5M)
- [Falso Positivo: quando o modelo acusa um inocente](https://www.youtube.com/shorts/tTtq4vYoOTU)
- [Sensibilidade: quantos doentes seu modelo encontra?](https://www.youtube.com/shorts/qAgx8YLSyNQ)
- [Especificidade: os negativos que o modelo acerta](https://www.youtube.com/shorts/phW8kudmbnI)
- [Acurácia: a métrica mais usada (e a mais perigosa)](https://www.youtube.com/shorts/NpTYKzUGZ4c)
- [Quando NÃO usar a Acurácia](https://www.youtube.com/shorts/kRQX43zV_2Y)
- [Matriz de Confusão: onde mora o Recall](https://www.youtube.com/shorts/XFm_OKrgxCA)
- [Como avaliar seu modelo pela Matriz de Confusão](https://www.youtube.com/shorts/hq9AOHdr2qk)
- [Os erros do modelo ficam fora da diagonal](https://www.youtube.com/shorts/5DfdQbnW1H4)
- [Sensibilidade x Especificidade: qual importa mais?](https://www.youtube.com/shorts/uSo_NZBlDD8)

**Interpretar modelos e dados**

- [LIME: modelos interpretáveis localmente](https://www.youtube.com/shorts/X1v16FyS6ZM)
- [Correlação: quanto mais próximo de 1, mais forte](https://www.youtube.com/shorts/--VqBkeOmCg)

**Modelagem supervisionada**

- [Modelagem Supervisionada: o que você vai dominar](https://www.youtube.com/shorts/2gMdevq6ILc)
- [Modelagem Supervisionada em 30 segundos](https://www.youtube.com/shorts/1LEuo8YfkqQ)
- [O que é Modelagem Supervisionada?](https://www.youtube.com/shorts/5gNOQGZpNLY)
- [Como identificar padrões nos dados (com exemplo)](https://www.youtube.com/shorts/lvsWUj6fK7Y)

**Regressão linear**

- [Regressão Linear: e se os dados não forem lineares?](https://www.youtube.com/shorts/NIags87SazU)
- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg)
- [Ajuste do Modelo Linear: RMSE e R²](https://www.youtube.com/shorts/iffnypx46Lo)
- [Regressão na prática: consumo de energia (código)](https://www.youtube.com/shorts/3nsip2lLkR4)
- [Quando a Regressão Linear NÃO funciona](https://www.youtube.com/shorts/ROlHHzoNxzU)
- [Mínimos Quadrados: a reta que minimiza o erro](https://www.youtube.com/shorts/v5_YwGYgZyw)
- [Regressão Linear: 3 Limitações que Quebram o seu Modelo](https://www.youtube.com/shorts/ED_7JidBIZg)
- [Regressão Linear na prática: prevendo custos médicos](https://www.youtube.com/shorts/AcSMmpcDZQA)
- [Mínimos Quadrados: como o Modelo Linear aprende](https://www.youtube.com/shorts/KgAh7O0o8WE)
- [Regressão Linear no dia a dia: preço, vendas e consumo](https://www.youtube.com/shorts/yuvMQiV84wg)

**Vieses e bom senso em modelos**

- [Por que mais GPUs NÃO garantem melhores modelos](https://www.youtube.com/shorts/CPv_AbmDd5k)

**Machine Learning e IA**

- [Machine Learning vs Inteligência Artificial: Qual é a diferença?](https://www.youtube.com/shorts/Vo7yEkeOvC8)
- [Ética na IA: Um Desafio Necessário](https://www.youtube.com/shorts/iVVYSlzRfgQ)
- [Dados sintéticos são o futuro do teste de IA](https://www.youtube.com/shorts/dyS5cCTjBJE)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg), a base teórica desta disciplina, que não ficaram em nenhuma etapa da trilha.

**Fundamentos de Data Science**

- [Do SQL ao Machine Learning: sua Jornada em Dados começa aqui | TalkSudoers](https://www.youtube.com/watch?v=aQd5_vcn18U)
- [Aula 01 - O que é Data Science](https://www.youtube.com/watch?v=OXYIyYiO1Dw)
- [Aula 02 - Papel do Data Science](https://www.youtube.com/watch?v=f8xyo7QKkwE)
- [Aula 03 - Diferenças entre BI e Data Science](https://www.youtube.com/watch?v=hjhMhx9cqEM)
- [Aula 04 - Diferença entre Data Science e Machine Learning](https://www.youtube.com/watch?v=P5ma0mzMVgU)
- [Aula 05 - Um pouco de história](https://www.youtube.com/watch?v=rOvdepjSvvg)
- [Aula 13 - Estudo de Casos](https://www.youtube.com/watch?v=BsXxfegCdBA)

**Estatística e análise exploratória**

- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4)
- [Aula 08 - Fluxo de Trabalho em Ciência de Dados](https://www.youtube.com/watch?v=lMcTlxLwEkA)
- [Aula 10 - Fazendo EDA Kaggle (parte 1) - Regressão (opcional)](https://www.youtube.com/watch?v=e3quRZ7mLQ8)
- [Aula 11 - Fazendo EDA Kaggle (parte 2) - Regressão (opcional)](https://www.youtube.com/watch?v=j9yq2QYYdpA)

**Machine Learning, do zero ao pipeline**

- [Aula 01 - Tipos de IA](https://www.youtube.com/watch?v=xDhakhbbuks)
- [Aula 02 - Libs para Machine Learning](https://www.youtube.com/watch?v=OqajKJcZ8II)
- [Aula 03 - Instance-Model vs Model-Based](https://www.youtube.com/watch?v=gs-KBy03NlI)
- [Aula 07 - Paradigmas de Aprendizado](https://www.youtube.com/watch?v=wXS2qouc3_s)
- [Aula 08 - Sistemas de recomendação](https://www.youtube.com/watch?v=fnhTXwmEBhM)
- [Aula 09 - O que é um pipeline de Machine Learning](https://www.youtube.com/watch?v=7H4eg46n2qo)

**A História do Bit**

- [Capítulo 07 — A Era da Previsão: Quando os Dados Aprenderam a Antecipar](https://www.youtube.com/watch?v=jgKQvyZ1Lco)
- [Capítulo 07 — A Era da Previsão: Quando os Dados Aprenderam a Antecipar](https://medium.com/@aquino.vale/cap%C3%ADtulo-07-a-era-da-previs%C3%A3o-quando-os-dados-aprenderam-a-antecipar-419e235acc4f) — artigo
- [Capítulo 08 — A Era da Inteligência: Quando os Sistemas Começaram a Decidir](https://medium.com/@aquino.vale/cap%C3%ADtulo-08-a-era-da-intelig%C3%AAncia-quando-os-sistemas-come%C3%A7aram-a-decidir-2d597759678c) — artigo
- [Capítulo 09 — A Era dos Agentes: Quando a Inteligência Aprendeu a Agir](https://medium.com/@aquino.vale/cap%C3%ADtulo-09-a-era-dos-agentes-quando-a-intelig%C3%AAncia-aprendeu-a-agir-57b36771e457) — artigo

**Comparar textos com Python**

- [Similaridade entre String](https://medium.com/@aquino.vale/similaridade-entre-string-70f8dc2975c6) — artigo

**A IA por trás do modelo**

- [A alma por trás da inteligência artificial](https://medium.com/@aquino.vale/a-alma-por-tr%C3%A1s-da-intelig%C3%AAncia-artificial-f60e6368161) — artigo
<!-- videos:fim aprofundar -->

## 📺 Playlist

Para assistir em vídeo, a playlist [A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM) (opcional).

As aulas práticas em sequência, da imputação ao pipeline de classificação no Titanic, estão na playlist
[Machine Learning — do zero ao pipeline](https://www.youtube.com/playlist?list=PLfAjqoDPQH7I).

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.

---

## 📚 Material de apoio

* [🔁 O ciclo de vida do modelo](./docs/ciclo.md) — o **porquê** de cada decisão
* [📊 Os dados](./docs/dados.md) — as colunas, as falhas de coleta e de onde tudo vem
* [📖 Glossário](./docs/glossario.md)
* [🪟 Preparando o Windows](./docs/windows.md)
* [✅ Checklist do aluno](./docs/checklist.md)
* [🔎 Validação por evidências](./docs/validacao_evidencia.md)
* [❓ FAQ](./docs/faq.md)
* [⌨️ Comandos](./docs/comandos.md)
* [👩‍💻 Perfis](./docs/perfis.md)
* [🔗 Integração com os outros repositórios](./integracao/README.md) — **opcional**

---

## 🤝 Contribuição

Contribuições são bem-vindas! Abra uma *issue* ou envie um *pull request*. Antes: `make testar-trilha`
e `make testar-docs`.

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.

---

# ➡️ Comece em [trilha/01_o_problema_e_a_regua/README.md](./trilha/01_o_problema_e_a_regua/README.md)
