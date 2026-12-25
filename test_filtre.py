from src.core import islemler as F


dizi = F.yukle("ornek/manzara.png")

# Temel filtreler
F.kaydet(F.gri(dizi), "ornek/gri.png")
F.kaydet(F.parlaklik(dizi, 50), "ornek/parlak.png")
F.kaydet(F.parlaklik(dizi, -50), "ornek/karanlik.png")
F.kaydet(F.negatif(dizi), "ornek/negatif.png")
F.kaydet(F.esik(dizi), "ornek/esik.png")
F.kaydet(F.sepya(dizi), "ornek/sepya.png")

# Geometrik işlemler
F.kaydet(F.dondur(dizi), "ornek/dondur.png")
F.kaydet(F.aynala(dizi), "ornek/aynala.png")

# Hazır filtreler
F.kaydet(F.bulanik(dizi), "ornek/bulanik.png")
F.kaydet(F.kenar(dizi), "ornek/kenar.png")
F.kaydet(F.keskinlestir(dizi), "ornek/keskin.png")

# Damga ekleme
F.kaydet(
    F.damga(dizi, "© Canpolat Yensay"),
    "ornek/damga.png"
)

print("Tüm görüntü işleme fonksiyonları çalıştırıldı.")