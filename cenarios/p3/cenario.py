# -*- coding: utf-8 -*-
"""p3: em MG, desde 20/07, o checkout novo nao manda o aparelho, e o modelo le o nulo como suspeita."""
import os

import numpy as np
from sklearn.base import clone

from liga.banco import executar, sql, valor
from liga.cenarios import Recusa
from liga.dados import COLUNAS, arrumar, dados
from liga.experimento import EXPERIMENTO
from liga.pipeline import candidatos
from liga.validacao import validar

ESTADO, DESDE = "MG", "2026-07-20"
GRANDES = ["MG", "RJ", "SP"]                # os tres estados com quase todos os pedidos
FOLGA = 0.005                               # o estado pode ficar ate meio ponto acima do pior dos outros
PEGAS_MINIMO = 0.70                         # das fraudes do estado, quantas a fila ainda tem que pegar
TOLERANCIA = 0.01
PEDIDOS = "SELECT %s, is_fraude FROM ml.pedidos WHERE particao = 'teste'" % ", ".join(COLUNAS)
FALHA = ("UPDATE chamados.pedidos_p3 SET dispositivo_modelo = NULL, dispositivo_sistema = NULL "
         "WHERE uf_compra = '%s' AND dt_venda >= '%s';" % (ESTADO, DESDE))


def _cliente():
    import mlflow
    from mlflow import MlflowClient
    uri = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    mlflow.set_tracking_uri(uri)
    return MlflowClient(tracking_uri=uri)


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'teste'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    try:
        _cliente().search_experiments(max_results=1)
    except Exception:                               # noqa: BLE001
        raise Recusa("O MLflow não responde. Veja com: make status") from None
    executar("CREATE SCHEMA IF NOT EXISTS chamados;"
             "DROP TABLE IF EXISTS chamados.pedidos_p3, chamados.notas_p3;"
             "CREATE TABLE chamados.pedidos_p3 AS " + PEDIDOS + ";" + FALHA, mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS chamados.pedidos_p3, chamados.notas_p3;", mostrar=False)


def _run(cliente, desde):
    exp = cliente.get_experiment_by_name(EXPERIMENTO)
    if exp is None:
        return None
    runs = cliente.search_runs(
        [exp.experiment_id],
        "tags.etapa = 'p3' and attributes.run_name = 'p3_por_estado' and attributes.status = 'FINISHED' "
        "and attributes.start_time >= %d" % desde,
        order_by=["attributes.start_time DESC"], max_results=1)
    return runs[0] if runs else None


def _resumo(origem, falha=""):
    """Quantos pedidos, quantos de cada estado, sem aparelho e fraudes: para ver se alguem mexeu nos pedidos."""
    sem = "count(*) FILTER (WHERE %s IS NULL" + falha + ")"
    return valor("SELECT count(*) || '/' || count(*) FILTER (WHERE uf_compra = '%s') || '/' || %s || '/' || %s "
                 "|| '/' || count(*) FILTER (WHERE is_fraude) || '/' || round(sum(valor_total), 2) FROM %s"
                 % (ESTADO, sem % "dispositivo_modelo", sem % "dispositivo_sistema", origem))


def _pct(v):
    return ("%.1f%%" % (100 * v)).replace(".", ",")


def _f(v):
    return ("%.3f" % v).replace(".", ",")


def conferir(aberto_em):
    if valor("SELECT to_regclass('chamados.pedidos_p3') IS NULL"):
        raise Recusa("a tabela chamados.pedidos_p3 sumiu: abra o chamado de novo (make cenario c=p3)")
    feito = _resumo("chamados.pedidos_p3")
    certo = _resumo("ml.pedidos WHERE particao = 'teste'",
                    " OR (uf_compra = '%s' AND dt_venda >= '%s')" % (ESTADO, DESDE))
    if feito != certo:
        return [(False, "os pedidos de chamados.pedidos_p3 mudaram: eles chegam assim. Abra o chamado de novo "
                        "(make cenario c=p3) e conserte no script, e não nos pedidos")]
    if valor("SELECT to_regclass('chamados.notas_p3') IS NULL"):
        return [(False, "ainda não existe chamados.notas_p3: rode o script (make rodar f=chamados/p3.py)")]

    tabela = sql("SELECT * FROM chamados.pedidos_p3 ORDER BY dt_venda, id_pedido")
    pedidos = arrumar(tabela[COLUNAS])
    fraude = tabela["is_fraude"].astype(int).to_numpy()
    X, y = dados()
    campeao = candidatos()["random_forest"]
    corte = float(np.nanquantile(validar(campeao, X, y, mostrar=False).oof, 0.90))
    certas = clone(campeao).fit(X, y).predict_proba(pedidos)[:, 1]

    notas = sql("SELECT * FROM chamados.notas_p3")
    if not {"id_pedido", "probabilidade"} <= set(notas.columns):
        return [(False, "chamados.notas_p3 precisa das colunas id_pedido e probabilidade")]
    notas = notas.dropna(subset=["probabilidade"]).drop_duplicates("id_pedido").set_index("id_pedido")
    p = notas["probabilidade"].astype(float).reindex(pedidos["id_pedido"].to_numpy()).to_numpy()
    if np.isnan(p).any():
        return [(False, "%d dos %d pedidos estão sem nota em chamados.notas_p3" % (int(np.isnan(p).sum()), len(p)))]
    if ((p < 0) | (p > 1)).any():
        return [(False, "há notas fora de 0 a 1 em chamados.notas_p3: a nota é uma probabilidade")]

    r = []
    uf = pedidos["uf_compra"].to_numpy()
    suspeitos = (uf == ESTADO) & pedidos["dispositivo_modelo"].isna().to_numpy()
    mudou = ~np.isclose(p, certas, atol=1e-6) & ~suspeitos
    if mudou.any():
        r.append((False, "%d pedido(s) sem o defeito mudaram de nota (%s): o modelo e o threshold continuam os "
                         "mesmos, e o conserto vale só para os pedidos com o problema"
                         % (int(mudou.sum()), ", ".join(sorted(set(uf[mudou])))[:60])))
    else:
        r.append((True, "as notas dos pedidos sem o defeito continuam as mesmas"))

    barrado = p >= corte
    fpr = {u: float(barrado[(uf == u) & (fraude == 0)].mean()) for u in GRANDES}
    outros = max(fpr[u] for u in GRANDES if u != ESTADO)
    texto = ", ".join("%s %s" % (u, _pct(fpr[u])) for u in GRANDES)
    if fpr[ESTADO] > outros + FOLGA:
        r.append((False, "um estado ainda barra bem mais pedidos bons que os outros: meça o erro por estado "
                         "(o run p3_por_estado) para achar qual, e por quê"))
    else:
        r.append((True, "pedidos bons barrados por estado: %s. Nenhum destoa" % texto))
    pegas = float(barrado[(uf == ESTADO) & (fraude == 1)].mean())
    if pegas < PEGAS_MINIMO:
        r.append((False, "no estado com o problema, a fila pega só %s das fraudes: o conserto não pode tirar a "
                         "vigilância do estado" % _pct(pegas)))
    else:
        r.append((True, "no estado com o problema, a fila continua pegando %s das fraudes" % _pct(pegas)))

    run = _run(_cliente(), int(aberto_em.timestamp() * 1000))
    if run is None:
        r.append((False, "falta o run 'p3_por_estado' (etapa p3) com fpr_MG, fpr_RJ e fpr_SP, gravado depois "
                         "de abrir o chamado"))
        return r
    m = run.data.metrics
    faltam = [u for u in GRANDES if "fpr_" + u not in m]
    if faltam:
        r.append((False, "p3_por_estado: falta %s" % ", ".join("fpr_" + u for u in faltam)))
    else:
        longe = [u for u in GRANDES if abs(m["fpr_" + u] - fpr[u]) > TOLERANCIA]
        if longe:
            u = longe[0]
            r.append((False, "p3_por_estado: fpr_%s = %s, mas as notas de chamados.notas_p3 dão %s: meça os "
                             "pedidos bons barrados (nota >= threshold) nas notas que você gravou"
                             % (u, _f(m["fpr_" + u]), _f(fpr[u]))))
        else:
            r.append((True, "p3_por_estado: o erro por estado está medido no MLflow"))
    return r
