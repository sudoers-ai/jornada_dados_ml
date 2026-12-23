# -*- coding: utf-8 -*-
"""s3: a equipe analisa 5 pedidos por dia, e a fila da API usa o threshold fixo, na ordem de chegada."""
import json
import os
import runpy
import sys

import numpy as np

from liga.banco import RAIZ, sql
from liga.cenarios import Recusa
from liga.dados import COLUNAS, arrumar
from liga.experimento import MODELO

ARQUIVO = os.path.join(RAIZ, "chamados", "s3.py")
CAPACIDADE = 5
SEM_CAMPEAO = ("o s3 usa o modelo @champion da trilha: termine a trilha até a etapa 10, "
               "inclusive as extras 9 e 10 (make conferir e=10), e abra o chamado de novo")


def _cliente():
    import mlflow
    from mlflow import MlflowClient
    uri = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    mlflow.set_tracking_uri(uri)
    return MlflowClient(tracking_uri=uri)


def _campeao():
    try:
        return _cliente().get_model_version_by_alias(MODELO, "champion")
    except Exception:                               # noqa: BLE001
        return None


def abrir():
    if not sql("SELECT 1 FROM ml.pedidos WHERE particao = 'teste' LIMIT 1").shape[0]:
        raise Recusa("ml.pedidos está vazia. Rode no terminal: make carregar")
    try:
        _cliente().search_experiments(max_results=1)
    except Exception:                               # noqa: BLE001
        raise Recusa("O MLflow não responde. Veja com: make status") from None
    if _campeao() is None:
        raise Recusa(SEM_CAMPEAO)


def desfazer():
    pass                                            # o chamado nao cria nada no banco; o arquivo do aluno fica


def _erro(e):
    return (str(e).strip().splitlines() or [repr(e)])[-1][:160]


def _lotes():
    """Tres lotes que o aluno nao viu, do periodo de teste: (nome, pedidos, k)."""
    import pandas as pd
    teste = arrumar(sql("SELECT * FROM ml.pedidos WHERE particao = 'teste' ORDER BY dt_venda, id_pedido")[COLUNAS])
    dia = teste["dt_venda"].dt.normalize()
    cheio = dia.value_counts().idxmax()
    sabado = dia[dia.dt.dayofweek == 5].iloc[0]
    fim_de_semana = teste[(dia >= sabado) & (dia <= sabado + np.timedelta64(2, "D"))]
    fim_de_semana = fim_de_semana.sample(frac=1, random_state=0)               # chegam fora de ordem
    inicio = dia.iloc[0] + np.timedelta64(14, "D")
    semana = teste[(dia >= inicio) & (dia < inicio + np.timedelta64(7, "D"))]
    madrugada = teste[dia == inicio + np.timedelta64(7, "D")].head(2)         # o comecinho do dia seguinte
    return [("o dia mais cheio", teste[dia == cheio], None),
            ("sábado, domingo e segunda, fora de ordem, com k=3", fim_de_semana, 3),
            ("uma semana e o comecinho do dia seguinte, com k=8", pd.concat([semana, madrugada]), 8)]


def _conferir_fila(nome, itens, pedidos, notas, k):
    """None se a fila do lote esta certa; senao, o que esta errado."""
    import pandas as pd
    try:
        fila = pd.DataFrame(itens)[["id_pedido", "dia", "posicao", "probabilidade"]]
    except Exception:                               # noqa: BLE001
        return "%s: cada item da fila precisa de id_pedido, dia, posicao e probabilidade" % nome
    real = pd.DataFrame({"id_pedido": pedidos["id_pedido"].to_numpy(), "nota": notas,
                         "dia": pedidos["dt_venda"].dt.date.astype(str).to_numpy()}).set_index("id_pedido")
    if fila["id_pedido"].duplicated().any():
        return "%s: um pedido aparece duas vezes na fila" % nome
    if not fila["id_pedido"].isin(real.index).all():
        return "%s: a fila tem pedido que não veio no lote" % nome
    fila = fila.join(real, on="id_pedido", rsuffix="_real")
    if (fila["dia"].astype(str) != fila["dia_real"]).any():
        return "%s: o dia de um pedido na fila não é o dia da compra (dt_venda)" % nome
    if not np.allclose(fila["probabilidade"].astype(float), fila["nota"], rtol=0, atol=1e-6):
        return "%s: as notas da fila não são as do @champion" % nome
    for dia, chegaram in real.groupby("dia"):
        deste = fila[fila["dia"] == dia].sort_values("posicao")
        vagas = min(k, len(chegaram))
        if len(deste) != vagas:
            return ("%s: no dia %s chegaram %d pedidos, a equipe analisa %d, e a fila tem %d"
                    % (nome, dia, len(chegaram), k, len(deste)))
        if list(deste["posicao"]) != list(range(1, vagas + 1)):
            return "%s: no dia %s, as posições não vão de 1 a %d" % (nome, dia, vagas)
        if (np.diff(deste["nota"].to_numpy()) > 1e-12).any():
            return "%s: no dia %s, a fila não vai do mais suspeito para o menos suspeito" % (nome, dia)
        fora = chegaram.loc[~chegaram.index.isin(deste["id_pedido"]), "nota"]
        if len(fora) and fora.max() > deste["nota"].min() + 1e-9:
            return ("%s: no dia %s, ficou de fora um pedido mais suspeito que um que está na fila"
                    % (nome, dia))
    return None


def conferir(aberto_em):
    import importlib
    import mlflow
    from fastapi.testclient import TestClient

    if not os.path.isfile(ARQUIVO):
        raise Recusa("o chamados/s3.py sumiu: abra o chamado de novo (make cenario c=s3)")
    versao = _campeao()
    if versao is None:
        raise Recusa(SEM_CAMPEAO)
    threshold = float(versao.tags.get("threshold", "nan"))
    campeao = mlflow.sklearn.load_model("models:/%s@champion" % MODELO)

    sys.modules.pop("api.app", None)                # a API como ela esta no disco, sem sobra de outra conferencia
    try:
        router = runpy.run_path(ARQUIVO)["router"]
        api = importlib.import_module("api.app")
        api.app.include_router(router)
    except Exception as erro:                       # noqa: BLE001
        raise Recusa("o chamados/s3.py deu erro (%s). Rode: make rodar f=chamados/s3.py" % _erro(erro)) from None
    cliente = TestClient(api.app)

    r = []
    lotes = _lotes()
    for nome, pedidos, k in lotes:
        corpo = {"pedidos": json.loads(pedidos.to_json(orient="records", date_format="iso"))}
        try:
            resposta = cliente.post("/fila", params={"k": k} if k else None, json=corpo)
        except Exception as erro:                   # noqa: BLE001
            r.append((False, "%s: a rota /fila deu erro (%s)" % (nome, _erro(erro))))
            continue
        if resposta.status_code != 200:
            r.append((False, "%s: a rota /fila respondeu %d" % (nome, resposta.status_code)))
            continue
        notas = campeao.predict_proba(pedidos)[:, 1]
        problema = _conferir_fila(nome, resposta.json().get("fila") or [], pedidos, notas, k or CAPACIDADE)
        dias = pedidos["dt_venda"].dt.date.nunique()
        r.append((False, problema) if problema else
                 (True, "%s: %d pedido(s) em %d dia(s), os %d mais suspeitos de cada dia, em ordem"
                        % (nome, len(pedidos), dias, k or CAPACIDADE)))

    _, pedidos, _ = lotes[0]
    corpo = {"pedidos": json.loads(pedidos.to_json(orient="records", date_format="iso"))}
    resposta = cliente.post("/predict", json=corpo)
    notas = campeao.predict_proba(pedidos)[:, 1]
    try:
        res = resposta.json()["resultados"]
        igual = (resposta.status_code == 200 and len(res) == len(notas)
                 and np.allclose([x["probabilidade"] for x in res], notas, rtol=0, atol=1e-6)
                 and [x["revisar"] for x in res] == [bool(p >= threshold) for p in notas])
    except Exception:                               # noqa: BLE001
        igual = False
    if igual:
        r.append((True, "/predict continua igual: a nota do @champion e o revisar pelo threshold da versão"))
    else:
        r.append((False, "o /predict mudou: o checkout o usa pedido a pedido. Deixe o api/app.py como veio"))
    return r
