"""Samsun kapağı: sol Paşa yakın plan (gece güverte), sağ sisli gecede Bandırma. Sağ alt köşe boş."""
import sys
sys.path.insert(0, "/tmp/claude-0/s/566395361896/scratchpad/kroniknane_wt/araclar")
from kurgu import font
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
D = sys.argv[1]
def tonla(im, c=0.8):
    im = ImageEnhance.Color(im).enhance(c); return ImageEnhance.Contrast(im).enhance(1.12)
def yazi(d, xy, t, f, renk, anchor, sw=11):
    d.text(xy, t, font=f, fill=renk, anchor=anchor, stroke_width=sw, stroke_fill=(8, 6, 14))
W, H = 1280, 720
bg = tonla(Image.open(f"{D}/w1.png").convert("RGB").resize((W, H))).convert("RGBA")
p = tonla(Image.open(f"{D}/o6.png").convert("RGB")).resize((W, H)).crop((250, 0, 1000, 720)).convert("RGBA")
m = Image.new("L", (750, 720), 255); dm = ImageDraw.Draw(m)
for x in range(620, 750): dm.line([(x, 0), (x, 720)], fill=int(255 * (750 - x) / 130))
bg.paste(p, (0, 0), m)
v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse((-300, -250, W + 300, H + 250), fill=255); v = v.filter(ImageFilter.GaussianBlur(110))
bg = Image.composite(bg, Image.new("RGBA", (W, H), (3, 4, 10, 255)), v)
g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
for y in range(0, 300): dg.line([(560, y), (W, y)], fill=(0, 0, 0, int(150 * (1 - y / 300))))
bg.alpha_composite(g)
d = ImageDraw.Draw(bg)
yazi(d, (1240, 40), "GİZLİCE", font(112), (255, 255, 255), "ra")
yazi(d, (1240, 150), "YOLA ÇIKTI!", font(112), (255, 206, 70), "ra")
yazi(d, (1240, 270), "BANDIRMA · 19 MAYIS 1919", font(44), (255, 255, 255), "ra", 7)
bg.convert("RGB").save(sys.argv[2])
