# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

> Cada etapa traz uma marca: **✅ conta** (entra na disciplina) ou **➕ extra**
> (opcional, aprofunda). As que contam são a **1 a 8** e a **12 a 14**; as **9 a 11**
> são de MLOps e ficam como extra, a ponte para a disciplina seguinte.

## 0) Ambiente

* [ ] `make verificar` sem ❌
* [ ] `make subir` terminou com `✅ Dados carregados`
* [ ] JupyterLab, MLflow e API abrem no navegador

## 1) [O problema e a régua](../trilha/01_o_problema_e_a_regua/README.md) — ✅ conta

* [ ] Sei por que acurácia não serve aqui
* [ ] Sei o que AP, AUC e `pegas_10` respondem
* [ ] Sei por que a divisão é no tempo
* [ ] Vi os dois runs no MLflow
* [ ] `make conferir e=1` deu ✅

## 2) [Imputação](../trilha/02_imputacao/README.md) — ✅ conta

* [ ] Sei a diferença entre MCAR, MAR e MNAR, com um exemplo da tabela
* [ ] Sei por que a moda apaga o sinal do aparelho
* [ ] Sei por que o imputer fica dentro do pipeline
* [ ] `make conferir e=2` deu ✅

## 3) [Feature engineering](../trilha/03_feature_engineering/README.md) — ✅ conta

* [ ] Sei por que a hora vira seno e cosseno
* [ ] Sei o que é uma interação e por que a logística precisa dela pronta
* [ ] Sei por que mais features não é sempre melhor
* [ ] `make conferir e=3` deu ✅

## 4) [Codificação: OHE e TE-OOF](../trilha/04_codificacao/README.md) — ✅ conta

* [ ] Sei quando usar OHE e quando usar TE
* [ ] Sei explicar o vazamento do TE ingênuo com um aparelho de um pedido só
* [ ] Sei a diferença entre OOF sorteado e OOF temporal
* [ ] Sei para que serve a suavização
* [ ] `make conferir e=4` deu ✅

## 5) [Normalização e padronização](../trilha/05_escala/README.md) — ✅ conta

* [ ] Sei a diferença entre normalizar e padronizar
* [ ] Sei que modelos precisam de escala e por quê
* [ ] Sei por que comparar escalas com um `C` fixo engana
* [ ] Sei o que o PCA faz, por que ele vem depois da escala e por que variância não é sinal
* [ ] `make conferir e=5` deu ✅

## 6) [Regularização](../trilha/06_regularizacao/README.md) — ✅ conta

* [ ] Sei a diferença entre L1 e L2
* [ ] Sei por que `C` pequeno é penalidade forte
* [ ] Sei ler *overfitting* e *underfitting* na curva
* [ ] `make conferir e=6` deu ✅

## 7) [Modelagem: três famílias](../trilha/07_modelos/README.md) — ✅ conta

* [ ] Sei em que cada família é forte
* [ ] Sei comparar modelos divisão a divisão
* [ ] Sei por que guardo um campeão **e** um desafiante
* [ ] `make conferir e=7` deu ✅

## 8) [Threshold](../trilha/08_threshold/README.md) — ✅ conta

* [ ] Sei por que 0,5 quase nunca é a resposta
* [ ] Sei o que cada critério pressupõe
* [ ] Sei o que é calibração e quando ela importa
* [ ] `make conferir e=8` deu ✅

## 9) [Prova final e registro](../trilha/09_registro/README.md) — ➕ extra (MLOps, opcional)

* [ ] Sei por que o teste só se abre uma vez
* [ ] Sei a diferença entre run, versão e alias
* [ ] Sei por que o threshold vai junto com a versão
* [ ] `make conferir e=9` deu ✅

## 10) [A API](../trilha/10_api/README.md) — ➕ extra (MLOps, opcional)

* [ ] Sei por que a API conhece um alias, e não um arquivo
* [ ] Sei o que é um contrato de entrada
* [ ] Promovi e fiz rollback sem mudar código
* [ ] `make conferir e=10` deu ✅

## 11) [Monitoramento e retreino](../trilha/11_monitoramento/README.md) — ➕ extra (MLOps, opcional)

* [ ] Sei o que dá para vigiar sem rótulo
* [ ] Sei por que PSI alto nem sempre é problema
* [ ] Sei por que uma semana não basta para trocar o modelo
* [ ] `make conferir e=11` deu ✅

## 12) [Regressão](../trilha/12_regressao/README.md) — ✅ conta

* [ ] Sei por que acurácia e AP não servem para um número
* [ ] Sei o que MAE, RMSE e R² respondem, e qual a unidade de cada um
* [ ] Sei por que o R² de "chutar a média" é 0
* [ ] Vi o run `regressao` no MLflow
* [ ] `make conferir e=12` deu ✅

## 13) [Agrupamento](../trilha/13_agrupamento/README.md) — ✅ conta

* [ ] Sei o que é aprendizado não supervisionado
* [ ] Sei por que escalar antes do KMeans
* [ ] Sei o que a silhueta mede e por que não basta olhar só ela
* [ ] Sei por que o número do grupo só ganha sentido no perfil médio
* [ ] `make conferir e=13` deu ✅

## 14) [Erro por grupo](../trilha/14_erro_por_grupo/README.md) — ✅ conta

* [ ] Sei por que uma média de erro pode esconder um grupo mal atendido
* [ ] Sei por que grupos pequenos ficam de fora da conta
* [ ] Sei o que fazer quando um grupo erra muito mais que a média
* [ ] `make conferir e=14` deu ✅

## 15) [Desafios](../desafios/desafios.md)

* [ ] As 11 etapas que contam (1 a 8 e 12 a 14) concluídas — as 9 a 11 (MLOps) são extra, opcionais
* [ ] Escolhi um nível e publiquei os entregáveis

## 16) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados do Júnior, do Pleno e do Sênior
* [ ] `make conferir c=j1`: **Chamado j1 resolvido**
* [ ] `make conferir c=j2`: resolvido
* [ ] `make conferir c=j3`: resolvido
* [ ] `make conferir c=p1`: resolvido
* [ ] `make conferir c=p2`: resolvido
* [ ] `make conferir c=p3`: resolvido
* [ ] `make conferir c=s1`: resolvido
* [ ] `make conferir c=s2`: resolvido
* [ ] `make conferir c=s3`: resolvido
