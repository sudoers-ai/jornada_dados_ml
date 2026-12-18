# -*- coding: utf-8 -*-
"""
Etapa 12 - Regressao: prever um NUMERO (o valor do pedido), e nao um sim/nao.

    X, y = dados_regressao()                 # entradas e o valor, so do TREINO
    r = validar_regressao(montar_regressao(), X, y)
    r.r2, r.mae, r.rmse                      # a regua da regressao, fora da amostra
    r.oof                                    # o valor previsto para cada pedido

A validacao e a MESMA da etapa 1 (temporal, TimeSeriesSplit): treina com o
passado, mede no bloco seguinte. O que muda e o alvo (um numero) e a regua.
"""
from dataclasses import dataclass

import numpy as np
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import TimeSeriesSplit
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from liga.dados import dados

ALVO = "valor_total"       # o que a regressao preve: o valor do pedido, em reais
# so entra o que se sabe ANTES de fechar a conta (nada derivado do proprio valor)
ENTRADAS_NUM = ["qtd_itens", "qtd_categorias", "peso_kg", "valor_medio_pedido"]
ENTRADAS_CAT = ["categoria_principal", "forma_pagamento", "uf_compra"]
DIVISOES = 5


def dados_regressao():
    """X (entradas, em ordem de data) e y (o valor do pedido, em reais), so do TREINO."""
    X, _ = dados()
    y = X[ALVO].astype(float).to_numpy()
    Xr = X[["dt_venda"] + ENTRADAS_NUM + ENTRADAS_CAT].reset_index(drop=True)
    return Xr, y


def montar_regressao(modelo=None):
    """
    O pipeline da regressao: imputacao + escala nas numericas, 'desconhecido' +
    OHE nas categoricas, e por fim o modelo (padrao: LinearRegression).
    """
    modelo = LinearRegression() if modelo is None else modelo
    preparo = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ENTRADAS_NUM),
        ("cat", make_pipeline(SimpleImputer(strategy="constant", fill_value="desconhecido"),
                              OneHotEncoder(handle_unknown="ignore", sparse_output=False)), ENTRADAS_CAT),
    ])
    return Pipeline([("preparo", preparo), ("modelo", modelo)])


def medir_regressao(y, p):
    """
    A regua da regressao, a partir do valor real `y` e do previsto `p`:

      reg_mae   erro medio em reais (quanto, em media, a previsao erra)
      reg_rmse  como o MAE, mas pesa mais os erros grandes (raiz do erro quadratico)
      reg_r2    quanto da variacao do valor o modelo explica (1 = perfeito,
                0 = nao explica nada, so chutar a media daria o mesmo)
    """
    y = np.asarray(y, dtype=float)
    p = np.asarray(p, dtype=float)
    return {"reg_rmse": float(np.sqrt(mean_squared_error(y, p))),
            "reg_mae": float(mean_absolute_error(y, p)),
            "reg_r2": float(r2_score(y, p))}


@dataclass
class ResultadoRegressao:
    rmse: float
    mae: float
    r2: float
    oof: np.ndarray = None       # o valor previsto fora da amostra; NaN no primeiro bloco
    y: np.ndarray = None

    def metricas(self):
        """O dicionario que vai para o MLflow (o R2 primeiro: e a medida principal)."""
        return {"reg_r2": self.r2, "reg_mae": self.mae, "reg_rmse": self.rmse}

    def __repr__(self):
        return "R2 %.3f | MAE R$ %.2f | RMSE R$ %.2f" % (self.r2, self.mae, self.rmse)


def validar_regressao(pipeline, X, y, divisoes=DIVISOES, mostrar=True, nome=None):
    """Validacao cruzada temporal de um regressor. Devolve um ResultadoRegressao."""
    y = np.asarray(y, dtype=float)
    oof = np.full(len(y), np.nan)
    for treino, valida in TimeSeriesSplit(n_splits=divisoes).split(X):
        m = clone(pipeline).fit(X.iloc[treino], y[treino])
        oof[valida] = m.predict(X.iloc[valida])
    aval = ~np.isnan(oof)
    d = medir_regressao(y[aval], oof[aval])
    r = ResultadoRegressao(rmse=d["reg_rmse"], mae=d["reg_mae"], r2=d["reg_r2"], oof=oof, y=y)
    if mostrar:
        print("%s%s" % ((nome + ": ") if nome else "", r))
    return r
