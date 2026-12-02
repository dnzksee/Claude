"""Kroniknâme Shorts (1080x1920, ≤30 sn): dikey kırpılmış klipler + Türkçe anlatım cümleleri + kanca yazısı.
python3 short.py <ayar.py> <klip_klasoru> <ses_klasoru> <cikti.mp4>
ayar.py:  KANCA = "SOMUT OLAYI SÖYLEYEN KANCA!"   (ilk 2.5 sn, ilk kare en hareketli sahne olmalı)
          PARCALAR = [(cümle_no, klip_dosyası, başlangıç_sn, x_merkez 0..1), ...]
          BUYUK = {cümle_no: "BÜYÜK YAZI"}   (kanca kaybolduktan sonra o cümlede gösterilir)
"""
import importlib.util, os, subprocess, sys, tempfile
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kurgu import yazi, ALTIN, BEYAZ, bantsiz, yumusat

W, H, FPS, X, BOSLUK = 1080, 1920, 24, 8 / 24, 0.3


def main(ayar, KD, SD, cikti):
    spec = importlib.util.spec_from_file_location("a", ayar); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
    tmp = tempfile.mkdtemp(prefix="short_", dir=os.path.dirname(os.path.abspath(cikti)))
    segs, t = [], 0.0
    for i, (k, f, b, cx, *ek) in enumerate(A.PARCALAR):
        vo = sf.info(f"{SD}/{k:02d}.wav").duration
        L = (0.25 if i == 0 else 0.0) + vo + BOSLUK
        segs.append(dict(k=k, f=os.path.join(KD, f), b=b, cx=cx, L=L, t=t, ses=(ek[0] if ek else 1.0))); t += L
    T = t + 0.6
    segs[-1]["L"] += 0.6
    if T > 30.5:
        print(f"UYARI: short {T:.1f} sn (30'u geçiyor)")
    dosyalar = []
    for i, s in enumerate(segs):
        d = s["L"] + X
        s["b"], oran = bantsiz(s["f"], s["b"], d, 1.0)
        kr = "" if oran >= 0.995 else f"crop=iw:ih*{oran:.4f}:0:(ih-ih*{oran:.4f})/2,"
        cw = int(1920 * 9 / 16 * 1080 / 1080)  # 1080 yükseklikte 607 genişlik → 1920 yüksekliğe ölçek
        vf = (f"{kr}scale=-2:1920:flags=lanczos,crop=1080:1920:'max(0,min(iw-1080,{s['cx']:.3f}*iw-540))':0,fps={FPS},"
              f"tpad=stop_mode=clone:stop_duration=5,trim=duration={d:.4f},setpts=PTS-STARTPTS,format=yuv420p")
        o = f"{tmp}/p{i}.mov"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['b']:.3f}", "-i", s["f"], "-vf", vf,
                        "-af", f"volume={0.22 * s['ses']:.3f},aresample=48000,apad,atrim=duration={d:.4f},volume=0:enable='lt(t,0.4)',afade=t=in:st=0.4:d=0.5,afade=t=out:st={d - 0.8:.4f}:d=0.45", "-ac", "2",
                        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", "-t", f"{d:.4f}", o], check=True)
        dosyalar.append(o)
    inp, fc, v, a = [], [], "[0:v]", "[0:a]"
    for f in dosyalar:
        inp += ["-i", f]
    for i in range(1, len(segs)):
        fc.append(f"{v}[{i}:v]xfade=transition=fade:duration={X:.4f}:offset={segs[i]['t']:.4f}[v{i}]")
        fc.append(f"{a}[{i}:a]acrossfade=d={X:.4f}[a{i}]"); v, a = f"[v{i}]", f"[a{i}]"
    ov = []

    def pngyaz(ad, satirlar, y0, boy, renk):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for j, s_ in enumerate(satirlar):
            yazi(im, s_, W / 2, y0 + j * boy * 1.05, boy, renk if j % 2 == 0 else BEYAZ, 1000)
        p = f"{tmp}/{ad}.png"; im.save(p); return p
    kel = A.KANCA.split(); satir, cur = [], ""
    for w_ in kel:
        if len(cur + " " + w_) > 14 and cur:
            satir.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    satir.append(cur)
    # Kanca = Short'un kapağı: ilk kare raflarda/TV'de küçük resim olarak görünür. Yazı ortadaki güvenli alanda
    # (TV rafı üstten-alttan kırpıyor), arkasında yumuşak koyu bant.
    kim = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bant = Image.new("L", (1, H), 0)
    boy = 132; yuk = len(satir) * boy * 1.08; ky = getattr(A, "KANCA_Y", 1300); y0 = ky - yuk / 2
    for y in range(H):
        u = abs(y - ky) / (yuk / 2 + 160); bant.putpixel((0, y), int(150 * max(0.0, 1 - u ** 3)))
    kim.alpha_composite(Image.merge("RGBA", [Image.new("L", (W, H), c) for c in (8, 6, 18)] + [bant.resize((W, H))]))
    for j, s_ in enumerate(satir):
        yazi(kim, s_, W / 2, y0 + boy * 0.54 + j * boy * 1.08, boy, ALTIN if j % 2 == 0 else BEYAZ, 1000)
    kp = f"{tmp}/kanca.png"; kim.save(kp)
    ov.append((kp, 0.0, 2.5))
    for s in segs:
        if s["k"] in A.BUYUK:
            a0 = max(2.6, s["t"] + 0.2)
            ov.append((pngyaz(f"b{s['k']}", A.BUYUK[s["k"]].split("\n"), 1450, 110, ALTIN), a0, s["t"] + s["L"]))
    j = len(dosyalar)
    for n, (p, a_, b_) in enumerate(ov):
        inp += ["-loop", "1", "-t", f"{T:.3f}", "-i", p]
        fi = f"[{j + n}:v]format=rgba" + ("" if a_ == 0 else f",fade=in:st={a_:.3f}:d=0.25:alpha=1") + f",fade=out:st={b_ - 0.25:.3f}:d=0.25:alpha=1[o{n}]"
        fc.append(fi); fc.append(f"{v}[o{n}]overlay=enable='between(t,{a_:.3f},{b_:.3f})'[w{n}]"); v = f"[w{n}]"
    gorsel = f"{tmp}/g.mov"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", v, "-map", a,
                    "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-c:a", "pcm_s16le", "-t", f"{T:.3f}", gorsel], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", gorsel, "-vn", "-ac", "2", "-ar", "48000", f"{tmp}/o.wav"], check=True)
    ort, sr = sf.read(f"{tmp}/o.wav", dtype="float32"); ses = np.zeros(len(ort), np.float32)
    for i, s in enumerate(segs):
        y, ysr = sf.read(f"{SD}/{s['k']:02d}.wav", dtype="float32")
        y = yumusat(np.interp(np.arange(0, len(y), ysr / sr), np.arange(len(y)), y).astype(np.float32), sr)
        st = int((s["t"] + (0.25 if i == 0 else 0)) * sr); y = y[:max(0, len(ses) - st)]; ses[st:st + len(y)] += y
    ses *= 0.25 / max(1e-6, np.sqrt(np.mean(ses[np.abs(ses) > 0.02] ** 2)))
    zarf = np.convolve((np.abs(ses) > 0.01).astype(np.float32), np.ones(int(0.3 * sr)) / int(0.3 * sr), "same")
    sf.write(f"{tmp}/m.wav", ort * (1 - 0.45 * np.clip(zarf, 0, 1))[:, None] + ses[:, None], sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", gorsel, "-i", f"{tmp}/m.wav", "-map", "0:v", "-map", "1:a",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", cikti], check=True)
    print("bitti", cikti, f"{T:.1f} sn")


if __name__ == "__main__":
    main(*sys.argv[1:5])
