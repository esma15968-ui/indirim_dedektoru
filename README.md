# indirim_dedektoru# indirim_dedektoru

Fiyat geçmişini okuyup indirim etiketlerinin gerçekliğini denetleyen, şüphe skoru (0-100) hesaplayıp sonuçları sıralayan ve raporlayan Python konsol uygulaması.

## Özellikler
- **Geçmiş Fiyat Analizi:** Etiket oranı, geçmiş en düşük fiyata göre gerçek indirim oranı ve geçmiş ortalamasına göre fiyat şişme oranını hesaplar.
- **Şüphe Skoru ve Karar (0-100):** Beş kurala göre puan toplar ve sonucu **Gerçek indirim** (0-29), **Şüpheli** (30-59) veya **Sahte indirim** (60-100) olarak sınıflandırır.
- **Veri Doğrulama ve Hata Yönetimi:** JSON/CSV verilerini doğrular; bozuk kayıt veya hatalı menü seçimlerinde `try/except` yapısıyla çökmeden menüye döner.
- **Raporlama:** Sonuçları konsolda gösterir ve `cikti/rapor.txt` dosyasına yazar.

## Proje Yapısı
- `main.py`: Giriş noktası ve konsol menüsü.
- `kaynak/` (`src/`): `modeller.py` (`Urun` sınıfı ve `dogrula()`), `veri_islemleri.py`, `analiz.py`, `raporlama.py`.
- `veri/` (`data/`): Girdi fiyat verileri (`JSON` / `CSV`).
- `cikti/`: Oluşturulan rapor çıktıları (`cikti/rapor.txt`).

## Kullanım
Python 3.12 ve standart kütüphaneler (`json`, `csv`, `math`, `statistics`) ile çalışır; harici kütüphane gerektirmez. Uygulamayı başlatmak için:

```bash
python main.py
