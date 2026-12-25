import sys
sys.path.insert(0,"/tmp/claude-0/s/566395361896/scratchpad/kroniknane_wt/araclar")
from kurgu import font
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
def tonla(im):
    im=ImageEnhance.Color(im).enhance(0.75); im=ImageEnhance.Contrast(im).enhance(1.15)
    r,g,b=im.split(); b=b.point(lambda v:min(255,int(v*1.08+4))); return Image.merge("RGB",(r,g,b))
def yazi(d,xy,t,f,renk,anchor="la",sw=10):
    d.text(xy,t,font=f,fill=renk,anchor=anchor,stroke_width=sw,stroke_fill=(10,6,14))
# yatay 1280x720
im=tonla(Image.open("f35_1.0.png").convert("RGB").resize((1280,720))).convert("RGBA")
g=Image.new("L",(1280,720),0); d=ImageDraw.Draw(g)
for y in range(420,720): d.line([(0,y),(1280,y)],fill=int(215*((y-420)/300)**0.9))
im.alpha_composite(Image.merge("RGBA",[Image.new("L",(1280,720),6)]*3+[g]))
v=Image.new("L",(1280,720),0); ImageDraw.Draw(v).ellipse((-250,-200,1530,920),fill=255); v=v.filter(ImageFilter.GaussianBlur(120))
im=Image.composite(im,Image.new("RGBA",(1280,720),(3,3,8,255)),v)
d=ImageDraw.Draw(im)
yazi(d,(50,600),"FUTBOL YASAKTI!",font(120),(255,206,70),"ls",12)
yazi(d,(56,670),"İLK TÜRK TAKIMI · 1901",font(56),(255,255,255),"ls",8)
im.convert("RGB").save(sys.argv[1])
# dikey 1080x1920
b=tonla(Image.open("f35_2.5.png").convert("RGB"))
h=1920; w=int(b.width*h/b.height); b=b.resize((w,h)); x0=int(w*0.52-540); b=b.crop((x0,0,x0+1080,1920)).convert("RGBA")
g=Image.new("L",(1080,1920),0); d=ImageDraw.Draw(g)
for y in range(1000,1920): d.line([(0,y),(1080,y)],fill=int(225*min(1,(y-1000)/350)))
b.alpha_composite(Image.merge("RGBA",[Image.new("L",(1080,1920),6)]*3+[g]))
d=ImageDraw.Draw(b)
for i,s in enumerate(["TÜRKLERİN","FUTBOL","OYNAMASI","YASAKTI!"]):
    yazi(d,(540,1180+i*135),s,font(132),(255,206,70) if i==3 else (255,255,255),"mm",12)
d.rounded_rectangle((300,1700,780,1790),40,fill=(20,15,30,230),outline=(255,200,60),width=4)
d.text((540,1745),"KRONİKNÂME",font=font(54),fill=(255,200,60),anchor="mm")
b.convert("RGB").save(sys.argv[2])
