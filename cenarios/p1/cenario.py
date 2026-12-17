# -*- coding: utf-8 -*-
"""p1: a fila de revisao triplicou; o corte fixo nao acompanha as notas da semana da promocao."""
import math
import os
import runpy

import numpy as np

from liga.banco import RAIZ, executar, sql, valor
from liga.cenarios import Recusa
from liga.dados import COLUNAS, arrumar, dados, rotulos_que_chegaram
from liga.pipeline import candidatos

ARQUIVO = os.path.join(RAIZ, "chamados", "p1.py")
CAPACIDADE = 0.10                  # a equipe revisa 10% dos pedidos
SEMANA = "SELECT %s FROM ml.pedidos WHERE particao = 'sem_rotulo'" % ", ".join(COLUNAS)
# a promocao que ninguem avisou: o valor dobra, e os pedidos de id par passam para o credito
PROMOCAO = ("UPDATE chamados.pedidos_semana SET valor_total = valor_total * 2;"
            "UPDATE chamados.pedidos_semana SET forma_pagamento = 'cartao_credito' WHERE mod(id_pedido, 2) = 0;")
OUTRO_ID = 10_000_000              # os lotes da conferencia vem com outro id: a fila decide pela nota


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'sem_rotulo'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    executar("CREATE SCHEMA IF NOT EXISTS chamados;"
             "DROP TABLE IF EXISTS chamados.pedidos_semana, chamados.fila_semana;"
             "CREATE TABLE chamados.pedidos_semana AS " + SEMANA + ";" + PROMOCAO, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS chamados.pedidos_semana, chamados.fila_semana;", mostrar=False)


def _f(v, casas=0):
    return ("%%.%df" % casas % v).replace(".", ",")


def _lotes():
    """Duas semanas que o aluno nao viu: uma sem novidade e uma com outra promocao."""
    teste = sql("SELECT * FROM ml.pedidos WHERE particao = 'teste' ORDER BY dt_venda, id_pedido")
    y = teste["is_fraude"].astype(int).to_numpy()
    normal = arrumar(teste[COLUNAS])
    outra = normal.copy()
    outra["valor_total"] = outra["valor_total"] * 3
    outra.loc[outra["id_pedido"] % 3 == 0, "forma_pagamento"] = "cartao_credito"
    for lote in (normal, outra):
        lote["id_pedido"] = lote["id_pedido"] + OUTRO_ID
    return [("outro lote (como os de sempre)", normal, y), ("outro lote (com outra novidade)", outra, y)]


def _medir(nome, fila, pedidos, y, certas):
    """Confere uma fila contra a capacidade e as fraudes que a equipe conseguiria pegar."""
    if not {"id_pedido", "probabilidade", "revisar"} <= set(fila.columns):
        return [(False, "%s: a fila precisa das colunas id_pedido, probabilidade e revisar" % nome)]
    f = fila.drop_duplicates("id_pedido").set_index("id_pedido").reindex(pedidos["id_pedido"].to_numpy())
    if f["revisar"].isna().any() or f["probabilidade"].isna().any():
        return [(False, "%s: %d pedido(s) ficaram fora da fila" % (nome, int(f["revisar"].isna().sum())))]
    notas = f["probabilidade"].astype(float).to_numpy()
    revisar = f["revisar"].astype(bool).to_numpy()
    if not np.allclose(notas, certas, atol=1e-6):
        return [(False, "%s: as notas não são as do campeão. Não troque o modelo nem mexa nos pedidos: "
                        "o problema não está neles" % nome)]
    n = len(notas)
    vagas = int(round(CAPACIDADE * n))
    limite = math.ceil(CAPACIDADE * n) + 1
    possivel = int(y[np.argsort(-certas, kind="stable")[:vagas]].sum())
    minimo = possivel - max(1, int(round(0.15 * possivel)))
    pegas, na_fila = int(y[revisar].sum()), int(revisar.sum())
    if na_fila > limite:
        return [(False, "%s: %d de %d pedidos na fila (%s%%), e a equipe revisa %d"
                        % (nome, na_fila, n, _f(100.0 * na_fila / n), vagas))]
    if pegas < minimo:
        return [(False, "%s: a fila cabe na equipe (%d pedidos), mas pega só %d das %d fraudes; com essa "
                        "equipe e essas notas, dá para pegar %d" % (nome, na_fila, pegas, int(y.sum()), possivel))]
    return [(True, "%s: %d de %d pedidos na fila (a equipe revisa %d), %d das %d fraudes pegas"
                   % (nome, na_fila, n, vagas, pegas, int(y.sum())))]


def conferir(aberto_em):
    if valor("SELECT to_regclass('chamados.pedidos_semana') IS NULL"):
        raise Recusa("a tabela chamados.pedidos_semana sumiu: abra o chamado de novo (make cenario c=p1)")
    if not os.path.isfile(ARQUIVO):
        raise Recusa("o chamados/p1.py sumiu: abra o chamado de novo (make cenario c=p1)")
    r = []
    feito = valor("SELECT count(*) || '/' || round(sum(valor_total), 2) || '/' || "
                  "count(*) FILTER (WHERE forma_pagamento = 'cartao_credito') FROM chamados.pedidos_semana")
    certo = valor("SELECT count(*) || '/' || round(sum(valor_total * 2), 2) || '/' || count(*) FILTER "
                  "(WHERE forma_pagamento = 'cartao_credito' OR mod(id_pedido, 2) = 0) FROM ml.pedidos "
                  "WHERE particao = 'sem_rotulo'")
    if feito != certo:
        return [(False, "os pedidos da semana mudaram: eles chegam assim. Abra o chamado de novo "
                        "(make cenario c=p1) e conserte o script, e não os pedidos")]

    X, y = dados()
    campeao = candidatos()["random_forest"].fit(X, y)
    semana = arrumar(sql("SELECT * FROM chamados.pedidos_semana ORDER BY dt_venda, id_pedido")[COLUNAS])
    if valor("SELECT to_regclass('chamados.fila_semana') IS NULL"):
        return [(False, "ainda não existe chamados.fila_semana: rode o script (make rodar f=chamados/p1.py)")]
    fila = sql("SELECT * FROM chamados.fila_semana")
    r += _medir("a semana do chamado", fila, semana, rotulos_que_chegaram(semana["id_pedido"]),
                campeao.predict_proba(semana)[:, 1])

    try:
        aluno = runpy.run_path(ARQUIVO)
    except Exception as erro:                       # noqa: BLE001
        raise Recusa("o chamados/p1.py deu erro (%s). Rode: make rodar f=chamados/p1.py"
                     % (str(erro).strip().splitlines() or [repr(erro)])[-1][:160]) from None
    if not callable(aluno.get("treinar")) or not callable(aluno.get("fila")):
        r.append((False, "o chamados/p1.py precisa das funções treinar() e fila(modelo, pedidos): "
                         "a conferência chama as duas com outras semanas"))
        return r
    try:
        modelo = aluno["treinar"]()
        for nome, pedidos, y_lote in _lotes():
            r += _medir(nome, aluno["fila"](modelo, pedidos.copy()), pedidos, y_lote,
                        campeao.predict_proba(pedidos)[:, 1])
    except Exception as erro:                       # noqa: BLE001
        r.append((False, "a sua fila() deu erro com outra semana: %s"
                         % (str(erro).strip().splitlines() or [repr(erro)])[-1][:160]))
    return r
