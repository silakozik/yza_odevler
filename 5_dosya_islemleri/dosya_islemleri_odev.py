# SORU 1
with open("notlar.txt", "w", encoding="utf-8") as dosya:
    dosya.write("74\n")
    dosya.write("68\n")
    dosya.write("80\n")
    dosya.write("94\n")
    dosya.write("78\n")

# SORU 2
notlar = []

with open("notlar.txt", "r", encoding="utf-8") as dosya:
    for satir in dosya:
        notlar.append(int(satir.strip()))

ortalama = sum(notlar) / len(notlar)
en_yuksek = max(notlar)
en_dusuk = min(notlar)

print("Notlar:", notlar)
print("Ortalama:", ortalama)
print("En yüksek not:", en_yuksek)
print("En düşük not:", en_dusuk)

# SORU 3
if ortalama >= 50:
    sonuc = "Sınıf geçti"
else:
    sonuc = "Sınıf kaldı"

with open("sonuc.txt", "w", encoding="utf-8") as dosya:
    dosya.write(f"Ortalama: {ortalama}\n")
    dosya.write(f"Sonuç: {sonuc}")

print("Sonuç dosyaya kaydedildi.")