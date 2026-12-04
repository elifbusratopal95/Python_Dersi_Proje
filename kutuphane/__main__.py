
import argparse
from datetime import date
from decimal import Decimal

from kutuphane.veri import (
    uyeleri_yukle,
    kitaplari_yukle,
    oduncleri_yukle
)
from kutuphane.menu import menu_goster
from kutuphane.cekirdek import gecikme_hesapla, ceza_hesapla
from kutuphane.rapor import json_raporu_olustur


def main():

    uyeler, hatali_uye = uyeleri_yukle()
    kitaplar, hatali_kitap = kitaplari_yukle()
    oduncler, hatali_odunc = oduncleri_yukle()
    toplam_hatali = hatali_uye + hatali_kitap + hatali_odunc

    print("Veriler yuklendi.")
    print("Hatali satir sayisi:", toplam_hatali)
    parser = argparse.ArgumentParser()

    parser.add_argument("--gecikenler", action="store_true")
    parser.add_argument("--ceza", type=str)
    parser.add_argument("--json", type=str)

    args = parser.parse_args()

    if args.gecikenler:
        for odunc in oduncler:
            gecikme = gecikme_hesapla(
                odunc.alis_tarihi, date.today()
            )
            if gecikme > 0:
                print(odunc.uye_id, odunc.kitap_id)
                print("Gecikme:", gecikme, "gun")
                print("Ceza:", ceza_hesapla(gecikme), "TL")
    elif args.ceza:
        toplam_ceza = Decimal("0.00")
        for odunc in oduncler:
            if odunc.uye_id == args.ceza:
                gecikme = gecikme_hesapla(
                    odunc.alis_tarihi, date.today()
                )
                toplam_ceza += ceza_hesapla(gecikme)

        print(args.ceza, "numarali uye icin ceza:", toplam_ceza, "TL")

    elif args.json:
        json_raporu_olustur(
            uyeler, kitaplar, oduncler, args.json
        )
    else:
        menu_goster(uyeler, kitaplar, oduncler)

if __name__ == "__main__":
    main()
