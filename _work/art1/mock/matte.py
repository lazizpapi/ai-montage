# rough flood-fill matte of the character on the user's process sheet (mock only)
import numpy as np
from PIL import Image, ImageFilter
from collections import deque
im=Image.open("/Users/smartbook/Downloads/IMG_5083.PNG").convert("RGB")
print(im.size, Image.open("/Users/smartbook/Downloads/IMG_5083.PNG").getchannel("A").getextrema())
W,H=im.size
box=(860,480,2360,3120)   # around the character, in full-res px
c=im.crop(box); s=2; c2=c.resize((c.width//s,c.height//s),Image.LANCZOS)
a=np.asarray(c2).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
lum=(r*.3+g*.59+b*.11)
bgish=(lum>112)&(b>=r-14)&(abs(r-g)<34)&((b-r)<110)
h,w=bgish.shape; seen=np.zeros((h,w),bool); q=deque()
for x in range(w):
    for y in (0,h-1):
        if bgish[y,x]: seen[y,x]=True; q.append((y,x))
for y in range(h):
    for x in (0,w-1):
        if bgish[y,x]: seen[y,x]=True; q.append((y,x))
while q:
    y,x=q.popleft()
    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
        Y,X=y+dy,x+dx
        if 0<=Y<h and 0<=X<w and not seen[Y,X] and bgish[Y,X]:
            seen[Y,X]=True; q.append((Y,X))
m=Image.fromarray(((~seen)*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
out=c2.convert("RGBA"); out.putalpha(m)
bb=out.getbbox(); out=out.crop(bb); print(out.size)
out.save("mock/char_rough.png")
bg=Image.new("RGB",out.size,(255,0,255)); bg.paste(out,(0,0),out); bg.save("mock/char_check.jpg",quality=85)
