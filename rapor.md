# GO-1 Kisa Raporu: Yaprak Goruntulerinden Hastalik Lekesi Tespiti

## Amac
Bu calismanin amaci, yaprak goruntulerindeki hastalıklı leke bolgelerini klasik goruntu isleme yontemleriyle tespit etmek, hastalıklı alan yuzdesini hesaplamak ve HSV renk esikleme ile Otsu esikleme yontemlerinin sonuclarini karsilastirmaktir.

## Yontem
Veri setinden secilen 100 adet Early Blight yaprak goruntusu (`veri_100`) `toplu_analiz.py` betigi ile toplu olarak islenmistir:
- Goruntuler BGR uzayindan HSV uzayina cevrilmis, koyu kahverengi/siyah leke tonlari `cv2.inRange` ile maskelenmis ve kucuk lekeleri silmemek icin `3x3` cekirdek ile hafif morfolojik kapatma (`MORPH_CLOSE`) uygulanmistir.
- Ayni goruntuler gri tonlamaya cevrilip `3x3` bulaniklastirma sonrasinda Otsu yontemi (`THRESH_OTSU`) ile otomatik esiklenmistir.
- Her maskede beyaz pikseller `cv2.countNonZero` ile sayilip toplam piksele oranlanarak yuzde alan hesaplanmis; sonuclar `sonuclar.csv` dosyasına yazilmis ve yan yana karsilastirma gorselleri `ornek_ciktilar` klasorune kaydedilmistir.

## Sonuc
100 yapraklik analizde HSV maskeleri hastalıklı leke bolgelerini daha secici sekilde yakalarken, Otsu esikleme yalnizca parlaklik dagilimina baktigi icin cogu goruntude zemin/arka plan ve yaprak/parlaklik ayrimina odaklanmistir. Bu nedenle `sonuclar.csv` tablosunda Otsu yuzdeleri leke alanini olcen HSV yuzdelerine gore daha yuksek cikmistir.

## Sinirliliklar
- Yaprak kenarlarindaki veya zemindeki koyu golgeler ve farkli isik kosullari maske sinirlarini etkileyebilmektedir.
- Sabit HSV esik degerleri, farkli hastalıklı bolge tonlarinda tum orneklerde tek basina tam isabet saglayamayabilir.
- Otsu yontemi renk bilgisi kullanmadigi icin benzer parlakliktaki bolgeleri ayirmakta sinirli kalmaktadir.
## HSV ve Otsu Yöntemlerinin Karşılaştırılması

100 yaprak görüntüsünden elde edilen `sonuclar.csv` verileri `grafik_ciz.py` ile görselleştirilerek `grafikler/` klasörü altına kaydedilmiştir.

**Saçılım analizi (`grafikler/scatter_xy.png`):** Noktaların büyük kısmı `x = y` referans çizgisinin üstünde toplanmıştır; bu da Otsu eşiklemesinin bu veri setinde HSV maskelemesine kıyasla genellikle daha yüksek yüzde ürettiğini gösterir.
**Dağılım ve sapma (`grafikler/dagilim.png`):** İki yöntemin medyanı ve yayılımı birbirinden belirgin şekilde ayrışmaktadır; bazı yapraklarda iki yöntem birbirine yakın çalışırken bazı örneklerde ciddi sapmalar görülmektedir.
**Uç örnekler (`grafikler/en_iyi_en_kotu.png`):** En yüksek ve en düşük skorlu yaprakların listelenmesi, hangi görüntülerin `ornek_ciktilar/` klasöründe parlama, gölge veya arka plan etkisi nedeniyle ayrı ayrı incelenmesi gerektiğini ortaya koymaktadır.