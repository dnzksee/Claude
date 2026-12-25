import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
W,H=2560,1440
k=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
X=lambda x:1280+(x-1280)*k
Y=lambda y:720+(y-720)*k
F=lambda n:int(n*k)
def tonla(im,sat=0.55,parl=0.62):
    im=ImageEnhance.Color(im).enhance(sat); im=ImageEnhance.Brightness(im).enhance(parl)
    r,g,b=im.split(); b=b.point(lambda v:min(255,int(v*1.12+6))); r=r.point(lambda v:int(v*0.9))
    return Image.merge("RGB",(r,g,b))
def yap(arka,out):
    im=tonla(Image.open(arka).convert("RGB").resize((W,H),Image.LANCZOS))
    im=im.convert("RGBA")
    # orta bant + vinyet
    m=Image.new("L",(W,H),0); d=ImageDraw.Draw(m)
    for y in range(H):
        a=max(0,1-abs(y-725)/(360*max(k,0.8))); d.line([(0,y),(W,y)],fill=int(235*a**0.7))
    im.alpha_composite(Image.merge("RGBA",[Image.new("L",(W,H),8)]*3+[m]))
    v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse((-500,-420,W+500,H+420),fill=255); v=v.filter(ImageFilter.GaussianBlur(260))
    im=Image.composite(im,Image.new("RGBA",(W,H),(4,4,10,255)),v)
    d=ImageDraw.Draw(im)
    AL=(222,176,82); AL2=(255,222,150)
    # ince altın çizgiler (güvenli alan içinde)
    for y in (Y(540),Y(915)):
        d.line([(X(560),y),(X(1130),y)],fill=AL+(230,),width=3); d.line([(X(1430),y),(X(2000),y)],fill=AL+(230,),width=3)
        cx=1280; d.polygon([(cx,y-14),(cx+14,y),(cx,y+14),(cx-14,y)],fill=AL+(255,))
        for s in (-1,1): d.polygon([(cx+s*150*k,y-8),(cx+s*150*k+8,y),(cx+s*150*k,y+8),(cx+s*150*k-8,y)],fill=AL+(255,))
    f=ImageFont.truetype("/usr/share/fonts/truetype/ebgaramond/EBGaramond12-Regular.ttf",F(190))
    t="KRONİKNÂME"; aralik=26*k
    ws=[d.textlength(c,font=f) for c in t]; tw=sum(ws)+aralik*(len(t)-1)
    # parıltı
    gl=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(gl); x=(W-tw)/2
    for c,w in zip(t,ws): g.text((x,Y(735)),c,font=f,fill=(255,170,60,200),anchor="lm"); x+=w+aralik
    im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(22)))
    d=ImageDraw.Draw(im); x=(W-tw)/2
    for c,w in zip(t,ws):
        d.text((x+6,Y(735)+6),c,font=f,fill=(0,0,0,220),anchor="lm",stroke_width=4,stroke_fill=(0,0,0,220)); d.text((x,Y(735)),c,font=f,fill=AL2,anchor="lm",stroke_width=4,stroke_fill=AL2); x+=w+aralik
    f2=ImageFont.truetype("/usr/share/fonts/truetype/ebgaramond/EBGaramond12-Italic.ttf",F(64))
    d.text((W/2,Y(598)),"tarihin karanlıkta kalan hikâyeleri",font=f2,fill=(225,225,235),anchor="mm")
    f3=ImageFont.truetype("/usr/share/fonts/truetype/ebgaramond/EBGaramond12-Regular.ttf",F(44))
    d.text((W/2,Y(862)),"GİZEMLER  ·  KAYIP MEDENİYETLER  ·  UNUTULMUŞ OLAYLAR",font=f3,fill=AL,anchor="mm",stroke_width=1,stroke_fill=AL)
    im.convert("RGB").save(out)
yap(sys.argv[1],sys.argv[2])
