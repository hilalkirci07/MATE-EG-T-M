from datetime import datetime 
gun=int(input("Sınavın gününü giriniz:"))
ay=int(input("Sınavın ayını giriniz:"))
yil=int(input("Sınavın yılını giriniz:"))
saat=int(input("Sınavın saatini giriniz:"))

sinav_tarihi= datetime(yil, ay, gun, saat)
simdi=datetime.now()
kalan_zaman = sinav_tarihi - simdi

if kalan_zaman.total_seconds() >0:
    kalan_gun = kalan_zaman.days
    kalan_saat= kalan_zaman.seconds // 3600

    print("Sınava", kalan_gun, "gün ve", kalan_saat, "saat kaldı.")
else: 
    print("Sınav tarihi geçmiş!")