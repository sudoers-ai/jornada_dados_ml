# -*- coding: utf-8 -*-
"""
Gera liga/referencia.json a partir dos runs gravados no MLflow. So para quem
MANTEM o repositorio, depois de mudar a trilha de proposito:

    make testar-trilha args="--com-solucao --gerar-referencia"

Cada numero e o que o notebook oficial produziu: CONFIRA o diff antes de commitar.
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.conferir import _cliente, ultimo_run      # noqa: E402
from liga.experimento import MODELO                 # noqa: E402

RUNS = {1: ["dummy", "primeiro_modelo"], 2: ["imputacao_moda", "imputacao"], 3: ["features"],
        4: ["codificacao_sem", "codificacao_ohe", "codificacao_te_ingenuo", "codificacao_te_oof", "codificacao"],
        5: ["escala_sem", "escala_normalizacao", "escala", "escala_pca"],
        6: ["regularizacao", "boosting_sem_freio", "boosting_com_freio"],
        7: ["logistica_l1", "random_forest", "boosting"], 8: ["threshold"], 11: ["monitoramento"],
        12: ["regressao"], 13: ["agrupamento"], 14: ["erro_por_grupo"]}
METRICAS = {8: ["threshold", "precisao", "recall"], 11: ["novos_ap", "psi_valor_total"],
            12: ["reg_r2"], 13: ["silhueta"], 14: ["razao"]}
PARAMS = {"regularizacao": ["penalidade", "C"], "agrupamento": ["n_grupos"]}
# metricas fora da faixa 0-1 (R$, razoes) ou sensiveis a biblioteca pedem uma folga maior
TOLERANCIAS = {"regressao": 0.01, "agrupamento": 0.02, "erro_por_grupo": 0.05}
# a logistica sem escala nao converge: o numero depende da maquina, so se confere que o run existe
SO_EXISTIR = {"escala_sem"}


def main():
    c, ref = _cliente(), {}
    for etapa, nomes in RUNS.items():
        ref[str(etapa)] = {}
        for nome in nomes:
            run = ultimo_run(c, etapa, nome)
            assert run, "falta o run %s (etapa %d)" % (nome, etapa)
            item = {"metricas": {m: round(run.data.metrics[m], 4) for m in METRICAS.get(etapa, ["cv_ap", "cv_auc"])}}
            if nome in PARAMS:
                item["params"] = {p: run.data.params[p] for p in PARAMS[nome]}
            if nome in TOLERANCIAS:
                item["tolerancia"] = TOLERANCIAS[nome]
            if nome in SO_EXISTIR:
                item.pop("metricas")
            ref[str(etapa)][nome] = item
    ref["9"] = {"prova_final": {"teste_ap": round(ultimo_run(c, 9, "prova_final").data.metrics["teste_ap"], 4)}}
    for a in ("champion", "challenger"):
        ref["9"][a] = {"threshold": round(float(c.get_model_version_by_alias(MODELO, a).tags["threshold"]), 4)}
    with open(os.path.join(RAIZ, "liga", "referencia.json"), "w", encoding="utf-8") as fh:
        json.dump(ref, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("escrito: liga/referencia.json")


if __name__ == "__main__":
    main()
