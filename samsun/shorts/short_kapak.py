import sys
sys.path.insert(0,"/tmp/claude-0/s/566395361896/scratchpad/kroniknane_wt/araclar")
from kurgu import font
from PIL import Image, ImageDraw, ImageEnhance
def tonla(im):
    im=ImageEnhance.Color(im).enhance(0.75); im=ImageEnhance.Contrast(im).enhance(1.15)
    r,g,b=im.split(); b=b.point(lambda v:min(255,int(v*1.08+4))); return Image.merge("RGB",(r,g,b))
def yazi(d,xy,t,f,renk):
    d.text(xy,t,font=f,fill=renk,anchor="mm",stroke_width=12,stroke_fill=(10,6,14))
b=tonla(Image.open(sys.argv[1]).convert("RGB"))
h=1920; w=int(b.width*h/b.height); b=b.resize((w,h)); x0=max(0,min(w-1080,int(w*float(sys.argv[3])-540))); b=b.crop((x0,0,x0+1080,1920)).convert("RGBA")
g=Image.new("L",(1080,1920),0); d=ImageDraw.Draw(g)
for y in range(1000,1920): d.line([(0,y),(1080,y)],fill=int(225*min(1,(y-1000)/350)))
b.alpha_composite(Image.merge("RGBA",[Image.new("L",(1080,1920),6)]*3+[g]))
d=ImageDraw.Draw(b)
for i,s in enumerate(["İŞGAL","ALTINDA","GİZLİ","YOLCULUK!"]):
    yazi(d,(540,1180+i*135),s,font(132),(255,206,70) if i>=2 else (255,255,255))
d.rounded_rectangle((300,1700,780,1790),40,fill=(20,15,30,230),outline=(255,200,60),width=4)
d.text((540,1745),"KRONİKNÂME",font=font(54),fill=(255,200,60),anchor="mm")
b.convert("RGB").save(sys.argv[2])
