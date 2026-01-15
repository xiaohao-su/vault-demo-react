import pandas as pd

def get_current_inventory():
    df = pd.read_csv("data/vault_inventory.csv")
    latest = df.sort_values("date").iloc[-1]

    return {
        "date": str(latest["date"]),
        "currency": str(latest["currency"]),
        "denomination": int(latest["denomination"]),
        "amount": int(latest["amount"])
    }
