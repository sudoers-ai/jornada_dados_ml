# -*- coding: utf-8 -*-
"""
Chamado p1: a fila de revisao da semana (script da Marta, da Prevenção a Fraude).

Treina o campeao da trilha, da nota aos pedidos da semana (chamados.pedidos_semana)
e grava a fila em chamados.fila_semana. Rode:

    make rodar f=chamados/p1.py

A conferencia tambem chama treinar() e fila(modelo, pedidos) com outras semanas:
mantenha as duas funcoes.
"""
import pandas as pd

from liga.banco import motor, sql
from liga.dados import COLUNAS, arrumar, dados
from liga.pipeline import candidatos

CORTE = 0.178        # o threshold da etapa 8: com ele, a equipe revisava 10% dos pedidos


def treinar():
    """O campeao da trilha (random_forest), treinado com todo o treino."""
    X, y = dados()
    return candidatos()["random_forest"].fit(X, y)


def fila(modelo, pedidos):
    """Uma linha por pedido: a nota e se ele vai para a revisao."""
    nota = modelo.predict_proba(pedidos)[:, 1]
    return pd.DataFrame({"id_pedido": pedidos["id_pedido"].to_numpy(), "probabilidade": nota,
                         "revisar": nota >= CORTE})


if __name__ == "__main__":
    pedidos = arrumar(sql("SELECT * FROM chamados.pedidos_semana ORDER BY dt_venda, id_pedido")[COLUNAS])
    f = fila(treinar(), pedidos)
    f.to_sql("fila_semana", motor(), schema="chamados", if_exists="replace", index=False)
    print("%d pedidos na semana, %d na fila de revisão (%.0f%%). A equipe revisa 10%% dos pedidos."
          % (len(f), f["revisar"].sum(), 100 * f["revisar"].mean()))
