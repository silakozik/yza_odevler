ad = "Kayra"
yas = 20
ortalama = 3.23

print("SORU 1 ÇÖZÜM:")
print(type(ad))
print(type(yas))
print(type(ortalama))
print("-" * 60)

# ============================================================

print("SORU 2 ÇÖZÜM:")
yas_str = input("Yaşınızı girin: ")
print("Gelen veri tipi:", type(yas_str))

yas_int = int(yas_str)
print("5 yıl sonra yaş:", yas_int + 5)
print("-" * 60)

# ============================================================

print("SORU 3 ÇÖZÜM:")
fiyat = float(input("Ürün fiyatını girin (örn: 99.90): "))
kdv = fiyat * 0.18
toplam = fiyat + kdv
print("KDV:", round(kdv, 2))
print("Toplam:", round(toplam, 2))
print("-" * 60)

# ============================================================

print("SORU 4 ÇÖZÜM:")
sayilar = [15, 20, 25, 30, 35]
print("İlk eleman:", sayilar[0])
print("Son eleman:", sayilar[-1])
print("2. indexten sonrası:", sayilar[2:])

sayilar.append(60)
print("60 eklendi:", sayilar)

sayilar.remove(20)
print("20 silindi:", sayilar)
print("-" * 60)

# ============================================================

print("SORU 5 ÇÖZÜM:")
koordinat = (13, 46)
x, y = koordinat
print("x:", x)
print("y:", y)

# koordinat[0] = 78  # Bu satır hata verir çünkü tuple immutable (değiştirilemez)
print("-" * 60)

# ============================================================

print("SORU 6 ÇÖZÜM:")
ogrenci = {"isim": "Sıla", "yas": 21, "bolum": "Yazılım"}
print("İsim:", ogrenci["isim"])

ogrenci["not"] = 85
ogrenci["yas"] = 21

print("Güncel sözlük:", ogrenci)
print("Anahtarlar:", list(ogrenci.keys()))
print("Değerler:", list(ogrenci.values()))
print("-" * 60)

# ============================================================

print("SORU 7 ÇÖZÜM:")
liste = ["Mavi", "Yeşil", "Pembe", "Mavi", "Kırmızı", "Pembe"]
benzersiz_isimler = set(liste)
print("Benzersiz isimler:", benzersiz_isimler)
print("Benzersiz isim sayısı:", len(benzersiz_isimler))
print("-" * 60)