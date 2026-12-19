import os


def rapor_metni_olustur(sonuclar, hatali_kayitlar=None):
    hatali_kayitlar = hatali_kayitlar or []
    toplam = len(sonuclar)
    gercek = sum(1 for s in sonuclar if s["karar"] == "Gercek Indirim")
    supheli = sum(1 for s in sonuclar if s["karar"] == "Supheli")
    sahte = sum(1 for s in sonuclar if s["karar"] == "Sahte Indirim")
    ort_skor = round(sum(s["skor"] for s in sonuclar) / toplam, 2) if toplam > 0 else 0

    satirlar = [
        "=== GERCEK INDIRIM DEDEKTORU - ANALIZ RAPORU ===",
        f"Toplam Gecerli Urun : {toplam}",
        f"Gercek Indirim      : {gercek}",
        f"Supheli             : {supheli}",
        f"Sahte Indirim       : {sahte}",
        f"Ortalama Suphe Skor : {ort_skor}",
        f"Hatali/Atlanan Kayit: {len(hatali_kayitlar)}",
        "-" * 50,
    ]

    for i, s in enumerate(sonuclar, start=1):
        u = s["urun"]
        satirlar.append(
            f"{i}. {u.ad} ({u.magaza}) | Skor: {s['skor']} | Karar: {s['karar']} | "
            f"Etiket Ind.: %{s['etiket_indirim']} | Gercek Ind.: %{s['gercek_indirim']} | "
            f"Sisme: %{s['sisme_orani']}"
        )

    if hatali_kayitlar:
        satirlar.append("-" * 50)
        satirlar.append("HATALI KAYITLAR:")
        for h in hatali_kayitlar:
            satirlar.append(f"- {h}")

    return "\n".join(satirlar)


def rapor_yaz(sonuclar, hatali_kayitlar=None, cikti_yolu="cikti/rapor.txt"):
    metin = rapor_metni_olustur(sonuclar, hatali_kayitlar)
    print("\n" + metin + "\n")

    os.makedirs(os.path.dirname(cikti_yolu), exist_ok=True)
    with open(cikti_yolu, "w", encoding="utf-8") as f:
        f.write(metin)