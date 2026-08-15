# Müşteri Churn Tahmini - Kalan Adımlar Planı

Bu dosya, `churn_analizi.py` dosyasına eklenmesi gereken kalan adımları tanımlar.
Her adım, ödevin ilgili sorusuna karşılık gelir. Kodun tamamı tek dosyada
(`churn_analizi.py`) birikimli olarak ilerlemeli — önceki adımlar (veri okuma,
eksik değer doldurma) zaten dosyada mevcut, onları koru.

## Şu ana kadar tamamlanan (dokunma, koru)
- Docstring (dosyanın amacı, kütüphaneler, çalıştırma adımları)
- `musteri_verisi.csv` okuma
- İlk 5 satır, shape, churn dağılımı yazdırma

## ÖNEMLİ — Sıralama prensibi (data leakage önleme)

İki tür işlem var, ikisi farklı kurallara tabi:

- **İstatistiksel işlemler** (medyan ile doldurma, StandardScaler ile ölçekleme):
  bunlar veri setinin dağılımına (ortalama, medyan, std) dayanır. Test/validation
  kümesinin dağılım bilgisi train'e karışmasın diye bu istatistikler SADECE
  train kümesinden hesaplanmalı, sonra val ve test'e aynen uygulanmalı (transform).
  Bu yüzden bu işlemler split SONRASINA alınır.
- **Deterministik işlemler** (One-Hot Encoding, öznitelik üretimi): bir satırın
  kendi değerinden türetilir, başka satırların bilgisine ihtiyaç duymaz. Split
  öncesi ya da sonrası yapılması sonucu değiştirmez — split öncesi yapmak daha
  pratik (One-Hot Encoding'de train/test arasında farklı kategori kombinasyonu
  çıkıp sütun uyuşmazlığı yaratma riskini de baştan önler).

Bu yüzden doğru sıra: **encoding + öznitelik üretimi (split öncesi) → split →
eksik değer doldurma + ölçekleme (split sonrası, sadece train'den hesaplanıp
val/test'e uygulanır) → model eğitimi.**

## Yapılacak adımlar (sırayla, `churn_analizi.py`'nin sonuna ekle)

### Adım A — Kategorik değişkenleri One-Hot Encoding ile dönüştür (Ödev Soru 5)
- `sehir` ve `uyelik_tipi` sütunlarını `pd.get_dummies()` ile sayısal forma çevir.
- `drop_first=True` kullan (dummy variable trap'i önlemek için — bir kategori
  referans olarak bırakılır, diğerleri 0/1 sütun olur).
- İşlem sonrası `df.head()` ve yeni sütun isimlerini yazdır, dönüşümün doğru
  çalıştığını göster.
- Not: `gelir` sütunundaki eksik değerlere HENÜZ dokunma — doldurma işlemi
  split sonrasına ertelendi (yukarıdaki prensibe bak).

### Adım B — En az 1 yeni öznitelik üret (Ödev Soru 7)
- Önerilen: `abonelik_yili` = `abonelik_suresi` (ay) / 12 — sürekli bir değişken.
- Ayrıca `destek_talebi_var_mi` = `destek_talebi_sayisi` > 0 ise 1, değilse 0
  (ikili/binary bir öznitelik) — iki farklı türde öznitelik üretmiş oluruz,
  bu çeşitliliği yorum kısmında değerli kılar.
- Üretilen yeni sütunları `df.head()` ile göster.

### Adım C — Train / Validation / Test bölme (Ödev Soru 8)
- `sklearn.model_selection.train_test_split` kullan, iki aşamalı:
  1. Önce train+val (%80) / test (%20) ayır.
  2. Sonra train+val'i train (%75) / validation (%25) olarak ikiye böl
     (toplamda train %60, val %20, test %20 olacak şekilde).
- Her iki ayırmada da `stratify=y` kullan (churn dağılımının her kümede
  benzer oranda kalması için — ödev bunu açıkça istiyor).
- `random_state=42` kullan (tekrar üretilebilirlik için, veri üretiminde
  kullandığımız tohumla tutarlı).
- Her kümenin boyutunu ve churn dağılımını yazdır (train/val/test'te oranın
  benzer kaldığını doğrulamak için — stratify'ın çalıştığının kanıtı).
- Bu noktada X_train, X_val, X_test, y_train, y_val, y_test elde edilmiş olmalı
  (henüz `gelir` sütununda eksik değerler var, henüz ölçeklenmemiş).

### Adım D — Eksik değer doldurma (Ödev Soru 4, split sonrası doğru şekilde)
- `gelir` sütununun medyanını SADECE X_train'den hesapla:
  `gelir_medyan = X_train['gelir'].median()`
- Bu medyanı X_train, X_val, X_test'in ÜÇÜNE de aynı şekilde uygula
  (`fillna(gelir_medyan)`), her birini ayrı ayrı doldur.
- Doldurmadan önce/sonra her kümedeki eksik değer sayısını yazdır.

### Adım E — Sayısal değişkenlerde ölçekleme (Ödev Soru 6, split sonrası doğru şekilde)
- `StandardScaler` kullan (sklearn.preprocessing).
- Ölçeklenecek sütunlar: `yas`, `gelir`, `abonelik_suresi`, `destek_talebi_sayisi`,
  `abonelik_yili`.
- Scaler'ı SADECE X_train ile fit et (`scaler.fit(X_train[sayisal_sutunlar])`).
- X_train, X_val, X_test'in sayısal sütunlarını `transform()` ile ölçekle
  (fit_transform değil, sadece transform — val ve test'e).

### Adım F — En az 2 model eğit (Ödev Soru 9)
- Model 1: `LogisticRegression` (sklearn.linear_model), `max_iter=1000`
  parametresiyle (yakınsama uyarısını önlemek için).
- Model 2: `KNeighborsClassifier` (sklearn.neighbors), `n_neighbors=5` ile
  başla.
- Bonus (opsiyonel, ödev "isterseniz" diyor): `DecisionTreeClassifier`
  (sklearn.tree), `random_state=42` ile.
- Her modeli `X_train, y_train` ile eğit (`.fit()`).

### Adım G — Validation performansını karşılaştır (Ödev Soru 10)
- Her model için X_val üzerinde tahmin yap (`.predict()`).
- Her model için accuracy, precision, recall, f1-score hesapla
  (sklearn.metrics: accuracy_score, precision_score, recall_score, f1_score).
- Sonuçları tek bir karşılaştırma tablosu (pandas DataFrame) olarak yazdır —
  satırlar modeller, sütunlar metrikler.
- En yüksek f1-score'a sahip modeli "seçilen model" olarak belirle (f1,
  precision ve recall'u dengelediği için accuracy'den daha güvenilir bir
  seçim kriteri — özellikle sınıflar tam dengeli olmadığında).

### Adım H — Seçilen modeli test verisinde değerlendir (Ödev Soru 10-11)
- Seçilen modelle X_test üzerinde tahmin yap.
- `confusion_matrix` (sklearn.metrics) hesapla ve yazdır.
- accuracy, precision, recall, f1-score hesapla ve yazdır (test seti için).
- Confusion matrix'i okunabilir şekilde yazdır (TP, TN, FP, FN etiketleriyle
  birlikte, sadece ham sayı matrisi değil).

### Adım I — Kapanış yorumu (Ödev Soru 12)
- Script'in en sonunda, print ile şu soruları cevaplayan 4-6 cümlelik bir
  yorum üret:
  - Hangi model validation'da daha iyi performans gösterdi (f1-score'a göre)?
  - Test performansı validation ile tutarlı mı (aşırı düşükse overfitting
    sinyali olabilir, bunu belirt)?
  - Neden bu model daha iyi olmuş olabilir (örn. Logistic Regression
    doğrusal bir ilişkiyi daha iyi yakalıyorsa, ya da KNN'in komşuluk
    mantığı bu veri yapısına daha uygunsa)?
  - Bu yorumu doğrudan üretilen metrik değerlerine referansla yaz (örn.
    "Model X, f1-score=0.XX ile Model Y'yi (f1-score=0.XX) geride bıraktı").

## Dosya sonunda ayrıca yapılacaklar (ayrı adımlar, ayrı dosyalar)

### README.md oluştur
İçermesi gerekenler:
- Projenin amacı (1-2 cümle: müşteri churn tahmini, temel ML akışı)
- Kurulum ve çalıştırma adımları (venv aktivasyonu, pip install -r
  requirements.txt, python veri_hazirlama.py, python churn_analizi.py)
- Kısa sonuç yorumu (Adım I'deki yorumun özeti, 2-3 cümle)
- Kullanılan veri setinin sentetik olduğu ve nasıl üretildiği (1 cümle)

### .gitignore kontrolü
- `venv/` klasörünün `.gitignore` içinde olduğundan emin ol (zaten mevcut
  bir .gitignore olabilir, kontrol et, yoksa ekle — sanal ortamın GitHub'a
  yüklenmemesi gerekiyor, boyut ve gereksizlik açısından).

## Genel kurallar (tüm adımlar için geçerli)
- Her adımdan sonra `print()` ile insan-okunur bir çıktı üret (ödev
  "çıktı ve grafikler notebook/script içinde görünmeli" demiyor ama
  değerlendirilebilir olması için terminal çıktısı önemli).
- Kod PEP8'e makul ölçüde uygun, açıklayıcı değişken isimleri kullanılmalı
  (Türkçe değişken isimleri projede tutarlı şekilde kullanılıyor, buna devam
  et).
- Data leakage'a dikkat: scaler ve herhangi bir istatistik (medyan, mod vb.)
  SADECE train verisiyle hesaplanmalı, sonra diğer kümelere uygulanmalı.
  Bu plan bu prensibe göre baştan doğru kurgulandı (bkz. "Sıralama prensibi"
  bölümü) — mevcut koddaki eski yaklaşım (medyanı split öncesi tüm veriyle
  hesaplama) bu planda düzeltildi, Adım A-E'yi bu sırayla uygula.
