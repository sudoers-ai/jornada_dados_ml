# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os notebooks dizem a MESMA coisa. Roda sem Docker:

    make testar-docs

  1. todo link relativo e ancora interna citados nos .md existem;
  2. todo `make <alvo>` citado existe, e todo e=N e uma etapa;
  3. todo arquivo `pasta/arquivo` citado em codigo no texto existe;
  4. os notebooks estao em dia com scripts/notebooks/ e SEM saida;
  5. todo numero "cv_ap/threshold/teste_ap = x" dos roteiros e o de liga/referencia.json;
  6. o gabarito (alvo, arquivos e mencao em mensagem) nao voltou ao repositorio publico.
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros, n_links, n_make, n_num = [], 0, 0, 0


def ler(c):
    with open(os.path.join(RAIZ, c), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in {".git", "saida", "entregas", ".ipynb_checkpoints"}]
        for n in sorted(nomes):
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def ancora(titulo):
    t = re.sub(r"[`*]", "", titulo.strip().lower())
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def ancoras(md):
    return {ancora(t) for t in re.findall(r"^#+ (.*)$", ler(md), re.M)}


_mk = ler("Makefile") + ("\n" + ler("liga.mk") if os.path.exists(os.path.join(RAIZ, "liga.mk")) else "")
alvos = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
etapas = sorted(d for d in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"\d\d_", d))
textos = [(m, ler(m)) for m in arquivos(".md")] + [
    (n, "\n".join("".join(c["source"]) for c in json.loads(ler(n))["cells"] if c["cell_type"] == "markdown"))
    for n in arquivos(".ipynb")]

for arq, texto in textos:
    for alvo in re.findall(r"\]\(([^)\s]+)", re.sub(r"```.*?```", "", texto, flags=re.S)):
        if re.match(r"(https?|mailto):", alvo):
            continue
        n_links += 1
        caminho, _, anc = unquote(alvo).partition("#")
        destino = os.path.normpath(os.path.join(os.path.dirname(arq), caminho)) if caminho else arq
        if not os.path.exists(os.path.join(RAIZ, destino)):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))
        elif anc and destino.endswith(".md") and anc not in ancoras(destino):
            erros.append("%s: ancora inexistente -> %s" % (arq, alvo))
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos:
            erros.append("%s: `make %s` nao existe" % (arq, alvo))
        for e in re.findall(r"\be=(\d+)", resto):
            if not 1 <= int(e) <= len(etapas):
                erros.append("%s: etapa %s nao existe" % (arq, e))
    for c in re.findall(r"`((?:notebooks|liga|api|carga|scripts|docs|trilha|tests)/[\w./-]+\.\w+)`", texto):
        if not os.path.exists(os.path.join(RAIZ, c)):
            erros.append("%s: arquivo citado nao existe -> %s" % (arq, c))

for fonte in arquivos(".txt"):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    cel = json.loads(ler(nb))["cells"]
    blocos = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    if blocos != ["".join(c["source"]).strip() for c in cel]:
        erros.append("%s: desatualizado (rode make notebooks)" % nb)
    if any(c.get("outputs") or c.get("execution_count") for c in cel if c["cell_type"] == "code"):
        erros.append("%s: tem saida (rode make notebooks)" % nb)

# a «Sua vez»: cada etapa que conta tem uma celula "# SUA VEZ", e as variaveis dela vem vazias
for i, d in enumerate(etapas, 1):
    cel = json.loads(ler("notebooks/%s.ipynb" % d))["cells"]
    lacunas = ["".join(c["source"]) for c in cel
               if c["cell_type"] == "code" and "".join(c["source"]).startswith("# SUA VEZ")]
    if len(lacunas) != (0 if i in (9, 10, 11) else 1):
        erros.append("notebooks/%s.ipynb: %d celula(s) «SUA VEZ»" % (d, len(lacunas)))
    for linha in "\n".join(lacunas).splitlines():
        if linha.strip() and not linha.startswith("#") and not re.match(r"\w+ = None\b", linha):
            erros.append("notebooks/%s.ipynb: a «Sua vez» veio preenchida: %s" % (d, linha.strip()))

ref = json.loads(ler("liga/referencia.json"))
for i, d in enumerate(etapas, 1):
    for run, m, x in re.findall(r"run '(\w+)': (\w+) = (\d,\d+), como esperado", ler("trilha/%s/README.md" % d)):
        n_num += 1
        item = ref.get(str(i), {}).get(run, {})
        esperado = item.get("metricas", item).get(m)
        if esperado is None or abs(esperado - float(x.replace(",", "."))) > 0.00051:
            erros.append("trilha/%s: %s %s = %s, referencia %s" % (d, run, m, x, esperado))

# o gabarito e privado: nem o alvo, nem os arquivos, nem a mencao podem voltar
for raiz, pastas, nomes in os.walk(RAIZ):
    pastas[:] = [p for p in pastas if p not in {".git", "saida", "entregas", "chamados", "__pycache__",
                                                ".ipynb_checkpoints"}]
    for n in sorted(pastas + nomes):
        if "gabarito" in n.lower():
            erros.append("%s: arquivo de gabarito no publico" % os.path.relpath(os.path.join(raiz, n), RAIZ))
for alvo in sorted(a for a in alvos if a.startswith("gabarito")):
    erros.append("Makefile: o alvo `make %s` voltou ao publico" % alvo)
for arq in list(arquivos(".py")) + list(arquivos(".sh")):
    if not arq.startswith(("tests" + os.sep, "carga" + os.sep)) and "make gabarito" in ler(arq):
        erros.append("%s: mensagem oferece `make gabarito`" % arq)

print("links: %d   comandos make: %d   numeros: %d   etapas: %d" % (n_links, n_make, n_num, len(etapas)))
for e in erros:
    print("%s❌%s %s" % (R, F, e))
if erros:
    sys.exit(1)
print("%s✅ Documentação e notebooks consistentes.%s" % (V, F))
