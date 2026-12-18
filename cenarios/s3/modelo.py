# -*- coding: utf-8 -*-
"""
Chamado s3: a fila de revisao do dia, uma rota nova da API (o Diego comecou).

A rota fica num APIRouter, que a equipe de plataforma pluga na API da trilha
(api/app.py) com app.include_router(router), sem mudar nada la. Ela usa o
mesmo contrato de entrada e o mesmo modelo @champion do /predict. Rode:

    make rodar f=chamados/s3.py

e veja a fila que a rota monta para os pedidos da ultima semana.
A conferencia pluga o seu router na API e chama a rota com outros lotes:
mantenha o router, a rota POST /fila e o formato da resposta.
"""
from typing import List, Optional

import pandas as pd
from fastapi import APIRouter, Query
from pydantic import BaseModel

from api.app import Entrada, obter
from liga.dados import COLUNAS, arrumar

CAPACIDADE = 5          # quantos pedidos a equipe analisa por dia

router = APIRouter()


class Item(BaseModel):
    id_pedido: Optional[int]
    dia: str                # o dia da compra (AAAA-MM-DD)
    posicao: int            # a ordem de analise dentro do dia: 1 e o primeiro
    probabilidade: float


class Fila(BaseModel):
    versao: str
    capacidade: int
    fila: List[Item]


@router.post("/fila", response_model=Fila, summary="A fila de revisão do dia")
def fila(entrada: Entrada, k: int = Query(CAPACIDADE, ge=1, description="quantos pedidos a equipe analisa por dia")):
    item = obter("champion")
    quadro = pd.DataFrame([p.model_dump() for p in entrada.pedidos])
    X = arrumar(quadro.reindex(columns=COLUNAS))
    notas = item["modelo"].predict_proba(X)[:, 1]
    marcados = [i for i, nota in enumerate(notas) if nota >= item["threshold"]]     # o threshold da versao
    return Fila(versao=item["versao"], capacidade=k, fila=[
        Item(id_pedido=entrada.pedidos[i].id_pedido, dia=str(X["dt_venda"].iloc[i].date()), posicao=n + 1,
             probabilidade=float(notas[i]))
        for n, i in enumerate(marcados)])


if __name__ == "__main__":
    import json

    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    from liga.dados import pedidos_novos

    api = FastAPI()
    api.include_router(router)
    semana = pedidos_novos()                        # os pedidos da ultima semana, como a equipe manda
    pedidos = json.loads(semana.to_json(orient="records", date_format="iso"))
    resposta = TestClient(api).post("/fila", json={"pedidos": pedidos})
    resposta.raise_for_status()
    fila_ = pd.DataFrame(resposta.json()["fila"], columns=["dia", "posicao", "id_pedido", "probabilidade"])
    por_dia = semana["dt_venda"].dt.date.astype(str).value_counts().sort_index()
    print("A equipe analisa %d pedidos por dia.\n" % CAPACIDADE)
    for dia, chegaram in por_dia.items():
        deste = fila_[fila_["dia"] == dia]
        print("  %s  %3d pedidos  %2d na fila  %s" % (dia, chegaram, len(deste),
              " ".join("%.2f" % p for p in deste["probabilidade"])))
