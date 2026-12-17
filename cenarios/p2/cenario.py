# -*- coding: utf-8 -*-
"""p2: o desafiante ganha num pedaco so do tempo; divisao a divisao, o ganho e menor que a variacao."""
import os

import numpy as np
from sklearn.ensemble import ExtraTreesClassifier

from liga.banco import valor
from liga.cenarios import Recusa
from liga.dados import dados
from liga.experimento import EXPERIMENTO
from liga.pipeline import candidatos, montar
from liga.validacao import DIVISOES, validar

TOLERANCIA = 0.01


def desafiante():
    """O ExtraTrees do Rafael, com o mesmo preparo do campeao."""
    return montar(ExtraTreesClassifier(n_estimators=300, min_samples_leaf=3, random_state=0, n_jobs=-1),
                  escala=None)


def _cliente():
    import mlflow
    from mlflow import MlflowClient
    uri = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    mlflow.set_tracking_uri(uri)
    return MlflowClient(tracking_uri=uri)


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'treino'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    try:
        _cliente().search_experiments(max_results=1)
    except Exception:                               # noqa: BLE001
        raise Recusa("O MLflow não responde. Veja com: make status") from None


def desfazer():
    pass                                            # os runs ficam: sao a historia do MLflow


def _run(cliente, nome, desde):
    exp = cliente.get_experiment_by_name(EXPERIMENTO)
    if exp is None:
        return None
    runs = cliente.search_runs(
        [exp.experiment_id],
        "tags.etapa = 'p2' and attributes.run_name = '%s' and attributes.status = 'FINISHED' "
        "and attributes.start_time >= %d" % (nome, desde),
        order_by=["attributes.start_time DESC"], max_results=1)
    return runs[0] if runs else None


def _f(v, casas=3):
    return ("%%.%df" % casas % v).replace(".", ",")


def _divisoes(nome, run, certo):
    """O AP de cada divisao gravado no run, contra o da regua da trilha."""
    m = run.data.metrics
    nomes = ["ap_divisao_%d" % i for i in range(1, DIVISOES + 1)]
    faltam = [n for n in nomes if n not in m]
    if faltam:
        return (False, "%s: falta o AP de cada divisão (%s): o 'ap' de um pedaço só não diz se o ganho é real"
                       % (nome, ", ".join(faltam)))
    gravado = np.array([m[n] for n in nomes])
    longe = np.abs(gravado - np.array(certo)) > TOLERANCIA
    if longe.any():
        i = int(np.argmax(longe))
        return (False, "%s: ap_divisao_%d = %s, mas a régua da trilha dá %s: meça com validar(modelo, X, y), "
                       "as %d divisões no tempo, sem trocar o modelo" % (nome, i + 1, _f(gravado[i]), _f(certo[i]),
                                                                       DIVISOES))
    return (True, "%s: o AP das %d divisões está gravado (%s)" % (nome, DIVISOES, " · ".join(_f(v) for v in certo)))


def conferir(aberto_em):
    cliente = _cliente()
    desde = int(aberto_em.timestamp() * 1000)
    runs = {nome: _run(cliente, nome, desde) for nome in ("p2_campeao", "p2_desafiante")}
    faltam = [n for n, run in runs.items() if run is None]
    if faltam:
        return [(False, "falta o run %s (etapa p2) gravado depois de abrir o chamado: rode "
                        "make rodar f=chamados/p2.py" % " e o ".join("'%s'" % n for n in faltam))]
    X, y = dados()
    campeao = validar(candidatos()["random_forest"], X, y, mostrar=False).ap_por_divisao
    novo = validar(desafiante(), X, y, mostrar=False).ap_por_divisao
    r = [_divisoes("p2_campeao", runs["p2_campeao"], campeao),
         _divisoes("p2_desafiante", runs["p2_desafiante"], novo)]

    d = np.array(novo) - np.array(campeao)
    vence = int((d > 0).sum())
    certa = "trocar" if vence == DIVISOES else "manter"
    run = runs["p2_desafiante"].data
    decisao = str(run.tags.get("decisao") or run.params.get("decisao") or "").strip().lower()
    resumo = ("o desafiante vence em %d das %d divisões, com ganho médio de %s e variação de ±%s entre elas"
              % (vence, DIVISOES, ("+" if d.mean() >= 0 else "") + _f(d.mean()), _f(d.std())))
    if decisao not in ("trocar", "manter"):
        r.append((False, "falta a decisão: a tag decisao ('trocar' ou 'manter') no run p2_desafiante"))
    elif not all(ok for ok, _ in r):
        r.append((False, "a decisão '%s' só vale com a comparação por divisão certa" % decisao))
    elif decisao != certa:
        r.append((False, "a decisão foi '%s', mas %s" % (decisao, resumo)))
    else:
        r.append((True, "decisão '%s': %s" % (decisao, resumo)))
    return r
