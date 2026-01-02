from backend.alerts.rules import cek_alert


def run_alert_engine():
    hasil = cek_alert()

    print("📊 RINGKASAN ALERT")
    print("=" * 40)

    for k, v in hasil.items():
        print(f"{k:25}: {v}")


if __name__ == "__main__":
    run_alert_engine()
