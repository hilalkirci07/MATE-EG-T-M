
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. VERİ TEMİZLEME VE EKSİK VERİ TAMAMLAMA

veri = {
    "Musteri": ["Ahmet", "Ayşe", "Mehmet", "Fatma", "Ali"],
    "Yas": [25, np.nan, 30, 22, np.nan],
    "Harcama": [1200, 850, np.nan, 3000, 1500]
}

df = pd.DataFrame(veri)

print("İLK VERİ TABLOSU")
print(df)

# Eksik verileri tespit etme
print("\nEKSİK VERİ SAYILARI")
print(df.isnull().sum())

# Yaş sütunundaki eksik değerleri ortalama ile doldurma
df["Yas"] = df["Yas"].fillna(df["Yas"].mean())

# Harcama sütunundaki eksik değerleri medyan ile doldurma
df["Harcama"] = df["Harcama"].fillna(df["Harcama"].median())

print("\nTEMİZLENMİŞ VERİ TABLOSU")
print(df)

# 2. VERİ GÖRSELLEŞTİRME - SICAKLIK GRAFİĞİ

gunler = [
    "Pazartesi", "Salı", "Çarşamba", "Perşembe",
    "Cuma", "Cumartesi", "Pazar"
]

sicakliklar = [18, 20, 19, 22, 24, 23, 21]

plt.plot(gunler, sicakliklar, color="red", marker="o")

plt.title("Haftalık Sıcaklık Grafiği")
plt.xlabel("Günler")
plt.ylabel("Sıcaklık (°C)")

plt.grid()
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()