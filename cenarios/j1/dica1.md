**Dica 1: onde olhar.** A última linha do erro diz o valor que ninguém conhecia. Compare as formas
de pagamento do parceiro com as do treino (`make psql`):
`SELECT forma_pagamento, count(*) FROM chamados.pedidos_parceiro GROUP BY 1;` e o mesmo em `ml.pedidos`.
