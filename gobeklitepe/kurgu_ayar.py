"""Göbeklitepe — kurgu ayarları (araclar/kurgu.py)."""
KANCA_KLIP = [("authenticated_video_3737783127591951729.mp4", 0.0, 0.55), ("authenticated_video_3436274358040149516.mp4", 0.0, 0.45)]   # yıldızlar altında meşaleli halka → toprak tapınağı örtüyor
KANCA_YAZI = ["PİRAMİTLERDEN 7000 YIL ÖNCE!", "ŞANLIURFA"]
BASLIK = ("GÖBEKLİTEPE", "MÖ 9600")
BASLIK_KLIP = ("authenticated_video_1536514917013863755.mp4", 2.0)
BOLUMLER = {5: "Keşif", 14: "Taşlar Konuşuyor", 22: "Kimler Yaptı?", 28: "Nasıl Yaptılar?", 34: "Kayıp Tapınak",
            40: "Önce Tapınak", 45: "Bugün"}
KARTLAR = {
    15: dict(ust="T şeklinde dev sütunlar", buyuk="5 METRE · 10 TON", alt="ve metal alet yoktu", klip=("authenticated_video_540900137605252091.mp4", 5.0)),
    24: dict(ust="Göbeklitepe: MÖ 9600", buyuk="7000 YIL ÖNCE", alt="Mısır piramitlerinden", klip=("authenticated_video_8731053215615134006.mp4", 0.0)),
    30: dict(ust="Yarım kalmış sütun", buyuk="7 METRE", alt="hâlâ kayada duruyor", klip=("authenticated_video_144653870002555052.mp4", 0.0)),
    45: dict(ust="2018", buyuk="UNESCO", alt="Dünya Mirası Listesi", klip=("authenticated_video_3491896240575563713.mp4", 5.0)),
}
KAPANIS_KLIP = ("authenticated_video_540900137605252091.mp4", 0.0)
KES = {5: (0.0, 5.0), 6: (5.0, 5.0), 11: (0.0, 4.5), 12: (4.5, 5.5), 16: (0.0, 6.0), 18: (6.0, 4.0), 28: (0.0, 5.0),
       29: (5.0, 5.0), 13: (0.0, 6.0), 42: (6.0, 4.0), 36: (0.0, 5.0), 46: (5.0, 5.0), 38: (5.0, 5.0), 8: (0.0, 5.0),
       37: (0.0, 3.5)}   # 37: Stonehenge'e benzeyen lentolar 4. sn'den sonra görünüyor
SECIM = {}
YAVAS = {37: 2.6, 42: 2.0, 11: 1.7, 12: 1.8}
SESSIZ = set()
ABONE_SN = 90
