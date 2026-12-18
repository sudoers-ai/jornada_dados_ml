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

1. **Cada etapa é um notebook guiado**, com um roteiro passo a passo na pasta `trilha/`.
2. **Cada tentativa é gravada no MLflow.** Nada se perde, e tudo se compara.
3. **Toda etapa termina com uma prova.** Os dados e as sementes são fixos: o repositório sabe que
   número o pipeline do roteiro dá, e aponta a causa provável quando o seu é diferente.
4. **Um placar mostra o seu avanço**: `make progresso`.
5. **Travou?** `make gabarito e=N` executa o notebook da etapa por você.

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

```bash
cd ~
git clone https://github.com/sudoers-ai/jornada_dados_ml.git
cd jornada_dados_ml
```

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

A pasta `entregas/` é sua: o Git a ignora. Os runs e as versões ficam no MLflow, e não nos notebooks:
o seu placar não muda, a não ser que a prova de uma etapa tenha mudado. Nesse caso, o `make conferir`
diz o que falta.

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
O Sênior vem depois do Pleno e pede a trilha até a etapa 10 (o `s3` usa o `@champion` e a
API): cada chamado junta uma investigação e uma decisão de projeto.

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

## 📺 Recursos complementares

O [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg)
é a base teórica desta disciplina. Cada roteiro indica os vídeos da sua etapa; a lista completa:

**Fundamentos de Data Science**
- [Proposta do Canal - O que me motivou](https://www.youtube.com/watch?v=aQd5_vcn18U&list=PLG3GQy8QFLFg)  
- [Aula 01 - O que é Data Science](https://www.youtube.com/watch?v=OXYIyYiO1Dw&list=PLG3GQy8QFLFg)  
- [Aula 02 - Papel do Data Science](https://www.youtube.com/watch?v=f8xyo7QKkwE&list=PLG3GQy8QFLFg)  
- [Aula 03 - Diferenças entre BI e Data Science](https://www.youtube.com/watch?v=hjhMhx9cqEM&list=PLG3GQy8QFLFg)  
- [Aula 04 - Diferença entre Data Science e Machine Learning](https://www.youtube.com/watch?v=P5ma0mzMVgU&list=PLG3GQy8QFLFg)  
- [Aula 05 - Um pouco de história](https://www.youtube.com/watch?v=rOvdepjSvvg&list=PLG3GQy8QFLFg)  
- [Aula 06 - Análise de Dados](https://www.youtube.com/watch?v=xxafVAQxHro&list=PLG3GQy8QFLFg)  
- [Aula 07 - Metodologia CRISP-DM](https://www.youtube.com/watch?v=lYmb30gK3DU&list=PLG3GQy8QFLFg)  
- [Aula 08 - Ciclo de Vida do Data Science](https://www.youtube.com/watch?v=blE14BGlMhk&list=PLG3GQy8QFLFg)  
- [Aula 09 - Papel da Equipe de Dados](https://www.youtube.com/watch?v=WaRAl1ix00U&list=PLG3GQy8QFLFg)  
- [Aula 10 - Fluxo de Trabalho do Data Science](https://www.youtube.com/watch?v=TaaVzt0zuqM&list=PLG3GQy8QFLFg)  
- [Aula 11 - Ética de um Data Science](https://www.youtube.com/watch?v=V9pl4i03O5w&list=PLG3GQy8QFLFg)  
- [Aula 12 - Viés e Responsabilidade do Data Science](https://www.youtube.com/watch?v=kmfpmDpcOuY&list=PLG3GQy8QFLFg)  
- [Aula 13 - Estudo de Casos](https://www.youtube.com/watch?v=BsXxfegCdBA&list=PLG3GQy8QFLFg)  

**Estatística e análise exploratória**
- [Aula 01 - Por que Estatística é essencial na Ciência de Dados](https://www.youtube.com/watch?v=RhfRHeSh-7Q&list=PLG3GQy8QFLFg)  
- [Aula 02 - Tipos de Dados](https://www.youtube.com/watch?v=vr0Ku2Bzgqg&list=PLG3GQy8QFLFg)  
- [Aula 03 - A importância de saber usar os tipos de dados](https://www.youtube.com/watch?v=TOvULYGOGes&list=PLG3GQy8QFLFg)  
- [Aula 04 - Amostragem e população](https://www.youtube.com/watch?v=j1DBGjyPVZ4&list=PLG3GQy8QFLFg)  
- [Aula 05 - Medidas de dispersão](https://www.youtube.com/watch?v=OQwU-hSo3kw&list=PLG3GQy8QFLFg)  
- [Aula 06 - Correlação: Relação entre variáveis](https://www.youtube.com/watch?v=gAdAnDHBcaA&list=PLG3GQy8QFLFg)  
- [Aula 07 - O que são Outliers?](https://www.youtube.com/watch?v=FJBTYt93YR4&list=PLG3GQy8QFLFg)  
- [Aula 08 - Fluxo de Trabalho em Ciência de Dados](https://www.youtube.com/watch?v=lMcTlxLwEkA&list=PLG3GQy8QFLFg)  
- [Aula 09 - Fazendo EDA no Titanic (Classificação)](https://www.youtube.com/watch?v=YSgRP76UBq8&list=PLG3GQy8QFLFg)  
- [Aula 10 - Fazendo EDA Kaggle (parte 1) - Regressão (opcional)](https://www.youtube.com/watch?v=e3quRZ7mLQ8&list=PLG3GQy8QFLFg)  
- [Aula 11 - Fazendo EDA Kaggle (parte 2) - Regressão (opcional)](https://www.youtube.com/watch?v=j9yq2QYYdpA&list=PLG3GQy8QFLFg)  

**Modelagem**
- [Aula 01 - Modelagem Supervisionada - Regressão](https://www.youtube.com/watch?v=eKaOJot51bM&list=PLG3GQy8QFLFg)  
- [Aula 02 - Modelagem Supervisionada - Classificação](https://www.youtube.com/watch?v=iOxAR-nNzsw&list=PLG3GQy8QFLFg)  
- [Aula 03 - Matriz de Confusão para Classificação](https://www.youtube.com/watch?v=3Ssae0I67YA&list=PLG3GQy8QFLFg)  
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw&list=PLG3GQy8QFLFg)  
- [Aula 05 - Curva ROC](https://www.youtube.com/watch?v=Td-1KXaLD88&list=PLG3GQy8QFLFg)  
- [Aula 06 - Modelagem não supervisionada](https://www.youtube.com/watch?v=kQ7GWtphJyY&list=PLG3GQy8QFLFg)  
- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o&list=PLG3GQy8QFLFg)  
- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg&list=PLG3GQy8QFLFg)  
- [Aula 09 - O que é Underfitting?](https://www.youtube.com/watch?v=phKYA4R_j88&list=PLG3GQy8QFLFg)  
- [Aula 10 - Regularização (L1/L2)](https://www.youtube.com/watch?v=xO8PKn6Qidk&list=PLG3GQy8QFLFg)  
- [Aula 11 - Interpretabilidade](https://www.youtube.com/watch?v=lQ6IwXyVeA4&list=PLG3GQy8QFLFg)  
- [Aula 12 - Interpretabilidade Hands-on](https://www.youtube.com/watch?v=P6CL2bVlg98&list=PLG3GQy8QFLFg)  
- [Aula 13 - Validação Cruzada](https://www.youtube.com/watch?v=_0CxkzVyFBM&list=PLG3GQy8QFLFg)  
- [Aula 14 - Fazendo EDA Avançado no Titanic (Classificação)](https://www.youtube.com/watch?v=gNVmpx-tSvg&list=PLG3GQy8QFLFg)  
- [Aula 15 - Conclusão do módulo](https://www.youtube.com/watch?v=8L0hqH0yGOw&list=PLG3GQy8QFLFg)  

**Machine Learning: do zero ao pipeline** (o módulo mais novo: uma aula para cada peça do pipeline desta disciplina)
- [Aula 01 - Tipos de IA](https://www.youtube.com/watch?v=xDhakhbbuks&list=PLG3GQy8QFLFg)  
- [Aula 02 - Libs para Machine Learning](https://www.youtube.com/watch?v=OqajKJcZ8II&list=PLG3GQy8QFLFg)  
- [Aula 03 - Instance-Model vs Model-Based](https://www.youtube.com/watch?v=gs-KBy03NlI&list=PLG3GQy8QFLFg)  
- [Aula 04 - O que são modelos ensemble?](https://www.youtube.com/watch?v=jPF8I0gDteY&list=PLG3GQy8QFLFg)  
- [Aula 05 - Modelos baseados em regras](https://www.youtube.com/watch?v=_OwnSEzR_6M&list=PLG3GQy8QFLFg)  
- [Aula 07 - Paradigmas de Aprendizado](https://www.youtube.com/watch?v=wXS2qouc3_s&list=PLG3GQy8QFLFg)  
- [Aula 08 - Sistemas de recomendação](https://www.youtube.com/watch?v=fnhTXwmEBhM&list=PLG3GQy8QFLFg)  
- [Aula 09 - O que é um pipeline de Machine Learning](https://www.youtube.com/watch?v=7H4eg46n2qo&list=PLG3GQy8QFLFg)  
- [Aula 10 - Um exemplo de como usar Machine Learning](https://www.youtube.com/watch?v=60SCiVw-p8s&list=PLG3GQy8QFLFg)  
- [Aula 11 - Introdução ao pipeline de Machine Learning](https://www.youtube.com/watch?v=h1tiPPxNIj4&list=PLG3GQy8QFLFg)  
- [Aula 12 - Imputação](https://www.youtube.com/watch?v=xj4fYhWtxAk&list=PLG3GQy8QFLFg)  
- [Aula 13 - Feature Engineering](https://www.youtube.com/watch?v=vG9AvjKCO5w&list=PLG3GQy8QFLFg)  
- [Aula 14 - Escalonamento e Normalização](https://www.youtube.com/watch?v=pQHh4jxFTbs&list=PLG3GQy8QFLFg)  
- [Aula 15 - Codificação](https://www.youtube.com/watch?v=HVCHbuFFGH8&list=PLG3GQy8QFLFg)  
- [Aula 16 - Validação Cruzada](https://www.youtube.com/watch?v=5AKkCUHwn64&list=PLG3GQy8QFLFg)  
- [Aula 17 - Modelos para Classificação](https://www.youtube.com/watch?v=yz82wIKvYn4&list=PLG3GQy8QFLFg)  
- [Aula 18 - Threshold](https://www.youtube.com/watch?v=wfpKvMMDjvQ&list=PLG3GQy8QFLFg)  
- [Aula 19 - Pipeline de Machine Learning para Classificação (Titanic)](https://www.youtube.com/watch?v=UDI1iL6KMgQ&list=PLG3GQy8QFLFg)  

**📖 Artigos**

Para ler com calma, no Medium, ou assistir na playlist
[A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM) (opcional):

- [A Era da Previsão](https://medium.com/@aquino.vale/cap%C3%ADtulo-07-a-era-da-previs%C3%A3o-quando-os-dados-aprenderam-a-antecipar-419e235acc4f): da estatística aos modelos preditivos · [📺 vídeo](https://www.youtube.com/watch?v=jgKQvyZ1Lco&list=PLN6BLxkzCZuM)
- [A Era da Inteligência](https://medium.com/@aquino.vale/cap%C3%ADtulo-08-a-era-da-intelig%C3%AAncia-quando-os-sistemas-come%C3%A7aram-a-decidir-2d597759678c): das regras ao aprendizado de máquina
- [Similaridade entre String](https://medium.com/@aquino.vale/similaridade-entre-string-70f8dc2975c6): comparar nomes parecidos com Python
- [A Era dos Agentes](https://medium.com/@aquino.vale/cap%C3%ADtulo-09-a-era-dos-agentes-quando-a-intelig%C3%AAncia-aprendeu-a-agir-57b36771e457): da resposta ao propósito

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
