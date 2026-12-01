# -*- coding: utf-8 -*-
"""Apaga o SEU trabalho no MLflow (experimento e modelo antifraude):  make recomecar"""
from mlflow.exceptions import MlflowException

from liga.banco import F, V
from liga.conferir import _cliente
from liga.experimento import EXPERIMENTO, MODELO


def limpar():
    c = _cliente()
    try:
        c.delete_registered_model(MODELO)
    except MlflowException:
        pass
    exp = c.get_experiment_by_name(EXPERIMENTO)
    if exp is not None:
        token = None
        while True:
            runs = c.search_runs([exp.experiment_id], max_results=500, page_token=token)
            for r in runs:
                c.delete_run(r.info.run_id)
            token = runs.token
            if not token:
                break
    print("%s✅ MLflow limpo:%s sem runs e sem versões de '%s'" % (V, F, MODELO))


if __name__ == "__main__":
    limpar()
