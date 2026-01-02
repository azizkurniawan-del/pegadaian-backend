import requests
import pandas as pd
from datetime import datetime, timedelta
import os

API_KEY = "90c32353792fc4271a13d0b2ca93f384"
DATA_PATH = "backend/gold_planner/data/gold_price_history.csv"


def get_harga_emas_tanggal(tanggal: str):
    """
    Mengambil harga emas (IDR/gram) pada tanggal tertentu
    """
    url = "https://api.metalpriceapi.com/v1/historical"
    params = {
        "api_key": API_KEY,
        "date": tanggal,
        "base": "IDR",
        "currencies": "XAU"
    }

    response = requests.get(url, params=params)
    data = response.json()

    rate_xau = data["rates"]["XAU"]

    harga_per_ounce = 1 / rate_xau
    harga_per_gram = harga_per_ounce / 31.1035

    return round(harga_per_gram, 0)


def backfill_1_tahun():
    """
    Mengambil data harga emas 1 tahun ke belakang
    dan menyimpannya ke CSV
    """

    if not os.path.exists(DATA_PATH):
        df = pd.DataFrame(columns=["date", "price"])
        df.to_csv(DATA_PATH, index=False)

    df = pd.read_csv(DATA_PATH)

    hari_ini = datetime.now().date()
    tanggal_mulai = hari_ini - timedelta(days=365)

    tanggal = tanggal_mulai

    while tanggal <= hari_ini:
        tanggal_str = tanggal.strftime("%Y-%m-%d")

        if tanggal_str in df["date"].astype(str).values:
            tanggal += timedelta(days=1)
            continue

        try:
            harga = get_harga_emas_tanggal(tanggal_str)
            new_row = {"date": tanggal_str, "price": harga}
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            print(f"✔ {tanggal_str} → {harga}")
        except Exception as e:
            print(f"✖ {tanggal_str} → gagal ({e})")

        tanggal += timedelta(days=1)

    df.sort_values("date", inplace=True)
    df.to_csv(DATA_PATH, index=False)

    print("✅ Backfill 1 tahun selesai")

if __name__ == "__main__":
    backfill_1_tahun()
