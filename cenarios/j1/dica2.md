**Dica 2: o que está errado.** O `OneHotEncoder` aprende, no `fit`, as categorias que existem no
treino. `pix_parcelado` não existia. Do jeito que está (`handle_unknown="error"`, o padrão), ele se
recusa a transformar o que não conhece. Tirar a coluna ou trocar o valor dos pedidos esconde o
problema e muda as notas de todo mundo.
