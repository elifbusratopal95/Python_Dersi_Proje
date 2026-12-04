
import csv
from datetime import datetime

"""from kutuphane.model import Uye, Kitap, Odunc"""
import model


def uyeleri_yukle():
    """Uyeleri CSV dosyasindan okur."""

    uyeler = []
    hatali_satir = 0

    try:
        with open("data/uyeler.csv", "r", encoding="utf-8") as dosya:
            okuyucu = csv.DictReader(dosya)

            for satir in okuyucu:
                try:
                    uye = Uye(
                        satir["uye_id"],
                        satir["ad_soyad"]
                    )
                    uyeler.append(uye)

                except (ValueError, KeyError, TypeError):
                    hatali_satir += 1

    except FileNotFoundError:
        print("Uyeler dosyasi bulunamadi!")

    return uyeler, hatali_satir


def kitaplari_yukle():
    """Kitaplari CSV dosyasindan okur."""

    kitaplar = []
    hatali_satir = 0

    try:
        with open("data/kitaplar.csv", "r", encoding="utf-8") as dosya:
            okuyucu = csv.DictReader(dosya)

            for satir in okuyucu:
                try:
                    kitap = Kitap(
                        satir["kitap_id"],
                        satir["kitap_adi"],
                        satir["yazar"]
                    )
                    kitaplar.append(kitap)

                except (ValueError, KeyError, TypeError):
                    hatali_satir += 1

    except FileNotFoundError:
        print("Kitaplar dosyasi bulunamadi!")

    return kitaplar, hatali_satir


def oduncleri_yukle():
    """Odunc kayitlarini CSV dosyasindan okur."""

    oduncler = []
    hatali_satir = 0

    try:
        with open("data/odunc.csv", "r", encoding="utf-8") as dosya:
            okuyucu = csv.DictReader(dosya)

            for satir in okuyucu:
                try:
                    tarih = datetime.strptime(
                        satir["alis_tarihi"], "%Y-%m-%d"
                    ).date()

                    odunc = Odunc(
                        satir["uye_id"],
                        satir["kitap_id"],
                        tarih
                    )

                    oduncler.append(odunc)

                except (ValueError, KeyError, TypeError):
                    hatali_satir += 1

    except FileNotFoundError:
        print("Odunc dosyasi bulunamadi!")

    return oduncler, hatali_satir
