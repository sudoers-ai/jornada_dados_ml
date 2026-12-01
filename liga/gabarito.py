# -*- coding: utf-8 -*-
"""
Roda o notebook de uma etapa do começo ao fim, sem abrir o JupyterLab:

    make gabarito e=4

O gabarito desta disciplina E o notebook: ele ja traz o codigo completo. O
que este comando faz e executa-lo por voce, para deixar o MLflow no estado
que a etapa seguinte espera. O arquivo do notebook NAO e alterado.
"""
import os
import sys
import time

import nbformat
from nbconvert.preprocessors import CellExecutionError, ExecutePreprocessor

from liga.banco import C, F, R, RAIZ, V
from liga.conferir import conferiu
from liga.etapas import ETAPAS, notebook


def aplicar(etapa, conferir_depois=True):
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("uso: make gabarito e=<número da etapa, de 1 a %d>" % len(ETAPAS))
        return False
    caminho = os.path.join(RAIZ, notebook(etapa))
    print("%sexecutando %s ...%s" % (C, notebook(etapa), F), flush=True)
    inicio = time.time()
    nb = nbformat.read(caminho, as_version=4)
    try:
        ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
            nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
    except CellExecutionError as e:
        print("%s❌ o notebook parou com erro:%s" % (R, F))
        print("\n".join(str(e).splitlines()[-12:]))
        return False
    print("%s✅ %s executado%s %s(%.0fs)%s" % (V, notebook(etapa), F, C, time.time() - inicio, F))
    return conferiu(etapa, silencioso=False) if conferir_depois else True


if __name__ == "__main__":
    raise SystemExit(0 if aplicar(sys.argv[1] if len(sys.argv) > 1 else "") else 1)
