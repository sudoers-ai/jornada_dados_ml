# -*- coding: utf-8 -*-
"""s1: o modelo novo "acerta tudo" porque usa colunas que so existem depois da compra."""
import os
import runpy

import numpy as np

from liga.banco import RAIZ, executar, sql, valor
from liga.cenarios import Recusa
from liga.dados import COLUNAS, arrumar
from liga.experimento import EXPERIMENTO
from liga.validacao import validar

ARQUIVO = os.path.join(RAIZ, "chamados", "s1.py")
TOLERANCIA = 0.01          # o cv_ap gravado contra o que a conferencia mede (na mesma maquina)
FOLGA = 0.03               # quanto o modelo honesto pode ficar abaixo do da trilha
# como cada coluna do futuro chega na hora da compra: o pedido acabou de ser criado
NA_COMPRA = {"status_pedido": "criado", "horas_ate_atualizacao": 0.0, "dias_ate_entrega": np.nan}
NOVAS = "status_pedido, horas_ate_atualizacao, dias_ate_entrega, qtd_pedidos_aparelho_24h"
# as colunas novas do Diego: o status de hoje, as horas ate a ultima atualizacao do pedido (a
# confirmacao da fraude atualiza o pedido), os dias ate a entrega (nulo se nunca foi entregue) e os
# pedidos do mesmo aparelho nas 24 horas anteriores (esta, sim, se sabe na hora da compra)
TABELA = """
WITH pedido AS (
    SELECT id_pedido, min(status)::text AS status_pedido,
           round((extract(epoch FROM coalesce(max(dt_fraude), min(dt_venda)) - min(dt_venda)) / 3600.0)::numeric, 1)
               ::float8 AS horas_ate_atualizacao
    FROM public.fato_pedidos GROUP BY 1),
entrega AS (SELECT id_pedido, min(dias_transito)::integer AS dias_ate_entrega FROM public.fato_entregas GROUP BY 1)
SELECT %s, p.status_pedido, p.horas_ate_atualizacao, e.dias_ate_entrega,
       (SELECT count(*) FROM ml.pedidos q WHERE q.device_id = m.device_id AND q.dt_venda < m.dt_venda
          AND q.dt_venda >= m.dt_venda - interval '24 hours')::integer AS qtd_pedidos_aparelho_24h,
       m.is_fraude
FROM ml.pedidos m JOIN pedido p USING (id_pedido) LEFT JOIN entrega e USING (id_pedido)
WHERE m.particao = 'treino'
""" % ", ".join("m." + c for c in COLUNAS)
RESUMO = ("SELECT count(*) || '/' || sum(is_fraude::int) || '/' || round(sum(horas_ate_atualizacao)::numeric, 1) "
          "|| '/' || count(dias_ate_entrega) || '/' || count(*) FILTER (WHERE status_pedido = 'cancelado') "
          "|| '/' || sum(qtd_pedidos_aparelho_24h) || '/' || round(sum(valor_total), 2) FROM %s")


def abrir():
    if not valor("SELECT count(*) FROM ml.pedidos WHERE particao = 'treino'"):
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    try:
        _cliente().search_experiments(max_results=1)
    except Exception:                               # noqa: BLE001
        raise Recusa("O MLflow não responde. Veja com: make status") from None
    executar("CREATE SCHEMA IF NOT EXISTS chamados;"
             "DROP TABLE IF EXISTS chamados.pedidos_s1;"
             "CREATE TABLE chamados.pedidos_s1 AS " + TABELA + " ORDER BY m.dt_venda, m.id_pedido;",
             mostrar=False)


def desfazer():
    executar("DROP TABLE IF EXISTS chamados.pedidos_s1;", mostrar=False)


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
        "tags.etapa = 's1' and attributes.run_name = 's1_modelo' and attributes.status = 'FINISHED' "
        "and attributes.start_time >= %d" % desde,
        order_by=["attributes.start_time DESC"], max_results=1)
    return runs[0] if runs else None


def carregar():
    """A tabela do chamado, com todas as colunas, como o pedido chega."""
    df = sql("SELECT * FROM chamados.pedidos_s1 ORDER BY dt_venda, id_pedido")
    return arrumar(df.drop(columns=["is_fraude"])).reset_index(drop=True), df["is_fraude"].astype(int).to_numpy()


def _f(v):
    return ("%.3f" % v).replace(".", ",")


def _erro(e):
    return (str(e).strip().splitlines() or [repr(e)])[-1][:160]


def conferir(aberto_em):
    from sklearn.linear_model import LogisticRegression
    from liga.pipeline import montar

    if valor("SELECT to_regclass('chamados.pedidos_s1') IS NULL"):
        raise Recusa("a tabela chamados.pedidos_s1 sumiu: abra o chamado de novo (make cenario c=s1)")
    if not os.path.isfile(ARQUIVO):
        raise Recusa("o chamados/s1.py sumiu: abra o chamado de novo (make cenario c=s1)")
    colunas = set(sql("SELECT * FROM chamados.pedidos_s1 LIMIT 0").columns)
    if not set(NOVAS.split(", ")) <= colunas or valor(RESUMO % "chamados.pedidos_s1") != valor(
            RESUMO % ("(" + TABELA + ") t")):
        return [(False, "a tabela chamados.pedidos_s1 mudou: em produção, o pedido chega com todas as colunas. "
                        "Abra o chamado de novo (make cenario c=s1) e escolha as colunas no montar_modelo()")]
    r = [(True, "a tabela do Diego continua como veio (o pedido chega com todas as colunas)")]

    run = _run(int(aberto_em.timestamp() * 1000))
    if run is None or "cv_ap" not in run.data.metrics:
        r.append((False, "falta o run 's1_modelo' (etapa s1), com o cv_ap, gravado depois de abrir o chamado: "
                         "rode make rodar f=chamados/s1.py"))
        return r
    try:
        montar_modelo = runpy.run_path(ARQUIVO)["montar_modelo"]
        X, y = carregar()
        modelo = montar_modelo().fit(X, y)
        nota = modelo.predict_proba(X)[:, 1]
        usa = 0
        for coluna, na_compra in NA_COMPRA.items():
            outro = X.copy()
            outro[coluna] = na_compra
            if not np.allclose(modelo.predict_proba(outro)[:, 1], nota, rtol=0, atol=1e-9):
                usa += 1
        medido = validar(montar_modelo(), X, y, mostrar=False).ap
    except Exception as erro:                       # noqa: BLE001
        raise Recusa("o montar_modelo() do chamados/s1.py deu erro (%s). Rode: make rodar f=chamados/s1.py"
                     % _erro(erro)) from None

    if usa:
        r.append((False, "o modelo ainda usa o que só se sabe depois da compra: com o pedido como ele chega na "
                         "hora da compra, as notas mudam. Investigue cada coluna nova"))
    else:
        r.append((True, "o modelo só usa o que se sabe na hora da compra: as notas não mudam com o pedido recém-criado"))

    gravado = run.data.metrics["cv_ap"]
    if abs(gravado - medido) > TOLERANCIA:
        r.append((False, "o s1_modelo gravou cv_ap = %s, mas a régua da trilha dá %s para o montar_modelo() de "
                         "agora: grave o resultado de validar(montar_modelo(), X, y) depois da última mudança"
                         % (_f(gravado), _f(medido))))
    else:
        r.append((True, "s1_modelo: cv_ap = %s, o mesmo que a régua da trilha mede para esse modelo" % _f(gravado)))

    trilha = validar(montar(LogisticRegression(max_iter=2000)), X[COLUNAS], y, mostrar=False).ap
    if medido < trilha - FOLGA:
        r.append((False, "o modelo ficou pior que o da trilha (%s contra %s): tire o que vem do futuro, e não o que "
                         "o modelo já sabia" % (_f(medido), _f(trilha))))
    else:
        r.append((True, "o modelo não perdeu o que o da trilha sabia (%s; a trilha dá %s)"
                        % (_f(medido), _f(trilha))))
    return r
