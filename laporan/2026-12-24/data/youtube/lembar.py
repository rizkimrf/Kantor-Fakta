import json,sys
from PIL import Image,ImageDraw
S={s['id']:s for s in json.load(open('/tmp/ev/yt/semua.json'))}
def lembar(ids,out,k=8,n=('oar1','oar2','oar3'),w=150):
    h=int(w*16/9); r=(len(ids)+k-1)//k; W=k*(w*len(n)+8); im=Image.new('RGB',(W,r*(h+22)),(10,10,10)); d=ImageDraw.Draw(im)
    for i,v in enumerate(ids):
        x0=(i%k)*(w*len(n)+8); y0=(i//k)*(h+22)
        for j,q in enumerate(n):
            try: im.paste(Image.open(f'/tmp/ev/yt/oar/{v}_{q}.jpg').convert('RGB').resize((w,h)),(x0+j*w,y0+18))
            except Exception as e: pass
        s=S.get(v,{}); d.text((x0+2,y0+3),f"{s.get('v',0)/1000:.1f}rb {s.get('c','')[:16]} | {s.get('j','')[:44]}",fill=(255,230,80))
    im.save(out,quality=88); print(out,im.size)
if __name__=='__main__':
    ks=['IoQt1SHp7Ao','HK7WCvdBIR0','pdCn08qSINw','tah340C_8_Y','GlzsKwqwZt4','ELCipd2tjko','IzG3Bb1UJsE','LYQfZidvbdY']
    import subprocess,os
    for i in ks:
        for q in ('oar1','oar2','oar3'):
            f=f'/tmp/ev/yt/oar/{i}_{q}.jpg'
            if not os.path.exists(f): subprocess.run(['curl','-s','-f','-m','20','-o',f,f'https://i.ytimg.com/vi/{i}/{q}.jpg'])
    lembar(ks,'/tmp/ev/yt/l_koksepi.jpg',k=4,w=165)
