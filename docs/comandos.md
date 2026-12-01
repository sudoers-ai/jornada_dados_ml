# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

| `make` | O que está por trás | Para quê |
|---|---|---|
| `make ajuda` | — | lista tudo |
| `make verificar` | `bash scripts/verificar.sh` | Docker, portas e memória, antes de subir |
| `make subir` | `docker compose build mlflow`, `docker compose up -d` e `carga/carregar.sh` | sobe tudo; carrega na primeira vez |
| `make status` | `bash scripts/status.sh` | containers e placar |
| `make enderecos` | — | os endereços do navegador |
| `make conferir e=3` | `python -m liga.conferir 3` (no container `jupyter`) | a prova da etapa |
| `make progresso` | `python -m liga.progresso` | o placar |
| `make gabarito e=3` | `python -m liga.gabarito 3` | executa o notebook da etapa por você |
| `make prever` | `curl -X POST .../predict` | manda `api/pedido_exemplo.json` para a API |
| `make psql` | `psql` no container `ml_postgres` | consultar o banco |
| `make logs s=api` | `docker compose logs -f api` | log de um serviço |
| `make recomecar` | `python -m liga.limpar` | apaga os **seus** runs e versões |
| `make carregar args=--limpar` | `carga/carregar.sh --limpar` | recarrega o banco do zero |
| `make derruba` | `docker compose down` | para tudo, **mantendo** o trabalho |
| `make limpar` | `bash scripts/limpar.sh` (`docker compose down -v`) | mostra o que vai apagar, pede `APAGAR` e **apaga** banco e MLflow |
| `make consertar` | `docker compose up -d --force-recreate` | recria containers, sem apagar dados |
| `make diagnostico` | `bash scripts/diagnostico.sh` | relatório para o instrutor |
| `make notebooks` | `scripts/gerar_notebooks.py` | manutenção: gera os `.ipynb` |
| `make testar-trilha` | `tests/testar_trilha.py` | manutenção: roda tudo (**apaga** os seus runs) |
| `make testar-docs` | `tests/conferir_docs.py` | manutenção: links e comandos |
