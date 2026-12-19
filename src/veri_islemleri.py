import csv
import json
from src.modeller import Urun


def json_oku(dosya_yolu="data/urunler.json"):
    urunler = []
    hatali_kayitlar = []

    try:
        with open(dosya_yolu, "r", encoding="utf-8") as f:
            veri = json.load(f)
    except Exception as e:
        return [], [f"JSON okuma hatasi: {e}"]

    if not isinstance(veri, list):
        return [], ["JSON kok yapisi liste olmalidir."]

    for idx, kayit in enumerate(veri, start=1):
        try:
            urun = Urun(
                ad=kayit["ad"],
                magaza=kayit["magaza"],
                normal=kayit["normal_fiyat"],
                etiket=kayit["etiket_fiyati"],
                gecmis=kayit["gecmis_fiyatlar"],
            )
            if urun.dogrula():
                urunler.append(urun)
            else:
                hatali_kayitlar.append(f"Kayit #{idx} dogrulamadan gecemedi: {kayit}")
        except Exception as e:
            hatali_kayitlar.append(f"Kayit #{idx} hatali ({e}): {kayit}")

    return urunler, hatali_kayitlar


def json_kaydet(urunler, dosya_yolu="data/urunler.json"):
    try:
        with open(dosya_yolu, "w", encoding="utf-8") as f:
            json.dump([u.sozluge_cevir() for u in urunler], f, ensure_ascii=False, indent=2)
        return True
    except Exception:
        return False


def csv_oku(dosya_yolu="data/urunler.csv"):
    urunler = []
    hatali_kayitlar = []

    try:
        with open(dosya_yolu, "r", encoding="utf-8") as f:
            okuyucu = csv.DictReader(f)
            for idx, satir in enumerate(okuyucu, start=1):
                try:
                    gecmis_ham = str(satir["gecmis_fiyatlar"]).split("|")
                    gecmis = [float(x.strip()) for x in gecmis_ham if x.strip()]
                    urun = Urun(
                        ad=satir["ad"],
                        magaza=satir["magaza"],
                        normal=satir["normal_fiyat"],
                        etiket=satir["etiket_fiyati"],
                        gecmis=gecmis,
                    )
                    if urun.dogrula():
                        urunler.append(urun)
                    else:
                        hatali_kayitlar.append(f"Satir #{idx} dogrulamadan gecemedi: {satir}")
                except Exception as e:
                    hatali_kayitlar.append(f"Satir #{idx} hatali ({e}): {satir}")
    except Exception as e:
        return [], [f"CSV okuma hatasi: {e}"]

    return urunler, hatali_kayitlar