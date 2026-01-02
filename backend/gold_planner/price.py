import requests

API_KEY = "90c32353792fc4271a13d0b2ca93f384"

def get_harga_emas_per_gram():
    """
    Mengambil harga emas terbaru (IDR per gram)
    dari MetalpriceAPI
    """

    url = "https://api.metalpriceapi.com/v1/latest"
    params = {
        "api_key": API_KEY,
        "base": "IDR",
        "currencies": "XAU"
    }

    response = requests.get(url, params=params)
    data = response.json()

    # MetalpriceAPI: 1 IDR = x XAU
    rate_xau = data["rates"]["XAU"]

    if rate_xau == 0:
        raise ValueError("Harga emas tidak valid dari API")

    # Konversi:
    # 1 XAU = 1 / rate_xau IDR
    harga_per_ounce = 1 / rate_xau

    # 1 troy ounce = 31.1035 gram
    harga_per_gram = harga_per_ounce / 31.1035

    return harga_per_gram
