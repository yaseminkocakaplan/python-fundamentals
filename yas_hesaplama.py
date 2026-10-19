isim = input("Adın nedir? ")
dogum_yili_str = input("Doğum yılın nedir? ")
dogum_yili = int(dogum_yili_str)
guncel_yil = 2026
yas = guncel_yil - dogum_yili
print(f"Merhaba {isim} , {guncel_yil} , yılı itibariyle {yas} yaşındasın. ") 