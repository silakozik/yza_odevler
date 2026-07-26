print("SORU 1 ÇÖZÜM (IF YAPISI):")
sayi = int(input("Bir sayı girin: "))

if sayi > 0:
    print("Pozitif")
elif sayi < 0:
    print("Negatif")
else:
    print("Sıfır")

print("-" * 60)

# ============================================================

print("SORU 2 ÇÖZÜM (FOR YAPISI):")
toplam = 0

for i in range(1, 11):
    print(i)
    toplam += i

print("Toplam:", toplam)
print("-" * 60)

# ============================================================

print("SORU 3 ÇÖZÜM (WHILE YAPISI):")
giris = ""

while giris != "q":
    giris = input("Bir şey yazın (çıkmak için q): ")
    if giris != "q":
        print(f"Girdiniz: {giris}")

print("Çıkış yapıldı")
print("-" * 60)

# ============================================================

print("SORU 4 ÇÖZÜM (NESTED YAPISI):")

for i in range(1, 21):
    # İlk kontrol: çift mi tek mi?
    if i % 2 == 0:
        tur = "Çift"
    else:
        tur = "Tek"

    # İkinci kontrol: 10'dan büyük mü?
    if i > 10:
        boyut = "Büyük"
    else:
        boyut = "Küçük/Eşit"

    print(f"{i} -> {tur} - {boyut}")

print("-" * 60)
print("ÖDEV TAMAMLANDI")