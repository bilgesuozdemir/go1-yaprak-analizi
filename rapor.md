# GÖ-1 · Yaprak Leke Tespiti ve HSV–Otsu Karşılaştırması – Rapor

Hazırlayan(lar): Bilge Özdemir  
Tarih: 23.12.2026

## 1. Amaç
Bu görevde, `veri_100` klasöründeki 100 yaprak görüntüsünde erken yanıklık (Early Blight) leke oranını ölçmek için sabit HSV renk maskelemesi ile Otsu eşikleme yöntemlerinin hangi koşullarda ayrıştığını karşılaştırdık. Amaç, hangi yöntemin daha tutarlı sonuç verdiğini ve uç örneklerde neden fark oluştuğunu belirlemektir.

## 2. Yöntem
- **Veri:** `veri_100` klasöründeki 100 adet yaprak görüntüsü ve analiz çıktısı `sonuclar.csv`.
- **Araçlar ve kütüphaneler:** Python, OpenCV (`cv2`), NumPy, `pandas`, `matplotlib`, `seaborn`, Visual Studio Code.
- **Adımlar:**
  1. Toplu analiz betiğiyle görüntüler HSV maskeleme ve Otsu eşikleme üzerinden işlendi; oranlar `sonuclar.csv` dosyasına yazıldı.
  2. `grafik_ciz.py` ile saçılım (`scatter_xy`), dağılım (`dagilim`) ve uç örnek (`en_iyi_en_kotu`) grafikleri üretildi.
  3. Karşılaştırma ve grafik okuma notları `hsv_otsu_rehberi.pdf` içinde toplandı.

## 3. Sonuçlar
- **Saçılım (`scatter_xy` / `grafikler/`):** Noktaların `x = y` çizgisinin altında ya da üstünde toplanması iki yöntemin aynı yaprakta farklı leke yüzdesi ürettiğini gösterir.
- **Dağılım (`dagilim` / `grafikler/`):** HSV medyanı düşük bantta (yaklaşık 5–6) kalırken Otsu medyanı daha yüksek (yaklaşık 59–60) seyreder; Otsu'nun yayılımı daha geniştir.
- **Uç örnekler (`en_iyi_en_kotu` / `grafikler/`):** En büyük farklar arka plan parlaması, gölge veya yoğun kloroz içeren yapraklarda görülür.

## 4. Sınırlılıklar
- Etiketli uzman maskesi (ground truth) olmadığı için hangi yöntemin mutlak doğru olduğu piksel bazında doğrulanamadı.
- Tek bir veri seti (`veri_100`) ve sabit eşik/maske varsayımları kullanıldı; farklı kamera ışığı ve hastalık evreleri test edilmedi.

## 5. Sonraki adımlar
- Farklı ışık ve yaprak türlerini içeren ek örneklerle doğrulama seti kurmak.
- Eşik değerlerini `veri_100` dışındaki görüntülerde hassasiyet analiziyle yeniden test etmek.
- Morfolojik temizleme adımlarını ayrı bir deney olarak karşılaştırmak.

## Kaynaklar
- OpenCV Dokümantasyonu (HSV renk uzayı ve `threshold` / Otsu)
- NumPy ve pandas Dokümantasyonu
- Depo dosyaları: `sonuclar.csv`, `grafik_ciz.py`, `grafikler/`, `hsv_otsu_rehberi.pdf`
