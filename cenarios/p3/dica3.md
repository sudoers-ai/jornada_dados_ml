**Dica 3: como resolver.** Nos pedidos em que o nulo é falha de coleta (um estado, a partir de um
dia), e só neles, o modelo não pode ler "aparelho escondido". Troque o nulo, nesses pedidos, por um
valor que o modelo nunca viu: o `OneHotEncoder` do pipeline ignora categoria nova (vira zeros, e não
"desconhecido"). Não mexa nos outros pedidos, no modelo nem no threshold. Meça de novo e grave
`fpr_MG`, `fpr_RJ` e `fpr_SP` com `registrar_run("p3_por_estado", etapa="p3", metricas=...)`.
