# -*- coding: utf-8 -*-
"""
Chamado p3: as notas dos pedidos de julho e agosto (script da equipe antifraude).

Treina o campeao da trilha, calcula o threshold como na etapa 9 (10% das notas
fora da amostra), da nota aos pedidos de chamados.pedidos_p3 e grava em
chamados.notas_p3. Rode:

    make rodar f=chamados/p3.py
"""
import numpy as np
import pandas as pd
from sklearn.base import clone

from liga.banco import motor, sql
from liga.dados import COLUNAS, arrumar, dados
from liga.pipeline import candidatos
from liga.validacao import validar

X, y = dados()
campeao = candidatos()["random_forest"]
corte = float(np.nanquantile(validar(campeao, X, y, mostrar=False).oof, 0.90))
modelo = clone(campeao).fit(X, y)

tabela = sql("SELECT * FROM chamados.pedidos_p3 ORDER BY dt_venda, id_pedido")
pedidos = arrumar(tabela[COLUNAS])
fraude = tabela["is_fraude"].astype(int).to_numpy()          # os rotulos ja chegaram
nota = modelo.predict_proba(pedidos)[:, 1]
revisar = nota >= corte

pd.DataFrame({"id_pedido": pedidos["id_pedido"], "probabilidade": nota, "revisar": revisar}).to_sql(
    "notas_p3", motor(), schema="chamados", if_exists="replace", index=False)
print("%d pedidos | threshold %.3f | %.1f%% para revisão | %.0f%% das fraudes pegas | %.1f%% dos bons barrados"
      % (len(nota), corte, 100 * revisar.mean(), 100 * revisar[fraude == 1].mean(), 100 * revisar[fraude == 0].mean()))
