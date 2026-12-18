# -*- coding: utf-8 -*-
"""
Etapa 14 - Erro por grupo: uma media esconde o pior caso.

    tabela = erro_por_grupo(grupo, erro)
    tabela.iloc[0]                 # o grupo com o MAIOR erro medio

Uma unica media de erro pode estar boa so porque o grupo grande puxa o numero
para baixo. Quebrar o erro por grupo mostra para quem o modelo e pior - o
mesmo raciocinio vale para qualquer modelo, de regressao ou de classificacao.
"""
import numpy as np
import pandas as pd


def erro_por_grupo(grupo, erro, minimo=30):
    """
    O erro medio dentro de cada grupo, do maior para o menor.

      grupo   o rotulo do grupo de cada pedido (ex.: a categoria do item)
      erro    o erro daquele pedido (ex.: o erro absoluto da regressao, em reais)
      minimo  ignora grupos com menos de `minimo` pedidos: com poucos casos, uma
              media de erro balanca demais e nao da para confiar nela

    Devolve um DataFrame com colunas grupo, n (quantos pedidos) e mae (erro medio),
    ordenado do maior erro para o menor.
    """
    df = pd.DataFrame({"grupo": np.asarray(grupo), "erro": np.asarray(erro, dtype=float)})
    tabela = df.groupby("grupo").agg(n=("erro", "size"), mae=("erro", "mean")).reset_index()
    tabela = tabela[tabela["n"] >= minimo]
    return tabela.sort_values(["mae", "grupo"], ascending=[False, True]).reset_index(drop=True)
