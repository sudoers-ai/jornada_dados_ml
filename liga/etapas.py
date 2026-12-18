# -*- coding: utf-8 -*-
"""A trilha: numero da etapa, nome, pasta do roteiro e notebook."""

ETAPAS = [
    (1,  "O problema e a régua",            "01_o_problema_e_a_regua"),
    (2,  "Imputação",                       "02_imputacao"),
    (3,  "Feature engineering",             "03_feature_engineering"),
    (4,  "Codificação: OHE e TE-OOF",       "04_codificacao"),
    (5,  "Normalização e padronização",     "05_escala"),
    (6,  "Regularização",                   "06_regularizacao"),
    (7,  "Modelagem: três famílias",        "07_modelos"),
    (8,  "Threshold",                       "08_threshold"),
    (9,  "Prova final e registro",          "09_registro"),
    (10, "A API",                           "10_api"),
    (11, "Monitoramento e retreino",        "11_monitoramento"),
    (12, "Regressão",                       "12_regressao"),
    (13, "Agrupamento",                     "13_agrupamento"),
    (14, "Erro por grupo",                  "14_erro_por_grupo"),
]


def pasta(n):
    return "trilha/%s" % ETAPAS[n - 1][2]


def notebook(n):
    return "notebooks/%s.ipynb" % ETAPAS[n - 1][2]
