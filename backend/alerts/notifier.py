def kirim_console(alerts):
    if not alerts:
        print("✅ Tidak ada alert hari ini")
        return

    print("🔔 ALERT AKTIF")
    for a in alerts:
        print("⚠️", a)
