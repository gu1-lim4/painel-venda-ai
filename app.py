"""Camada 3: painel e conversa. Rode com: streamlit run app.py"""
import plotly.express as px
import streamlit as st
import chat
import metricas
from dados import carregar

st.set_page_config(page_title="Vendas da loja", layout="wide")
df = carregar()


def reais(valor):
    return "R$ " + f"{valor:,.2f}".translate(str.maketrans(",.", ".,"))


menu = st.sidebar.radio("Menu", ["Painel", "Conversa"])

if menu == "Painel":
    st.title("Vendas da loja")
    opcao = st.selectbox("Categoria", ["Todas", *sorted(df["categoria"].unique())])
    cat = None if opcao == "Todas" else opcao

    a, b, c = st.columns(3)
    a.metric("Receita total", reais(metricas.receita_total(df, cat)))
    b.metric("Pedidos", metricas.total_pedidos(df, cat))
    c.metric("Ticket médio", reais(metricas.ticket_medio(df, cat)))
    d, e, f = st.columns(3)
    d.metric("Clientes únicos", metricas.clientes_unicos(df, cat))
    e.metric("Receita por cliente", reais(metricas.receita_por_cliente(df, cat)))
    f.metric("Cancelamento", f"{metricas.taxa_cancelamento(df, cat):.1f}%".replace(".", ","))

    mensal = metricas.receita_por_mes(df, cat)
    fig = px.bar(x=list(mensal), y=list(mensal.values()), title="Receita por mês",
                 labels={"x": "Mês", "y": "Receita (R$)"})
    fig.update_xaxes(type="category")
    st.plotly_chart(fig)

    cidades = metricas.top_cidades(df, cat)
    st.plotly_chart(px.bar(x=list(cidades), y=list(cidades.values()), title="Cinco cidades que mais vendem",
                           labels={"x": "Cidade", "y": "Receita (R$)"}))
else:
    st.title("Converse com os dados")
    historico = st.session_state.setdefault("historico", [])
    for m in historico:
        st.chat_message(m["role"]).text(m["content"])
    if pergunta := st.chat_input("Ex.: qual a receita de Móveis?"):
        st.chat_message("user").text(pergunta)
        mensagem = {"role": "user", "content": pergunta}
        try:
            resposta = chat.responder(df, [*historico, mensagem])
        except KeyError:
            st.error("Falta OPENROUTER_API_KEY no arquivo .env.")
        except Exception as erro:
            st.error(f"O modelo falhou. Tente de novo. Detalhe: {erro}")
        else:
            historico += [mensagem, {"role": "assistant", "content": resposta}]
            st.chat_message("assistant").text(resposta)
