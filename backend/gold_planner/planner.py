from backend.gold_planner.price import get_harga_emas_per_gram


def hitung_target(
    tujuan: str,
    tahun: int,
    input_mode: str = "preset",
    nilai: float | None = None,
    satuan: str | None = None
):
    """
    Gold Life Planner dengan konversi otomatis harga emas
    """

    tujuan_default = {
        "nikah": 20,
        "haji": 30,
        "sekolah": 25,
        "rumah": 50
    }

    tujuan = tujuan.lower()

    # =====================
    # Tentukan total gram
    # =====================
    if input_mode == "preset":
        if tujuan not in tujuan_default:
            return {"error": "Tujuan tidak dikenali"}

        total_gram = tujuan_default[tujuan]

        if nilai is not None and satuan is not None:
            if satuan == "gram":
                total_gram = nilai
            elif satuan == "rupiah":
                harga_emas = get_harga_emas_per_gram()
                total_gram = nilai / harga_emas

    elif input_mode == "custom":
        if nilai is None or satuan is None:
            return {"error": "Nilai dan satuan wajib diisi"}

        if satuan == "gram":
            total_gram = nilai
        elif satuan == "rupiah":
            harga_emas = get_harga_emas_per_gram()
            total_gram = nilai / harga_emas
        else:
            return {"error": "Satuan tidak valid"}

    else:
        return {"error": "Mode input tidak valid"}

    # =====================
    # Perhitungan tabungan
    # =====================
    bulan = tahun * 12
    gram_per_bulan = total_gram / bulan

    return {
        "tujuan": tujuan,
        "input_mode": input_mode,
        "total_gram": round(total_gram, 3),
        "durasi_tahun": tahun,
        "durasi_bulan": bulan,
        "gram_per_bulan": round(gram_per_bulan, 3),
        "harga_emas_per_gram": round(get_harga_emas_per_gram(), 0)
    }
