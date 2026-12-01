# 📊 Os dados

> ⬅️ [README principal](../README.md)

Os dados são **sintéticos**: o universo da Liga Sudoers, com o mesmo gerador e a mesma semente dos
repositórios NoSQL e de modelagem. Nenhuma pessoa é real. As datas são fixas (a "foto" é de 01/09/2026), para que os números do roteiro
sejam sempre os mesmos.

```text
gerador/  →  transacional  →  ETL  →  star schema  →  analytics.ds_pedido_fraude  →  ml.pedidos
```

Tudo até `ds_pedido_fraude` vem de
[`jornada_dados_modelagem_ds`](https://github.com/sudoers-ai/jornada_dados_modelagem_ds). A última
tabela, [`ml.pedidos`](../carga/analytics/03_ml_pedidos.sql), é desta disciplina.

## As colunas de `ml.pedidos`

| Grupo | Colunas |
|---|---|
| Identificação | `id_pedido`, `id_pessoa`, `dt_venda` |
| O pedido | `valor_total`, `qtd_itens`, `qtd_categorias`, `peso_kg`, `forma_pagamento`, `categoria_principal` |
| De onde e com o quê | `uf_compra`, `geohash5`, `device_id`, `dispositivo_modelo`, `dispositivo_sistema`, `is_fora_da_area`, `is_uf_diferente_do_cadastro`, `is_dispositivo_novo`, `qtd_outras_contas_no_dispositivo` |
| O cliente, no início do dia | `dias_de_cadastro`, `qtd_pedidos_total`, `qtd_pedidos_30d`, `valor_medio_pedido`, `dias_desde_ultimo_pedido`, `qtd_dispositivos` |
| Rótulo e divisão | `is_fraude`, `particao` |

`id_pedido`, `id_pessoa` e `geohash5` **não** entram no modelo.

## As falhas de coleta são simuladas

| Coluna | Falta em | Mecanismo |
|---|---|---|
| `peso_kg` | 6% | ao acaso (MCAR) |
| `valor_medio_pedido`, `dias_desde_ultimo_pedido` | 1ª compra | explicada por outra coluna (MAR) — esta é natural, e não simulada |
| `dispositivo_modelo`, `dispositivo_sistema` | 3% dos pedidos comuns, 30% dos de cartão clonado | o próprio sinal (MNAR) |

A falha MNAR é plantada a partir do **motivo da fraude confirmada**. É uma simplificação didática: no
mundo real ninguém conhece o mecanismo, e é por isso que se examina a taxa de fraude nos nulos.

## O teste já foi visto por quem fez a disciplina

Para desenhar a trilha, o autor explorou estes dados, **inclusive o teste**, antes de fixar o
roteiro: a falha MNAR e a lista de modelos candidatos vêm dessa exploração. Para **você** o teste é
novo. Mas o AP de 0,757 da etapa 9 não deve ser lido como a estimativa perfeitamente isenta de um
projeto real. A partição `sem_rotulo`, da etapa 11, não foi usada em nenhuma escolha.

## Poucas fraudes

São 235 no treino, 117 no teste e 13 na última semana. É pouco, e é realista. A trilha usa isso a
favor: você aprende a **não** comemorar diferenças que são ruído.
