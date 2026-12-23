# -*- coding: utf-8 -*-
"""
A conferência contra resultados errados, resultados antigos e resultados certos.
Roda sem Docker e sem pacotes extras: o MLflow é de mentira.

    python3 tests/test_conferencia.py
"""
import contextlib
import io
import json
import os
import re
import runpy
import sys
import types

sys.dont_write_bytecode = True
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
ANSI = re.compile(r"\x1b\[[0-9;]*m")
NAN = float("nan")


def modulo(nome, **atributos):
    m = types.ModuleType(nome)
    m.__dict__.update(atributos)
    sys.modules[nome] = m
    return m


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


# o pacote de mentira evita o liga/__init__, que carrega o ambiente inteiro
modulo("liga", __path__=[os.path.join(RAIZ, "liga")])
modulo("liga.banco", A="", C="", F="", N="", R="", V="", RAIZ=RAIZ)
modulo("liga.experimento", EXPERIMENTO="antifraude", MODELO="antifraude")

import importlib  # noqa: E402

conferir = importlib.import_module("liga.conferir")
REF = json.loads(ler("liga/referencia.json"))

# os parâmetros que a célula da «Sua vez» grava hoje, quando está certa
CERTOS = {
    "imputacao": {"num_estrategia": "median", "num_indicador": "True", "cat_estrategia": "constant"},
    "features": {"features_criadas": "8", "colunas": "22"},
    "escala_pca": {"componentes": "20", "variancia": "0.9541", "variancia_sem_o_ultimo": "0.9487"},
}
# os parâmetros que o notebook da versão anterior gravava
ANTIGOS = {
    "imputacao": {"num": "mediana+indicador", "cat": "desconhecido"},
    "features": {"features_criadas": "8"},
    "escala_pca": {"modelo": "logistica", "escala": "padronizacao", "reducao": "pca_95"},
}


def certos(etapa):
    """Os runs de uma etapa, todos certos."""
    runs = {}
    for nome, esperado in REF[str(etapa)].items():
        params = dict(esperado.get("params", {}))
        params.update(CERTOS.get(nome, {}))
        metricas = dict(esperado.get("metricas", {}))
        if nome == "erro_por_grupo":
            metricas.update(mae_geral=100.0, mae_pior=100.0 * metricas["razao"])
        runs[nome] = [params, metricas]
    return runs


class Cliente:
    def __init__(self, runs):
        self.runs = runs

    def get_experiment_by_name(self, _):
        return types.SimpleNamespace(experiment_id="1")

    def search_runs(self, _ids, filtro, **_):
        nome = re.search(r"run_name = '(\w+)'", filtro).group(1)
        if nome not in self.runs:
            return []
        params, metricas = self.runs[nome]
        return [types.SimpleNamespace(data=types.SimpleNamespace(params=params, metrics=metricas))]


def conferencia(etapa, runs):
    """(aprovou, o texto que o aluno lê)."""
    conferir._cliente = lambda: Cliente(runs)
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        ok = conferir.conferiu(etapa, silencioso=False)
    return ok, ANSI.sub("", saida.getvalue())


FALHAS = []


def exige(condicao, texto):
    if not condicao:
        FALHAS.append(texto)


def aprova(etapa, runs, caso):
    ok, texto = conferencia(etapa, runs)
    exige(ok, "etapa %d devia aprovar: %s\n%s" % (etapa, caso, texto))


def reprova(etapa, runs, caso):
    ok, texto = conferencia(etapa, runs)
    exige(not ok, "etapa %d devia reprovar: %s" % (etapa, caso))
    return texto


def muda(etapa, nome, params=None, metricas=None):
    runs = certos(etapa)
    runs[nome][0].update(params or {})
    runs[nome][1].update(metricas or {})
    return runs


for e in (1, 2, 3, 5, 12, 14):
    aprova(e, certos(e), "os runs certos")

# nan não é um número que confere
for e, nome, m in ((12, "regressao", "reg_r2"), (14, "erro_por_grupo", "razao"), (1, "dummy", "cv_ap")):
    texto = reprova(e, muda(e, nome, metricas={m: NAN}), "%s = nan" % m)
    exige("a conta deu nan: sobrou pedido sem previsão" in texto, "etapa %d: falta a frase do nan" % e)

# etapa 2: a estratégia e o indicador, e não só o número
for caso, params in (("média sem indicador", {"num_estrategia": "mean", "num_indicador": "False"}),
                     ("zero nas numéricas", {"num_estrategia": "constant"}),
                     ("a linha pronta da tabela 2.3", {"num_indicador": "False"}),
                     ("moda nas categóricas", {"cat_estrategia": "most_frequent"})):
    reprova(2, muda(2, "imputacao", params=params), caso)

# etapa 3: quantas colunas entraram
reprova(3, muda(3, "features", params={"colunas": "14"}), "só as colunas do modelo base")

# etapa 5: o PCA é o menor que guarda 95%
reprova(5, muda(5, "escala_pca", params={"variancia": "0.9912", "variancia_sem_o_ultimo": "0.9868"}), "PCA de 99%")
reprova(5, muda(5, "escala_pca", params={"variancia": "0.9010", "variancia_sem_o_ultimo": "0.8900"}), "PCA de 90%")

# etapa 14: a razão é a do próprio run
runs = muda(14, "erro_por_grupo", metricas={"mae_pior": 150.0})
reprova(14, runs, "razao que não é mae_pior / mae_geral")

# run sem métricas: a conferência diz o que passar e continua nos outros
runs = muda(1, "primeiro_modelo")
runs["primeiro_modelo"][1] = {}
runs["dummy"][1]["cv_ap"] = 0.9
texto = reprova(1, runs, "run sem métricas")
exige("a conferência parou" not in texto, "run sem métricas derruba a conferência")
exige("passe resultado= ao registrar_run" in texto, "run sem métricas: falta dizer o que passar")
exige("run 'dummy': o resultado não é" in texto, "os outros runs deixaram de ser conferidos")

# progresso antigo continua valendo
for e, nome in ((2, "imputacao"), (3, "features"), (5, "escala_pca")):
    runs = certos(e)
    runs[nome][0] = dict(ANTIGOS[nome])
    aprova(e, runs, "run gravado pela versão anterior")
aprova(14, certos(14), "run da versão anterior (mesmas métricas)")

# a resposta da 5.5 saiu da aula e do pipeline
for arq in ("scripts/notebooks/05_escala.txt", "liga/pipeline.py"):
    exige("n_components=0.95" not in ler(arq), "%s entrega o PCA de 95%%" % arq)

# quem vai voltar um notebook guarda a cópia antes
for arq in ("README.md", "docs/faq.md"):
    texto = ler(arq)
    for m in re.finditer(r"git checkout (?:-- )?notebooks", texto):
        antes, depois = texto[max(0, m.start() - 400):m.start()], texto[m.end():m.end() + 500]
        exige("entregas/" in antes and "Sua vez" in depois,
              "%s: manda voltar o notebook sem guardar a cópia e trazer a «Sua vez»" % arq)


# ------------------------------------------------ o testar_trilha, sem ambiente
def testar_trilha(args, pendencias):
    """Roda o tests/testar_trilha.py com o ambiente de mentira. Devolve o que o main devolveu."""
    class Nada:
        def __init__(self, *a, **k):
            pass

        def preprocess(self, *a, **k):
            pass

    antes = dict(sys.modules)
    modulo("nbformat", read=lambda *a, **k: object(), write=lambda *a, **k: None)
    modulo("nbconvert")
    modulo("nbconvert.preprocessors", ExecutePreprocessor=Nada)
    modulo("liga.limpar", limpar=lambda: None)
    modulo("liga.etapas", ETAPAS=[(1, "a", "a")], notebook=lambda n: "notebooks/x.ipynb")
    rodou = []

    def conferiu(n, **_):
        rodou.append(n)
        return False                      # antes e depois de rodar: a etapa 1 tem «Sua vez»

    modulo("liga.conferir", SUA_VEZ={(1, "primeiro_modelo"): "1.4"}, conferiu=conferiu,
           pendencias=lambda n: pendencias)
    argv, sys.argv = sys.argv, ["testar_trilha.py"] + args
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            r = runpy.run_path(os.path.join(RAIZ, "tests", "testar_trilha.py"))["main"]()
    finally:
        sys.argv = argv
        sys.modules.clear()
        sys.modules.update(antes)
    return r, rodou


so_a_sua_vez = ["falta o run 'primeiro_modelo' (com a tag etapa=1) no experimento antifraude"]
r, _ = testar_trilha([], so_a_sua_vez)
exige(r == 0, "teste público: só a «Sua vez» pendente devia passar")
r, _ = testar_trilha([], so_a_sua_vez + ["run 'dummy': o resultado não é o do pipeline do roteiro"])
exige(r != 0, "teste público: aceitou uma pendência que não é a da «Sua vez»")
r, rodou = testar_trilha(["--com-solucao"], so_a_sua_vez)
exige(r != 0 and not rodou, "--com-solucao sem a trilha preenchida devia ser erro, antes de rodar")

if FALHAS:
    print("\n".join("❌ " + f for f in FALHAS))
    print("%d falha(s)." % len(FALHAS))
    sys.exit(1)
print("✅ a conferência recusa os resultados errados e mantém o progresso antigo")
