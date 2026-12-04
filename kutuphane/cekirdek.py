
from datetime import date
from decimal import Decimal


def gecikme_hesapla(alis_tarihi: date, bugun: date) -> int:
    gecen_gun = (bugun - alis_tarihi).days
    gecikme = gecen_gun - 14

    if gecikme < 0:
        gecikme = 0

    return gecikme

"""ceza tutarı"""
def ceza_hesapla(gecikme_gunu: int) -> Decimal: 
    gunluk_ceza = Decimal("2.50")
    ceza = Decimal(gecikme_gunu) * gunluk_ceza
    return ceza
