# throwaway layout mocks on real frames, no motion
import numpy as np, glob
from collections import deque
from PIL import Image, ImageDraw, ImageFilter, ImageFont
font=["../cl1/fonts/Urbanist-900.ttf"]
print(font[:1])
def F(s): return ImageFont.truetype(font[0],s)
def shadow(base,spr,x,y,off=16,blur=20,a=.32):
    sh=Image.new("RGBA",base.size,(0,0,0,0))
    al=spr.getchannel("A").point(lambda v:int(v*a))
    blk=Image.new("RGBA",spr.size,(0,0,0,255)); blk.putalpha(al)
    sh.paste(blk,(x,y+off),blk); sh=sh.filter(ImageFilter.GaussianBlur(blur))
    base.alpha_composite(sh); base.alpha_composite(spr,(x,y))
def label(base,txt,cx,y,s=64):
    l=Image.new("RGBA",base.size,(0,0,0,0)); d=ImageDraw.Draw(l)
    w=d.textlength(txt,font=F(s)); d.text((cx-w/2,y+5),txt,font=F(s),fill=(0,0,0,110))
    base.alpha_composite(l.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(base).text((cx-w/2,y),txt,font=F(s),fill="white")
# character
ch=Image.open("mock/char_rough.png"); d=ImageDraw.Draw(ch)
a=ch.getchannel("A"); ImageDraw.Draw(a).polygon([(0,740),(80,740),(62,862),(16,884),(0,1010)],fill=0); ch.putalpha(a)
# photo card lifted from the user's sheet (blue gouache frame + paper clip)
sh=Image.open("/Users/smartbook/Downloads/IMG_5083.PNG").convert("RGB").crop((60,130,830,1070))
A=np.asarray(sh).astype(int); r,g,b=A[...,0],A[...,1],A[...,2]
bg=(abs(r-g)<9)&(abs(g-b)<12)&(r>205)
# keep the white clip: only flood from the border
h,w=bg.shape; seen=np.zeros((h,w),bool); q=deque()
for x in range(w):
    for y in (0,h-1):
        if bg[y,x]: seen[y,x]=True; q.append((y,x))
for y in range(h):
    for x in (0,w-1):
        if bg[y,x]: seen[y,x]=True; q.append((y,x))
while q:
    y,x=q.popleft()
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
        Y,X=y+dy,x+dx
        if 0<=Y<h and 0<=X<w and not seen[Y,X] and bg[Y,X]: seen[Y,X]=True; q.append((Y,X))
card=sh.convert("RGBA"); card.putalpha(Image.fromarray(((~seen)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1)))
card=card.crop(card.getbbox())
# A: before on the right palm, after standing on the left palm
f=Image.open("mock/f17.9.png").convert("RGBA")
H=800; c=ch.resize((int(ch.width*H/ch.height),H),Image.LANCZOS)
shadow(f,c,120,905-H+20)
H=560; k=card.resize((int(card.width*H/card.height),H),Image.LANCZOS).rotate(-4,expand=True,resample=Image.BICUBIC)
shadow(f,k,1120,205)
f.convert("RGB").save("mock/A_before_after_17.9s.jpg",quality=90)
# B: vector vs raster over the same hands
f=Image.open("mock/f10.5.png").convert("RGBA")
S=4; R=190; 
v=Image.new("RGBA",(560*S,560*S),(0,0,0,0)); d=ImageDraw.Draw(v); c0=280*S
d.ellipse([c0-R*S,c0-R*S,c0+R*S,c0+R*S],fill=(240,150,70,255),outline=(120,62,20,255),width=4*S)
ink=(255,255,255,255)
for ang,(px,py,hx,hy) in enumerate([(0,-1,1,0),(1,0,0,1),(0,1,1,0),(-1,0,0,1)]):
    x=c0+px*R*S; y=c0+py*R*S; L=105*S
    d.line([x-hx*L,y-hy*L,x+hx*L,y+hy*L],fill=ink,width=3*S)
    for s in (-1,1):
        X=x+s*hx*L; Y=y+s*hy*L; d.ellipse([X-8*S,Y-8*S,X+8*S,Y+8*S],fill=(217,60,120,255),outline=ink,width=2*S)
    d.rectangle([x-12*S,y-12*S,x+12*S,y+12*S],fill=ink,outline=(40,40,40,255),width=2*S)
v=v.resize((560,560),Image.LANCZOS); shadow(f,v,20,70)
n=19; cell=2*R//n+2
r_=Image.new("RGBA",(560,560),(0,0,0,0)); d=ImageDraw.Draw(r_)
ox=280-n*cell//2
for i in range(n):
    for j in range(n):
        cx=(i+.5)/n*2-1; cy=(j+.5)/n*2-1; D=(cx*cx+cy*cy)**.5
        if D<1.02:
            t=(i*7+j*13)%5; col=(240-t*4,150-t*5,70+t*3,255)
            if D>.84: col=(150+t*8,90+t*5,40,255)
            d.rectangle([ox+i*cell,ox+j*cell,ox+(i+1)*cell-1,ox+(j+1)*cell-1],fill=col)
shadow(f,r_,1185,70)
label(f,"Vektor",300,600); label(f,"Raster",1465,600)
f.convert("RGB").save("mock/B_vector_raster_10.5s.jpg",quality=90)
