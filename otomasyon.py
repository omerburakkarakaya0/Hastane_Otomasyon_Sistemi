class Kisi:
    def __init__(self, ad, soyad, tckn, yas, cinsiyet, telNo):
        self.ad = ad
        self.soyad = soyad
        self.tckn = tckn
        self.yas = yas
        self.cinsiyet = cinsiyet
        self.telNo = telNo

    def bilgiGoruntule(self):
        print("Kişi Bilgileri")
        print(f"Ad Soyad   : {self.ad} {self.soyad}")
        print(f"TCKN       : {self.tckn}")
        print(f"Yaş        : {self.yas}")
        print(f"Cinsiyet   : {self.cinsiyet}")
        print(f"Telefon No : {self.telNo}")

    def bilgiGuncelle(self, ad=None, soyad=None, yas=None, telNo=None):
        if ad is not None:
            self.ad = ad
        if soyad is not None:
            self.soyad = soyad
        if yas is not None:
            self.yas = yas
        if telNo is not None:
            self.telNo = telNo

        print("Kişi bilgileri başarıyla güncellendi.")

class Hasta(Kisi):
    def __init__(self, hasta_id, ad, soyad, tckn, yas, cinsiyet, telNo):
        super().__init__(ad, soyad, tckn, yas, cinsiyet, telNo)
        self.hasta_id = hasta_id
        self.randevular = []
        self.rahatsizlik = []

    def randevuAl(self, randevu):
        self.randevular.append(randevu)
        print(f"{self.ad} {self.soyad} için randevu alındı.")

    def randevuIptalEt(self, randevu):
        if randevu in self.randevular:
            self.randevular.remove(randevu)
            print("Randevu iptal edildi.")
        else:
            print("Bu randevu bulunamadı.")

    def randevuGoruntule(self):
        print(f"--- {self.ad} {self.soyad} Randevuları:")
        if not self.randevular:
            print("Henüz randevu yok.")
        else:
            for r in self.randevular:
                print(f"Tarih: {r.tarih}, Saat: {r.saat}, Doktor: {r.doktor.ad} {r.doktor.soyad}")

    def rahatsizlikEkle(self, hastalik):
        self.rahatsizlik.append(hastalik)
        print(f"{hastalik.hastalik_adi} rahatsızlığı eklendi.")

class Doktor(Kisi):
    def __init__(self, doktor_id, ad, soyad, tckn, yas, cinsiyet, telNo, alan, maas):
        super().__init__(ad, soyad, tckn, yas, cinsiyet, telNo)
        self.doktor_id = doktor_id
        self.alan = alan
        self.maas = maas
        self.izin_durumu = False
        self.hastalar = []
        self.randevular = []

    def izinAl(self):
        self.izin_durumu = True
        print(f"Dr. {self.ad} {self.soyad} izin aldı.")

    def izinIptalEt(self):
        self.izin_durumu = False
        print(f"Dr. {self.ad} {self.soyad} izni iptal edildi.")

    def gunlukHastalariGoruntule(self):
        print(f"--- Dr. {self.ad} {self.soyad} Günlük Hasta Listesi:")
        if not self.hastalar:
            print("Bugün için hasta yok.")
        else:
            for hasta in self.hastalar:
                print(f"- {hasta.ad} {hasta.soyad}")

    def randevuOnayla(self, randevu):
        if self.izin_durumu:
            print("Doktor izinli olduğu için randevu onaylanamaz.")
            return

        if randevu not in self.randevular:
            self.randevular.append(randevu)

        if randevu.hasta not in self.hastalar:
            self.hastalar.append(randevu.hasta)

        print("Randevu doktor tarafından onaylandı.")

    def randevuIptalEt(self, randevu):
        if randevu in self.randevular:
            self.randevular.remove(randevu)
            print("Randevu doktor tarafından iptal edildi.")
        else:
            print("Bu randevu bulunamadı.")

class Bolum:
    def __init__(self, bolum_adi, gunluk_hasta_sayisi):
        self.bolum_adi = bolum_adi
        self.gunluk_hasta_sayisi = gunluk_hasta_sayisi
        self.calisan_doktorlar = []

    def doktorEkle(self, doktor):
        if doktor not in self.calisan_doktorlar:
            self.calisan_doktorlar.append(doktor)
            print(f"Dr. {doktor.ad} {doktor.soyad}, {self.bolum_adi} bölümüne eklendi.")
        else:
            print("Bu doktor zaten bölümde mevcut.")

    def doktorSil(self, doktor):
        if doktor in self.calisan_doktorlar:
            self.calisan_doktorlar.remove(doktor)
            print(f"Dr. {doktor.ad} {doktor.soyad}, {self.bolum_adi} bölümünden çıkarıldı.")
        else:
            print("Bu doktor bu bölümde bulunmuyor.")

    def hastalariGoruntule(self):
        print(f"--- {self.bolum_adi} Bölümü Hastaları:")

        hastalar = set()

        for doktor in self.calisan_doktorlar:
            for hasta in doktor.hastalar:
                hastalar.add(hasta)

        if not hastalar:
            print("Bu bölümde henüz hasta bulunmamaktadır.")
        else:
            for hasta in hastalar:
                print(f"- {hasta.ad} {hasta.soyad}")

class Hastalik:
    def __init__(self, hastalik_adi, belirtiler, tedavi_yontemi):
        self.hastalik_adi = hastalik_adi
        self.belirtiler = belirtiler
        self.tedavi_yontemi = tedavi_yontemi
        self.kullanilacak_ilaclar_listesi = []

    def tedaviUygula(self):
        print(f"{self.hastalik_adi} Tedavi Süreci:")
        print(f"Belirtiler      : {self.belirtiler}")
        print(f"Tedavi Yöntemi  : {self.tedavi_yontemi}")

        if not self.kullanilacak_ilaclar_listesi:
            print("Bu hastalık için henüz ilaç tanımlanmamış.")
        else:
            print("Kullanılacak İlaçlar:")
            for ilac in self.kullanilacak_ilaclar_listesi:
                print(f"- {ilac.ilac_adi}")

class Randevu:
    def __init__(self, tarih, saat, Hasta, Doktor):
        self.tarih = tarih
        self.saat = saat
        self.hasta = Hasta
        self.doktor = Doktor

    def randevuOlustur(self):
        self.hasta.randevuAl(self)
        print("Randevu oluşturuldu, doktor onayı bekleniyor.")

    def randevuOnayla(self):
        if self.doktor.izin_durumu:
            print("Doktor izinli olduğu için randevu onaylanamaz.")
            return

        self.onayli = True
        self.doktor.randevuOnayla(self)
        print("Randevu başarıyla onaylandı.")

    def randevuIptalEt(self):
        self.hasta.randevuIptalEt(self)
        self.doktor.randevuIptalEt(self)
        self.onayli = False
        print("Randevu iptal edildi.")

class Recete:
    def __init__(self, recete_id, hasta_id):
        self.recete_id = recete_id
        self.hasta_id = hasta_id
        self.ilac_listesi = []

    def ilacEkle(self, ilac):
        if ilac not in self.ilac_listesi:
            self.ilac_listesi.append(ilac)
            print(f"{ilac.ilac_adi} ilacı reçeteye eklendi.")
        else:
            print("Bu ilaç zaten reçetede mevcut.")

    def receteGoruntule(self):
        print(f"Reçete No: {self.recete_id}")
        if not self.ilac_listesi:
            print("Reçetede ilaç bulunmamaktadır.")
        else:
            for ilac in self.ilac_listesi:
                print(f"- {ilac.ilac_adi}")

class Ilac:
    def __init__(self, ilac_adi, son_kullanma_tarihi, kullanim_amaci, yan_etkiler):
        self.ilac_adi = ilac_adi
        self.son_kullanma_tarihi = son_kullanma_tarihi
        self.kullanim_amaci = kullanim_amaci
        self.yan_etkiler = yan_etkiler

    def ilacBilgisiGoster(self):
        print("İlaç Bilgileri")
        print(f"İlaç Adı             : {self.ilac_adi}")
        print(f"Son Kullanma Tarihi  : {self.son_kullanma_tarihi}")
        print(f"Kullanım Amacı       : {self.kullanim_amaci}")
        print(f"Yan Etkiler          : {self.yan_etkiler}")

    def ilacRecetele(self):
        print(f"{self.ilac_adi} ilacı reçeteye yazılabilir.")