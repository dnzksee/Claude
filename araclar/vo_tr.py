"""Türkçe anlatım (Gemini TTS, ses Kore, heyecanlı belgesel tonu; hız değiştirilmez).
python3 vo_tr.py <kaynak tr.py> <cikti_klasoru>
Bölüm bölüm okur (tr.py GRUPLAR; kanca grup 0'a eklenir), Whisper ile cümlelere böler, Gemini ile yazıya döküp
kontrol eder, sorunluları (benzerlik < 0.85) tek başına yeniden okutur. Var olan cümleleri yeniden okumaz.
Çıktı: <cikti>/NN.wav (00 = kanca, son = kapanış), kontrol.json"""
import importlib.util, json, os, sys
import soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dublaj as D

STIL = "Çok heyecanlı, enerjik ve şaşkınlık dolu bir belgesel anlatıcısı gibi oku:\n"


def tts_tr(metin, _diladi=None):
    D._sayac()
    body = {"contents": [{"parts": [{"text": STIL + metin}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Kore"}}}}}
    d = D._post(D.TTS, body, aralik=6.5)
    for p in d["candidates"][0]["content"]["parts"]:
        if "inlineData" in p:
            return D.np.frombuffer(D.base64.b64decode(p["inlineData"]["data"]), dtype="<i2").astype(D.np.float32) / 32768
    raise RuntimeError("TTS yanıtında ses yok")


def main(kaynak, out):
    spec = importlib.util.spec_from_file_location("tr", kaynak); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
    metin = [E.KANCA[0]] + [s for s, _ in E.CUMLE]
    os.makedirs(out, exist_ok=True)
    yol = lambda k: f"{out}/{k:02d}.wav"
    kes = [0] + [g + 1 for g in E.GRUPLAR[1:]] + [len(metin)]
    for g in range(len(kes) - 1):
        ks = list(range(kes[g], kes[g + 1]))
        if all(os.path.exists(yol(k)) for k in ks):
            continue
        for deneme in range(3):
            x = tts_tr("\n\n".join(metin[k] for k in ks)); sf.write(f"{out}/ham{g}.wav", x, D.SR)
            try:
                parcalar = D.bol(x, [metin[k] for k in ks], "tr"); break
            except ValueError as e:
                print(f"  grup {g}: bölme başarısız ({e})", flush=True)
        else:
            continue
        for k, p in zip(ks, parcalar):
            sf.write(yol(k), p, D.SR)
        print(f"grup {g} tamam", flush=True)
    kf = f"{out}/kontrol.json"
    kv = json.load(open(kf)) if os.path.exists(kf) else {}
    for k in range(len(metin)):
        if os.path.exists(yol(k)) and kv.get(str(k), [0])[0] < D.ESIK:
            d = D.dokum(sf.read(yol(k), dtype="float32")[0], "Turkish"); kv[str(k)] = [round(D.benz(metin[k], d), 3), d]
    json.dump(kv, open(kf, "w"), ensure_ascii=False, indent=1)
    kotu = [k for k in range(len(metin)) if kv.get(str(k), [0])[0] < D.ESIK]
    print("sorunlu:", kotu, flush=True)
    for k in kotu[:12]:
        en = (kv.get(str(k), [0, ""])[0], None, kv.get(str(k), [0, ""]))
        for deneme in range(2):
            try:
                y = D.bol(tts_tr(metin[k]), [metin[k]], "tr")[0]
            except ValueError:
                continue
            d = D.dokum(y, "Turkish"); r = D.benz(metin[k], d)
            if r > en[0]:
                en = (r, y, [round(r, 3), d])
            if r >= 0.92:
                break
        if en[1] is not None:
            sf.write(yol(k), en[1], D.SR); kv[str(k)] = en[2]
        print(f"  {k}: {kv[str(k)][0]} | {kv[str(k)][1][:60]}", flush=True)
    json.dump(kv, open(kf, "w"), ensure_ascii=False, indent=1)
    print("sonuç sorunlu:", [k for k in range(len(metin)) if kv.get(str(k), [0])[0] < D.ESIK], flush=True)


if __name__ == "__main__":
    try:
        main(*sys.argv[1:3])
    except D.KotaBitti as e:
        print("KOTA:", e); sys.exit(3)
