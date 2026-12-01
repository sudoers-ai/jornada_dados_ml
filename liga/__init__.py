# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina. Nos notebooks:

    from liga import sql, dados, validar, registrar_run, conferir, progresso

    sql("SELECT ...")            -> um DataFrame com o resultado
    dados()                      -> X, y de TREINO (o teste fica guardado)
    validar(pipeline, X, y)      -> validacao cruzada TEMPORAL do pipeline
    registrar_run(nome, ...)     -> grava o resultado no MLflow
    conferir(3)                  -> a prova da etapa 3
    progresso()                  -> o seu placar na trilha

O codigo de cada uma esta em liga/*.py: sao poucas linhas, e a etapa 1
constroi as duas principais (validar e registrar_run) na sua frente.
"""
from liga.banco import executar, sql                         # noqa: F401
from liga.dados import dados, dados_de_teste, pedidos_novos, rotulos_que_chegaram, arrumar  # noqa: F401
from liga.validacao import validar, medir                    # noqa: F401
from liga.experimento import registrar_run, registrar_versao, EXPERIMENTO, MODELO  # noqa: F401
from liga.conferir import conferir                           # noqa: F401
from liga.progresso import progresso                         # noqa: F401
from liga.pipeline import montar, candidatos                 # noqa: F401
