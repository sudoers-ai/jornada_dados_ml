# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.banco import A, C, F, N, V
from liga.conferir import _cliente, conferiu, ultimo_run, referencia
from liga.etapas import ETAPAS
from liga.experimento import MODELO

# As etapas de MLOps (9 a 11) são extra: não contam para a trilha completa.
EXTRA = {9, 10, 11}


def _comecou(cliente, n):
    """A etapa ja tem alguma coisa feita (mesmo que com pendencias)?"""
    try:
        if n <= 8 or n >= 12:
            return any(ultimo_run(cliente, n, nome) for nome in referencia()[str(n)])
        if n in (10, 11):
            return bool(ultimo_run(cliente, n, {10: "api", 11: "monitoramento"}[n]))
        if n == 9:
            return bool(cliente.search_model_versions("name = '%s'" % MODELO))
    except Exception:               # noqa: BLE001
        return False
    return False


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    try:
        cliente = _cliente()
    except Exception:               # noqa: BLE001
        cliente = None
    anterior_ok = True
    for n, nome, _ in ETAPAS:
        ok = conferiu(n)
        extra = n in EXTRA
        if ok:
            if not extra:
                feitas += 1
            estado = "%s✅ concluída%s" % (V, F)
        elif cliente is not None and _comecou(cliente, n):
            estado = "%s⚠️  com pendências: make conferir e=%d%s" % (A, n, F)
        elif n == 10 and anterior_ok:
            estado = "%s⏳ falta rodar o notebook%s" % (A, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        anterior_ok = ok
        marca = "  %s➕ extra (MLOps, opcional)%s" % (C, F) if extra else ""
        print("  Etapa %2d  %-32s %s%s" % (n, nome, estado, marca))
    total = len(ETAPAS) - len(EXTRA)
    print()
    print("  %s  %d de %d que contam" % ("█" * feitas + "░" * (total - feitas), feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os desafios: desafios/desafios.md%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
