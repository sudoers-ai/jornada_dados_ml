# -*- coding: utf-8 -*-
"""
Chamado j1: a pontuacao dos pedidos do parceiro (script do Diego).

Treina o modelo com o treino, da nota aos pedidos de chamados.pedidos_parceiro
e grava em chamados.notas_parceiro. Rode:

    make rodar f=chamados/j1.py
"""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from liga.banco import motor, sql
from liga.dados import BOOLEANAS, CATEGORICAS, COLUNAS, NUMERICAS, arrumar, dados

X, y = dados()
modelo = make_pipeline(
    ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERICAS + BOOLEANAS),
        ("cat", make_pipeline(SimpleImputer(strategy="constant", fill_value="desconhecido"),
                              OneHotEncoder(sparse_output=False)), CATEGORICAS),
    ]),
    LogisticRegression(max_iter=2000),
)
modelo.fit(X, y)

pedidos = arrumar(sql("SELECT * FROM chamados.pedidos_parceiro ORDER BY id_pedido")[COLUNAS])
notas = modelo.predict_proba(pedidos)[:, 1]

pd.DataFrame({"id_pedido": pedidos["id_pedido"], "probabilidade": notas}).to_sql(
    "notas_parceiro", motor(), schema="chamados", if_exists="replace", index=False)
print("✅ %d pedidos pontuados em chamados.notas_parceiro" % len(pedidos))
