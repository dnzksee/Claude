"""Kroniknâme uzun video kurgusu (1920x1080, 24 fps, 10 karelik geçişler).
python3 kurgu.py <konu_klasoru> <klip_klasoru> <ses_klasoru> <cikti.mp4> [--plan]

Konu klasöründe: dil_kaynak/tr.py (metin), cumle_klip.json (cümle → [klip dosyaları]), kurgu_ayar.py:
  KANCA_KLIP = [(cümle_anahtarı veya dosya, başlangıç_sn, pay)]   kanca görüntüleri (pay = süre oranı)
  KANCA_YAZI = ["ÜST YAZI 1", "ÜST YAZI 2"]
  BASLIK = ("BAŞLIK", "ALT SATIR"), BASLIK_KLIP = (dosya, başlangıç_sn)
  BOLUMLER = {cümle_no: "Bölüm adı"}
  KARTLAR = {cümle_no: dict(ust=..., buyuk=..., alt=..., klip=(dosya, başlangıç_sn))}   bilgi kartı (≤4.5 sn ekranda)
  KAPANIS_KLIP = (dosya, başlangıç_sn), KES = {cümle: (başlangıç, en_fazla_süre)}, SECIM = {cümle: sürüm_indeksi}
  YAVAS = {cümle: en_fazla_yavaşlatma}, SESSIZ = {cümle,...} (klip sesi kapalı), ABONE_SN = 90
Kurallar: L = max(min(5, süre*1.35), 0.25 + ses + 1.3); kartlar 4 sn taban; donma (bekleme > 0.3 sn) raporlanır.
"""
import importlib.util, json, os, subprocess, sys, tempfile
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 24
X = 10 / FPS                    # geçiş süresi
LEAD = 0.25
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontlar", "Baloo2.ttf")
ALTIN, BEYAZ, MERCAN, MUREKKEP = (255, 200, 60), (255, 255, 255), (255, 122, 94), (25, 18, 30)


def font(boy, agirlik=b"ExtraBold"):
    f = ImageFont.truetype(FONT, boy); f.set_variation_by_name(agirlik); return f


def yazi(im, metin, cx, cy, boy, renk=BEYAZ, max_w=1700, golge=True, kontur=True):
    while True:
        f = font(boy); x0, y0, x1, y1 = ImageDraw.Draw(im).textbbox((0, 0), metin, font=f)
        if x1 - x0 <= max_w or boy < 30:
            break
        boy -= 4
    x, y = cx - (x1 - x0) / 2 - x0, cy - (y1 - y0) / 2 - y0
    st = max(4, boy // 10) if kontur else 0
    if golge:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).text((x + boy * .05, y + boy * .07), metin, font=f, fill=(0, 0, 0, 170), stroke_width=st, stroke_fill=(0, 0, 0, 170))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(boy * .05)))
    ImageDraw.Draw(im).text((x, y), metin, font=f, fill=renk, stroke_width=st, stroke_fill=MUREKKEP)


def artik_kes(y, sr, pencere=0.25):
    """Baştaki/sondaki komşu cümle artığını keser: ilk/son 250 ms içinde sessizliğe inen bir çukur varsa oradan."""
    f = int(0.01 * sr); n = int(pencere * sr) // f
    tepe = lambda i: float(np.abs(y[i * f:(i + 1) * f]).max()) if (i + 1) * f <= len(y) else 0.0
    bas = [tepe(i) for i in range(n)]
    if bas and bas[0] > 0.15:
        for i in range(1, n):
            if bas[i] < 0.03 and max(bas[i:] or [0]) > 0.1:
                y = y[i * f:]; break
    # Sonda: TTS bölüm sonuna kısa (~0.2-0.4 sn), tavana vuran (≈1.0) bir patlama ekliyor. Gerçek konuşma ~0.7'yi
    # geçmez. Son 600 ms'de ilk ≥0.95'lik pencereyi bul; sonrası 0.45 sn'den kısaysa ondan önceki sessizlikten kes.
    m = len(y) // f; bas0 = max(0, m - 60)
    son = [tepe(i) for i in range(bas0, m)]
    kes = None
    for j, v in enumerate(son):
        if v >= 0.95 and (len(son) - j) * f <= 0.45 * sr:
            k = j
            while k > 0 and son[k - 1] >= 0.05:
                k -= 1
            kes = (bas0 + k) * f
            break
    if kes:
        y = y[:kes]
    return y


def yumusat(y, sr, gir=0.025, cik=0.06):
    """Cümle parçalarının başında/sonunda çıt sesi olmasın diye artığı kes + kısa fade."""
    y = artik_kes(y.copy(), sr); a, b = min(len(y), int(gir * sr)), min(len(y), int(cik * sr))
    if a: y[:a] *= np.linspace(0, 1, a) ** 2
    if b: y[-b:] *= np.linspace(1, 0, b) ** 2
    return y


def png(yol, ciz):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ciz(im); im.save(yol); return yol


def kart_png(yol, ust, buyuk, alt):
    def ciz(im):
        p = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
        d.rounded_rectangle((300, 250, 1620, 830), 48, fill=(250, 238, 210, 238), outline=MUREKKEP, width=10)
        d.rounded_rectangle((330, 280, 1590, 800), 34, outline=(190, 140, 60, 255), width=4)
        im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 90))); im.alpha_composite(p)
        if ust: yazi(im, ust, W / 2, 355, 78, MUREKKEP, 1150, golge=False, kontur=False)
        yazi(im, buyuk, W / 2, 530, 170, ALTIN, 1180)
        if alt: yazi(im, alt, W / 2, 712, 68, (95, 50, 25), 1150, golge=False, kontur=False)
    return png(yol, ciz)


def sure(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


_bant = {}


def bant(f):
    """Klibin 4 fps'de algılanan görüntü yüksekliği listesi (Veo bazen siyah bantla açılıyor)."""
    if f not in _bant:
        import re
        r = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-vf", "fps=4,cropdetect=24:1:0", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        hs = [int(h) for _, h, _, _ in re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r)]
        ih = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=height", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)
        _bant[f] = ([min(ih, h) for h in hs] or [ih], ih)
    return _bant[f]


def bantsiz(f, b, kaynak_sure, mx=1.5):
    """Başlangıcı bantların açıldığı ana kaydırır; yer yoksa kullanılan aralıktaki bantları kırpar. → (b, kirp_oran)"""
    hs, ih = bant(f)
    acik = next((i for i, h in enumerate(hs) if h >= ih - 4), len(hs)) / 4
    if b >= acik:
        return b, 1.0
    if sure(f) - (acik + 0.05) >= kaynak_sure / mx:
        return acik + 0.05, 1.0
    a, z = int(b * 4), int((b + kaynak_sure) * 4) + 1
    return b, min(hs[a:z] or [ih]) / ih


def yukle(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def plan(P, KD, SD):
    E, A = yukle(f"{P}/dil_kaynak/tr.py", "tr"), yukle(f"{P}/kurgu_ayar.py", "ayar")
    eslesme = json.load(open(f"{P}/cumle_klip.json"))
    klip = lambda ad: os.path.join(KD, ad)
    vo = {k: sf.info(f"{SD}/{k:02d}.wav").duration for k in range(len(E.CUMLE) + 1)}
    segs, bilgi = [], []        # seg: dict(dosya, bas, L, hiz, ses, cumle, katman)
    # kanca
    Lk = LEAD + vo[0] + 0.7
    toplam_pay = sum(p for _, _, p in A.KANCA_KLIP)
    for i, (a, b, p) in enumerate(A.KANCA_KLIP):
        f = klip(eslesme[str(a)][0]) if isinstance(a, int) else klip(a)
        Lp = Lk * p / toplam_pay; b, oran = bantsiz(f, b, Lp + X)
        segs.append(dict(dosya=f, bas=b, L=Lp, hiz=1.0, oran=oran, ses=0.0 if a in A.SESSIZ else 1, cumle=0 if i == 0 else None))
    fb = klip(A.BASLIK_KLIP[0]); bb, ob = bantsiz(fb, A.BASLIK_KLIP[1], 3.0 + X)
    segs.append(dict(dosya=fb, bas=bb, L=3.0, hiz=1.0, oran=ob, ses=1, cumle=None, baslik=True))
    n = len(E.CUMLE)
    for k in range(1, n + 1):
        L0 = LEAD + vo[k] + 1.3
        if k in A.KARTLAR:
            f, b = A.KARTLAR[k]["klip"]; f = klip(f); L = max(4.0, L0); dmax = sure(f) - b
        elif k == n:
            f, b = A.KAPANIS_KLIP; f = klip(f); L = max(4.0, LEAD + vo[k] + 2.5); dmax = sure(f) - b
        else:
            f = klip(eslesme[str(k)][A.SECIM.get(k, 0)])
            b, dmax = A.KES.get(k, (0.0, None)); dmax = dmax or (sure(f) - b)
            L = max(min(5, dmax * min(1.35, A.YAVAS.get(k, getattr(A, "YAVAS_MAX", 1.5))) - X), L0)
        mx = A.YAVAS.get(k, getattr(A, "YAVAS_MAX", 1.5))
        parcalar = [(f, b, dmax)] + [(klip(ef), eb, ed if ed else sure(klip(ef)) - eb) for ef, eb, ed in getattr(A, "EK", {}).get(k, [])]
        D = sum(p[2] for p in parcalar); kalan = L
        for j, (f, b, dmax) in enumerate(parcalar):
            Lj = kalan if j == len(parcalar) - 1 else round(L * dmax / D, 3); kalan -= Lj
            b2, oran = bantsiz(f, b, min(dmax, Lj + X), mx)
            if b2 != b:
                dmax -= (b2 - b); b = b2
            hiz = min(max(1.0, (Lj + X) / dmax), mx)
            bekle = (Lj + X) - dmax * hiz
            if bekle > 0.3:
                bilgi.append(f"⚠ DONMA cümle {k}: {bekle:.1f} sn bekleme (klip {dmax:.1f} sn, yavaşlatma {hiz:.2f})")
            ilk = j == 0
            segs.append(dict(dosya=f, bas=b, L=Lj, hiz=hiz, oran=oran, ses=0.0 if k in A.SESSIZ else 1, cumle=k if ilk else None,
                             kart=A.KARTLAR.get(k) if ilk else None, kapanis=(k == n) if ilk else False, ek=not ilk))
    t = 0.0
    for s in segs:
        s["t"] = t; t += s["L"]
    return E, A, segs, bilgi, vo, t + X


def render(P, KD, SD, cikti):
    E, A, segs, bilgi, vo, T = plan(P, KD, SD)
    print("\n".join(bilgi) or "donma yok"); print(f"süre {T:.1f} sn, {len(segs)} parça", flush=True)
    tmp = os.environ.get("KURGU_TMP") or tempfile.mkdtemp(prefix="kurgu_", dir=os.path.dirname(os.path.abspath(cikti)))
    # 1) parçalar
    import concurrent.futures as cf

    def parca(i):
        s = segs[i]; o = f"{tmp}/p{i:03d}.mp4"; d = s["L"] + X
        if os.path.exists(o[:-4] + ".mov") and os.path.getsize(o[:-4] + ".mov") > 0 and os.environ.get("KURGU_TMP"):
            return o[:-4] + ".mov"
        kr = "" if s.get("oran", 1) >= 0.995 else f"crop=iw:ih*{s['oran']:.4f}:0:(ih-ih*{s['oran']:.4f})/2,"
        vf = (f"{kr}setpts=PTS*{s['hiz']:.4f},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=5,"
              f"trim=duration={d:.4f},setpts=PTS-STARTPTS,format=yuv420p")
        af = (f"volume={0.28 * s['ses']:.3f},aresample=48000,apad,atrim=duration={d:.4f},asetpts=PTS-STARTPTS,"
              f"volume=0:enable='lt(t,0.5)',"
              f"afade=t=in:st=0.5:d=0.6,afade=t=out:st={d - 0.9:.4f}:d=0.5")   # geçişlerde klip sesi yok
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['bas']:.3f}", "-i", s["dosya"], "-vf", vf, "-af", af,
                        "-ac", "2", "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", "-t", f"{d:.4f}", o[:-4] + ".mov"], check=True)
        return o[:-4] + ".mov"
    with cf.ThreadPoolExecutor(4) as ex:
        dosyalar = list(ex.map(parca, range(len(segs))))
    # 2) geçişli birleştirme (bellek için 25'erli parçalar hâlinde)
    def zincir(liste, offs, out):
        inp, fc, v, a = [], [], "[0:v]", "[0:a]"
        for f in liste:
            inp += ["-i", f]
        for i in range(1, len(liste)):
            fc.append(f"{v}[{i}:v]xfade=transition=fade:duration={X:.4f}:offset={offs[i]:.4f}[v{i}]")
            fc.append(f"{a}[{i}:a]acrossfade=d={X:.4f}[a{i}]")
            v, a = f"[v{i}]", f"[a{i}]"
        if len(liste) == 1:
            fc = ["[0:v]null[vo]", "[0:a]anull[ao]"]; v, a = "[vo]", "[ao]"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", v, "-map", a,
                        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", out], check=True)
    P_ = 25; parcalar_ = []
    for c0 in range(0, len(segs), P_):
        idx = list(range(c0, min(c0 + P_, len(segs))))
        o = f"{tmp}/grup{c0:03d}.mov"
        zincir([dosyalar[i] for i in idx], [segs[i]["t"] - segs[c0]["t"] for i in idx], o); parcalar_.append((c0, o))
    taban = f"{tmp}/taban.mov"
    zincir([o for _, o in parcalar_], [segs[c0]["t"] for c0, _ in parcalar_], taban)
    # 3) üst katmanlar
    ov = []   # (png, başla, bitir)
    k0 = segs[0]["t"]
    if A.KANCA_YAZI:
        yari = LEAD + vo[0] * 0.5
        ov.append((png(f"{tmp}/k1.png", lambda im: yazi(im, A.KANCA_YAZI[0], W / 2, 170, 120, ALTIN)), 0.3, yari))
        if len(A.KANCA_YAZI) > 1:
            ov.append((png(f"{tmp}/k2.png", lambda im: yazi(im, A.KANCA_YAZI[1], W / 2, 170, 150, ALTIN)), yari, LEAD + vo[0] + 0.5))
    for s in segs:
        if s.get("baslik"):
            def c(im):
                im.alpha_composite(Image.new("RGBA", (W, H), (10, 8, 20, 120)))
                yazi(im, A.BASLIK[0], W / 2, 480, 150, ALTIN); yazi(im, A.BASLIK[1], W / 2, 640, 80, BEYAZ)
            ov.append((png(f"{tmp}/baslik.png", c), s["t"] + 0.1, s["t"] + s["L"] + X * 0.5))
        k = s.get("cumle")
        if k in A.BOLUMLER:
            def c(im, ad=A.BOLUMLER[k]):
                f = font(58); x0, y0, x1, y1 = ImageDraw.Draw(im).textbbox((0, 0), ad.upper(), font=f)
                d = ImageDraw.Draw(im); d.rounded_rectangle((70, 70, 70 + x1 - x0 + 80, 170), 24, fill=(20, 15, 30, 200), outline=ALTIN, width=4)
                d.text((110 - x0, 120 - (y1 + y0) / 2), ad.upper(), font=f, fill=ALTIN)
            ov.append((png(f"{tmp}/b{k}.png", c), s["t"] + 0.3, s["t"] + 3.0))
        if s.get("kart"):
            kr = s["kart"]
            ov.append((kart_png(f"{tmp}/kart{k}.png", kr.get("ust"), kr["buyuk"], kr.get("alt")), s["t"] + 0.15, s["t"] + min(s["L"], 4.5)))
        if s.get("kapanis"):
            def c(im, m=E.CUMLE[-1][0]):
                im.alpha_composite(Image.new("RGBA", (W, H), (10, 8, 20, 140)))
                soru = m.split("?")[0] + "?"
                kel = soru.split(); yarim = len(kel) // 2
                yazi(im, " ".join(kel[:yarim]), W / 2, 420, 96, BEYAZ); yazi(im, " ".join(kel[yarim:]), W / 2, 550, 96, ALTIN)
                yazi(im, "Yorumlarda buluşalım!", W / 2, 720, 64, MERCAN)
            ov.append((png(f"{tmp}/kapanis.png", c), s["t"] + 0.3, T))
    # abone ol
    ab = min(segs, key=lambda s: abs(s["t"] - getattr(A, "ABONE_SN", 90)) if s.get("cumle") and not s.get("kart") else 1e9)

    def c(im):
        d = ImageDraw.Draw(im); x0, y0 = W / 2 - 230, H - 230
        d.rounded_rectangle((x0, y0, x0 + 460, y0 + 120), 60, fill=(230, 30, 35, 255), outline=(255, 255, 255, 255), width=6)
        f = font(66); d.text((x0 + 120, y0 + 60), "ABONE OL", font=f, fill=BEYAZ, anchor="lm")
        d.polygon([(x0 + 55, y0 + 35), (x0 + 55, y0 + 85), (x0 + 98, y0 + 60)], fill=BEYAZ)
    ov.append((png(f"{tmp}/abone.png", c), ab["t"] + 0.5, ab["t"] + 4.0))
    inp, fc, v = ["-i", taban], [], "[0:v]"
    for i, (p, a_, b_) in enumerate(ov, 1):
        inp += ["-loop", "1", "-t", f"{T:.3f}", "-i", p]
        fc.append(f"[{i}:v]format=rgba,fade=in:st={a_:.3f}:d=0.3:alpha=1,fade=out:st={max(a_, b_ - 0.3):.3f}:d=0.3:alpha=1[o{i}]")
        fc.append(f"{v}[o{i}]overlay=enable='between(t,{a_:.3f},{b_:.3f})'[w{i}]"); v = f"[w{i}]"
    gorsel = f"{tmp}/gorsel.mov"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", v, "-map", "0:a",
                    "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "copy", "-t", f"{T:.3f}", gorsel], check=True)
    # 4) anlatım + ortam sesi
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", gorsel, "-vn", "-ac", "2", "-ar", "48000", f"{tmp}/ortam.wav"], check=True)
    ort, sr = sf.read(f"{tmp}/ortam.wav", dtype="float32")
    ses = np.zeros(len(ort), np.float32)
    zaman = []
    for s in segs:
        k = s.get("cumle")
        if k is None:
            continue
        y, ysr = sf.read(f"{SD}/{k:02d}.wav", dtype="float32")
        y = yumusat(np.interp(np.arange(0, len(y), ysr / sr), np.arange(len(y)), y).astype(np.float32), sr)
        i = int((s["t"] + LEAD) * sr); y = y[:max(0, len(ses) - i)]; ses[i:i + len(y)] += y
        zaman.append((k, s["t"] + LEAD, s["t"] + LEAD + len(y) / sr))
    ses *= 0.25 / max(1e-6, np.sqrt(np.mean(ses[np.abs(ses) > 0.02] ** 2)))
    # anlatım sırasında ortam sesini biraz kıs
    zarf = np.convolve((np.abs(ses) > 0.01).astype(np.float32), np.ones(int(0.3 * sr)) / int(0.3 * sr), "same")
    ort = ort * (1 - 0.45 * np.clip(zarf, 0, 1))[:, None]
    mix = ort + ses[:, None]
    sf.write(f"{tmp}/mix.wav", mix, sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", gorsel, "-i", f"{tmp}/mix.wav", "-map", "0:v", "-map", "1:a",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", cikti], check=True)
    # altyazı + zaman çizelgesi
    zs = lambda t: f"{int(t // 3600):02d}:{int(t // 60 % 60):02d}:{int(t % 60):02d},{int(t * 1000 % 1000):03d}"
    metin = [E.KANCA[0]] + [s for s, _ in E.CUMLE]
    srt = [f"{i}\n{zs(a)} --> {zs(b)}\n{metin[k]}\n" for i, (k, a, b) in enumerate(zaman, 1)]
    open(os.path.join(os.path.dirname(cikti), "altyazi.srt"), "w").write("\n".join(f"{i + 1}\n" + s.split("\n", 1)[1] for i, s in enumerate(srt)))
    json.dump([dict(cumle=s.get("cumle"), t=round(s["t"], 3), L=round(s["L"], 3), dosya=os.path.basename(s["dosya"]), bas=s["bas"], hiz=round(s["hiz"], 3)) for s in segs],
              open(os.path.join(os.path.dirname(cikti), "zaman.json"), "w"), indent=0)
    print("bitti", cikti, f"{T:.1f} sn")


if __name__ == "__main__":
    P, KD, SD, out = sys.argv[1:5]
    if "--plan" in sys.argv:
        E, A, segs, bilgi, vo, T = plan(P, KD, SD)
        for s in segs:
            print(f"{s['t']:7.2f}  L={s['L']:.2f}  cümle={s.get('cumle')}  {os.path.basename(s['dosya'])[23:31]} @{s['bas']:.2f} x{s['hiz']:.2f} kırp={s.get('oran', 1):.2f}")
        print("\n".join(bilgi)); print(f"toplam {T:.1f} sn")
    else:
        render(P, KD, SD, out)
