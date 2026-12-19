class Urun:
    def __init__(self, ad, magaza, normal, etiket, gecmis):
        self.ad = str(ad)
        self.magaza = str(magaza)
        self.normal_fiyat = float(normal)
        self.etiket_fiyati = float(etiket)
        self.gecmis_fiyatlar = [float(f) for f in gecmis]

    def dogrula(self):
        return (
            bool(self.ad.strip())
            and bool(self.magaza.strip())
            and self.normal_fiyat > 0
            and self.etiket_fiyati > 0
            and self.etiket_fiyati < self.normal_fiyat
            and len(self.gecmis_fiyatlar) > 0
            and all(f > 0 for f in self.gecmis_fiyatlar)
        )

    def indirim_orani(self):
        return (self.normal_fiyat - self.etiket_fiyati) / self.normal_fiyat * 100

    def gercek_indirim(self):
        en_dusuk = min(self.gecmis_fiyatlar)
        return (en_dusuk - self.etiket_fiyati) / en_dusuk * 100

    def sisme_orani(self):
        ort = sum(self.gecmis_fiyatlar) / len(self.gecmis_fiyatlar)
        return (self.normal_fiyat - ort) / ort * 100

    def sozluge_cevir(self):
        return {
            "ad": self.ad,
            "magaza": self.magaza,
            "normal_fiyat": self.normal_fiyat,
            "etiket_fiyati": self.etiket_fiyati,
            "gecmis_fiyatlar": self.gecmis_fiyatlar,
        }