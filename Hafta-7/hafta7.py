
import pandas as pd

# Aykiri deger analizi
veri = {
    'Calisan': ['Ali', 'Veli', 'Ayse', 'Fatma', 'Ahmet', 'Mehmet', 'Can'],
    'Maas': [25000, 27000, 24000, 26000, 28000, 250000, 23000]
}

df = pd.DataFrame(veri)

# Ortalama ve medyan hesaplama
print("Ilk veri seti:")
print(df)

print("\nIlk Ortalama:", df['Maas'].mean())
print("Ilk Medyan:", df['Maas'].median())

# Aykiri degeri cikarma
df_temiz = df[df['Maas'] < 100000]

print("\nTemizlenmis veri seti:")
print(df_temiz)

# Yeni ortalama ve medyan
print("\nYeni Ortalama:", df_temiz['Maas'].mean())
print("Yeni Medyan:", df_temiz['Maas'].median())


from sklearn.preprocessing import OrdinalEncoder, OneHotEncoder

# Ornek veri seti
veri = pd.DataFrame({
    'Egitim': ['Lise', 'Universite', 'Yuksek Lisans', 'Lise', 'Universite'],
    'Sehir': ['Istanbul', 'Ankara', 'Izmir', 'Izmir', 'Istanbul']
})

print("\nOrijinal veri:")
print(veri)

# Ordinal Encoding
ordinal = OrdinalEncoder(categories=[['Lise', 'Universite', 'Yuksek Lisans']])

veri['Egitim_Encoded'] = ordinal.fit_transform(veri[['Egitim']])

print("\nOrdinal Encoding sonucu:")
print(veri)

# One-Hot Encoding
onehot = pd.get_dummies(veri['Sehir'], prefix='Sehir', dtype=int)

veri = pd.concat([veri, onehot], axis=1)

print("\nOne-Hot Encoding sonucu:")
print(veri)


from sklearn.preprocessing import MinMaxScaler, StandardScaler

# Ornek veri seti
veriler = pd.DataFrame({
    'Yas': [20, 25, 30, 35, 40],
    'Maas': [10000, 15000, 20000, 25000, 30000]
})

print("\nOrijinal veriler:")
print(veriler)

# MinMax Scaling
minmax = MinMaxScaler()
minmax_sonuc = minmax.fit_transform(veriler)

print("\nMinMax Scaling sonucu:")
print(pd.DataFrame(minmax_sonuc, columns=veriler.columns))

# Standard Scaling
standard = StandardScaler()
standard_sonuc = standard.fit_transform(veriler)

print("\nStandard Scaling sonucu:")
print(pd.DataFrame(standard_sonuc, columns=veriler.columns))
