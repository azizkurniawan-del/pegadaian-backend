import pandas as pd

DATA_PATH = "backend/gold_planner/data/gold_price_history.csv"

# 1. Baca data
df = pd.read_csv(DATA_PATH)

print("📌 Data sebelum dibersihkan:")
print(df.head())

# 2. Bersihkan kolom price (format Indonesia: 2.410.421)
df["price"] = (
    df["price"]
    .astype(str)
    .str.replace(".", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(int)
)

# 3. Bersihkan kolom date (DD/MM/YYYY → YYYY-MM-DD)
df["date"] = pd.to_datetime(
    df["date"],
    format="%d/%m/%Y",
    errors="coerce"
)

df["date"] = df["date"].dt.strftime("%Y-%m-%d")

# 4. Urutkan berdasarkan tanggal
df = df.sort_values("date")

# 5. Simpan kembali ke file yang sama
df.to_csv(DATA_PATH, index=False)

print("\n✅ Data setelah dibersihkan:")
print(df.head())
