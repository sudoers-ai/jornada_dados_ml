# ==========================================================================
# Liga Sudoers - Machine Learning - atalhos
#
#   make ajuda      lista tudo
#
# Todo `make` corresponde a comandos `docker` (veja docs/comandos.md).
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python -W ignore::RuntimeWarning

# os containers rodam com o seu usuario (os notebooks salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
# as portas escolhidas no .env valem tambem para o verificar e para as mensagens
-include .env
export PORTA_POSTGRES PORTA_JUPYTER PORTA_MLFLOW PORTA_API

# ---- familia de imagens e momento dos dados (peca comum: liga.mk) ----
# O core dos dados e o MOMENTO v1-padrao-2026-09, reproduzido pelo gerador
# canonico (md5 c3dfeabc, identico ao momento) em carga/carregar.sh; as
# extensoes (extensao_modelagem, ruido_ds) rodam sobre ele. Por isso
# restaurar-momento recarrega essa carga gerativa e conferir-momento confere
# as contagens-ancora do momento no transacional.
LIGA_SERVICO_BANCO := postgres
LIGA_SERVICO_DADOS := liga-dados
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := liga_sudoers_dw
LIGA_CMD_MOMENTO   := $(NO_JUPYTER) sh -c 'ls -1 /momento 2>/dev/null | head -1'
LIGA_CMD_CONFERIR  := $(NO_JUPYTER) psql -v ON_ERROR_STOP=1 -tAqX -U sudoers -d liga_sudoers -c "SELECT 1/(CASE WHEN (SELECT count(*) FROM pessoas)=500 AND (SELECT count(*) FROM produtos)=200 AND (SELECT count(*) FROM pedidos)=5000 AND (SELECT count(*) FROM itens_pedidos)=14976 THEN 1 ELSE 0 END)" >/dev/null
include liga.mk

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        enderecos psql conferir progresso gabarito recomecar prever notebooks testar-trilha testar-docs \
        cenario dica cenarios rodar testar-cenarios \
        instalar testar-sem-solucao testar-com-solucao restaurar-momento

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Machine Learning"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso ## sobe tudo e carrega os dados na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@$(MAKE) --no-print-directory enderecos
	@echo "  Continue em trilha/01_o_problema_e_a_regua/README.md"
	@echo ""

carregar:    ## carrega os dados (args=--limpar apaga os dados e carrega de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os containers e o seu placar
	@bash scripts/status.sh

enderecos:   ## mostra os enderecos para abrir no navegador
	@echo ""
	@echo "  JupyterLab   http://localhost:$${PORTA_JUPYTER:-8898}"
	@echo "  MLflow       http://localhost:$${PORTA_MLFLOW:-5050}"
	@echo "  API          http://localhost:$${PORTA_API:-8100}/docs"
	@echo ""

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o banco e o MLflow (os notebooks continuam)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=api)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

psql:        ## abre o psql no Data Warehouse (saia com \q)
	@docker exec -i $$([ -t 0 ] && echo -t) ml_postgres psql -U sudoers -d liga_sudoers_dw

# ---------------------------------------------------------------- provas
conferir:    ## confere uma etapa (make conferir e=3), todas (make conferir) ou um chamado (make conferir c=j1)
	@bash scripts/esperar.sh
	@if [ -n "$(c)" ]; then $(PY) -m liga.cenarios conferir "$(c)"; else $(PY) -m liga.conferir $(e); fi

progresso:   ## o seu placar na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

gabarito:    ## executa por voce o notebook de uma etapa (make gabarito e=4)
	@test -n "$(e)" || (echo "uso: make gabarito e=<numero da etapa>" && exit 1)
	@$(PY) -m liga.gabarito $(e)

recomecar:   ## apaga o SEU trabalho no MLflow para refazer a trilha do zero
	@$(PY) -m liga.limpar
	@curl -s -X POST http://localhost:$${PORTA_API:-8100}/recarregar >/dev/null || true

prever:      ## manda um pedido de exemplo para a API (etapa 10)
	@curl -s -X POST http://localhost:$${PORTA_API:-8100}/predict \
	  -H 'Content-Type: application/json' -d @api/pedido_exemplo.json; echo

# -------------------------------------------------------------- manutencao
notebooks:   ## (manutencao) gera notebooks/*.ipynb a partir de scripts/notebooks/*.txt
	@$(NO_JUPYTER) python scripts/gerar_notebooks.py

testar-trilha: ## (manutencao) executa todos os notebooks, em ordem, e confere
	@$(PY) tests/testar_trilha.py $(args)

testar-docs: ## (prova) coerencia dos .md, notebooks e a sentinela da familia
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

rodar:       ## roda um arquivo .py no container, como no notebook (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -c "import runpy, sys; sys.argv = ['$(f)']; runpy.run_path('$(f)', run_name='__main__')"

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python -W ignore tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# ------------------------------------------------- provas publicas (sem solucao)
testar-sem-solucao: ## (prova) a trilha e os chamados reprovam sem nada feito + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga o seu trabalho no MLflow: as runs do experimento e as versões"; \
	  echo "  do modelo antifraude."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@$(PY) tests/testar_trilha.py
	@$(NO_JUPYTER) python -W ignore tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova, repo privado) SOLUCOES=pasta: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=caminho/da/pasta" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@$(PY) tests/testar_trilha.py
	@rm -rf saida/solucoes && mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python -W ignore tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# ---- restaurar-momento do ml: carga GERATIVA (= momento por md5) ----
# Sobrescreve o alvo generico do liga.mk: aqui o banco nao vem de uma imagem
# de dados, e sim do gerador canonico (identico ao momento por md5) + extensoes.
restaurar-momento:
	@if [ "$(SIM)" != "1" ]; then \
	  echo "  Isto APAGA o banco e recarrega o momento $(MOMENTO)."; \
	  printf "  Para confirmar, digite SIM: "; read r; \
	  [ "$$r" = "SIM" ] || { echo "  Cancelado."; exit 1; }; \
	fi
	@$(DC) up -d
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh --limpar
	@echo "  Momento $(MOMENTO) recarregado (carga do gerador canonico)."
