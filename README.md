# Müşteri Churn Tahmini

Bu proje, sentetik müşteri verisi üzerinde uçtan uca bir sınıflandırma akışı uygular: veri temizliği, öznitelik mühendisliği, model eğitimi ve değerlendirme. Amaç, müşterilerin ayrılma (churn) olasılığını temel makine öğrenmesi modelleriyle tahmin etmektir.

## Kurulum ve Çalıştırma

```
venv\Scripts\activate
pip install -r requirements.txt
python veri_hazirlama.py
python churn_analizi.py
```

## Sonuç Özeti

Validation kümesinde en iyi F1-score'u Logistic Regression modeli elde etti (0.537), Decision Tree (0.471) ve KNN'i (0.405) geride bıraktı. Train (0.618), validation (0.537) ve test (0.427) arasındaki kademeli düşüş klasik bir overfitting'ten çok, düşük kapasiteli/doğrusal bir modelin genelleme boşluğu olarak değerlendiriliyor. Bu boşluk muhtemelen sentetik verideki kasıtlı gürültüden ve küçük test setinden (100 satır) kaynaklanıyor.

## Veri Seti

`musteri_verisi.csv`, `veri_hazirlama.py` scripti ile üretilmiş sentetik (yapay) bir müşteri veri setidir.
