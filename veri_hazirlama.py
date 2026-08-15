"""
Müşteri Ayrılma (Churn) Tahmini - Sentetik Veri Üretimi

Bu script, gerçek bir müşteri veri seti bulunmadığı için 500 satırlık
sentetik (yapay) bir müşteri veri seti üretir. churn (ayrılma) değişkeni,
gerçekçi bir ilişki kurmak amacıyla abonelik süresi ve destek talebi
sayısına bağlı bir olasılık mantığıyla atanmıştır.

Kullanılan kütüphaneler: pandas, numpy
Çalıştırma: python veri_hazirlama.py
"""

import pandas as pd
import numpy as np

np.random.seed(42)  # tekrar üretilebilirlik için sabit tohum

n = 500

yas = np.random.randint(18, 70, size=n)
gelir = np.random.randint(8000, 60000, size=n)
abonelik_suresi = np.random.randint(1, 60, size=n)  # ay cinsinden
destek_talebi_sayisi = np.random.poisson(2, size=n)
sehir = np.random.choice(['İstanbul', 'Ankara', 'İzmir', 'Bursa', 'Antalya'], size=n)
uyelik_tipi = np.random.choice(['Standart', 'Premium', 'Vip'], size=n, p=[0.5, 0.35, 0.15])

# churn olasılığını gerçekçi bir mantıkla kuruyoruz:
# abonelik süresi kısaldıkça ve destek talebi arttıkça churn olasılığı artar
churn_olasilik = (
    0.5
    - (abonelik_suresi / 60) * 0.35
    + (destek_talebi_sayisi / destek_talebi_sayisi.max()) * 0.3
)
churn_olasilik = np.clip(churn_olasilik, 0.02, 0.95)  # olasılık sınırları dışına taşmasın

churn = np.random.binomial(1, churn_olasilik)

df = pd.DataFrame({
    'yas': yas,
    'gelir': gelir,
    'abonelik_suresi': abonelik_suresi,
    'destek_talebi_sayisi': destek_talebi_sayisi,
    'sehir': sehir,
    'uyelik_tipi': uyelik_tipi,
    'churn': churn
})

# Bilinçli olarak birkaç eksik değer ekliyoruz (ödev "eksik değer kontrolü" istiyor)
eksik_indeksler = np.random.choice(df.index, size=15, replace=False)
df.loc[eksik_indeksler, 'gelir'] = np.nan

df.to_csv('musteri_verisi.csv', index=False)
print("Veri seti oluşturuldu: musteri_verisi.csv")
print("Satır sayısı:", len(df))
print("\nİlk 5 satır:")
print(df.head())
print("\nChurn dağılımı:")
print(df['churn'].value_counts())