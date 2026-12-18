**Dica 2: o que está errado.** Compare cada coluna nova com o rótulo em `chamados.pedidos_s1`
(`make psql`): o `status_pedido` por `is_fraude`, quantas fraudes têm `horas_ate_atualizacao > 0` e
quantas têm `dias_ate_entrega` nulo. Tirar só a coluna mais gritante derruba o número para perto do
campeão da trilha, e parece resolvido. Não é: o nulo também é informação (etapa 2), e o imputer com
`add_indicator=True` transforma "ainda não foi entregue" em coluna.
