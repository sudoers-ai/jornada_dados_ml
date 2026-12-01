# 🔗 Integração com os outros repositórios (opcional)

> ⬅️ [README principal](../README.md)

> 🛑 **Nada aqui é necessário para concluir a disciplina.**

| Repositório | O que ensina | Como se liga a este |
|---|---|---|
| [`liga_sudoers`](https://github.com/sudoers-ai/liga_sudoers) | OLTP, DW e ETL tradicionais | o ponto de partida |
| [`jornada_dados`](https://github.com/sudoers-ai/jornada_dados) | CDC, Kafka, Spark, Delta Lake, dbt, Airflow | onde o retreino da etapa 11 seria agendado |
| [`jornada_dados_sql`](https://github.com/sudoers-ai/jornada_dados_sql) | SQL | ler as tabelas do DW |
| [`jornada_dados_nosql`](https://github.com/sudoers-ai/jornada_dados_nosql) | cinco bancos não relacionais | o grafo de aparelhos é uma feature de fraude |
| [`jornada_dados_modelagem`](https://github.com/sudoers-ai/jornada_dados_modelagem) | modelagem transacional e dimensional | constrói o DW |
| [`jornada_dados_modelagem_ds`](https://github.com/sudoers-ai/jornada_dados_modelagem_ds) | a tabela de treino | constrói a `ds_pedido_fraude` que este repositório **recebe** |

`jornada_dados_nosql`, `jornada_dados_modelagem`, `jornada_dados_modelagem_ds` e este usam o mesmo
gerador, com a mesma semente: o pedido 1 é o mesmo pedido nos quatro. Não há dependência: cada um
carrega a sua cópia do gerador. Os outros trazem a própria carga, então não conte com os mesmos ids.
(O `jornada_dados` só passa a ter os mesmos depois da carga opcional do `jornada_dados_nosql`, que
**apaga** a base de lá.)

**Uma diferença para reparar.** Em `jornada_dados_modelagem_ds`, a avaliação da tabela de fraude mede AP 0,736 no
teste com um boosting fixo. A etapa 9 daqui mede 0,757. Os números **não** são diretamente
comparáveis: `ml.pedidos` tem colunas a mais e falhas de coleta simuladas
([Os dados](../docs/dados.md)).
