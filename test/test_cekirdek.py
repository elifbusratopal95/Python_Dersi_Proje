
import pytest
from datetime import date
from decimal import Decimal

from kutuphane.cekirdek import gecikme_hesapla, ceza_hesapla


@pytest.mark.parametrize(
    "alis, bugun, beklenen",
    [
        (date(2026, 11, 20), date(2026, 12, 4), 0),
        (date(2026, 11, 10), date(2026, 12, 4), 10),
        (date(2026, 11, 1), date(2026, 12, 4), 19)
    ]
)
def test_gecikme_hesapla(alis, bugun, beklenen):
    assert gecikme_hesapla(alis, bugun) == beklenen


def test_ceza_hesapla():
    assert ceza_hesapla(10) == Decimal("25.00")


def test_negatif_gecikme():
    with pytest.raises(ValueError):
        ceza_hesapla(-5)
