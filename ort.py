sınav1=int(input("1. sınav notunuzu giriniz:"))
sınav2=int(input("2. sınav notunuzu giriniz:"))
ort=sınav1+sınav2/2
print("ortalamanız:",ort)
if ort >= 50:
    print("GEÇTİNİZ")
elif ort <= 50:
    print("KALDINIZ")