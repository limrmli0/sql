import pandas as pd
import random
from datetime import datetime, timedelta

data = []

for i in range(1000):
    data.append([
        i,
        random.randint(1, 100),
        random.randint(1000, 1000000),
        datetime.now() - timedelta(days=random.randint(0, 30)),
        "shop_" + str(random.randint(1, 20))
    ])

df = pd.DataFrame(data, columns=[
    "transaction_id", "user_id", "amount", "date", "merchant"
] )

df.to_csv("transactions.csv", index=False)