# Araçlar (çok dilli seslendirme)

Bulut ortamı yenilenince çalışma klasörü silinir; araçlar burada yedeklidir.

Kota: Gemini TTS günlük kotası Pasifik gece yarısı (≈08:00 UTC) sıfırlanır; sayaç dosyası ~/.tts_sayac_pt_<PT tarihi>.

Kurulum: `pip install faster-whisper soundfile requests demucs` + `pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu`,
`apt-get update && apt-get install -y fonts-noto-core fonts-noto-cjk libraqm0`. Anahtar: `GEMINI_API_KEY` ortam değişkeni.

Bir video için çalışma klasörü:
1. `ffmpeg -i <konu>/<konu>_1080p.mp4 -vn -ac 2 -ar 44100 tr_mix.wav`
2. `python3 -m demucs --two-stems vocals -n htdemucs -o sep tr_mix.wav` → `no_vocals.wav` = `arka.wav`, `vocals.wav` = `vokal.wav`
3. `<konu>/altyazi.srt` → `tr.srt`; `<konu>/dil_kaynak/<dil>.py` çevirileri buraya
4. `python3 dublaj.py . <dil> <DilAdi> hepsi` (üret → kontrol → onar → birleştir). Kota dolarsa ertesi gün aynı komut kaldığı yerden sürer.
5. Kapak: `python3 kapak_dil.py <konu>/dil_kaynak/kapak_arka.png kapak_<dil>.png <dil> "satır1" "satır2" "satır3" 950`
   Yazısız arka plan yoksa: `python3 yazi_sil.py <konu>/kapak.png <konu>/dil_kaynak/kapak_arka.png` (gemini-3.1-flash-image; TTS kotası harcamaz).

Toplu yürütme: `TTS_SINIR=100 bash araclar/sirayla.sh` (depo kökünden). Biten dilleri atlar, çalışma klasörü yoksa hazırlar,
her bitişte `BITTI <konu> <dil>` yazar ve dosyaları `<konu>/<dil>/` içine koyar; kota dolunca `KOTA_BITTI` ile durur (kod 3).

## Ağır çekim yok (Aralık 2026)
Kullanıcı yavaşlatılmış klipleri "donma gibi" buluyor. `kurgu_ayar.py` içinde `YAVAS_MAX = 1.08` ver; kısa (4 sn) kliplerde cümleyi
doldurmak için `EK = {cümle: [(dosya, başlangıç, süre), ...]}` ile ikinci bir klip parçası ekle. `--plan` donma uyarısı vermeyene kadar düzenle.
Birleştirme 25'erli gruplarla yapılır (bellek); yarıda kalan işi `KURGU_TMP=<eski kurgu_ klasörü>` ile sürdür.
