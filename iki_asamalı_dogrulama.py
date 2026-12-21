sistem_parolasi="Fatih1453"
dogrulama_kodu=5532

girilen_parola=input("sistem parolasını gir:")
if girilen_parola != sistem_parolasi:
    print("erişim engellendi hatalı parola")
else:
    print("1.Aşama Başarılı:Parola doğrulandı.")
    girilen_kod=int(input("doğrulama kodunu giriniz"))
    if girilen_kod == dogrulama_kodu:
        print("2.aşama başarılı kimlik doğrulandı giriş yapıldı")
    else:
        print("2. aşama başarısız kimlik doğrulanmadı")


