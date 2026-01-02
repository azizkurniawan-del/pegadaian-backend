import pandas as pd
from prophet import Prophet
from datetime import timedelta

DATA_PATH = "backend/gold_planner/data/gold_price_history.csv"

def forecast_30_hari():
    # 1. Load data
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"])

    # 2. Rename kolom (WAJIB untuk Prophet)
    prophet_df = df.rename(columns={
        "date": "ds",
        "price": "y"
    })

    # 3. Inisialisasi model
    model = Prophet(
        daily_seasonality=False,
        weekly_seasonality=True,
        yearly_seasonality=True
    )

    model.fit(prophet_df)

    # 4. Buat future dataframe (30 hari)
    future = model.make_future_dataframe(periods=30)

    forecast = model.predict(future)

    # 5. Ambil hanya 30 hari ke depan
    last_date = prophet_df["ds"].max()

    hasil = []
    for _, row in forecast.iterrows():
        if row["ds"] > last_date:
            hasil.append({
                "hari_ke": (row["ds"] - last_date).days,
                "tanggal": row["ds"].isoformat(),
                "harga_prediksi": round(row["yhat"], 0)
            })

    return hasil

if __name__ == "__main__":
    hasil = forecast_30_hari()

    print("📈 Forecast Harga Emas 30 Hari Ke Depan")
    print("=" * 40)

    for h in hasil:
        print(
            f"Hari ke-{h['hari_ke']:>2} | "
            f"{h['tanggal'][:10]} | "
            f"Rp {h['harga_prediksi']:,}"
        )
