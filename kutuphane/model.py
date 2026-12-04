class Uye:
    def __init__(self, uye_id, ad_soyad):
        self.uye_id = uye_id
        self.ad_soyad = ad_soyad
    def bilgileri_goster(self):
        print("Uye ID:", self.uye_id)
        print("Ad Soyad:", self.ad_soyad)

class Kitap:
    def __init__(self, kitap_id, kitap_adi, yazar):
        self.kitap_id = kitap_id
        self.kitap_adi = kitap_adi
        self.yazar = yazar
    def bilgileri_goster(self):
        print("Kitap ID:", self.kitap_id)
        print("Kitap Adi:", self.kitap_adi)
        print("Yazar:", self.yazar)

class Odunc:
    def __init__(self, uye_id, kitap_id, alis_tarihi):
        self.uye_id = uye_id
        self.kitap_id = kitap_id
        self.alis_tarihi = alis_tarihi
    def bilgileri_goster(self):
        print("Uye ID:", self.uye_id)
        print("Kitap ID:", self.kitap_id)
        print("Alis Tarihi:", self.alis_tarihi)
