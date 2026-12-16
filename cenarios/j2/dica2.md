**Dica 2: o que está errado.** Com 7% de fraude, dizer "não" para tudo já acerta 93%: a acurácia
não enxerga a fraude. A medida da equipe é a precisão média (`cv_ap` no MLflow), que olha se as fraudes ficam no
topo da lista. E ela tem que vir de fora da amostra, com a régua da trilha: `validar(modelo, X, y)`.
O baseline é um `DummyClassifier(strategy="prior")`, medido do mesmo jeito.
