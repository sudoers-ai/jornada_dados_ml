# -*- coding: utf-8 -*-
"""s2: a fraude leva dias para ser confirmada, e a validacao treina com rotulos que ainda nao existiriam."""
import json
import math
import os
import runpy

import numpy as np

from liga.banco import RAIZ, executar, valor
from liga.cenarios import Recusa
from liga.experimento import EXPERIMENTO

ARQUIVO = os.path.join(RAIZ, "chamados", "s2.py")
TOLERANCIA = 0.01          # o AP gravado contra o que a conferencia mede (na mesma maquina)
REGUA = 0.005              # a regua da trilha contra liga/referencia.json (a mesma folga do make conferir)
MINIMO_VALIDADO = 0.60     # que parte dos pedidos a validacao precisa avaliar
DIA = 86400.0
CONFIRMACOES = """
SELECT m.id_pedido, m.dt_venda, f.dt_fraude AS dt_confirmacao
FROM ml.pedidos m
JOIN (SELECT id_pedido, max(dt_fraude) AS dt_fraude FROM public.fato_pedidos WHERE is_fraude GROUP BY 1) f
  USING (id_pedido)
WHERE m.particao = 'treino'
"""


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'treino'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    try:
        _cliente().search_experiments(max_results=1)
    except Exception:                               # noqa: BLE001
        raise Recusa("O MLflow não responde. Veja com: make status") from None
    executar("CREATE SCHEMA IF NOT EXISTS chamados;"
             "DROP TABLE IF EXISTS chamados.confirmacoes_s2;"
             "CREATE TABLE chamados.confirmacoes_s2 AS " + CONFIRMACOES + " ORDER BY m.dt_venda;",
             mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS chamados.confirmacoes_s2;", mostrar=False)


def _cliente():
    import mlflow
    from mlflow import MlflowClient
    uri = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    mlflow.set_tracking_uri(uri)
    return MlflowClient(tracking_uri=uri)


def _run(desde):
    cliente = _cliente()
    exp = cliente.get_experiment_by_name(EXPERIMENTO)
    if exp is None:
        return None
    runs = cliente.search_runs(
        [exp.experiment_id],
        "tags.etapa = 's2' and attributes.run_name = 's2_validacao' and attributes.status = 'FINISHED' "
        "and attributes.start_time >= %d" % desde,
        order_by=["attributes.start_time DESC"], max_results=1)
    return runs[0] if runs else None


def _f(v, casas=3):
    return ("%%.%df" % casas % v).replace(".", ",")


def _tempo(dias):
    return ("%s dias" % _f(dias, 1)) if dias >= 1 else ("%d horas" % round(dias * 24))


def _erro(e):
    return (str(e).strip().splitlines() or [repr(e)])[-1][:160]


def _medir(modelo, X, y, partes):
    """A regua da trilha com estas divisoes: as notas fora da amostra, juntas, numa medida so."""
    from sklearn.base import clone
    from liga.validacao import medir
    nota = np.full(len(y), np.nan)
    for treino, valida in partes:
        nota[valida] = clone(modelo).fit(X.iloc[treino], y[treino]).predict_proba(X.iloc[valida])[:, 1]
    avaliados = ~np.isnan(nota)
    return medir(y[avaliados], nota[avaliados])["ap"]


def _partes(divisoes, X):
    """As divisoes do aluno, conferidas uma a uma. Devolve (partes, problema)."""
    partes = []
    for n, parte in enumerate(divisoes(X.copy()), 1):
        treino, valida = (np.asarray(p, dtype=int).ravel() for p in parte)
        if not len(treino) or not len(valida):
            return None, "a divisão %d tem o treino ou a validação vazios" % n
        if min(treino.min(), valida.min()) < 0 or max(treino.max(), valida.max()) >= len(X):
            return None, "a divisão %d tem posições fora de X: use as posições das linhas (0 a %d)" % (n, len(X) - 1)
        partes.append((treino, valida))
    return partes, None


def conferir(aberto_em):
    from liga.dados import dados
    from liga.pipeline import candidatos
    from liga.validacao import validar

    if valor("SELECT to_regclass('chamados.confirmacoes_s2') IS NULL"):
        raise Recusa("a tabela chamados.confirmacoes_s2 sumiu: abra o chamado de novo (make cenario c=s2)")
    if not os.path.isfile(ARQUIVO):
        raise Recusa("o chamados/s2.py sumiu: abra o chamado de novo (make cenario c=s2)")
    # o maior atraso de confirmacao, do DW (e nao da tabela do chamado, que o aluno pode mexer)
    atraso = float(valor("SELECT max(extract(epoch FROM dt_confirmacao - dt_venda)) FROM (%s) c" % CONFIRMACOES)) / DIA
    teto = 2 * math.ceil(atraso)

    run = _run(int(aberto_em.timestamp() * 1000))
    m = run.data.metrics if run is not None else {}
    if "cv_ap" not in m or "cv_ap_sem_intervalo" not in m:
        return [(False, "falta o run 's2_validacao' (etapa s2), com cv_ap e cv_ap_sem_intervalo, gravado depois de "
                        "abrir o chamado: rode make rodar f=chamados/s2.py")]
    X, y = dados()
    data = X["dt_venda"]
    try:
        partes, problema = _partes(runpy.run_path(ARQUIVO)["divisoes"], X)
    except Exception as erro:                       # noqa: BLE001
        raise Recusa("a divisoes(X) do chamados/s2.py deu erro (%s). Rode: make rodar f=chamados/s2.py"
                     % _erro(erro)) from None
    if problema:
        return [(False, problema)]
    if len(partes) < 3:
        return [(False, "só %d divisão(ões): a validação precisa de pelo menos 3 blocos, como a da trilha"
                        % len(partes))]

    r = []
    validados = np.concatenate([v for _, v in partes])
    folgas, esquecidos = [], []
    for treino, valida in partes:
        inicio = data.iloc[valida].min()
        folgas.append((inicio - data.iloc[treino].max()).total_seconds() / DIA)
        maduros = np.flatnonzero((data <= inicio - np.timedelta64(int(teto * DIA), "s")).to_numpy())
        esquecidos.append(len(np.setdiff1d(maduros, treino)))
    pior, n_pior = min(folgas), int(np.argmin(folgas)) + 1
    if len(np.unique(validados)) != len(validados):
        r.append((False, "os blocos de validação se repetem: cada pedido é validado uma vez só"))
    elif len(validados) < MINIMO_VALIDADO * len(X):
        r.append((False, "a validação avalia só %d dos %d pedidos: use blocos que cubram a maior parte do treino"
                         % (len(validados), len(X))))
    elif pior <= 0:
        r.append((False, "na divisão %d, o treino tem pedidos depois do começo da validação: o treino vem "
                         "sempre antes" % n_pior))
    elif pior < atraso:
        r.append((False, "na divisão %d, o treino termina %s antes da validação começar, e ainda há fraude que "
                         "leva mais que isso para ser confirmada: esse rótulo não existiria no retreino"
                         % (n_pior, _tempo(pior))))
    elif max(folgas) > teto:
        r.append((False, "na divisão %d, o intervalo é de %s dias: bem mais que o tempo de confirmação, e o retreino "
                         "de segunda teria esses pedidos" % (int(np.argmax(folgas)) + 1, _f(max(folgas), 1))))
    elif max(esquecidos):
        r.append((False, "na divisão %d, o treino deixou de fora %d pedido(s) antigos, já confirmados: o retreino "
                         "de segunda usa tudo o que já se sabe" % (int(np.argmax(esquecidos)) + 1, max(esquecidos))))
    else:
        r.append((True, "%d divisões: o treino termina pelo menos %s dias antes de cada validação, e nenhum rótulo "
                        "do treino estaria por confirmar" % (len(partes), _f(pior, 1))))

    campeao = candidatos()["random_forest"]
    sem = validar(campeao, X, y, mostrar=False).ap
    with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
        esperado = json.load(fh)["7"]["random_forest"]["metricas"]["cv_ap"]
    if abs(sem - esperado) > REGUA:
        r.append((False, "a régua da trilha mudou (o campeão dá %s, e a trilha espera %s): deixe liga/validacao.py "
                         "e liga/pipeline.py como vieram" % (_f(sem), _f(esperado))))
    elif abs(m["cv_ap_sem_intervalo"] - sem) > TOLERANCIA:
        r.append((False, "o cv_ap_sem_intervalo gravado (%s) não é o da régua da trilha para o campeão (%s)"
                         % (_f(m["cv_ap_sem_intervalo"]), _f(sem))))
    if not r[0][0]:
        return r
    com = _medir(campeao, X, y, partes)
    if abs(m["cv_ap"] - com) > TOLERANCIA:
        r.append((False, "o s2_validacao gravou cv_ap = %s, mas o campeão, com as suas divisões, dá %s: grave o "
                         "resultado das divisões de agora, sem trocar o modelo" % (_f(m["cv_ap"]), _f(com))))
    else:
        r.append((True, "s2_validacao: cv_ap = %s com o intervalo, ao lado de %s sem ele"
                        % (_f(m["cv_ap"]), _f(m["cv_ap_sem_intervalo"]))))
    return r
