# -*- coding: utf-8 -*-
"""
A prova de cada etapa.

    make conferir e=4        (no terminal)
    conferir(4)              (no notebook)
    make conferir            (todas)

A conferencia olha o ESTADO, nao o que voce digitou:

  etapas 1 a 8   os runs que voce gravou no MLflow: existem? com as metricas
                 certas? Como os dados e as sementes sao fixos, o repositorio
                 sabe que numero cada etapa tem que dar (liga/referencia.json).
                 Se o seu numero for diferente, alguma coisa no pipeline nao
                 e o que o roteiro pede - e a conferencia da uma pista.
  etapa 9        o Model Registry: versoes, aliases, threshold, e se o modelo
                 carrega e preve.
  etapa 10       a API: esta no ar, serve a versao certa e devolve a mesma
                 probabilidade que o modelo da quando carregado direto. E o run
                 'api', que guarda o que VOCE viu a API responder (a etapa 9
                 ja deixa a API pronta: sem ele, pular a 10 passaria).
  etapa 11       o run de monitoramento e a versao retreinada (@candidato).
"""
import json
import os
import sys

from liga.banco import A, C, F, N, R, RAIZ, V
from liga.etapas import ETAPAS, notebook, pasta
from liga.experimento import EXPERIMENTO, MODELO

TOLERANCIA = 0.005
# nan não é maior nem menor que nada: toda comparação daqui é escrita como «está perto?»,
# que com nan responde não. Assim ele reprova em vez de passar despercebido.
NAN = "a conta deu nan: sobrou pedido sem previsão"
_REF = None


def referencia():
    global _REF
    if _REF is None:
        with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
            _REF = json.load(fh)
    return _REF


# Pistas para quando o numero nao bate: (etapa, run) -> texto
PISTAS = {
    (1, "primeiro_modelo"): "a validação é temporal (TimeSeriesSplit, 5 divisões), com o treino em ordem de data, "
                            "e o modelo usa só as colunas numéricas e booleanas",
    (2, "imputacao"): "volte à tabela da seção 2.1: nas categóricas, a própria falta é um sinal; nas "
                      "numéricas, o indicador de nulo vai ligado",
    (3, "features"): "o modelo com as oito recebe as colunas do modelo base e também as criadas",
    (4, "codificacao"): "o codificador do device_id é o que só usa o passado (seção 4.2), e ele entra DENTRO "
                        "do pipeline",
    (5, "escala"): "o bloco numérico termina em StandardScaler(), depois do imputer",
    (5, "escala_pca"): "o número de componentes é o menor em que a variância acumulada chega a 95% "
                       "(seção 5.5), e o PCA entra DENTRO do pipeline, entre o preparo e o modelo",
    (6, "regularizacao"): "a penalidade e o C são os de maior AP fora da amostra na tabela da seção 6.1",
    (7, "random_forest"): "use os pipelines de liga.pipeline.candidatos(), sem alterar parâmetros",
    (8, "threshold"): "o threshold sai das probabilidades FORA DA AMOSTRA (r.oof) do modelo campeão, "
                      "pelo critério da capacidade: a equipe só revisa 10% dos pedidos",
    (12, "regressao"): "o R² compara o erro do modelo com o erro de chutar a média, nos pedidos avaliados "
                       "(seção 12.4)",
    (13, "agrupamento"): "o menor k em que nenhum grupo passa de 30% dos pedidos (seção 13.3)",
    (14, "erro_por_grupo"): "a razão é o erro médio do pior grupo comparado com o erro médio geral (seção 14.2)",
}

# os runs que dependem da «Sua vez»: (etapa, run) -> a secao do notebook em que ela esta
SUA_VEZ = {(1, "primeiro_modelo"): "1.4", (2, "imputacao"): "2.4", (3, "features"): "3.3",
           (4, "codificacao"): "4.4", (5, "escala_pca"): "5.5", (6, "regularizacao"): "6.4",
           (7, "logistica_l1"): "7.4", (7, "random_forest"): "7.4", (7, "boosting"): "7.4",
           (8, "threshold"): "8.4", (12, "regressao"): "12.4", (13, "agrupamento"): "13.3",
           (14, "erro_por_grupo"): "14.2"}
# nestas, o proprio numero e a resposta: a conferencia nao o mostra quando nao bate
SEM_ESPERADO = {(8, "threshold"), (12, "regressao"), (14, "erro_por_grupo")}
# o que a «Sua vez» tem que deixar no run, além do número: (etapa, run) -> {parâmetro: valor}
EXIGIDOS = {
    (2, "imputacao"): {"num_estrategia": "median", "num_indicador": "True", "cat_estrategia": "constant"},
    (3, "features"): {"colunas": "22"},
}
# progresso antigo continua valendo: o run que o notebook da versão anterior gravava não tem os
# parâmetros novos. Ele é reconhecido por estes, e só quando nenhum dos novos está lá.
ANTIGOS = {
    (2, "imputacao"): ({"num": "mediana+indicador", "cat": "desconhecido"}, ("num_estrategia",)),
    (3, "features"): ({"features_criadas": "8"}, ("colunas",)),
    (5, "escala_pca"): ({"reducao": "pca_95"}, ("variancia",)),
}


class _Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)

    def aviso(self, texto):
        self.linhas.append("  %s⚠️  %s%s" % (A, texto, F))


def _cliente():
    import mlflow
    from mlflow import MlflowClient
    uri = os.getenv("MLFLOW_TRACKING_URI", "http://mlflow:5000")
    mlflow.set_tracking_uri(uri)
    return MlflowClient(tracking_uri=uri)


def ultimo_run(cliente, etapa, nome):
    """O run mais recente, terminado, com aquele nome e aquela etapa. None se nao houver."""
    exp = cliente.get_experiment_by_name(EXPERIMENTO)
    if exp is None:
        return None
    runs = cliente.search_runs(
        [exp.experiment_id],
        "tags.etapa = '%d' and attributes.run_name = '%s' and attributes.status = 'FINISHED'" % (etapa, nome),
        order_by=["attributes.start_time DESC"], max_results=1)
    return runs[0] if runs else None


def _f(v):
    return ("%.3f" % v).replace(".", ",")


def _perto(achado, esperado, tolerancia):
    return abs(achado - esperado) <= tolerancia          # com nan é sempre False


def _se_nan(*valores):
    """A linha que explica o nan, para juntar ao erro."""
    return [NAN] if any(v != v for v in valores) else []


def _numero(dicionario, chave):
    try:
        return float(dicionario.get(chave, "nan"))
    except (TypeError, ValueError):
        return float("nan")


def _run_antigo(etapa, nome, params):
    if (etapa, nome) not in ANTIGOS:
        return False
    iguais, novos = ANTIGOS[(etapa, nome)]
    return (all(str(params.get(p)) == v for p, v in iguais.items())
            and not any(p in params for p in novos))


def _confere_o_feito(rel, etapa, nome, run):
    """O que o número sozinho não mostra: como a «Sua vez» foi feita."""
    params = run.data.params
    pista = "confira: " + PISTAS.get((etapa, nome), "o roteiro da etapa")
    if not _run_antigo(etapa, nome, params):
        for p, v in EXIGIDOS.get((etapa, nome), {}).items():
            achado = params.get(p)
            if achado is None:
                rel.erro("run '%s': falta o parâmetro '%s'" % (nome, p),
                         "rode a célula da «Sua vez» e a seguinte, como estão no notebook")
            elif str(achado) != v:
                rel.erro("run '%s': o parâmetro %s = %s não é o que a etapa pede" % (nome, p, achado), pista)
        if (etapa, nome) == (5, "escala_pca"):
            com, sem = _numero(params, "variancia"), _numero(params, "variancia_sem_o_ultimo")
            if not sem < 0.95 <= com:
                rel.erro("run '%s': o número de componentes não é o menor que guarda 95%% da variância"
                         % nome, pista)
    if (etapa, nome) == (14, "erro_por_grupo"):
        razao, geral, pior = (_numero(run.data.metrics, k) for k in ("razao", "mae_geral", "mae_pior"))
        if not (geral > 0 and _perto(razao, pior / geral, 0.01)):
            rel.erro("run '%s': a razao não é o erro do pior grupo comparado com o erro geral deste run" % nome,
                     *(_se_nan(razao, geral, pior) + [pista]))


def _runs_da_etapa(rel, cliente, etapa):
    """Confere os runs de uma etapa contra a referencia: existencia, parametros e metricas."""
    for nome, esperado in referencia()[str(etapa)].items():
        run = ultimo_run(cliente, etapa, nome)
        if run is None:
            secao = SUA_VEZ.get((etapa, nome))
            rel.erro("falta o run '%s' (com a tag etapa=%d) no experimento %s" % (nome, etapa, EXPERIMENTO),
                     "preencha a «Sua vez» da seção %s no notebook %s e rode as células" % (secao, notebook(etapa))
                     if secao else "ele é gravado no notebook %s" % notebook(etapa))
            continue
        rel.ok("run '%s' gravado no MLflow" % nome)
        for p, v in esperado.get("params", {}).items():
            achado = run.data.params.get(p)
            if achado is None:
                rel.erro("run '%s': falta o parâmetro '%s'" % (nome, p))
            elif str(achado) != str(v):
                rel.erro("run '%s': o parâmetro %s = %s não é o que a etapa pede" % (nome, p, achado),
                         "confira: " + PISTAS.get((etapa, nome), "o roteiro da etapa"))
        antes = len(rel.pend)
        _confere_o_feito(rel, etapa, nome, run)
        como_pedido = len(rel.pend) == antes
        ruins, faltam = [], []
        for m, v in esperado.get("metricas", {}).items():
            achado = run.data.metrics.get(m)
            if achado is None:
                faltam.append(m)
                rel.erro("run '%s': falta a métrica '%s'" % (nome, m),
                         "passe %s= ao registrar_run, como no notebook da etapa"
                         % ("resultado" if m.startswith("cv_") else "metricas"))
            elif not _perto(achado, v, esperado.get("tolerancia", TOLERANCIA)):
                ruins.append((m, achado, v))
        if ruins:
            m, achado, v = ruins[0]
            if (etapa, nome) in SEM_ESPERADO:
                detalhes = ["%s = %s não é o valor que a etapa dá" % (m, _f(achado))]
            else:
                detalhes = ["%s = %s, esperado %s (±%s)"
                            % (m, _f(achado), _f(v), _f(esperado.get("tolerancia", TOLERANCIA)))]
            detalhes = _se_nan(achado) or detalhes
            if achado < v - 0.03 and (etapa, nome) == (4, "codificacao"):
                detalhes.append("um número tão abaixo do esperado é a marca do target encoding ingênuo")
            if (etapa, nome) in PISTAS:
                detalhes.append("confira: " + PISTAS[(etapa, nome)])
            rel.erro("run '%s': o resultado não é o do pipeline do roteiro" % nome, *detalhes)
        elif esperado.get("metricas") and como_pedido and not faltam:
            principal = next(iter(esperado["metricas"]))
            rel.ok("run '%s': %s = %s, como esperado" % (nome, principal, _f(run.data.metrics[principal])))


def _etapa_9(rel, cliente):
    import mlflow
    from mlflow.exceptions import MlflowException
    from liga.dados import dados
    try:
        cliente.get_registered_model(MODELO)
    except MlflowException:
        rel.erro("o modelo '%s' ainda não existe no Model Registry" % MODELO,
                 "ele é registrado no notebook %s" % notebook(9))
        return
    versoes = cliente.search_model_versions("name = '%s'" % MODELO)
    if len(versoes) < 2:
        rel.erro("o modelo '%s' tem %d versão; o roteiro registra duas (campeão e desafiante)"
                 % (MODELO, len(versoes)))
    else:
        rel.ok("modelo '%s' registrado, com %d versões" % (MODELO, len(versoes)))
    ref = referencia()["9"]
    X, _ = dados()
    for alias in ("champion", "challenger"):
        try:
            mv = cliente.get_model_version_by_alias(MODELO, alias)
        except MlflowException:
            rel.erro("nenhuma versão tem o alias @%s" % alias,
                     "use client.set_registered_model_alias('%s', '%s', <versão>)" % (MODELO, alias))
            continue
        rel.ok("alias @%s aponta para a versão %s" % (alias, mv.version))
        t = mv.tags.get("threshold")
        if t is None:
            rel.erro("a versão %s (@%s) não tem a tag 'threshold'" % (mv.version, alias),
                     "sem ela a API não sabe a partir de que probabilidade mandar revisar")
            continue
        esperado = ref[alias]["threshold"]
        if not _perto(float(t), esperado, 0.01):
            rel.erro("@%s: threshold %s, esperado %s" % (alias, _f(float(t)), _f(esperado)),
                     *_se_nan(float(t)),
                     "o threshold de cada versão sai das probabilidades fora da amostra DELA (quantil 90%)")
        else:
            rel.ok("@%s: threshold %s gravado na versão" % (alias, _f(float(t))))
        try:
            modelo = mlflow.sklearn.load_model("models:/%s@%s" % (MODELO, alias))
            p = modelo.predict_proba(X.head(50))[:, 1]
            assert len(p) == 50 and 0 <= p.min() and p.max() <= 1
            rel.ok("@%s carrega do registry e prevê" % alias)
        except Exception as e:      # noqa: BLE001
            rel.erro("@%s não carregou ou não conseguiu prever: %s" % (alias, str(e).splitlines()[0][:120]))
    run = ultimo_run(cliente, 9, "prova_final")
    if run is None:
        rel.erro("falta o run 'prova_final' (etapa 9), com as medidas no conjunto de teste")
    else:
        achado, esperado = run.data.metrics.get("teste_ap"), ref["prova_final"]["teste_ap"]
        if achado is None or not _perto(achado, esperado, TOLERANCIA):
            rel.erro("run 'prova_final': teste_ap = %s, esperado %s"
                     % ("ausente" if achado is None else _f(achado), _f(esperado)),
                     *([] if achado is None else _se_nan(achado)))
        else:
            rel.ok("run 'prova_final': teste_ap = %s, como esperado" % _f(achado))


def _etapa_10(rel, cliente):
    import mlflow
    import numpy as np
    import requests
    from mlflow.exceptions import MlflowException
    from liga.dados import dados

    url = os.getenv("API_URL", "http://api:8000")
    try:
        saude = requests.get(url + "/health", timeout=10).json()
    except Exception as e:          # noqa: BLE001
        rel.erro("a API não respondeu em %s/health" % url, "veja: make status  e  make logs s=api",
                 str(e).splitlines()[0][:120])
        return
    rel.ok("a API está no ar")
    try:
        mv = cliente.get_model_version_by_alias(MODELO, "champion")
    except MlflowException:
        rel.erro("não há versão com o alias @champion no registry", "faça a etapa 9 antes")
        return
    try:
        requests.post(url + "/recarregar", timeout=60)
        info = requests.get(url + "/modelo", timeout=10).json()
    except Exception as e:          # noqa: BLE001
        rel.erro("a API não respondeu em /modelo: %s" % str(e).splitlines()[0][:120])
        return
    servida = (info.get("champion") or {}).get("versao")
    if str(servida) != str(mv.version):
        rel.erro("a API serve a versão %s, mas o @champion do registry é a versão %s" % (servida, mv.version),
                 "chame POST /recarregar depois de mudar um alias")
        return
    rel.ok("a API serve a versão %s, a mesma do @champion no registry" % mv.version)

    X, _ = dados()
    amostra = X.tail(25)
    pedidos = json.loads(amostra.to_json(orient="records", date_format="iso"))
    try:
        resposta = requests.post(url + "/predict", json={"pedidos": pedidos}, timeout=60)
        resposta.raise_for_status()
        corpo = resposta.json()
    except Exception as e:          # noqa: BLE001
        rel.erro("POST /predict falhou: %s" % str(e).splitlines()[0][:140])
        return
    da_api = np.array([r["probabilidade"] for r in corpo["resultados"]])
    local = mlflow.sklearn.load_model("models:/%s@champion" % MODELO).predict_proba(amostra)[:, 1]
    if len(da_api) != len(local) or not np.abs(da_api - local).max() <= 1e-6:
        rel.erro("a probabilidade da API é diferente da do modelo carregado direto do registry",
                 *([NAN] if np.isnan(da_api).any() or np.isnan(local).any() else []),
                 "o pedido tem que passar pela mesma função `arrumar` usada no treino")
    else:
        rel.ok("/predict: 25 pedidos, mesma probabilidade do modelo carregado do registry")
    t = float(mv.tags.get("threshold", "nan"))
    decisoes = [r["revisar"] for r in corpo["resultados"]]
    da_resposta = _numero(corpo, "threshold")
    if not _perto(da_resposta, t, 1e-9) or decisoes != [bool(p >= t) for p in da_api]:
        rel.erro("a decisão 'revisar' não segue o threshold gravado na versão (%s)" % _f(t),
                 *_se_nan(da_resposta, t))
    else:
        rel.ok("/predict: a decisão 'revisar' usa o threshold da versão (%s)" % _f(t))
    ruim = requests.post(url + "/predict", json={"pedidos": [{"valor_total": "caro"}]}, timeout=10)
    if ruim.status_code != 422:
        rel.erro("um pedido inválido deveria ser recusado com 422, e voltou %d" % ruim.status_code)
    else:
        rel.ok("pedido inválido é recusado com 422 (o contrato de entrada funciona)")
    if info.get("challenger"):
        outro = requests.post(url + "/predict", params={"alias": "challenger"}, json={"pedidos": pedidos[:3]},
                              timeout=60)
        if outro.status_code == 200:
            rel.ok("/predict?alias=challenger responde com a versão %s" % outro.json().get("versao"))
        else:
            rel.erro("/predict?alias=challenger voltou %d" % outro.status_code)
    _run_da_api(rel, cliente, mv)


def _run_da_api(rel, cliente, campeao):
    """O run 'api' (secao 10.8): as notas, o desafiante em sombra, a promocao e o rollback."""
    import mlflow
    from liga.dados import pedidos_novos
    run = ultimo_run(cliente, 10, "api")
    if run is None:
        rel.erro("falta o run 'api' (com a tag etapa=10) no experimento %s" % EXPERIMENTO,
                 "ele é gravado na seção 10.8 do notebook %s" % notebook(10))
        return
    p, m = run.data.params, run.data.metrics
    faltam = [k for k in ("versao", "desafiante", "promovida", "voltou", "pedido_invalido") if k not in p]
    faltam += [k for k in ("nota_media", "nota_primeiro") if k not in m]
    if faltam:
        rel.erro("run 'api': falta %s" % ", ".join(faltam), "rode a seção 10.8 como está no roteiro")
        return
    if p["pedido_invalido"] != "422":
        rel.erro("run 'api': o pedido inválido voltou %s, e devia voltar 422" % p["pedido_invalido"],
                 "rode a seção 10.4 antes da 10.8")
    if p["versao"] == p["desafiante"] or p["promovida"] != p["desafiante"] or p["voltou"] != p["versao"]:
        rel.erro("run 'api': a promoção e o rollback não fecham (no ar: %s; promovida: %s; voltou: %s)"
                 % (p["versao"], p["promovida"], p["voltou"]), "rode a 10.5, a 10.6 e a 10.8, nesta ordem")
    else:
        rel.ok("run 'api': a versão %s foi promovida e o rollback devolveu a %s" % (p["promovida"], p["voltou"]))
    try:
        notas = mlflow.sklearn.load_model("models:/%s/%s" % (MODELO, p["versao"])).predict_proba(pedidos_novos())[:, 1]
    except Exception as e:          # noqa: BLE001
        rel.erro("run 'api': não consegui carregar a versão %s: %s" % (p["versao"], str(e).splitlines()[0][:120]),
                 "refez a etapa 9? rode o notebook da etapa 10 de novo")
        return
    if not (_perto(m["nota_media"], notas.mean(), 1e-6) and _perto(m["nota_primeiro"], notas[0], 1e-6)):
        rel.erro("run 'api': as notas gravadas não são as que a versão %s dá aos pedidos novos" % p["versao"],
                 *_se_nan(m["nota_media"], m["nota_primeiro"], notas.mean()),
                 "rode o notebook inteiro: Kernel → Restart and Run All")
    else:
        rel.ok("run 'api': as notas gravadas são as da versão %s (média %s)" % (p["versao"], _f(m["nota_media"])))
    if p["versao"] != str(campeao.version):
        rel.aviso("o run 'api' é da versão %s, e o @champion agora é a %s" % (p["versao"], campeao.version))


def _etapa_11(rel, cliente):
    from mlflow.exceptions import MlflowException
    _runs_da_etapa(rel, cliente, 11)
    try:
        mv = cliente.get_model_version_by_alias(MODELO, "candidato")
    except MlflowException:
        rel.erro("nenhuma versão tem o alias @candidato (o modelo retreinado)")
        return
    rel.ok("o retreino virou a versão %s, com o alias @candidato" % mv.version)
    if "threshold" in mv.tags:
        rel.ok("@candidato: threshold %s gravado na versão" % _f(float(mv.tags["threshold"])))
    else:
        rel.erro("a versão %s (@candidato) não tem a tag 'threshold'" % mv.version)


def _relatorio(etapa):
    rel = _Relatorio()
    try:
        cliente = _cliente()
        if etapa <= 8 or etapa >= 12:
            _runs_da_etapa(rel, cliente, etapa)
        elif etapa == 9:
            _etapa_9(rel, cliente)
        elif etapa == 10:
            _etapa_10(rel, cliente)
        else:
            _etapa_11(rel, cliente)
    except Exception as e:          # noqa: BLE001
        rel.erro("a conferência parou: %s" % (str(e).splitlines() or [repr(e)])[0][:140],
                 "o MLflow está no ar? make status")
    return rel


def pendencias(etapa):
    """O texto de cada item pendente da etapa, sem imprimir."""
    return _relatorio(int(etapa)).pend


def conferir(etapa=None):
    """Confere uma etapa (ou todas) e mostra o relatorio."""
    conferiu(etapa, silencioso=False)


def conferiu(etapa=None, silencioso=True):
    """Confere e devolve True se estiver tudo certo (sem imprimir, por padrao)."""
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, _, _ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Não conheço a etapa '%s'.%s Use um número de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    rel = _relatorio(etapa)
    if not silencioso:
        nome = ETAPAS[etapa - 1][1]
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, nome, F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s❌ %d pendência(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), etapa, F))
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo "
                  "resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=%d` para ver o que falta "
                  "e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia "
                  "no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o "
                  "Cogno responde com uma dica enigmática, nunca com a resposta pronta." % etapa)
        else:
            print("%s✅ Etapa %d concluída!%s" % (V, etapa, F))
        print()
    return not rel.pend


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
