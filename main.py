
from otomasyon import *

doktorlar = []
hastalar = []
bolumler = []
hastaliklar = []
ilaclar = []
receteler = []
randevular = []

def verileri_yukle():
    try:
        with open("hastalar.txt", "r", encoding="utf-8") as f:
            for s in f:
                h = s.strip().split(";")
                hastalar.append(Hasta(int(h[0]), h[1], h[2], h[3], int(h[4]), h[5], h[6]))
    except FileNotFoundError:
        pass

    try:
        with open("doktorlar.txt", "r", encoding="utf-8") as f:
            for s in f:
                d = s.strip().split(";")
                doktorlar.append(Doktor(
                    int(d[0]), d[1], d[2], d[3], int(d[4]), d[5], d[6], d[7], int(d[8])
                ))
    except FileNotFoundError:
        pass

    try:
        with open("bolum.txt", "r", encoding="utf-8") as f:
            for s in f:
                if not s.strip():
                    continue

                bolum_adi, gunluk, doktorlar_str = s.strip().split(";")
                bolum = Bolum(bolum_adi, int(gunluk))

                if doktorlar_str:
                    for did in doktorlar_str.split(","):
                        doktor = next((d for d in doktorlar if d.doktor_id == int(did)), None)
                        if doktor:
                            bolum.doktorEkle(doktor)

                bolumler.append(bolum)
    except FileNotFoundError:
        pass

    try:
        with open("hastalıklar.txt", "r", encoding="utf-8") as f:
            for s in f:
                h = s.strip().split(";")
                hastaliklar.append(Hastalik(h[0], h[1], h[2]))
    except FileNotFoundError:
        pass

    try:
        with open("ilaclar.txt", "r", encoding="utf-8") as f:
            for s in f:
                i = s.strip().split(";")
                ilaclar.append(Ilac(i[0], i[1], i[2], i[3]))
    except FileNotFoundError:
        pass

    try:
        with open("randevular.txt", "r", encoding="utf-8") as f:
            for s in f:
                tarih, saat, hid, did, onay = s.strip().split(";")
                hasta = next((h for h in hastalar if h.hasta_id == int(hid)), None)
                doktor = next((d for d in doktorlar if d.doktor_id == int(did)), None)
                if hasta and doktor:
                    r = Randevu(tarih, saat, hasta, doktor)
                    r.onayli = onay == "True"
                    randevular.append(r)
                    hasta.randevular.append(r)
    except FileNotFoundError:
        pass

    try:
        with open("receteler.txt", "r", encoding="utf-8") as f:
            for s in f:
                rid, hid, ilaclar_str = s.strip().split(";")
                recete = Recete(int(rid), int(hid))

                for ilac_adi in ilaclar_str.split(","):
                    ilac = next((i for i in ilaclar if i.ilac_adi == ilac_adi), None)
                    if ilac:
                        recete.ilac_listesi.append(ilac)

                receteler.append(recete)
    except FileNotFoundError:
        pass

def verileri_kaydet():
    with open("hastalar.txt", "w", encoding="utf-8") as f:
        for h in hastalar:
            f.write(f"{h.hasta_id};{h.ad};{h.soyad};{h.tckn};{h.yas};{h.cinsiyet};{h.telNo}\n")

    with open("doktorlar.txt", "w", encoding="utf-8") as f:
        for d in doktorlar:
            f.write(f"{d.doktor_id};{d.ad};{d.soyad};{d.tckn};{d.yas};{d.cinsiyet};{d.telNo};{d.alan};{d.maas}\n")

    with open("bolum.txt", "w", encoding="utf-8") as f:
        for b in bolumler:
            doktor_ids = ",".join([str(d.doktor_id) for d in b.calisan_doktorlar])
            f.write(f"{b.bolum_adi};{b.gunluk_hasta_sayisi};{doktor_ids}\n")

    with open("hastalıklar.txt", "w", encoding="utf-8") as f:
        for h in hastaliklar:
            f.write(f"{h.hastalik_adi};{h.belirtiler};{h.tedavi_yontemi}\n")

    with open("ilaclar.txt", "w", encoding="utf-8") as f:
        for i in ilaclar:
            f.write(f"{i.ilac_adi};{i.son_kullanma_tarihi};{i.kullanim_amaci};{i.yan_etkiler}\n")

    with open("randevular.txt", "w", encoding="utf-8") as f:
        for r in randevular:
            f.write(f"{r.tarih};{r.saat};{r.hasta.hasta_id};{r.doktor.doktor_id};{getattr(r,'onayli',False)}\n")

    with open("receteler.txt", "w", encoding="utf-8") as f:
        for r in receteler:
            ilaclar_str = ",".join([i.ilac_adi for i in r.ilac_listesi])
            f.write(f"{r.recete_id};{r.hasta_id};{ilaclar_str}\n")


def menu():
    print("\nHASTANE OTOMASYON SİSTEMİ")
    print("1- Hasta İşlemleri")
    print("2- Doktor İşlemleri")
    print("3- Bölüm İşlemleri")
    print("4- Hastalık İşlemleri")
    print("5- Reçete İşlemleri")
    print("6- İlaç İşlemleri")
    print("0- Çıkış")

def hasta_menu():
    while True:
        print("\nHASTA İŞLEMLERİ")
        print("1- Hasta Ekle")
        print("2- Hastaları Görüntüle")
        print("3- Hasta Randevularını Görüntüle")
        print("4- Randevu Al")
        print("5- Randevu İptal Et")
        print("6- Hastaya Hastalık Ekle")
        print("0- Geri Dön")

        secim = input("Seçim: ")

        if secim == "1":
            ad = input("Ad             : ")
            soyad = input("Soyad       : ")
            tckn = input("TCKN         : ")
            yas = int(input("Yaş       : "))
            cinsiyet = input("Cinsiyet : ")
            tel = input("Telefon       : ")

            hasta = Hasta(len(hastalar)+1, ad, soyad, tckn, yas, cinsiyet, tel)
            hastalar.append(hasta)
            verileri_kaydet()
            print("Hasta eklendi.")

        elif secim == "2":
            for h in hastalar:
                print(f"\nHasta ID: {h.hasta_id}")
                h.bilgiGoruntule()

        elif secim == "3":
            hasta_id = int(input("Hasta ID: "))
            hasta = next((h for h in hastalar if h.hasta_id == hasta_id), None)
            if hasta:
                hasta.randevuGoruntule()
            else:
                print("Hasta bulunamadı.")

        elif secim == "4":
            hasta_id = int(input("Hasta ID: "))
            doktor_id = int(input("Doktor ID: "))

            hasta = next((h for h in hastalar if h.hasta_id == hasta_id), None)
            doktor = next((d for d in doktorlar if d.doktor_id == doktor_id), None)

            if hasta and doktor:
                tarih = input("Tarih: ")
                saat = input("Saat: ")
                r = Randevu(tarih, saat, hasta, doktor)
                r.randevuOlustur()
                randevular.append(r)
            else:
                print("Hasta veya doktor bulunamadı.")

        elif secim == "5":
            hasta_id = int(input("Hasta ID: "))
            hasta = next((h for h in hastalar if h.hasta_id == hasta_id), None)

            if hasta and hasta.randevular:
                for i, r in enumerate(hasta.randevular):
                    print(f"{i+1}- {r.tarih} {r.saat}")
                sec = int(input("İptal no: ")) - 1
                hasta.randevular[sec].randevuIptalEt()
            else:
                print("Randevu bulunamadı.")

        elif secim == "6":
            hasta_id = int(input("Hasta ID: "))
            hasta = next((h for h in hastalar if h.hasta_id == hasta_id), None)

            for i, hst in enumerate(hastaliklar):
                print(f"{i+1}- {hst.hastalik_adi}")

            sec = int(input("Seçim: ")) - 1
            if hasta:
                hasta.rahatsizlikEkle(hastaliklar[sec])

        elif secim == "0":
            break

def doktor_menu():
    while True:
        print("\nDOKTOR İŞLEMLERİ")
        print("1- Doktor Ekle")
        print("2- Doktorları Görüntüle")
        print("3- İzin Al")
        print("4- İzin İptal Et")
        print("0- Geri Dön")

        secim = input("Seçim: ")

        if secim == "1":
            ad = input("Ad             : ")
            soyad = input("Soyad       : ")
            tckn = input("TCKN         : ")
            yas = int(input("Yaş       : "))
            cinsiyet = input("Cinsiyet : ")
            tel = input("Telefon       : ")
            alan = input("Alan (Branş) : ")
            maas = int(input("Maaş     : "))

            doktor = Doktor(len(doktorlar)+1, ad, soyad, tckn, yas, cinsiyet, tel, alan, maas)
            doktorlar.append(doktor)
            verileri_kaydet()
            print("Doktor eklendi.")

        elif secim == "2":
            for d in doktorlar:
                print(f"\nDoktor ID: {d.doktor_id}")
                d.bilgiGoruntule()

        elif secim == "3":
            doktorlar[int(input("Doktor ID: "))-1].izinAl()

        elif secim == "4":
            doktorlar[int(input("Doktor ID: "))-1].izinIptalEt()

        elif secim == "0":
            break

def bolum_menu():
    while True:
        print("\nBÖLÜM İŞLEMLERİ")
        print("1- Bölüm Ekle")
        print("2- Bölümleri Görüntüle")
        print("3- Bölüme Doktor Ata")
        print("4- Bölüm Hastalarını Görüntüle")
        print("0- Geri Dön")

        secim = input("Seçim: ")

        if secim == "1":
            ad = input("Bölüm Adı: ")
            gunluk = int(input("Günlük Hasta Sayısı: "))
            bolumler.append(Bolum(ad, gunluk))
            verileri_kaydet()
            print("Bölüm eklendi.")

        elif secim == "2":
            if not bolumler:
                print("Kayıtlı bölüm yok.")
            for i, b in enumerate(bolumler):
                print(f"{i+1}- {b.bolum_adi} (Günlük Kapasite: {b.gunluk_hasta_sayisi})")

        elif secim == "3":
            if not bolumler or not doktorlar:
                print("Önce bölüm ve doktor ekleyin.")
                continue

            for i, b in enumerate(bolumler):
                print(f"{i+1}- {b.bolum_adi}")

            bsec = int(input("Bölüm seç: ")) - 1
            bolum = bolumler[bsec]

            for d in doktorlar:
                print(f"{d.doktor_id}- Dr. {d.ad} {d.soyad}")

            did = int(input("Doktor ID: "))
            doktor = next((d for d in doktorlar if d.doktor_id == did), None)

            if doktor:
                bolum.doktorEkle(doktor)
            else:
                print("Doktor bulunamadı.")
            verileri_kaydet()

        elif secim == "4":
            if not bolumler:
                print("Bölüm yok.")
                continue

            for i, b in enumerate(bolumler):
                print(f"{i+1}- {b.bolum_adi}")

            sec = int(input("Bölüm seç: ")) - 1
            bolumler[sec].hastalariGoruntule()

        elif secim == "0":
            break

def hastalik_menu():
    while True:
        print("\nHASTALIK İŞLEMLERİ")
        print("1- Hastalık Ekle")
        print("2- Hastalıkları Görüntüle")
        print("0- Geri Dön")

        secim = input("Seçim: ")

        if secim == "1":
            ad = input("Ad          : ")
            bel = input("Belirtiler : ")
            ted = input("Tedavi     : ")
            hastaliklar.append(Hastalik(ad, bel, ted))
            verileri_kaydet()
            print("Hastalık eklendi.")

        elif secim == "2":
            for h in hastaliklar:
                h.tedaviUygula()

        elif secim == "0":
            break

def ilac_menu():
    while True:
        print("\nİLAÇ İŞLEMLERİ")
        print("1- İlaç Ekle")
        print("2- İlaçları Görüntüle")
        print("0- Geri Dön")

        secim = input("Seçim: ")

        if secim == "1":
            ilaclar.append(Ilac(
                input("Ad       : "),
                input("SKT      : "),
                input("Amaç     : "),
                input("Yan Etki : ")
            ))
            verileri_kaydet()
            print("İlaç eklendi.")

        elif secim == "2":
            for i in ilaclar:
                i.ilacBilgisiGoster()

        elif secim == "0":
            break

def recete_menu():
    while True:
        print("\nREÇETE İŞLEMLERİ")
        print("1- Reçete Oluştur")
        print("2- Reçeteleri Görüntüle")
        print("0- Geri Dön")

        secim = input("Seçim: ")

        if secim == "1":
            hasta_id = int(input("Hasta ID: "))
            hasta = next((h for h in hastalar if h.hasta_id == hasta_id), None)

            if not hasta:
                print("Hasta bulunamadı.")
                return

            recete = Recete(len(receteler) + 1, hasta_id)

            for i, ilac in enumerate(ilaclar):
                print(f"{i + 1}- {ilac.ilac_adi}")

            sec = int(input("İlaç seç: ")) - 1
            recete.ilacEkle(ilaclar[sec])

            receteler.append(recete)
            verileri_kaydet()
            print("Reçete oluşturuldu.")

        elif secim == "2":
            for r in receteler:
                r.receteGoruntule()

        elif secim == "0":
            break

verileri_yukle()

while True:
    menu()
    secim = input("Seçim: ")

    if secim == "1":
        hasta_menu()
    elif secim == "2":
        doktor_menu()
    elif secim == "3":
        bolum_menu()
    elif secim == "4":
        hastalik_menu()
    elif secim == "5":
        recete_menu()
    elif secim == "6":
        ilac_menu()
    elif secim == "0":
        verileri_kaydet()
        print("Çıkış yapılıyor")
        break

