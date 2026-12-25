import sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=1600; W=800  # 2x çizip küçült
AL=(222,176,82); AL2=(255,224,155)
random.seed(7)
im=Image.new("RGB",(S,S),(6,6,14)); px=im.load()
# radyal gece mavisi
for y in range(S):
    for x in range(0,S,2):
        r=math.hypot(x-S*0.5,y-S*0.42)/(S*0.75); k=max(0,1-r)
        c=(int(8+30*k),int(10+34*k),int(22+60*k)); px[x,y]=c; px[min(S-1,x+1),y]=c
im=im.convert("RGBA"); d=ImageDraw.Draw(im)
# yıldızlar
for _ in range(140):
    x,y=random.randrange(S),random.randrange(int(S*0.75)); a=random.randint(60,200); s=random.choice((2,2,3,4))
    d.ellipse((x,y,x+s,y+s),fill=(230,230,255,a))
# hilal ay + parıltı
ay=Image.new("RGBA",(S,S),(0,0,0,0)); g=ImageDraw.Draw(ay)
cx,cy,R=1080,520,330
g.ellipse((cx-R,cy-R,cx+R,cy+R),fill=(255,236,190,255)); g.ellipse((cx-R+150,cy-R-60,cx+R+150,cy+R-60),fill=(0,0,0,0))
glow=ay.filter(ImageFilter.GaussianBlur(60))
im.alpha_composite(glow); im.alpha_composite(glow); im.alpha_composite(ay)
# gotik siluet: sivri kemerli kule ve kırık çit (alt)
sil=Image.new("RGBA",(S,S),(0,0,0,0)); g=ImageDraw.Draw(sil); K=(3,3,8,255)
g.rectangle((0,1330,S,S),fill=K)
for x0,w,h in ((140,170,520),(1290,150,430)):
    g.rectangle((x0,1330-h,x0+w,1330),fill=K); g.polygon([(x0-10,1330-h),(x0+w/2,1330-h-230),(x0+w+10,1330-h)],fill=K)
for x in range(0,S,70): g.polygon([(x,1340),(x+12,1250-((x*37)%60)),(x+24,1340)],fill=K)
# sis
sis=Image.new("RGBA",(S,S),(0,0,0,0)); g2=ImageDraw.Draw(sis)
for i in range(9): y=1180+i*28; g2.ellipse((-200+i*90,y,900+i*120,y+140),fill=(150,160,190,22))
im.alpha_composite(sil); im.alpha_composite(sis.filter(ImageFilter.GaussianBlur(30)))
# büyük altın K
f=ImageFont.truetype("/usr/share/fonts/truetype/ebgaramond/EBGaramond12-Regular.ttf",1050)
p=Image.new("RGBA",(S,S),(0,0,0,0)); ImageDraw.Draw(p).text((S/2,S*0.53),"K",font=f,fill=(255,160,50,230),anchor="mm")
im.alpha_composite(p.filter(ImageFilter.GaussianBlur(40)))
d=ImageDraw.Draw(im)
d.text((S/2+12,S*0.53+14),"K",font=f,fill=(0,0,0,230),anchor="mm",stroke_width=10,stroke_fill=(0,0,0,230))
d.text((S/2,S*0.53),"K",font=f,fill=AL2,anchor="mm",stroke_width=10,stroke_fill=AL)
# çift altın halka (daire kırpmada görünür kalsın)
for r,wd in ((735,10),(700,4)): d.ellipse((S/2-r,S/2-r,S/2+r,S/2+r),outline=AL+(255,),width=wd)
for a in range(0,360,45):
    x=S/2+717*math.cos(math.radians(a-90)); y=S/2+717*math.sin(math.radians(a-90))
    d.polygon([(x,y-18),(x+18,y),(x,y+18),(x-18,y)],fill=AL+(255,))
# vinyet
v=Image.new("L",(S,S),0); ImageDraw.Draw(v).ellipse((-150,-150,S+150,S+150),fill=255); v=v.filter(ImageFilter.GaussianBlur(160))
im=Image.composite(im,Image.new("RGBA",(S,S),(2,2,6,255)),v)
im.convert("RGB").resize((W,W),Image.LANCZOS).save(sys.argv[1])
# daire önizleme
m=Image.new("L",(W,W),0); ImageDraw.Draw(m).ellipse((0,0,W,W),fill=255)
o=Image.new("RGB",(W,W),(255,255,255)); o.paste(Image.open(sys.argv[1]),(0,0),m); o.resize((400,400)).save(sys.argv[2])
