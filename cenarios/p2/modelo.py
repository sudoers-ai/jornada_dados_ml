# -*- coding: utf-8 -*-
"""
Chamado p2: o modelo novo do Rafael ("ganha 0,047 de AP!").

Treina o campeao e o desafiante com o passado, mede os dois nas ultimas
semanas do treino e grava os dois no MLflow, com a decisao. Rode:

    make rodar f=chamados/p2.py
"""
from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import average_precision_score

from liga.dados import dados
from liga.experimento import registrar_run
from liga.pipeline import candidatos, montar

X, y = dados()                                   # em ordem de data
corte = int(len(X) * 5 / 6)                      # treina com o passado, mede nas ultimas semanas

modelos = {                                      # os dois ficam estes: a pergunta e se a troca vale
    "p2_campeao": candidatos()["random_forest"],
    "p2_desafiante": montar(ExtraTreesClassifier(n_estimators=300, min_samples_leaf=3, random_state=0,
                                                 n_jobs=-1), escala=None),
}
ap = {}
for nome, modelo in modelos.items():
    modelo.fit(X.iloc[:corte], y[:corte])
    ap[nome] = average_precision_score(y[corte:], modelo.predict_proba(X.iloc[corte:])[:, 1])

ganho = ap["p2_desafiante"] - ap["p2_campeao"]
decisao = "trocar" if ganho > 0 else "manter"
print("campeão %.3f | desafiante %.3f | ganho %+.3f de AP -> %s" % (ap["p2_campeao"], ap["p2_desafiante"], ganho, decisao))

registrar_run("p2_campeao", etapa="p2", metricas={"ap": ap["p2_campeao"]})
registrar_run("p2_desafiante", etapa="p2", metricas={"ap": ap["p2_desafiante"]}, tags={"decisao": decisao})
