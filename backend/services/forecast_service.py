import pandas as pd
import warnings
from statsmodels.tsa.holtwinters import ExponentialSmoothing

warnings.filterwarnings("ignore")

def forecast_next_30_days():
    df = pd.read_csv("data/vault_inventory.csv")
    ts = df["amount"].astype(float)

    model = ExponentialSmoothing(
        ts,
        trend="add",
        seasonal=None,
        initialization_method="estimated"
    )

    fit = model.fit()
    forecast = fit.forecast(30)

    return {
        "forecast": [int(x) for x in forecast]
    }
