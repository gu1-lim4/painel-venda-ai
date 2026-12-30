# Vendas da loja

Painel e chat sobre vendas. O Python calcula, a IA só explica.

## Como rodar

1. `pip install -r requirements.txt`
2. Copie `.env.example` para `.env` e coloque sua chave do OpenRouter.
3. `streamlit run app.py`

## Arquivos

- `dados.py`: limpeza
- `metricas.py`: cálculos
- `app.py`: painel e conversa
- `chat.py`: ferramentas e modelo

## Melhorias

Receita média por cliente e gráfico das cinco cidades que mais vendem.

## Telas
![Painel](prints/painel.png)
![Conversa](prints/chat.png)

## Tecnologias
Python, pandas, Streamlit, Plotly e OpenRouter.

## Como funciona
O modelo escolhe uma ferramenta, o Python faz o cálculo e a IA explica o resultado.

## Créditos
Projeto baseado nas aulas do curso, com melhorias próprias.
