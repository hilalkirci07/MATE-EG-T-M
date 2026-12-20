import numpy as np

# Sinav notlari
notlar = np.array([50, 75, 90, 60, 85])

# Hesaplamalar
ortalama = np.mean(notlar)
en_yuksek = np.max(notlar)
en_dusuk = np.min(notlar)

print("Sinav Notlari:", notlar)
print("Sinif Ortalamasi:", ortalama)
print("En Yuksek Not:", en_yuksek)
print("En Dusuk Not:", en_dusuk)

import pandas as pd
#Meyve tablosu olusturma
veriler = {
    "Meyve": ["Elma", "Muz", "Cilek", "Portakal", "Kivi"],
    "Fiyat": [30, 45, 60, 35, 55],
    "Stok": [50, 30, 20, 40, 15]
}
df = pd.DataFrame(veriler)

# Tabloyu yazdirma 
print("\nMeyve Tablosu:")
print(df)

# Fiyati 40 TL'den fazla olanlari filtreleme
pahali_meyveler = df[df["Fiyat"] > 40]

print("\nFiyati 40 TL'den Fazla Olan Meyveler:")
print(pahali_meyveler)

import numpy as np
import pandas as pd 

# Haftalık adim sayilari 
adimlar = np.array([8500, 12000, 9500, 11000, 7500, 13000, 10000])

# Toplam ve ortalama
toplam = np.sum(adimlar)
ortalama = np.mean(adimlar)

print("\nHaftalik Toplam Adim:", toplam)
print("Gunluk Ortalama Adim:", ortalama)

# Gunleri belirleme 
gunler = ["Pazartesi", "Sali", "Carsamba", "Persembe", "Cuma", "Cumartesi", "Pazar"]

# Pandas tablosu
df_adim = pd.DataFrame({
    "Gun": gunler,
    "Adim Sayisi": adimlar
})

print("\nHaftalik Adim Tablosu:")
print(df_adim)

# 10000'den fazla adim atilan gunler
hedef = df_adim[df_adim["Adim Sayisi"] > 10000]

print("\n10000'den Fazla Adim Atan Gunler:")
print(hedef)