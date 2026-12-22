# -*- coding: utf-8 -*-
"""
Chamado j2: o modelo do estagiario ("acerta 96%!").

Rode:
    make rodar f=chamados/j2.py
"""
from sklearn.linear_model import LogisticRegression

from liga.dados import dados
from liga.experimento import registrar_run
from liga.pipeline import montar

X, y = dados()
modelo = montar(LogisticRegression(max_iter=2000))     # o modelo fica este: a pergunta e se ELE e bom

modelo.fit(X, y)
acuracia = float((modelo.predict(X) == y).mean())
print("Acurácia: %.1f%%" % (100 * acuracia))

registrar_run("j2_modelo", etapa="j2", metricas={"acuracia": acuracia})
