# Gemini TTS ile Türkçe seslendirme — adım adım (Kroniknâme yöntemi)

## Kullandığımız ayarlar
- **Model:** `gemini-3.8-flash-tts` (Gemini API, ücretsiz katman: günde ~10 istek)
- **Ses:** `Kore` (kadın, net, belgesel anlatıcısı)
- **Çıktı:** 24 000 Hz, 16-bit, mono ham PCM ses → WAV olarak kaydedilir
- **Hız:** asla hızlandırılmaz/yavaşlatılmaz
- **Ton talimatı:** metnin başına bir satır eklenir:
  `Çok heyecanlı, enerjik ve şaşkınlık dolu bir belgesel anlatıcısı gibi oku:`

## Yöntem A — Google AI Studio arayüzünden (kod yok)
1. aistudio.google.com → sol menüden **Generate speech** (veya "Stream / Speech generation").
2. **Single-speaker audio** seç.
3. Model: **Gemini … Flash TTS** (listede "TTS" yazan model).
4. Voice: **Kore**.
5. **Style instructions** kutusuna: `Çok heyecanlı, enerjik ve şaşkınlık dolu bir belgesel anlatıcısı gibi oku`
6. Metin kutusuna senaryoyu **parça parça** yapıştır (her seferde **8–10 cümle**, ~600–900 karakter).
   Tek seferde bütün senaryo verilirse ses kesilir, kayar ya da hata verir.
7. **Run** → oynat → indir (WAV). Her parçayı `01.wav`, `02.wav`… diye kaydet.
8. Ton talimatı bazen sesin başında okunur: indirdiğin sesin ilk saniyesini dinle, okunmuşsa o kısmı kes
   (veya talimatı metne değil sadece "Style instructions" kutusuna yaz).

### AI Studio'da sık yaşanan sorunlar
| Sorun | Çözüm |
|---|---|
| "Quota exceeded / 429" | Ücretsiz TTS günde ~10 istek. Ertesi gün (≈ 08:00 UTC = 11:00 TR) sıfırlanır. Parçaları büyük tut, boşa deneme yapma. |
| Ses yarıda kesiliyor / bazı cümleleri atlıyor | Parçayı küçült (5–8 cümle). Cümleler arasına boş satır koy. |
| Türkçe yerine İngilizce aksanlı okuyor | Talimata "Türkçe oku" ekle; metin tamamen Türkçe olsun. |
| Rakamları/kısaltmaları yanlış okuyor | Sorunlu olanları yazıyla yaz (II. → İkinci, 19'uncu → on dokuzuncu). |
| Ses yok / boş dosya | Model gerçekten TTS modeli mi kontrol et; normal Gemini modelleri ses üretmez. |

## Yöntem B — API ile (Python, benim kullandığım)
API anahtarını aistudio.google.com → **Get API key** ile al ve **ortam değişkeni** olarak ver
(`GEMINI_API_KEY`). Anahtarı koda veya sohbete yazma.

```python
# seslendir.py  —  kullanım:  python3 seslendir.py metin.txt cikti_klasoru
# metin.txt: her satır bir cümle. Script 8'er cümlelik parçalar halinde okutur.
import base64, json, os, sys, time, wave, urllib.request

MODEL = "gemini-3.8-flash-tts"
SES = "Kore"
STIL = "Çok heyecanlı, enerjik ve şaşkınlık dolu bir belgesel anlatıcısı gibi oku:\n"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
PARCA = 8   # bir istekte kaç cümle

def tts(metin):
    body = {"contents": [{"parts": [{"text": STIL + metin}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": SES}}}}}
    req = urllib.request.Request(URL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    for deneme in range(5):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.load(r)
            for p in d["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    return base64.b64decode(p["inlineData"]["data"])   # ham PCM, 24 kHz, 16-bit, mono
            raise RuntimeError("yanıtta ses yok")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                sys.exit("Günlük TTS kotası doldu; yarın tekrar dene.")
            time.sleep(10 * (deneme + 1))   # 500/503: biraz bekle, tekrar dene
    raise RuntimeError("TTS başarısız")

def wav_yaz(yol, pcm):
    with wave.open(yol, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)

cumleler = [s.strip() for s in open(sys.argv[1], encoding="utf-8") if s.strip()]
os.makedirs(sys.argv[2], exist_ok=True)
for i in range(0, len(cumleler), PARCA):
    yol = f"{sys.argv[2]}/parca{i // PARCA + 1:02d}.wav"
    if os.path.exists(yol):
        continue                       # kotayı boşa harcama: biteni tekrar okutma
    wav_yaz(yol, tts("\n\n".join(cumleler[i:i + PARCA])))
    print("tamam:", yol)
    time.sleep(7)                      # dakikadaki istek sınırına takılmamak için
```

Çalıştırma:
```bash
export GEMINI_API_KEY="...anahtarın..."     # sadece kendi bilgisayarında
python3 seslendir.py metin.txt ses
```

## Benim ek adımlarım (isteğe bağlı, kurgu için)
1. **Cümlelere bölme:** Her parça sesini Whisper (faster-whisper, `medium`, dil `tr`) ile kelime zamanlarına çevirip
   metinle hizalıyorum → her cümle ayrı `NN.wav` olur (videoda her cümleye ayrı sahne koymak için).
2. **Kontrol:** Her cümle sesini tekrar yazıya döküp orijinal metinle karşılaştırıyorum; benzerlik %85'in altındaysa
   sadece o cümleyi tek başına yeniden okutuyorum.
3. **Baştaki talimat:** Gemini bazen ton talimatını sesli okuyor; bölme adımında o kısmı atıyorum.
   Elle yapıyorsan sesin başını dinleyip kes.
4. **Ses seviyesi:** Videoda ses -16 LUFS'a (Shorts'ta -14) normalize ediliyor (ffmpeg `loudnorm`).
