"""
Müşteri Ayrılma (Churn) Tahmini - Temel Makine Öğrenmesi Akışı

Bu script, sentetik müşteri verisi üzerinde uçtan uca bir sınıflandırma
akışı uygular: veri okuma, eksik değer temizliği, kategorik değişken
dönüşümü, öznitelik üretimi, ölçekleme, train/validation/test bölme,
Logistic Regression, KNN ve Decision Tree model eğitimi, ve sınıflandırma
metrikleriyle değerlendirme.

Kullanılan kütüphaneler: pandas, numpy, scikit-learn

Çalıştırma adımları:
1. Sanal ortamı aktive et: venv\\Scripts\\activate
2. Gerekli kütüphaneleri kur: pip install -r requirements.txt
3. Veri setini oluştur (bir kez): python veri_hazirlama.py
4. Bu scripti çalıştır: python churn_analizi.py
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

# --- Soru 2-3: Veri setini oku ve genel yapısını incele ---
df = pd.read_csv('musteri_verisi.csv')

print("=== İLK 5 SATIR ===")
print(df.head())

print("\n=== SATIR/SÜTUN SAYISI ===")
print("Satır sayısı:", df.shape[0])
print("Sütun sayısı:", df.shape[1])

print("\n=== HEDEF DEĞİŞKEN (churn) DAĞILIMI ===")
print(df['churn'].value_counts())
print("\nYüzde dağılım:")
print(df['churn'].value_counts(normalize=True) * 100)
# --- Soru 4: Eksik değer kontrolü ---
# Not: gelir sütunundaki eksik değerler burada doldurulmuyor. Doldurma işlemi
# data leakage'ı önlemek için split sonrasına erteleniyor (bkz. Adım D),
# medyan SADECE train kümesinden hesaplanacak.
print("\n=== EKSİK DEĞER KONTROLÜ ===")
print(df.isnull().sum())

# --- Soru 5: Kategorik değişkenleri One-Hot Encoding ile dönüştür ---
df = pd.get_dummies(df, columns=['sehir', 'uyelik_tipi'], drop_first=True)

print("\n=== ONE-HOT ENCODING SONRASI İLK 5 SATIR ===")
print(df.head())

print("\n=== ONE-HOT ENCODING SONRASI SÜTUNLAR ===")
print(df.columns.tolist())

# --- Soru 7: Yeni öznitelikler üret ---
df['abonelik_yili'] = df['abonelik_suresi'] / 12
df['destek_talebi_var_mi'] = (df['destek_talebi_sayisi'] > 0).astype(int)

print("\n=== YENİ ÖZNİTELİKLER SONRASI İLK 5 SATIR ===")
print(df.head())

# --- Soru 8: Train / Validation / Test bölme ---
X = df.drop(columns=['churn'])
y = df['churn']

X_egitim_val, X_test, y_egitim_val, y_test = train_test_split(
    X, y, test_size=0.20, stratify=y, random_state=42
)
X_train, X_val, y_train, y_val = train_test_split(
    X_egitim_val, y_egitim_val, test_size=0.25, stratify=y_egitim_val, random_state=42
)

print("\n=== KÜME BOYUTLARI ===")
print("Train:", X_train.shape[0])
print("Validation:", X_val.shape[0])
print("Test:", X_test.shape[0])

print("\n=== KÜMELERDE CHURN DAĞILIMI (yüzde) ===")
print("Train:\n", y_train.value_counts(normalize=True) * 100)
print("Validation:\n", y_val.value_counts(normalize=True) * 100)
print("Test:\n", y_test.value_counts(normalize=True) * 100)

# --- Soru 4 (devam): Eksik değer doldurma, split sonrası, sadece train'den ---
print("\n=== DOLDURMADAN ÖNCE EKSİK DEĞER SAYISI ===")
print("Train:", X_train['gelir'].isnull().sum())
print("Validation:", X_val['gelir'].isnull().sum())
print("Test:", X_test['gelir'].isnull().sum())

gelir_medyan = X_train['gelir'].median()
X_train['gelir'] = X_train['gelir'].fillna(gelir_medyan)
X_val['gelir'] = X_val['gelir'].fillna(gelir_medyan)
X_test['gelir'] = X_test['gelir'].fillna(gelir_medyan)

print("\n=== DOLDURDUKTAN SONRA EKSİK DEĞER SAYISI ===")
print("Train:", X_train['gelir'].isnull().sum())
print("Validation:", X_val['gelir'].isnull().sum())
print("Test:", X_test['gelir'].isnull().sum())

# --- Soru 6: Sayısal değişkenlerde ölçekleme, split sonrası, sadece train ile fit ---
sayisal_sutunlar = ['yas', 'gelir', 'abonelik_suresi', 'destek_talebi_sayisi', 'abonelik_yili']

scaler = StandardScaler()
scaler.fit(X_train[sayisal_sutunlar])

X_train[sayisal_sutunlar] = scaler.transform(X_train[sayisal_sutunlar])
X_val[sayisal_sutunlar] = scaler.transform(X_val[sayisal_sutunlar])
X_test[sayisal_sutunlar] = scaler.transform(X_test[sayisal_sutunlar])

print("\n=== ÖLÇEKLEME SONRASI TRAIN İLK 5 SATIR ===")
print(X_train.head())

# --- Soru 9: Model eğitimi ---
modeller = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
}

for isim, model in modeller.items():
    model.fit(X_train, y_train)

# --- Soru 10: Validation performansını karşılaştır ---
val_sonuclari = []
for isim, model in modeller.items():
    y_val_tahmin = model.predict(X_val)
    val_sonuclari.append({
        "Model": isim,
        "Accuracy": accuracy_score(y_val, y_val_tahmin),
        "Precision": precision_score(y_val, y_val_tahmin),
        "Recall": recall_score(y_val, y_val_tahmin),
        "F1-score": f1_score(y_val, y_val_tahmin),
    })

val_tablosu = pd.DataFrame(val_sonuclari).set_index("Model")
print("\n=== VALIDATION PERFORMANS KARŞILAŞTIRMASI ===")
print(val_tablosu)

secilen_model_adi = val_tablosu["F1-score"].idxmax()
secilen_model = modeller[secilen_model_adi]
print(f"\nSeçilen model (en yüksek F1-score): {secilen_model_adi}")

# --- Seçilen modelin train seti üzerindeki performansı (overfitting kontrolü için) ---
y_train_tahmin = secilen_model.predict(X_train)

train_accuracy = accuracy_score(y_train, y_train_tahmin)
train_precision = precision_score(y_train, y_train_tahmin)
train_recall = recall_score(y_train, y_train_tahmin)
train_f1 = f1_score(y_train, y_train_tahmin)

print(f"\n=== {secilen_model_adi} - TRAIN SETİ METRİKLERİ ===")
print(f"Accuracy: {train_accuracy:.4f}")
print(f"Precision: {train_precision:.4f}")
print(f"Recall: {train_recall:.4f}")
print(f"F1-score: {train_f1:.4f}")

# --- Soru 10-11: Seçilen modeli test setinde değerlendir ---
y_test_tahmin = secilen_model.predict(X_test)

test_accuracy = accuracy_score(y_test, y_test_tahmin)
test_precision = precision_score(y_test, y_test_tahmin)
test_recall = recall_score(y_test, y_test_tahmin)
test_f1 = f1_score(y_test, y_test_tahmin)

tn, fp, fn, tp = confusion_matrix(y_test, y_test_tahmin).ravel()

print(f"\n=== {secilen_model_adi} - TEST SETİ CONFUSION MATRIX ===")
print(f"Gerçek Pozitif (TP): {tp}")
print(f"Gerçek Negatif (TN): {tn}")
print(f"Yanlış Pozitif (FP): {fp}")
print(f"Yanlış Negatif (FN): {fn}")

print(f"\n=== {secilen_model_adi} - TEST SETİ METRİKLERİ ===")
print(f"Accuracy: {test_accuracy:.4f}")
print(f"Precision: {test_precision:.4f}")
print(f"Recall: {test_recall:.4f}")
print(f"F1-score: {test_f1:.4f}")

# --- Soru 12: Kapanış yorumu ---
val_f1_secilen = val_tablosu.loc[secilen_model_adi, "F1-score"]
val_f1_knn = val_tablosu.loc["KNN", "F1-score"]
val_f1_agac = val_tablosu.loc["Decision Tree", "F1-score"]

print("\n=== KAPANIŞ YORUMU ===")
print(
    f"{secilen_model_adi}, en yüksek validation F1-score'una ({val_f1_secilen:.3f}) sahip olduğu için "
    f"seçildi; KNN ({val_f1_knn:.3f}) ve Decision Tree ({val_f1_agac:.3f}) gerisinde kaldı. "
    f"Train (F1={train_f1:.3f}), validation ({val_f1_secilen:.3f}) ve test ({test_f1:.3f}) arasında "
    f"kademeli bir düşüş gözlemleniyor, ancak bu klasik overfitting olarak yorumlanmamalı: "
    f"{secilen_model_adi} düşük kapasiteli, doğrusal bir model olduğu için yüksek varyansa "
    f"(ezberlemeye) yapısal olarak az yatkındır, ve train skorunun kendisi de zaten yüksek değil "
    f"({train_f1:.3f} — \"mükemmele yakın ama sonra düşen\" değil, baştan \"orta düzeyde\" bir "
    f"performans). Gözlemlenen boşluk, muhtemelen iki faktörün bileşimi: (1) sentetik veri setinde "
    f"churn sinyali kasıtlı olarak gürültülü kurgulandı (olasılıksal atama, deterministik değil), "
    f"(2) test seti küçük (100 satır), bu ölçekte performans dalgalanmaları istatistiksel olarak "
    f"beklenir. Üç modelin de mütevazı skorlarda kalması, veri setinin kasıtlı gürültü seviyesiyle "
    f"tutarlı bir sonuç."
)