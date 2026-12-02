"""İlk Aşı ve İstanbul — kurgu ayarları (araclar/kurgu.py)."""
G = "gemini_generated_video_{}.mp4".format
KANCA_KLIP = [(G("82a91924"), 5.0, 0.45), (G("5b9e71ce"), 0.0, 0.55)]   # hasta yatağı başında doktorlar → yaşlı kadın ve kutusu (yedek çekim)
KANCA_YAZI = ["AŞIYI İSTANBUL ÖĞRETTİ!", "1717"]
BASLIK = ("İLK AŞI VE İSTANBUL", "1717")
BASLIK_KLIP = (G("f545d708"), 6.3)                       # İstanbul gün doğumu (cümle 5 klibinin sonu)
BOLUMLER = {6: "Lady Mary", 12: "İstanbul'un Sırrı", 21: "Mektup", 25: "Oğlunu Aşılatıyor", 30: "Londra'da Direniş",
            37: "Kraliyet Deneyi", 42: "Aşının Doğuşu", 46: "Bugün"}
KARTLAR = {
    2: dict(ust="Avrupa'da her yıl", buyuk="YÜZ BİNLERCE", alt="insan çiçek hastalığından ölüyordu", klip=(G("35d21ad9"), 5.0)),
    15: dict(ust="Bu yöntemin adı", buyuk="AŞILAMA", alt="İstanbul usulü", klip=(G("16f79399"), 5.5)),
    25: dict(ust="İstanbul", buyuk="1718", alt="Lady Mary harekete geçiyor", klip=(G("8d2da529"), 0.0)),
    44: dict(ust="Latincede", buyuk="VACCA = İNEK", alt="vaccine: aşı", klip=(G("2c0ffb1e"), 5.0)),
}
KAPANIS_KLIP = (G("84176e39"), 0.0)                       # lale bahçesi (yedek çekim)
KES = {1: (0.0, 5.0), 5: (0.0, 6.2), 31: (5.6, 4.4), 33: (2.6, 7.4), 43: (0.0, 5.0)}   # 31: soldaki doktor 5. sn de siliniyor; 33: doktorlar 1-2.5 sn arası karışıyor
SECIM = {}
YAVAS = {44: 1.6}
SESSIZ = {6, 12, 17, 37, 40, 48}                         # 40: İngilizce konuşma; diğerleri: kullanıcı 'çat' sesi duydu
ABONE_SN = 90
