# -*- coding: utf-8 -*-
"""j3: o treino sorteia sem semente; dois treinos tem que dar o mesmo resultado."""
import os
import re
import subprocess
import sys

from liga.banco import RAIZ, valor
from liga.cenarios import Recusa

ARQUIVO = os.path.join("chamados", "j3.py")
TREINO = ("import runpy, warnings; warnings.simplefilter('ignore'); "
          "print('AP=%r' % runpy.run_path(" + repr(ARQUIVO) + ")['treinar']())")


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'treino'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")


def desfazer():
    pass                                            # o arquivo do aluno fica


def _treino():
    p = subprocess.run([sys.executable, "-c", TREINO], cwd=RAIZ, capture_output=True, text=True, timeout=900)
    achou = re.search(r"AP=([0-9.eE+-]+)", p.stdout)
    if p.returncode != 0 or not achou:
        erro = (p.stderr.strip().splitlines() or ["sem saída"])[-1]
        raise Recusa("o chamados/j3.py deu erro (%s). Rode: make rodar f=chamados/j3.py" % erro[:160])
    return float(achou.group(1))


def _f(v):
    return ("%.4f" % v).replace(".", ",")


def conferir(aberto_em):
    if not os.path.isfile(os.path.join(RAIZ, ARQUIVO)):
        raise Recusa("o chamados/j3.py sumiu: abra o chamado de novo (make cenario c=j3)")
    a, b = _treino(), _treino()
    r = []
    if a == b:
        r.append((True, "dois treinos, o mesmo resultado: AP = %s" % _f(a)))
    else:
        r.append((False, "dois treinos deram %s e %s: ainda há sorteio sem semente (na divisão ou no modelo)"
                         % (_f(a), _f(b))))
    if not 0.05 < a < 0.99:
        r.append((False, "AP = %s não parece um treino de verdade: não troque o modelo nem os dados" % _f(a)))
    return r
