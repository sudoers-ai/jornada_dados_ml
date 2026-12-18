# -*- coding: utf-8 -*-
"""
Chamado s1: o modelo novo do Diego ("precisao media de 0,99!").

Treina com chamados.pedidos_s1 (o treino da trilha com quatro colunas novas),
valida com a regua da trilha e grava o run s1_modelo no MLflow. Rode:

    make rodar f=chamados/s1.py

A conferencia chama montar_modelo() e treina com a tabela como ela e: mantenha
a funcao. E o modelo que escolhe as colunas que usa.
"""
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from liga.banco import sql
from liga.codificacao import TargetEncodingTemporal
from liga.dados import BOOLEANAS, CATEGORICAS, NUMERICAS, arrumar
from liga.experimento import registrar_run
from liga.features import FEATURES_CRIADAS, CriarFeatures
from liga.validacao import validar

# as colunas novas que o Diego trouxe do sistema de pedidos e da logistica
NOVAS_NUMERICAS = ["horas_ate_atualizacao", "dias_ate_entrega", "qtd_pedidos_aparelho_24h"]
NOVAS_CATEGORICAS = ["status_pedido"]


def carregar():
    """X e y da tabela do Diego (todas as colunas), em ordem de data, como o dados() da trilha."""
    df = sql("SELECT * FROM chamados.pedidos_s1 ORDER BY dt_venda, id_pedido")
    return arrumar(df.drop(columns=["is_fraude"])), df["is_fraude"].astype(int).to_numpy()


def montar_modelo():
    """O pipeline da trilha (o da etapa 5), com as colunas novas."""
    blocos = [
        ("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()),
         NUMERICAS + BOOLEANAS + FEATURES_CRIADAS + NOVAS_NUMERICAS),
        ("cat", make_pipeline(SimpleImputer(strategy="constant", fill_value="desconhecido"),
                              OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
         CATEGORICAS + NOVAS_CATEGORICAS),
        ("te", make_pipeline(TargetEncodingTemporal(), StandardScaler()), ["device_id"]),
    ]
    return Pipeline([("features", CriarFeatures()), ("preparo", ColumnTransformer(blocos)),
                     ("modelo", LogisticRegression(max_iter=2000))])


if __name__ == "__main__":
    X, y = carregar()
    r = validar(montar_modelo(), X, y, nome="modelo novo")
    registrar_run("s1_modelo", etapa="s1", resultado=r,
                  params={"novas": ", ".join(NOVAS_NUMERICAS + NOVAS_CATEGORICAS) or "nenhuma"})
