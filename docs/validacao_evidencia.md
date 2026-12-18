# 🔎 Guia de validação por evidências

> ⬅️ [README principal](../README.md)

"Rodou sem erro" não é evidência. Evidência é um **resultado que você consegue mostrar** e que só
existe se a etapa deu certo.

| Etapa | Comando de prova | Evidência de sucesso |
|---|---|---|
| 0 | `make status` | 4 containers `healthy` |
| 1 | `make conferir e=1` | dois runs no MLflow; AP do primeiro modelo 0,439 |
| 2 | `make conferir e=2` | AP 0,502 com 'desconhecido' e indicador |
| 3 | `make conferir e=3` | AP 0,526 com as oito features |
| 4 | `make conferir e=4` | TE ingênuo 0,359 contra temporal 0,522 |
| 5 | `make conferir e=5` | padronização 0,522, normalização 0,549 com `C=1` |
| 6 | `make conferir e=6` | L1, `C=0.3`, AP 0,573 |
| 7 | `make conferir e=7` | random forest 0,617 |
| 8 | `make conferir e=8` | threshold 0,178 |
| 9 ➕ extra | `make conferir e=9` | duas versões com alias e threshold; AP no teste 0,757 |
| 10 ➕ extra | `make conferir e=10` | a nota da API igual à do modelo carregado do registry, e o run `api` |
| 11 ➕ extra | `make conferir e=11` | run `monitoramento` e versão `@candidato` |
| 12 | `make conferir e=12` | run `regressao`; R² 0,555 |
| 13 | `make conferir e=13` | run `agrupamento` com k=4; silhueta 0,142 |
| 14 | `make conferir e=14` | run `erro_por_grupo`; razão 1,103 |
| fim | `make progresso` | `11 de 11 que contam` |

## O que guardar

* Um print do experimento **antifraude** no MLflow, com a comparação dos três modelos (etapa 7).
* O gráfico **previsto × real** da regressão (etapa 12).
* O **perfil médio dos grupos** do agrupamento (etapa 13).
* A **tabela de erro por categoria** (etapa 14).
* Um print de **Models → antifraude**, com os aliases (etapa 9, ➕ extra).
* A resposta do `make prever` (etapa 10, ➕ extra).
* A tabela de PSI, com a sua leitura: esperado, acaso ou real (etapa 11, ➕ extra).
