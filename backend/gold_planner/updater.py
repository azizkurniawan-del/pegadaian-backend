import pandas as pd
from datetime import datetime
import os
from backend.gold_planner.price import get_harga_emas_per_gram

DATA_PATH = "backend/gold_planner/data/gold_price_history.csv"

def update_harian():
    today = datetime.now().strftime("%Y-%m-%d")

    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError("Data historis belum ada")

    df = pd.read_csv(DATA_PATH)

    if today in df["date"].values:
        print("📌 Data hari ini sudah ada")
        return

    harga = get_harga_emas_per_gram()

    new_row = {"date": today, "price": harga}
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

    df = df.sort_values("date")
    df.to_csv(DATA_PATH, index=False)

    print(f"✅ Data {today} ditambahkan: {harga}")

if __name__ == "__main__":
    update_harian()
