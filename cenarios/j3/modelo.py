# -*- coding: utf-8 -*-
"""
Chamado j3: o treino que cada vez da um numero.

Rode duas vezes e compare:
    make rodar f=chamados/j3.py
"""
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score
from sklearn.model_selection import train_test_split

from liga.dados import dados
from liga.pipeline import montar


def treinar():
    """Treina o modelo e devolve a precisao media (AP) na validacao."""
    X, y = dados()
    X_treino, X_valid, y_treino, y_valid = train_test_split(X, y, test_size=0.3, stratify=y)
    modelo = montar(RandomForestClassifier(n_estimators=100, min_samples_leaf=3, n_jobs=-1), escala=None)
    modelo.fit(X_treino, y_treino)
    return average_precision_score(y_valid, modelo.predict_proba(X_valid)[:, 1])


if __name__ == "__main__":
    print("AP na validação: %.4f" % treinar())
