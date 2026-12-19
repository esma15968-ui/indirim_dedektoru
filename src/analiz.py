import statistics


def hesapla_skor(urun):
    etiket_oran = urun.indirim_orani()
    sisme_oran = urun.sisme_orani()
    en_dusuk = min(urun.gecmis_fiyatlar)
    ort = sum(urun.gecmis_fiyatlar) / len(urun.gecmis_fiyatlar)

    skor = 0

    # 1. Eski fiyat sisirilmis (+30)
    if urun.normal_fiyat > en_dusuk * 1.25:
        skor += 30

    # 2. Etiket gecmiste gorulmemis (+20)
    if urun.etiket_fiyati > en_dusuk * 0.90:
        skor += 20

    # 3. Indirim orani abartili (+25)
    if etiket_oran >= 70:
        skor += 25

    # 4. Fiyat gecmisi zayif (+15)
    if len(urun.gecmis_fiyatlar) < 3:
        skor += 15

    # 5. Gecmis fiyat tutarsiz (+10)
    if len(urun.gecmis_fiyatlar) >= 2 and ort > 0:
        std_sapma = statistics.stdev(urun.gecmis_fiyatlar)
        if (std_sapma / ort) > 0.15:
            skor += 10

    return min(max(skor, 0), 100)


def karar_ver(skor):
    if skor < 30:
        return "Gercek Indirim"
    elif skor < 60:
        return "Supheli"
    else:
        return "Sahte Indirim"


def analiz_et(urunler):
    sonuclar = []
    for urun in urunler:
        if urun.dogrula():
            skor = hesapla_skor(urun)
            karar = karar_ver(skor)
            sonuclar.append({
                "urun": urun,
                "etiket_indirim": round(urun.indirim_orani(), 2),
                "gercek_indirim": round(urun.gercek_indirim(), 2),
                "sisme_orani": round(urun.sisme_orani(), 2),
                "skor": skor,
                "karar": karar,
            })
    return sonuclar


def sirala(sonuclar, azalan=True):
    return sorted(sonuclar, key=lambda x: x["skor"], reverse=azalan)