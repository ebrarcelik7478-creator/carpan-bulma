sayi = int(input("Bir sayı giriniz: "))

carpanlar = []
for i in range(1, sayi + 1):
    if sayi % i == 0:
        carpanlar.append(i)

print(carpanlar)
