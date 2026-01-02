from backend.gold_planner.price import get_harga_emas_per_gram
from backend.gold_planner.forecast import forecast_30_hari


def cek_alert():
    hasil_alert = []

    # 1. Ambil harga emas hari ini
    harga_hari_ini = get_harga_emas_per_gram()

    # 2. Ambil forecast 30 hari ke depan
    forecast = forecast_30_hari()

    if not forecast:
        return {
            "status": "GAGAL",
            "pesan": "Forecast tidak tersedia"
        }

    # 3. Ambil harga prediksi hari ke-30
    harga_prediksi_akhir = forecast[-1]["harga_prediksi"]

    # 4. Tentukan tren
    if harga_prediksi_akhir > harga_hari_ini:
        tren = "naik"
        rekomendasi = "BELI"
        alasan = "Harga diprediksi naik dalam 30 hari ke depan"
    elif harga_prediksi_akhir < harga_hari_ini:
        tren = "turun"
        rekomendasi = "TUNDA"
        alasan = "Harga diprediksi turun dalam 30 hari ke depan"
    else:
        tren = "stabil"
        rekomendasi = "HOLD"
        alasan = "Harga diprediksi relatif stabil"

    # 5. Output final
    return {
        "harga_hari_ini": harga_hari_ini,
        "harga_prediksi_30_hari": harga_prediksi_akhir,
        "tren": tren,
        "rekomendasi": rekomendasi,
        "alasan": alasan
    }
