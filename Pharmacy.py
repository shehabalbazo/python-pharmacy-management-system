# İlaçları kaydeden List tipinde (ilaclar) değişkeni kullandım.
ilaclar = []

# Hastaları kaydeden sözlük tipinde (yeni_hasta) değişkeni kullandım.
yeni_hasta = {}

# Hastaların kullandıkları ilaçları kaydeden Sözlük tipinde (hasta_ilac_kaydi) değişkeni kullandım.
hasta_ilac_kaydi = {}

# Temel kontrol fonksiyonu ve seçim menüsü.
def temel_kontrol():
    while True:
        print("\n╔═══════════════════════╗")
        print("║       ANA MENÜ        ║")
        print("╠═══════════════════════╣")
        print("║  1- İlaç Ekleme       ║")
        print("║  2- İlaç Silme        ║")
        print("║  3- İlaç Arama        ║")
        print("║  4- İlaç Güncelleme   ║")
        print("║  5- Hasta Yönetimi    ║")
        print("║  6- Çıkış             ║")
        print("╚═══════════════════════╝")

        print("NOT: Hasta Kaydı, İlaç Tanımlama ve İlaç Listeleme İçin Hasta Yönetimi Seçiniz!\n")
        secim = int(input("📌 Seçiminiz (1-6): "))

        if secim == 1:
            ilac_ekle()

        elif secim == 2:
            ilac_silme()

        elif secim == 3:
            ilac_arama()

        elif secim == 4:
            ilac_guncelleme()

        elif secim == 5:
            Hasta_Yonetimi()

        elif secim == 6:
            print("\n🔴 Programdan Çıkılıyor... 👋")
            break

        else:
            print("⚠️ Geçersiz Seçim! Lütfen Tekrar Deneyin.")


# Yeni ilaçları dosyaya ekleme fonksiyonu.
def ilac_ekle():
    try:                    # Birinici try except
        ilac_barkod = input("\n🏷️ İlac'ın Barkodu Girin: ").split()
        ilaclar = ilac_barkod
        ilac_ad = input("💊 İlac'ın Adı Girin (BOŞLUK OLMADAN): ").split()
        ilaclar += ilac_ad
        ilac_firma = input("🏭 İlac'ın Ürettiği Firma Adını Girin (BOŞLUK OLMADAN): ").split()
        ilaclar += ilac_firma
        ilac_adet = input("📦 İlac'ın Adedi (KUTU SAYİSİ) Girin: ").split()
        ilaclar += ilac_adet
        ilac_fiyat = input("💰 İlac'ın Fiyati Girin: ").split()
        ilaclar += ilac_fiyat

        print("\n✅ İlaç Başarı İle Eklendi!")

        with open("ilaclar.txt", "a") as yazilacak:
            yazilacak.write(str(ilaclar) + '\n')

    except ValueError as Error:
        print(f"❌ Geçersiz Değer Girilidi: {Error}")


# İlaçları dosyadan silme fonksiyonu.
def ilac_silme():
    try:           # İkinci try except
        ilac_barkod = input("🏷️ Silmek İstediğiniz İlac'ın Barkodu Girin: ")

        with open("ilaclar.txt", "r") as okunacak:
            okunan = okunacak.readlines()

        yeni_ilaclar = []
        bulundumu = False

        for satir in okunan:
            ilac = eval(
                satir.strip())  # Her bir satırı bir python objesi olarak değerlendirir ve sondaki boşlukları temizler.
            if ilac[0] != ilac_barkod:  # Eğer barkod eşleşmiyorsa yeni_ilaclar listesine ekliyor.
                yeni_ilaclar.append(satir)
            else:
                bulundumu = True  # ilaç bulunduğu anlamında.

        if bulundumu:
            with open("ilaclar.txt", "w") as silinensizyazilacak:
                silinensizyazilacak.writelines(
                    yeni_ilaclar)  # İlaç silindikten sonra dosyanın güncellenmiş halini yazar.
            print("\n✅ İlaç Başarı İle Silindi!")

        else:
            print("\n❌ Bu Barkoda Sahip İlaç Bulunmamaktadır!")

    except ValueError as Error:
        print(f"❌ Geçersiz Değer Girilidi: {Error}")

# İlaçları dosyadan okumak ve kullanıcının girdiği barkoda göre güncelleme fonksiyonu.
def ilac_guncelleme():
    ilac_barkod = input("🏷️ Güncellemek İstediğiniz İlac'ın Barkodu Girin: ")

    with open("ilaclar.txt", "r") as okunacak:
        okunan = okunacak.readlines()

    guncel_ilaclar = []
    bulundumu = False

    for satir in okunan:
        ilac = eval(satir.strip())       # Her bir satırı bir python objesi olarak değerlendirir ve sondaki boşlukları temizler.
        if str(ilac[0]) == ilac_barkod:  # Eğer barkod eşleşiyorsa ilcın fiyatı ve adedi değiştirip guncel_ilaclar listesine ekliyor.
            bulundumu = True
            print(f"\n📦 Mevcut İlacın Kutu Sayısı: {ilac[3]}")
            print(f"💰 Mevcut İlacın Fiyatı: {ilac[4]}"+"TL\n")

            yeni_adet = input("📦 İlac'ın Yeni Adedi (KUTU SAYISI) Girin: ")
            yeni_fiyat = input("💰 İlac'ın Yeni Fiyatını Girin: ")

            # İlaç bilgilerini güncelle
            ilac[3] = yeni_adet
            ilac[4] = yeni_fiyat

            guncel_ilaclar.append(str(ilac) + "\n")
        else:      # Eğer barkod eşleşmiyorsa ilacın kendisi guncel_ilaclar listesine ekliyor.
            guncel_ilaclar.append(satir)

    if bulundumu:       # Güncelledikten sonra dosyaya yazıyor.
        with open("ilaclar.txt", "w") as guncellenendensonra:
            guncellenendensonra.writelines(guncel_ilaclar)
        print("\n✅ İlaç Başarı İle Güncellendi!")
    else:       # barkod eşleşmediyse.
        print("\n❌ Bu Barkoda Sahip İlaç Bulunmamaktadır!")


# İlaçları dosyadan okumak ve kullanıcının girdiği barkoda göre ilaç bilgilerini gösterme fonksiyonu.
def ilac_arama():
    ilac_barkod = input("🏷️ Aramak İstediğiniz İlac'ın Barkodu Girin: ")

    with open("ilaclar.txt", "r") as okunacak:
        okunan = okunacak.readlines()

    bulunan_ilac = None

    for satir in okunan:
        ilac = eval(satir.strip())  # Her bir satırı bir python objesi olarak değerlendirir ve sondaki boşlukları temizler.

        if str(ilac[0]) == ilac_barkod:  # Eğer barkod eşleşiyorsa seçtiğiniz barkodun ilaç bilgilerini bulunan_ilac değişkenine ekliyor.
            bulunan_ilac = ilac
            break

    if bulunan_ilac:
        print("\n**💊 İLAÇ BİLGİLERİ 💊**\n")
        print(f"🏷️ İlac'ın Barkodu: {bulunan_ilac[0]}")
        print(f"💊 İlac'ın Adı: {bulunan_ilac[1]}")
        print(f"🏭 İlac'ı Üreten Firma: {bulunan_ilac[2]}")
        print(f"📦 İlac'ın Adedi: {bulunan_ilac[3]}")
        print(f"💰 İlac'ın Fiyatı: {bulunan_ilac[4]}"+"TL")
    else:
        print("\n❌ Bu Barkoda Sahip İlaç Bulunmamaktadır!")


# Hasta kaydı, hastaya ilaç tanımlama ve hastanın kullandığı ilaçları iç içe üç fonksiyon.
def Hasta_Yonetimi():

    # Hasta kaydı fonksiyonu
    def Hasta_Kaydi():
        print("\n**🤒 YENİ HASTA KAYDI 🤒**\n")

        while True:    # Hastanın TC'sine göre daha önce eklenmişse kontrol döngüsü
            tc_no = input("🆔 Hastanın TC Kimlik No: ")
            bulundumu = False
            with open("hastalar.txt", "r") as okunacak:
                okunan = okunacak.readlines()

                for satir in okunan:
                    hasta = eval(satir.strip())     # Her bir satırı bir python objesi olarak değerlendirir ve sondaki boşlukları temizler.

                    if hasta["tc"] == tc_no:    # Girilen barkod dosyadaki ile eşleşirse
                        bulundumu = True
                        break

            if bulundumu:
                print("❌ Bu TC Kimlik No'ya Ait Kayıt Var!\n")
                continue
            break          # Girilen barkod dosyadaki ile eşleşmezse döngüden çıkıp diğer biligileri almaya devam eder ve sözlükte tutar

        yeni_hasta = {
            "tc": tc_no,
            "ad": input("Ad: "),
            "soyad": input("Soyad: "),
            "dogum_tarihi": input("Doğum Tarihi (GG/AA/YYYY): ")
        }

        with open("hastalar.txt", "a") as dosyayayaz:       # Bilgiler alındıktan sonra hastalar dosyasına yazma
            dosyayayaz.write(str(yeni_hasta) + '\n')

        print(f"\n✅ {yeni_hasta['ad']} {yeni_hasta['soyad']} Başarıyla Kaydedildi!")

    # Hastaya ilaç tanımlama fonksiyonu
    def Ilac_Tanimlama():
        while True:         # Hastanın TC'sine göre hasta kaydı varsa ilaç tanımlanabilmek için kontrol döngüsü
            tc_no = input("\n🆔 Hastanın TC Kimlik No: ")
            bulundumu = False
            with open("hastalar.txt", "r") as okunacak:
                okunan = okunacak.readlines()

                for satir in okunan:
                    hasta = eval(satir.strip())     # Her bir satırı bir python objesi olarak değerlendirir ve sondaki boşlukları temizler.

                    if hasta['tc'] == tc_no:
                        bulundumu = True

            if not bulundumu:
                print("❌ Bu TC Kimlik No'ya Ait Kayıt yok!")
                continue
            break

        ilac_barkod = input("🏷️ İlaç Barkod No: ")

        # İlaç bilgilerini bul
        with open("ilaclar.txt", "r") as ilac_dosya:
            for satir in ilac_dosya:
                ilac = eval(satir.strip())               # Her bir satırı bir python objesi olarak değerlendirir ve sondaki boşlukları temizler.

                if ilac[0] == ilac_barkod:        # Girilen barkod dosyadan bir barokda eşleşirse hastaya ilaç kaydı yapar ve kullanilan_ilac dosyasına yazar
                    hasta_ilac_kaydi = {
                        "tc": tc_no,
                        "barkod": ilac_barkod,
                        "ilac_adi": ilac[1],
                        "tarih": input("Kullanım Tarihi (GG/AA/YYYY): "),
                        "adet": int(input("Kutu Adeti: "))
                    }

                    with open("kullanilan_ilac.txt", "a") as kayit:
                        kayit.write(str(hasta_ilac_kaydi) + '\n')

                    print(f"\n✅ {ilac[1]} İlacı Hastaya Tanımlandı")
                    return

        print("❌ İlaç Bulunamadı!")         # Girilen barkod dosyadan bir barokda eşleşmezse

    # Hastanın kullandığı ilaçları listeleme fonksiyonu
    def Ilac_Listele():
        tc_no = input("\n🆔 Hastanın TC Kimlik No: ")
        kayit_bulundu = False
        ilk_kayit = True

        with open("kullanilan_ilac.txt", "r") as dosya:
            for satir in dosya:
                kayit = eval(satir.strip())

                if kayit["tc"] == tc_no:
                    if ilk_kayit:
                        print("\n**📜 HASTANIN KULLANDIĞI İLAÇLAR 📜**\n")         # Birden fazla ilaç kullanıyorsa mesajı birden fazla defa yazdırmamak için.
                        print("-" * 20)
                        ilk_kayit = False
                        kayit_bulundu = True


                    print(f" İlaç: {kayit['ilac_adi']}")
                    print(f" Tarih: {kayit['tarih']}")
                    print(f" Adet: {kayit['adet']}")
                    print("-" * 20)

        if not kayit_bulundu:
            print("❌ Bu TC Kimlik No'ya Ait İlaç Kaydı yok!")

    # Hasta Yönetim Menüsü
    while True:
        print("\n╔═══════════════════════╗")
        print("║     HASTA YÖNETİMİ    ║")
        print("╠═══════════════════════╣")
        print("║ 1- Yeni Hasta Kaydı   ║")
        print("║ 2- İlaç Tanımla       ║")
        print("║ 3- İlaçları Listele   ║")
        print("║ 4- Ana Menüye Dön     ║")
        print("╚═══════════════════════╝")

        secim = input("📌 Seçiminiz (1-4): ")

        if secim == "1":
            Hasta_Kaydi()

        elif secim == "2":
            Ilac_Tanimlama()

        elif secim == "3":
            Ilac_Listele()

        elif secim == "4":
            break

        else:
            print("⚠️ Geçersiz Seçim! Lütfen 1-4 Arası Değer Girin.")

temel_kontrol()