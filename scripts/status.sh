#!/usr/bin/env bash
# Onde eu parei? Mostra os containers e o placar da trilha.
set -uo pipefail
docker compose ps -a --format 'table {{.Name}}\t{{.Service}}\t{{.Status}}'
if [ "$(docker inspect -f '{{.State.Health.Status}}' ml_jupyter 2>/dev/null)" = "healthy" ]; then
  docker compose exec -T jupyter python -W ignore::RuntimeWarning -m liga.progresso
else
  echo; echo "  Os containers não estão prontos. Rode: make subir"; echo
fi
