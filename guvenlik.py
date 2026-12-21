rol=input("rol bilginizi giriniz")
if rol == "yönetici":
    print("erişim izni verildi hoş geldiniz")
elif rol == "personel":
    print("bir sonraki aşamaya geçiniz")
    güvenlik=int(input("güvenlik derecenizi giriniz"))
    if güvenlik >= 3:
        print("erişim izni verildi laboratuvar alanına geçebilirsiniz")
    else:
        print("erişim engellendi")
else:
    print("hatalı rol tanımlama")