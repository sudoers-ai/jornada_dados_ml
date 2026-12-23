# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                             (roda tudo e confere)
    make testar-trilha args=--salvar               (grava os executados em saida/)
    make testar-trilha args=--gerar-referencia     (regrava liga/referencia.json)

Os notebooks originais NAO sao alterados. Antes, apaga o trabalho no MLflow
(experimento e modelo `antifraude`). Falha se uma celula der erro ou se uma
conferencia passar ANTES de o notebook da etapa rodar.

Como os notebooks vem, as etapas com «Sua vez» tem que REPROVAR depois de
rodar (as demais, passar). Quando a trilha preenchida esta no clone (so na
prova de quem mantem o curso), todas tem que passar.
"""
import os
import subprocess
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import C, F, R, V                                # noqa: E402
from liga.conferir import SUA_VEZ, conferiu                      # noqa: E402
from liga.etapas import ETAPAS, notebook                         # noqa: E402
from liga.limpar import limpar                                   # noqa: E402

try:
    from liga.gabarito import preencher                          # noqa: E402
except ImportError:                                              # o repositorio publico nao o tem
    preencher = None


def main():
    salvar, gerar = "--salvar" in sys.argv, "--gerar-referencia" in sys.argv
    if gerar and preencher is None:
        print("%s❌ a referencia so se regrava com a «Sua vez» preenchida%s" % (R, F))
        return 1
    limpar()
    for n, _, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa antes de o notebook rodar%s" % (R, n, F))
            return 1
        inicio = time.time()
        nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
        if preencher is not None:
            preencher(nb, n)
        try:
            ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
                nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
        except Exception as e:      # noqa: BLE001
            print("%s❌ %s: %s%s" % (R, notebook(n), str(e)[-1500:], F))
            return 1
        finally:
            if salvar:
                os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
                nbformat.write(nb, os.path.join(RAIZ, "saida", os.path.basename(notebook(n))))
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    if gerar:
        subprocess.check_call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
        return 0
    if preencher is not None:
        return 0 if conferiu(None, silencioso=False) else 1
    com_sua_vez = {e for e, _ in SUA_VEZ}
    erradas = [n for n, _, _ in ETAPAS if conferiu(n) != (n not in com_sua_vez)]
    for n, _, _ in ETAPAS:
        if n in erradas:
            conferiu(n, silencioso=False)
    if erradas:
        print("%s❌ com os notebooks como vem, o resultado esta trocado nas etapas %s%s" % (R, erradas, F))
        return 1
    print("%s✅ como os notebooks vem, as etapas %s reprovam e as demais passam%s" % (V, sorted(com_sua_vez), F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
