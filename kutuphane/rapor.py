import json
def metin_raporu_olustur(uyeler, kitaplar, oduncler):
    with open("rapor.txt", "w", encoding="utf-8") as dosya:
        dosya.write("KUTUPHANE RAPORU\n")
        dosya.write("====================\n\n")
        dosya.write("UYELER\n")

        for uye in uyeler:
            dosya.write(uye.uye_id + " - " + uye.ad_soyad + "\n")
        dosya.write("\nKITAPLAR\n")

        for kitap in kitaplar:
            dosya.write(kitap.kitap_id + " - " + kitap.kitap_adi + "\n")
        dosya.write("\nODUNC KAYITLARI\n")

        for odunc in oduncler:
            dosya.write(
                odunc.uye_id + " - " +
                odunc.kitap_id + " - " +
                str(odunc.alis_tarihi) + "\n"
            )
    print("Metin raporu olusturuldu.")


def json_raporu_olustur(uyeler, kitaplar, oduncler, dosya_adi):
    veriler = {
        "uyeler": [],
        "kitaplar": [],
        "oduncler": []
    }

    for uye in uyeler:
        veriler["uyeler"].append({
            "uye_id": uye.uye_id,
            "ad_soyad": uye.ad_soyad
        })

    for kitap in kitaplar:
        veriler["kitaplar"].append({
            "kitap_id": kitap.kitap_id,
            "kitap_adi": kitap.kitap_adi,
            "yazar": kitap.yazar
        })

    for odunc in oduncler:
        veriler["oduncler"].append({
            "uye_id": odunc.uye_id,
            "kitap_id": odunc.kitap_id,
            "alis_tarihi": str(odunc.alis_tarihi)
        })

    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        json.dump(veriler, dosya, ensure_ascii=False, indent=4)
    print("JSON raporu olusturuldu.")
