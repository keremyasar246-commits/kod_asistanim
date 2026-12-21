print("---KOD ASİSTAN SİSTEMİNE HOŞ GELDİNİZ---")
kullanici_adi=input("lütfen adınızı giriniz")
print(f"Merhaba{kullanici_adi}Giriş başarılı işlemi seçiniz")
print("1-Siber Güvenlik Ve kimlik Doğrulama")
print("2-kararlı vücut kitle indeksi hesaplama")
print("3-sistem sürüm bilgisi ve çıkış")
secim=input("\nseçiminiz (1/2/3):")
if secim == "1":
    print ("\nsiber güvenlik modülü aktif")
    kullanici_turu=input("kullanıcı türünü giriniz (yönetici/misafir)")
    if kullanici_turu=="yönetici":
        print("tam yetki sağlandı")
    elif kullanici_turu== "misafir":
        print("kısıtlı yetki sağlandı")
    else:
        print("tanımsız rol!")
elif secim =="2":
    print("\nvücut kitle indeks hesaplayıcı aktif")
    kilo =float(input("kilonuzu giriniz"))
    boy =float(input("boyunuzu giriniz"))
    vki=kilo/boy**2
    print(f"\nhesaplanan indeks değeriniz : {vki:.2f}")
    if vki < 18.5:
        print("standart değerin altı")
    elif 18.5 <= 25:
        print("standart değerdesiniz")
    else:
        print("standart değerin üstü")
elif secim=="3":
    print(f"\nsistemden çıkılıyor ... güvenli günler dileriz {kullanici_adi}")
    print("mevcut proje deposu : githubv0.3 kararlı sürüm")
else:
    print("\nhatalı seçim lütfen menüde belirtilen rakamlardan birini seçiniz(1,2veya3)")