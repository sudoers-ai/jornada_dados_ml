**Dica 3: como resolver.** No lugar do `fit` e da conta da acurácia:

```python
import numpy as np
from sklearn.dummy import DummyClassifier
from liga.validacao import validar

def acuracia(r):
    m = ~np.isnan(r.oof)
    return float(((r.oof[m] >= 0.5) == r.y[m]).mean())

r = validar(modelo, X, y)
registrar_run("j2_modelo", etapa="j2", resultado=r, metricas={"acuracia": acuracia(r)})
b = validar(DummyClassifier(strategy="prior"), X, y)
registrar_run("j2_baseline", etapa="j2", resultado=b, metricas={"acuracia": acuracia(b)})
```

Rode, compare os dois no MLflow e `make conferir c=j2`.
