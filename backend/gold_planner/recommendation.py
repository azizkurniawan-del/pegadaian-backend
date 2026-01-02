from backend.gold_planner.forecast import forecast_30_hari
from backend.gold_planner.price import get_harga_emas_per_gram

def rekomendasi_tren():
    harga_hari_ini = get_harga_emas_per_gram()
    forecast = forecast_30_hari()

    harga_awal = forecast[0]["harga_prediksi"]
    harga_akhir = forecast[-1]["harga_prediksi"]

    perubahan = (harga_akhir - harga_awal) / harga_awal * 100

    if perubahan > 1:
        rekomendasi = "BELI"
        alasan = "Tren harga emas diprediksi naik dalam 30 hari ke depan"
        tren = "naik"
    elif perubahan < -1:
        rekomendasi = "TUNGGU"
        alasan = "Tren harga emas diprediksi turun"
        tren = "turun"
    else:
        rekomendasi = "NETRAL"
        alasan = "Tren harga relatif stabil"
        tren = "datar"

    return {
        "harga_hari_ini": harga_hari_ini,
        "harga_prediksi_30_hari": harga_akhir,
        "perubahan_persen": round(perubahan, 2),
        "tren": tren,
        "rekomendasi": rekomendasi,
        "alasan": alasan,
        "forecast_harian": forecast
    }

from backend.gold_planner.recommendation import rekomendasi_tren

if __name__ == "__main__":
    hasil = rekomendasi_tren()

    print("📊 REKOMENDASI EMAS HARI INI")
    print("=" * 40)

    for k, v in hasil.items():
        print(f"{k:25} : {v}")