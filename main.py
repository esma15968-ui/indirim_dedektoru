from src.analiz import analiz_et, sirala
from src.raporlama import rapor_yaz
from src.veri_islemleri import json_oku


def menu_goster():
    print("\n--- INDIRIM DEDEKTORU MENU ---")
    print("1. Tum urunleri analiz et")
    print("2. Ozet istatistikleri goster")
    print("3. Suphe skoruna gore sirali listele")
    print("4. Yalnizca sahte ve supheli urunleri goster")
    print("5. Raporu ekrana ve cikti/rapor.txt dosyasina yaz")
    print("0. Cikis")


def main():
    urunler, hatali_kayitlar = json_oku("data/urunler.json")
    sonuclar = analiz_et(urunler)

    while True:
        menu_goster()
        secim = input("Seciminiz: ").strip()

        if secim == "1":
            urunler, hatali_kayitlar = json_oku("data/urunler.json")
            sonuclar = analiz_et(urunler)
            print(f"{len(sonuclar)} urun analiz edildi.")
        elif secim == "2":
            toplam = len(sonuclar)
            sahte = sum(1 for s in sonuclar if s["karar"] == "Sahte Indirim")
            supheli = sum(1 for s in sonuclar if s["karar"] == "Supheli")
            gercek = sum(1 for s in sonuclar if s["karar"] == "Gercek Indirim")
            print(f"Toplam: {toplam} | Gercek: {gercek} | Supheli: {supheli} | Sahte: {sahte}")
        elif secim == "3":
            sirali = sirala(sonuclar, azalan=True)
            for s in sirali:
                print(f"{s['urun'].ad} -> Skor: {s['skor']} ({s['karar']})")
        elif secim == "4":
            riskli = [s for s in sonuclar if s["karar"] in ("Sahte Indirim", "Supheli")]
            for s in riskli:
                print(f"{s['urun'].ad} [{s['urun'].magaza}] -> Skor: {s['skor']} ({s['karar']})")
        elif secim == "5":
            rapor_yaz(sirala(sonuclar, azalan=True), hatali_kayitlar, "cikti/rapor.txt")
        elif secim == "0":
            print("Programdan cikiliyor.")
            break
        else:
            print("Gecersiz secim, tekrar deneyin.")


if __name__ == "__main__":
    main()