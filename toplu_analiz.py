import csv
import os
import cv2
import numpy as np

GIRIS_KLASORU = "veri_100"
CIKTI_KLASORU = "ornek_ciktilar"
CSV_DOSYASI = "sonuclar.csv"

os.makedirs(CIKTI_KLASORU, exist_ok=True)

# Early Blight koyu kahve / siyah leke tonları için ayarlanmış HSV aralığı
alt_hsv = np.array([5, 55, 35])
ust_hsv = np.array([28, 255, 185])

# Küçük benekleri silmeden leke içindeki ufak boşlukları kapatmak için 3x3 çekirdek
cekirdek = np.ones((3, 3), np.uint8)

uzantilar = (".jpg", ".jpeg", ".png", ".bmp")
dosyalar = sorted(
    f for f in os.listdir(GIRIS_KLASORU)
    if f.lower().endswith(uzantilar)
)

kayitlar = []

for dosya in dosyalar:
    tam_yol = os.path.join(GIRIS_KLASORU, dosya)
    img = cv2.imread(tam_yol)
    if img is None:
        continue

    # 1. HSV maskeleme + hafif kapatma (küçük lekeleri korumak için)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hsv_maske = cv2.inRange(hsv, alt_hsv, ust_hsv)
    hsv_temiz = cv2.morphologyEx(hsv_maske, cv2.MORPH_CLOSE, cekirdek, iterations=1)

    # 2. Otsu eşikleme
    gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gri_bulanik = cv2.GaussianBlur(gri, (3, 3), 0)
    _, otsu_maske = cv2.threshold(
        gri_bulanik, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # 3. Alan yüzdesi hesabı
    toplam_piksel = hsv_temiz.size
    hsv_yuzde = (cv2.countNonZero(hsv_temiz) / toplam_piksel) * 100
    otsu_yuzde = (cv2.countNonZero(otsu_maske) / toplam_piksel) * 100
    fark = abs(otsu_yuzde - hsv_yuzde)

    kayitlar.append({
        "dosya": dosya,
        "hsv_yuzde": round(hsv_yuzde, 2),
        "otsu_yuzde": round(otsu_yuzde, 2),
        "mutlak_fark": round(fark, 2),
    })

    # 4. Orijinal | HSV | Otsu yan yana karşılaştırma görseli
    yan_yana = np.hstack([
        img,
        cv2.cvtColor(hsv_temiz, cv2.COLOR_GRAY2BGR),
        cv2.cvtColor(otsu_maske, cv2.COLOR_GRAY2BGR),
    ])
    cv2.imwrite(os.path.join(CIKTI_KLASORU, f"kars_{dosya}.png"), yan_yana)

with open(CSV_DOSYASI, mode="w", newline="", encoding="utf-8") as f:
    yazici = csv.DictWriter(
        f, fieldnames=["dosya", "hsv_yuzde", "otsu_yuzde", "mutlak_fark"]
    )
    yazici.writeheader()
    yazici.writerows(kayitlar)

print(f"Tamamlandi! İşlenen görsel sayisi: {len(kayitlar)}")
print(f"Sonuç tablosu: {CSV_DOSYASI}")