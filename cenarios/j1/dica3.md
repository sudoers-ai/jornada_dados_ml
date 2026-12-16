**Dica 3: como resolver.** Troque o codificador por
`OneHotEncoder(handle_unknown="ignore", sparse_output=False)`: a categoria nova vira zeros nas
colunas de `forma_pagamento`, e o resto do pedido continua contando. É o que o pipeline da trilha
(`liga/pipeline.py`) já faz. Rode `make rodar f=chamados/j1.py` e `make conferir c=j1`.
