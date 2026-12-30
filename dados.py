"""Camada 1: limpa o sales.csv e salva o resultado."""
from pathlib import Path
import pandas as pd

PASTA = Path(__file__).parent / "data"
ORIGEM = PASTA / "sales.csv"
LIMPO = PASTA / "sales_limpo.csv"


def limpar():
    df = pd.read_csv(ORIGEM)
    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["status"] = df["status"].astype("string").str.strip().str.lower()
    df = df.dropna(subset=["data"]).drop_duplicates()
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df["mes"] = df["data"].dt.strftime("%Y-%m")
    df.to_csv(LIMPO, sep=";", decimal=",", index=False)


def carregar():
    if not LIMPO.exists():
        limpar()
    return pd.read_csv(LIMPO, sep=";", decimal=",", parse_dates=["data"])


if __name__ == "__main__":
    limpar()
    print(carregar().head())
