**Dica 3: como resolver.** Para cada um dos dois modelos, sem mudar nenhum:

```python
r = validar(modelo, X, y)
divisoes = {"ap_divisao_%d" % i: v for i, v in enumerate(r.ap_por_divisao, 1)}
registrar_run(nome, etapa="p2", resultado=r, metricas=divisoes)
```

Depois, compare as divisões: em quantas o desafiante vence? O ganho médio é maior que a variação
entre elas? Grave a sua decisão no run do desafiante, com `tags={"decisao": ...}`, e
`make conferir c=p2`.
