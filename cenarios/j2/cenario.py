# -*- coding: utf-8 -*-
"""j2: a acuracia engana com 7% de fraude; a medida certa e a precisao media, ao lado do baseline."""
import os

from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression

from liga.banco import valor
from liga.cenarios import Recusa
from liga.dados import dados
from liga.experimento import EXPERIMENTO
from liga.pipeline import montar
from liga.validacao import validar

TOLERANCIA = 0.01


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
        "tags.etapa = 'j2' and attributes.run_name = '%s' and attributes.status = 'FINISHED' "
        "and attributes.start_time >= %d" % (nome, desde),
        order_by=["attributes.start_time DESC"], max_results=1)
    return runs[0] if runs else None


def _f(v):
    return ("%.3f" % v).replace(".", ",")


def conferir(aberto_em):
    cliente = _cliente()
    desde = int(aberto_em.timestamp() * 1000)
    modelo, base = _run(cliente, "j2_modelo", desde), _run(cliente, "j2_baseline", desde)
    if modelo is None:
        return [(False, "falta o run 'j2_modelo' (etapa j2) gravado depois de abrir o chamado: "
                        "rode make rodar f=chamados/j2.py")]
    X, y = dados()
    r = []
    m = modelo.data.metrics
    certo = validar(montar(LogisticRegression(max_iter=2000)), X, y, mostrar=False).ap
    if "acuracia" in m:
        r.append((True, "j2_modelo: acurácia gravada (%s)" % _f(m["acuracia"])))
    else:
        r.append((False, "j2_modelo: falta a métrica 'acuracia', para comparar com o baseline"))
    if "cv_ap" not in m:
        r.append((False, "j2_modelo: falta a precisão média ('cv_ap'), a medida da equipe: grave com "
                         "registrar_run(..., resultado=validar(modelo, X, y))"))
    elif abs(m["cv_ap"] - certo) > TOLERANCIA:
        r.append((False, "j2_modelo: cv_ap = %s, mas a validação temporal desse modelo dá %s: meça fora da "
                         "amostra, com validar(modelo, X, y), sem trocar o modelo" % (_f(m["cv_ap"]), _f(certo))))
    else:
        r.append((True, "j2_modelo: cv_ap = %s, medida fora da amostra" % _f(m["cv_ap"])))

    if base is None:
        r.append((False, "falta o run 'j2_baseline' (etapa j2): o que um modelo que não sabe nada faria"))
        return r
    b = base.data.metrics
    piso = validar(DummyClassifier(strategy="prior"), X, y, mostrar=False).ap
    if "acuracia" not in b or "cv_ap" not in b:
        r.append((False, "j2_baseline: precisa das métricas 'acuracia' e 'cv_ap'"))
    elif abs(b["cv_ap"] - piso) > TOLERANCIA:
        r.append((False, "j2_baseline: cv_ap = %s, mas um DummyClassifier(strategy='prior') validado dá %s"
                         % (_f(b["cv_ap"]), _f(piso))))
    else:
        r.append((True, "j2_baseline ao lado: acerta %s dos pedidos sem achar fraude nenhuma (cv_ap = %s)"
                        % (_f(b["acuracia"]), _f(b["cv_ap"]))))
    return r
