# -*- coding: utf-8 -*-
"""
A tabela de treino: ml.pedidos, 1 linha por pedido.

    X, y = dados()                  # so o TREINO
    X_teste, y_teste = dados_de_teste()   # so na etapa 9, uma unica vez

Por que o teste fica separado ate o fim? Porque toda decisao que voce toma
olhando um numero (qual imputacao, qual modelo, qual threshold) "ensina" um
pouco desse numero ao seu pipeline. Um conjunto que nunca foi olhado e a
unica medida honesta do que vai acontecer em producao.
"""
import numpy as np
import pandas as pd

from liga.banco import A, F, sql

ROTULO = "is_fraude"

# as colunas de ml.pedidos, por tipo (o contrato desta disciplina)
IDENTIFICACAO = ["id_pedido", "id_pessoa", "dt_venda"]
NUMERICAS = ["valor_total", "qtd_itens", "qtd_categorias", "peso_kg",
             "qtd_outras_contas_no_dispositivo", "dias_de_cadastro", "qtd_pedidos_total",
             "qtd_pedidos_30d", "valor_medio_pedido", "dias_desde_ultimo_pedido", "qtd_dispositivos"]
BOOLEANAS = ["is_fora_da_area", "is_uf_diferente_do_cadastro", "is_dispositivo_novo"]
CATEGORICAS = ["forma_pagamento", "categoria_principal", "uf_compra",
               "dispositivo_modelo", "dispositivo_sistema"]
ALTA_CARDINALIDADE = ["device_id", "geohash5"]
COLUNAS = IDENTIFICACAO + NUMERICAS + BOOLEANAS + CATEGORICAS + ALTA_CARDINALIDADE


def arrumar(df):
    """
    Deixa os tipos como o scikit-learn espera. A MESMA funcao e usada aqui,
    no treino, e na API, na hora de prever: e o que garante que o modelo
    recebe em producao exatamente o formato em que foi treinado.

      numeros   -> float (o banco devolve Decimal; o JSON devolve int ou None)
      booleanos -> 0.0 / 1.0
      textos    -> texto, com NaN no lugar de None (e o que os imputers procuram)
      dt_venda  -> data e hora
    """
    df = df.copy()
    for c in NUMERICAS + BOOLEANAS:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").astype(float)
    for c in CATEGORICAS + ALTA_CARDINALIDADE:
        if c in df.columns:
            df[c] = df[c].astype(object).where(df[c].notna(), np.nan)
    if "dt_venda" in df.columns:
        df["dt_venda"] = pd.to_datetime(df["dt_venda"])
    return df


def _particao(nome):
    df = sql("SELECT * FROM ml.pedidos WHERE particao = :p ORDER BY dt_venda, id_pedido", p=nome)
    if df.empty:
        raise RuntimeError("ml.pedidos está vazia. Rode no terminal: make carregar")
    y = df[ROTULO].astype(int).to_numpy()
    return arrumar(df[COLUNAS]).reset_index(drop=True), y


def dados():
    """X e y de TREINO, em ordem de data. E com isto que voce trabalha nas etapas 1 a 8."""
    return _particao("treino")


def dados_de_teste():
    """X e y de TESTE. Abra UMA vez, na etapa 9, com o modelo e o threshold ja decididos."""
    print("%s⚠️  Você está abrindo o conjunto de TESTE.%s Ele só vale como prova se nenhuma decisão"
          % (A, F))
    print("   (features, modelo, threshold) for tomada olhando para ele.")
    return _particao("teste")


def pedidos_novos():
    """Os pedidos da ultima semana (particao `sem_rotulo`): chegaram, e ninguem sabe se sao fraude."""
    df = sql("SELECT * FROM ml.pedidos WHERE particao = 'sem_rotulo' ORDER BY dt_venda, id_pedido")
    return arrumar(df[COLUNAS]).reset_index(drop=True)


def rotulos_que_chegaram(ids):
    """Etapa 11: dias depois, a equipe confirmou (ou nao) as fraudes. Vem direto do DW."""
    df = sql("SELECT id_pedido, bool_or(is_fraude)::int AS y FROM fato_pedidos GROUP BY 1").set_index("id_pedido")
    return df.loc[list(ids), "y"].to_numpy()
