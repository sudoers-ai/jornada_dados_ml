# -*- coding: utf-8 -*-
"""
Chamado s2: a validacao do retreino de segunda-feira.

Valida o campeao da trilha com as divisoes de divisoes(X) e grava o run
s2_validacao no MLflow, ao lado do numero da regua da trilha. Rode:

    make rodar f=chamados/s2.py

A conferencia chama divisoes(X): mantenha a funcao. Ela devolve uma lista de
pares (treino, validacao), com as posicoes das linhas de X, que vem em ordem de data.
"""
import numpy as np
from sklearn.base import clone
from sklearn.model_selection import TimeSeriesSplit

from liga.dados import dados
from liga.experimento import registrar_run
from liga.pipeline import candidatos
from liga.validacao import medir, validar


def divisoes(X):
    """As divisoes da validacao: o treino sempre antes do bloco de validacao."""
    return list(TimeSeriesSplit(n_splits=5).split(X))


def validar_com(modelo, X, y, partes):
    """A regua da trilha (liga/validacao.py), com as divisoes que voce passar."""
    nota = np.full(len(y), np.nan)
    for treino, valida in partes:
        nota[valida] = clone(modelo).fit(X.iloc[treino], y[treino]).predict_proba(X.iloc[valida])[:, 1]
    avaliados = ~np.isnan(nota)
    return medir(y[avaliados], nota[avaliados])


if __name__ == "__main__":
    X, y = dados()
    modelo = candidatos()["random_forest"]          # o campeao da trilha: o modelo fica este
    partes = divisoes(X)
    for n, (treino, valida) in enumerate(partes, 1):
        print("divisão %d: treino até %s, validação de %s a %s"
              % (n, X["dt_venda"].iloc[treino].max(), X["dt_venda"].iloc[valida].min(),
                 X["dt_venda"].iloc[valida].max()))
    antes = validar(modelo, X, y, mostrar=False).ap
    agora = validar_com(modelo, X, y, partes)["ap"]
    print("AP com estas divisões: %.3f | AP da régua da trilha: %.3f" % (agora, antes))
    registrar_run("s2_validacao", etapa="s2", metricas={"cv_ap": agora, "cv_ap_sem_intervalo": antes})
