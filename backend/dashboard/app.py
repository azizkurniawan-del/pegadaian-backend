import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from backend.gold_planner.forecast import forecast_30_hari
from backend.gold_planner.price import get_harga_emas_per_gram
from backend.alerts.rules import cek_alert

DATA_PATH = "backend/gold_planner/data/gold_price_history.csv"

# =========================
# KONFIGURASI DASHBOARD
# =========================
st.set_page_config(
    page_title="Dashboard Emas Pegadaian",
    layout="wide"
)

st.title("📊 Dashboard Analitik Harga Emas")
st.markdown("Monitoring harga emas, forecast, dan rekomendasi cerdas")

# =========================
# LOAD DATA HISTORIS
# =========================
df = pd.read_csv(DATA_PATH)
df["date"] = pd.to_datetime(df["date"])

# =========================
# HARGA & ALERT
# =========================
col1, col2, col3 = st.columns(3)

harga_hari_ini = get_harga_emas_per_gram()
alert = cek_alert()

col1.metric("💰 Harga Emas Hari Ini", f"Rp {harga_hari_ini:,}")
col2.metric("📈 Tren 30 Hari", alert["tren"].upper())
col3.metric("🧠 Rekomendasi", alert["rekomendasi"])

st.info(alert["alasan"])

# =========================
# GRAFIK HISTORIS
# =========================
st.subheader("📉 Harga Emas Historis (1 Tahun)")

fig_hist = go.Figure()
fig_hist.add_trace(go.Scatter(
    x=df["date"],
    y=df["price"],
    mode="lines",
    name="Harga Historis"
))

fig_hist.update_layout(
    xaxis_title="Tanggal",
    yaxis_title="Harga (Rp)",
    height=400
)

st.plotly_chart(fig_hist, use_container_width=True)

# =========================
# FORECAST 30 HARI
# =========================
st.subheader("🔮 Forecast Harga Emas 30 Hari Ke Depan")

forecast = forecast_30_hari()
forecast_df = pd.DataFrame(forecast)
forecast_df["tanggal"] = pd.to_datetime(forecast_df["tanggal"])

fig_forecast = go.Figure()

fig_forecast.add_trace(go.Scatter(
    x=df["date"],
    y=df["price"],
    mode="lines",
    name="Historis"
))

fig_forecast.add_trace(go.Scatter(
    x=forecast_df["tanggal"],
    y=forecast_df["harga_prediksi"],
    mode="lines+markers",
    name="Forecast 30 Hari"
))

fig_forecast.update_layout(
    xaxis_title="Tanggal",
    yaxis_title="Harga (Rp)",
    height=450
)

st.plotly_chart(fig_forecast, use_container_width=True)

# =========================
# TABEL FORECAST
# =========================
st.subheader("📅 Detail Forecast Harian")

st.dataframe(
    forecast_df[["hari_ke", "tanggal", "harga_prediksi"]],
    use_container_width=True
)
