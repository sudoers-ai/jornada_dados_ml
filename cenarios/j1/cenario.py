# -*- coding: utf-8 -*-
"""j1: os pedidos do parceiro chegam com uma forma de pagamento que o modelo nunca viu."""
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from liga.banco import executar, sql, valor
from liga.cenarios import Recusa
from liga.dados import BOOLEANAS, CATEGORICAS, COLUNAS, NUMERICAS, arrumar, dados

NOVA = "pix_parcelado"
SEMANA = "SELECT %s FROM ml.pedidos WHERE particao = 'sem_rotulo'" % ", ".join(COLUNAS)


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'sem_rotulo'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados;"
             "DROP TABLE IF EXISTS chamados.pedidos_parceiro, chamados.notas_parceiro;"
             "CREATE TABLE chamados.pedidos_parceiro AS " + SEMANA + ";"
             "UPDATE chamados.pedidos_parceiro SET forma_pagamento = '" + NOVA + "' WHERE mod(id_pedido, 10) = 0;",
             mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS chamados.pedidos_parceiro, chamados.notas_parceiro;", mostrar=False)


def referencia():
    """O script do Diego, com o codificador que aguenta categoria nova."""
    return make_pipeline(
        ColumnTransformer([
            ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERICAS + BOOLEANAS),
            ("cat", make_pipeline(SimpleImputer(strategy="constant", fill_value="desconhecido"),
                                  OneHotEncoder(handle_unknown="ignore", sparse_output=False)), CATEGORICAS),
        ]),
        LogisticRegression(max_iter=2000),
    )


def conferir(aberto_em):
    r = []
    if valor("SELECT to_regclass('chamados.pedidos_parceiro') IS NULL"):
        raise Recusa("a tabela chamados.pedidos_parceiro sumiu: abra o chamado de novo (make cenario c=j1)")
    pedidos = arrumar(sql("SELECT * FROM chamados.pedidos_parceiro ORDER BY id_pedido")[COLUNAS])
    total = valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'sem_rotulo'")
    esperado = valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'sem_rotulo' AND mod(id_pedido, 10) = 0")
    novos = int((pedidos["forma_pagamento"] == NOVA).sum())
    if len(pedidos) != total or novos != esperado:
        r.append((False, "os pedidos do parceiro mudaram (%d pedidos, %d com %s): eles chegam assim, "
                         "e é o modelo que precisa aguentar" % (len(pedidos), novos, NOVA)))
    else:
        r.append((True, "os %d pedidos do parceiro continuam como chegaram (%d com %s)" % (total, novos, NOVA)))

    if valor("SELECT to_regclass('chamados.notas_parceiro') IS NULL"):
        r.append((False, "ainda não existe chamados.notas_parceiro: rode o script (make rodar f=chamados/j1.py)"))
        return r
    notas = sql("SELECT * FROM chamados.notas_parceiro")
    if not {"id_pedido", "probabilidade"} <= set(notas.columns):
        r.append((False, "chamados.notas_parceiro precisa das colunas id_pedido e probabilidade"))
        return r
    notas = notas.dropna().drop_duplicates("id_pedido").set_index("id_pedido")["probabilidade"].astype(float)
    sem = [i for i in pedidos["id_pedido"] if i not in notas.index]
    fora = int(((notas < 0) | (notas > 1)).sum())
    if sem:
        r.append((False, "%d dos %d pedidos do parceiro estão sem nota" % (len(sem), len(pedidos))))
    elif fora:
        r.append((False, "%d nota(s) fora de 0 a 1: a nota é uma probabilidade" % fora))
    else:
        r.append((True, "todos os %d pedidos têm nota, inclusive os %d com %s" % (len(pedidos), novos, NOVA)))

    X, y = dados()
    conhecidos = np.ones(len(pedidos), dtype=bool)
    for c in CATEGORICAS:
        vistos = set(X[c].fillna("desconhecido"))
        conhecidos &= pedidos[c].fillna("desconhecido").isin(vistos).to_numpy()
    certo = referencia().fit(X, y).predict_proba(pedidos[conhecidos])[:, 1]
    do_aluno = notas.reindex(pedidos.loc[conhecidos, "id_pedido"]).to_numpy()
    mudou = int((~np.isclose(do_aluno, certo, atol=1e-6)).sum())
    if mudou:
        r.append((False, "%d dos %d pedidos que já funcionavam mudaram de nota: o modelo precisa continuar o "
                         "mesmo (as mesmas colunas, o mesmo treino)" % (mudou, int(conhecidos.sum()))))
    else:
        r.append((True, "as notas dos %d pedidos que já funcionavam continuam as mesmas" % int(conhecidos.sum())))
    return r
