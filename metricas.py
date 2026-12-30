"""Camada 2: o Python calcula. Uma função por pergunta de negócio."""


def filtrar(df, categoria=None):
    return df[df["categoria"] == categoria] if categoria else df


def concluidos(df, categoria=None):
    df = filtrar(df, categoria)
    return df[df["status"] == "concluido"]


def receita_total(df, categoria=None):
    return round(float(concluidos(df, categoria)["receita"].sum()), 2)


def total_pedidos(df, categoria=None):
    return int(concluidos(df, categoria)["pedido_id"].nunique())


def ticket_medio(df, categoria=None):
    pedidos = total_pedidos(df, categoria)
    return round(receita_total(df, categoria) / pedidos, 2) if pedidos else 0.0


def clientes_unicos(df, categoria=None):
    return int(concluidos(df, categoria)["cliente_id"].nunique())


def receita_por_cliente(df, categoria=None):
    clientes = clientes_unicos(df, categoria)
    return round(receita_total(df, categoria) / clientes, 2) if clientes else 0.0


def taxa_cancelamento(df, categoria=None):
    """Percentual sobre todos os pedidos, não só os concluídos."""
    df = filtrar(df, categoria)
    return round(float((df["status"] == "cancelado").mean() * 100), 2) if len(df) else 0.0


def receita_por_mes(df, categoria=None):
    return concluidos(df, categoria).groupby("mes")["receita"].sum().round(2).to_dict()


def top_cidades(df, categoria=None):
    soma = concluidos(df, categoria).groupby("cidade")["receita"].sum()
    return soma.nlargest(5).round(2).to_dict()
