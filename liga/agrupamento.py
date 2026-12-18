# -*- coding: utf-8 -*-
"""
Etapa 13 - Agrupamento: achar grupos de pedidos parecidos SEM rotulo.

    X = dados_agrupamento()
    pipe = montar_agrupamento(k=4)
    medidas, rotulos = avaliar_agrupamento(pipe, X)
    medidas["silhueta"]          # quao separados e coesos ficaram os grupos

Nao ha resposta certa para comparar: o KMeans so junta quem esta perto no
espaco das colunas. Por isso a escala vem ANTES (como na etapa 5), senao a
coluna de maior numero manda sozinha na distancia.
"""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from liga.dados import dados

# o perfil do pedido e do cliente (sem o rotulo, sem texto): e o que o KMeans compara
COLUNAS = ["valor_total", "qtd_itens", "qtd_categorias", "peso_kg", "qtd_pedidos_total",
           "qtd_pedidos_30d", "valor_medio_pedido", "dias_de_cadastro", "dias_desde_ultimo_pedido"]


def dados_agrupamento():
    """So as colunas numericas do perfil, do TREINO (agrupar nao usa rotulo)."""
    X, _ = dados()
    return X[COLUNAS].reset_index(drop=True)


def montar_agrupamento(k=4):
    """Imputacao + escala + KMeans com k grupos. A semente e fixa: o resultado se repete."""
    return make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                         KMeans(n_clusters=k, n_init=10, random_state=0))


def avaliar_agrupamento(pipeline, X):
    """
    Treina o agrupamento e mede:

      silhueta     de -1 a 1: perto de 1, grupos coesos e separados; perto de 0,
                   sobrepostos. E calculada no MESMO espaco (ja escalado) em que
                   o KMeans mediu distancia.
      maior_grupo  a fracao de pedidos no maior grupo (perto de 1 = um grupo so
                   engole quase tudo, o agrupamento diz pouco)
      n_grupos     quantos grupos (o k escolhido)

    Devolve (medidas, rotulos).
    """
    rotulos = pipeline.fit_predict(X)
    espaco = pipeline[:-1].transform(X)
    _, contagem = np.unique(rotulos, return_counts=True)
    medidas = {"silhueta": float(silhouette_score(espaco, rotulos)),
               "maior_grupo": float(contagem.max() / len(rotulos)),
               "n_grupos": int(len(contagem))}
    return medidas, rotulos
