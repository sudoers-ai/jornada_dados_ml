# 🔁 O ciclo de vida do modelo

> ⬅️ [README principal](../README.md)

O CRISP-DM, traduzido para esta trilha:

| Fase | Pergunta | Etapa |
|---|---|---|
| Entendimento do negócio | Que decisão o modelo apoia? (quais 10% revisar) | 1 |
| Entendimento dos dados | Por que falta? O que cada coluna conta? | 1, 2, 3 |
| Preparação | Como viro isto em número sem vazar? | 2, 3, 4, 5 |
| Modelagem | Aprendeu ou decorou? Qual família? | 6, 7 |
| Avaliação | A partir de que nota agir? Vale no futuro? | 8, 9 |
| Implantação | Como outro sistema usa? Como volto atrás? | 9, 10 |
| Operação | O mundo mudou? Quando retreinar? | 11 → volta à 1 |

## As regras que valem em todas as etapas

**1. Tudo que se aprende com dados fica dentro do pipeline.** Mediana, categorias, taxas, médias e
desvios são aprendidos no treino de **cada divisão**. Fora do pipeline, a validação já viu o futuro.

**2. O tempo manda.** A validação treina no passado e avalia no bloco seguinte; o target encoding só
olha para trás; o teste é o fim da linha do tempo.

**3. O teste se abre uma vez.** Toda decisão tomada olhando um número gasta um pouco desse número.

**4. Compare divisão a divisão.** Com poucas fraudes, o AP balança ±0,1. Duas médias não bastam.

**5. Modelo e threshold são um par.** Registrados juntos, promovidos juntos, revertidos juntos.

**6. Um código só.** Treino, validação e API executam o mesmo `arrumar` e o mesmo pipeline.

## Por que a regressão logística e as árvores veem dados diferentes

`montar(modelo, escala=None)` desliga a escala para as árvores. O resto é igual. Uma árvore só
pergunta "é maior que X?", e a resposta não muda com a régua.

## Por que o PCA não entra no modelo final

Na seção 5.5, guardar 95% da variância corta mais da metade das colunas e o AP fica igual. Mas o
modelo passa a falar em componentes, e as etapas 6 (pesos), 7 (importância) e 11 (drift) leem as
colunas pelo nome. Com tão poucas colunas, os nomes valem mais. E o PCA escolhe pela variância, não
pela fraude: quem corta colunas olhando o sinal é a L1 da etapa 6.

## O que fica de fora, de propósito

Busca automática de hiperparâmetros, reamostragem (SMOTE), redes neurais e *feature store* online.
Os três primeiros aparecem nos [desafios](../desafios/desafios.md).
