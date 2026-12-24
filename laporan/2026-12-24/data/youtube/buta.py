import json,random
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('warna.json')); G=[r for r in R if r['v']>=5000 or 900<=r['v']<=1700]; random.seed(2412); random.shuffle(G); json.dump([r['id'] for r in G],open('buta_urut.json','w')); print(len(G))
w,h,k,per=84,149,8,40; F=ImageFont.load_default(16)
for p in range(0,len(G),per):
    q=G[p:p+per]; rr=(len(q)+k-1)//k; im=Image.new('RGB',(k*(3*w+10),rr*(h+24)),(90,90,90)); d=ImageDraw.Draw(im)
    for i,r in enumerate(q):
        x0=(i%k)*(3*w+10); y0=(i//k)*(h+24); d.text((x0+4,y0+3),str(p+i),fill=(255,255,0),font=F)
        for j,n in enumerate(('oar1','oar2','oar3')):
            try: im.paste(Image.open(f"oar/{r['id']}_{n}.jpg").convert('RGB').resize((w,h)),(x0+j*w,y0+22))
            except Exception: pass
    im.save(f'buta_{p//per}.jpg',quality=86); print(p//per,im.size)
