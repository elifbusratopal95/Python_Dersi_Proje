
from datetime import date

"""from kutuphane.cekirdek import gecikme_hesapla, ceza_hesapla"""
import cekirdek
"""from kutuphane.rapor import metin_raporu_olustur"""
import rapor

def menu_goster(uyeler, kitaplar, oduncler):
    while True:

        print("\n===== KÜTÜPHANE YÖNETİM SİSTEMİ =====")
        print("1- Üyeleri Listele")
        print("2- Kitaplari Listele")
        print("3- Ödünc Kayitlarini Listele")
        print("4- Geciken Kitaplari Listele")
        print("5- Üye Ceza Sorgula")
        print("6- Rapor Olustur")
        print("7- Kitap Ara")
        print("0- Çıkıs")

        secim = input("Seçiminiz: ")

        if secim == "1":
            for uye in uyeler:
                uye.bilgileri_goster()
                print("----------------")

        elif secim == "2":
            for kitap in kitaplar:
                kitap.bilgileri_goster()
                print("----------------")

        elif secim == "3":
            for odunc in oduncler:
                odunc.bilgileri_goster()
                print("----------------")

        elif secim == "4":
            geciken_var = False
            for odunc in oduncler:
                gecikme = gecikme_hesapla(
                    odunc.alis_tarihi, date.today()
                )

                if gecikme > 0:
                    geciken_var = True
                    print("Uye:", odunc.uye_id)
                    print("Kitap:", odunc.kitap_id)
                    print("Gecikme:", gecikme, "gun")
                    print("Ceza:", ceza_hesapla(gecikme), "TL")
                    print("----------------")

            if not geciken_var:
                print("Geciken kitap bulunmuyor.")

        elif secim == "5":
            uye_no = input("Uye numarasini giriniz: ")
            toplam_ceza = 0
            for odunc in oduncler:

                if odunc.uye_id == uye_no:
                    gecikme = gecikme_hesapla(
                        odunc.alis_tarihi, date.today()
                    )
                    toplam_ceza += ceza_hesapla(gecikme)
            print("Toplam ceza:", toplam_ceza, "TL")

        elif secim == "6":
            metin_raporu_olustur(
                uyeler, kitaplar, oduncler
            )

        elif secim == "7":
            aranan = input("Kitap adini giriniz: ").lower()
            bulundu = False
            for kitap in kitaplar:
                if aranan in kitap.kitap_adi.lower():
                    kitap.bilgileri_goster()
                    bulundu = True
            if not bulundu:
                print("Kitap bulunamadi.")

        elif secim == "0":
            print("Programdan cikiliyor...")
            break

        else:
            print("Hatali secim yaptiniz!")
