import pandas as pd
import numpy as np
from datetime import datetime, timedelta

START_DATE = datetime(2025, 1, 1)
DAYS = 365

BASE_AMOUNT = 50_000_000  # 5000 万基准库存
records = []

np.random.seed(42)

for i in range(DAYS):
    date = START_DATE + timedelta(days=i)

    # 基础日波动（±30万）
    daily_noise = np.random.randint(-300_000, 300_000)

    # 春节（2月前后）现金需求上升
    spring_festival_effect = 0
    if date.month == 1 or date.month == 2:
        spring_festival_effect = - np.random.randint(200_000, 800_000)

    # 国庆（10月）
    national_day_effect = 0
    if date.month == 10:
        national_day_effect = - np.random.randint(150_000, 500_000)

    amount = (
        BASE_AMOUNT
        + daily_noise
        + spring_festival_effect
        + national_day_effect
    )

    records.append({
        "date": date.strftime("%Y-%m-%d"),
        "currency": "CNY",
        "denomination": 100,
        "amount": max(amount, 35_000_000)  # 设置硬下限，防止异常
    })

df = pd.DataFrame(records)
df.to_csv("vault_inventory.csv", index=False, encoding="utf-8-sig")

print("一年历史库存数据生成完成：vault_inventory.csv")
