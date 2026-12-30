"""Camada 4: o modelo escolhe a função, o Python executa, o modelo explica."""
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
import metricas

load_dotenv()

DESCRICOES = {
    "receita_total": "Receita total em reais",
    "total_pedidos": "Quantidade de pedidos concluídos",
    "ticket_medio": "Valor médio por pedido em reais",
    "clientes_unicos": "Quantidade de clientes diferentes",
    "receita_por_cliente": "Receita média por cliente em reais",
    "taxa_cancelamento": "Percentual de pedidos cancelados",
    "receita_por_mes": "Receita de cada mês em reais",
    "top_cidades": "As cinco cidades com maior receita",
}

SISTEMA = (
    "Você responde em português sobre as vendas de uma loja. "
    "Todo número deve vir das ferramentas; não calcule nem invente. "
    "Se nenhuma ferramenta responder à pergunta, diga isso."
)


def ferramentas(df):
    categorias = sorted(df["categoria"].unique().tolist())
    parametros = {
        "type": "object",
        "properties": {"categoria": {"type": "string", "enum": categorias}},
    }
    return [
        {"type": "function", "function": {"name": n, "description": d, "parameters": parametros}}
        for n, d in DESCRICOES.items()
    ]


def executar(df, nome, argumentos):
    if nome not in DESCRICOES:
        return {"erro": "ferramenta desconhecida"}
    try:
        categoria = json.loads(argumentos or "{}").get("categoria")
        return getattr(metricas, nome)(df, categoria)
    except (ValueError, AttributeError):
        return {"erro": "argumentos inválidos"}


def responder(df, historico):
    cliente = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
    mensagens = [{"role": "system", "content": SISTEMA}, *historico]
    for _ in range(4):
        msg = cliente.chat.completions.create(
            model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
            messages=mensagens,
            tools=ferramentas(df),
        ).choices[0].message
        if not msg.tool_calls:
            return msg.content or "O modelo não respondeu. Tente de novo."
        mensagens.append(msg.model_dump(exclude_none=True))
        for chamada in msg.tool_calls:
            resultado = executar(df, chamada.function.name, chamada.function.arguments)
            mensagens.append({
                "role": "tool",
                "tool_call_id": chamada.id,
                "content": json.dumps(resultado, ensure_ascii=False),
            })
    return "Não consegui concluir a resposta. Reformule a pergunta."
