from gerak1 import *
import gerak1 as g1
def sobek(x0,y0,y1,arah,n=26,amp=16,seed=5):   # tepi sobekan bergerigi
    r=np.random.default_rng(seed); return [(x0+arah*r.uniform(-amp*.4,amp),y0+(y1-y0)*i/n) for i in range(n+1)]
PUC='#aab3ad'; 
def separuh(K,sisi,seed=5,dy=0):   # setengah wajah pucat dengan tepi sobek putih
    tep=sobek(642,640,1100,sisi*-1,seed=seed); 
    luar=[('C',472,980,464,720,642,650)] if sisi<0 else [('C',812,980,820,720,642,650)]
    def f(off):
        q=[('M',642-sisi*0,650)]+[('L',x+sisi*-1*off,y) for x,y in tep]+[('L',642,1090)]
        q+= [('C',540,1082,472,980,470,850),('C',464,720,540,650,642,650)] if sisi<0 else [('C',744,1082,812,980,814,852),('C',820,720,744,650,642,650)]
        return P(*q,('Z',))
    K.lapis(f(9),kertas('#f0ece0',.09),by=12,bl=14,ba=.65,tepi=.2,dalam=.05); K.lapis(f(-4),kertas(PUC,.075,.03),by=2,bl=3,ba=.25,tepi=.15,dalam=.42)
def hantu(level):
    H_={}
    K=Sprite(); K.lapis(P(('M',392,1460),('C',400,1230,470,1140,640,1120),('C',810,1140,880,1230,890,1460),('Z',)),pola('#7f7450',parang(58),'#7c7350','#4f4a38'),by=18,bl=22)
    lk=0 if level<3 else 150
    K.lapis(P(('M',600,1020-lk),('L',684,1020-lk),('L',696,1150),('L',642,1186),('L',588,1150),('Z',)),kertas('#8b9690'),by=8,bl=10)
    K.lapis(P(('M',560,1128),('C',590,1190,620,1196,642,1186),('L',610,1238),('C',560,1220,530,1180,528,1146),('Z',)),kertas('#a9a48e'),by=6,bl=7); K.lapis(P(('M',724,1128),('C',694,1190,664,1196,642,1186),('L',674,1238),('C',724,1220,754,1180,756,1146),('Z',)),kertas('#a9a48e'),by=6,bl=7); H_['badan']=K.jadi((642,1400))
    K=Sprite(); K.lapis(P(('M',428,840),('C',400,1040,410,1200,452,1262),('L',470,1210),('L',492,1290),('L',516,1206),('L',540,1262),('C',548,1180,540,1120,540,1060),('L',744,1060),('C',744,1120,736,1180,744,1262),('L',768,1206),('L',790,1290),('L',812,1210),('L',832,1262),('C',874,1200,884,1040,856,840),('Z',)),kertas('#101015',.14,.14),by=14,bl=16); H_['rambut']=K.jadi((642,1050))
    K=Sprite(); separuh(K,-1,5); cx=566; K.lapis(E(cx,880,72,76),kertas('#5d5f66',.05),ba=0,tepi=0,dalam=0,alpha=.6); K.lapis(E(cx,872,50,54),kertas('#efe8d6',.035),by=5,bl=5,ba=.6,tepi=.25,dalam=.3,kasar=.6); 
    if level<3: K.lapis(E(cx-20,850,11,11),kertas('#0c0a0c'),ba=0,tepi=0,dalam=0,kasar=.3)
    H_['kiri']=K.jadi((642,1080))
    K=Sprite(); separuh(K,1,8); cx=722; K.lapis(E(cx,884,82,86),kertas('#5d5f66',.05),ba=0,tepi=0,dalam=0,alpha=.6); K.lapis(E(cx,876,60,63),kertas('#efe8d6',.035),by=5,bl=5,ba=.6,tepi=.25,dalam=.3,kasar=.6)
    if level<3: K.lapis(E(cx+22,900,11,11),kertas('#0c0a0c'),ba=0,tepi=0,dalam=0,kasar=.3)
    H_['kanan']=K.jadi((642,1080))
    K=Sprite()
    if level<3:   # senyum guntingan yang ditempel miring dan terlalu lebar
        K.lapis(P(('M',506,962),('C',560,1036,726,1040,790,950),('C',770,1052,700,1076,642,1074),('C',580,1072,522,1040,506,962),('Z',)),kertas('#f0ece0',.08),by=6,bl=7,ba=.55); K.lapis(P(('M',520,980),('C',572,1040,718,1044,776,970),('C',752,1046,694,1064,642,1062),('C',586,1060,536,1034,520,980),('Z',)),kertas('#14090b'),ba=0,tepi=0,dalam=.1)
        r=np.random.default_rng(4)
        for i in range(9):
            u=(i+.5)/9; x=536+u*224; y=985+math.sin(u*math.pi)*42-(u-.5)*10; w=9+4*r.random(); K.lapis(P(('M',x-w,y),('L',x+w,y),('L',x+w*.8,y+18+8*r.random()),('L',x-w*.8,y+18+8*r.random()),('Z',)),kertas('#d9d2bd'),by=2,bl=2,ba=.4,tepi=.2,dalam=0,kasar=.4)
    else:
        K.lapis(P(('M',528,930),('C',560,900,724,900,756,930),('C',790,1080,740,1230,642,1240),('C',544,1230,494,1080,528,930),('Z',)),kertas('#f0ece0',.08),by=8,bl=9,ba=.6); K.lapis(P(('M',544,948),('C',574,922,710,922,740,948),('C',768,1080,724,1212,642,1220),('C',560,1212,516,1080,544,948),('Z',)),kertas('#0d0507'),ba=0,tepi=0,dalam=.2)
        for i in range(8):
            u=(i+.5)/8; x=556+u*172
            for a,b in ((944,1),(1196,-1)): K.lapis(P(('M',x-10,a-math.sin(u*math.pi)*10*b),('L',x+10,a-math.sin(u*math.pi)*10*b),('L',x,a+42*b),('Z',)),kertas('#d9d2bd'),by=2,bl=2,ba=.4,tepi=.2,dalam=0,kasar=.4)
    H_['mulut']=K.jadi((642,1000))
    K=Sprite(); K.lapis(P(('M',440,900),('C',410,690,516,596,642,596),('C',774,596,874,690,844,900),('C',840,836,816,770,790,748),('L',770,868),('L',738,742),('L',700,846),('L',664,738),('L',628,790),('L',590,740),('L',556,858),('L',528,752),('L',496,880),('C',470,790,452,830,440,900),('Z',)),kertas('#14131a',.14,.16),by=11,bl=11)
    K.lapis(banyak(P(('M',476,700),('C',520,650,570,660,554,710),('C',546,734,510,732,476,710),('Z',)),P(('M',476,704),('C',450,650,400,642,410,690),('C',416,716,450,722,476,710),('Z',)),E(478,704,17,17)),kertas('#5e2428',.05),by=6,bl=7); H_['poni']=K.jadi((642,1080))
    return H_
def tangan(x0,y0,s=1.0,cermin=1,r0=0.0,warna_='#9fb0ae'):   # tangan kertas pucat: telapak + 5 jari panjang beruas
    K=Sprite(); w=19*s
    K.lapis(P(('M',x0-62*s*cermin,y0+10*s),('C',x0-70*s*cermin,y0+80*s,x0-46*s*cermin,y0+150*s,x0,y0+156*s),('C',x0+50*s*cermin,y0+150*s,x0+74*s*cermin,y0+80*s,x0+62*s*cermin,y0+6*s),('Z',)),kertas(warna_,.06),by=9,bl=10,dalam=.3)
    for i,(dx,p,r) in enumerate(((-50,150,-.16),(-18,184,-.05),(16,178,.05),(48,140,.17),(70,104,.75))):
        x=x0+dx*s*cermin; y=y0+(12 if i<4 else 70)*s; rr=r*cermin+r0; c,s_=math.cos(rr),math.sin(rr); q=lambda a,b:(x+a*c-b*s_,y+a*s_+b*c)
        for y0_,y1_,w0 in ((-p*s*.42,16*s,w*1.06),(-p*s*.74,-p*s*.36,w),(-p*s,-p*s*.68,w*.9)):
            a=[q(-w0,y1_),q(-w0*.94,y0_+w0*.7),q(-w0*.8,y0_),q(w0*.8,y0_),q(w0*.94,y0_+w0*.7),q(w0,y1_)]; K.lapis(P(('M',*a[0]),('L',*a[1]),('C',*a[2],*a[3],*a[4]),('L',*a[5]),('Z',)),kertas(warna_,.06),by=6,bl=7,ba=.6,dalam=.26)
        K.lapis(P(('M',*q(-w*.5,-p*s*.84)),('C',*q(-w*.56,-p*s*1.03),*q(w*.56,-p*s*1.03),*q(w*.5,-p*s*.84)),('C',*q(w*.3,-p*s*.79),*q(-w*.3,-p*s*.79),*q(-w*.5,-p*s*.84)),('Z',)),kertas('#7e2b33',.04),by=2,bl=2,ba=.4,tepi=.5,kasar=.5)
    return K.jadi((x0,y0+150*s))
def grading(im,sinar,biru=.5,jenuh=.74,terang=1.0):   # sinar: (x,y,r,kuat,warna BGR)
    g=im.astype(np.float32)*(1.6/255); L=np.zeros((H,W,3),np.float32)+np.array([.30,.235,.17],np.float32)*biru
    for x,y,r,k,w in sinar: L+=(np.exp(-(((XX-x)**2+((YY-y)/1.12)**2)/(r*r)))*k)[...,None]*np.array(w,np.float32)
    o=g*L*terang; m=o.mean(2,keepdims=True); o=m+(o-m)*jenuh; o*=VIN[...,None]; o=np.clip(o,0,1)**.90; o+=.016*np.random.default_rng(3).standard_normal((H,W,1)).astype(np.float32); return (np.clip(o,0,1)*255).astype(np.uint8)
def hias(level):
    im=np.zeros((H,W,3),np.uint8); cam=(1.12,500,1010,540,960); tempel(im,g1.BG,cam=(1.05,520,985,540,960))
    if level==1:
        im2=im; tempel(im,S['n_badan'],cam=cam)
        for k in ('n_kepala','n_pki','n_pka','n_kki','n_kka'): tempel(im,S[k],cam=cam)
        d=np.zeros((H,W),np.float32); d=cv2.GaussianBlur(topeng(E(790,1010,330,470),0),(0,0),90)*.93; im[:]=(im*(1-d[...,None])).astype(np.uint8)
        for ex in (716,820): e=Sprite(); e.lapis(E(ex,880,27,29),kertas('#d9d6c2',.05),ba=0,tepi=.2,dalam=.35,kasar=.5); e.lapis(E(ex-6,876,6.5,6.5),kertas('#060606'),ba=0,tepi=0,dalam=0,kasar=.2); tempel(im,e.jadi((ex,880)))
    else:
        h=hantu(level); hc=dict(cam=(1.16,470,1000,540,960)); dy=-150 if level==3 else -40
        tempel(im,h['badan'],dy=-10,**hc); kw=dict(rot=.10,p=(642,1080),**hc)
        tempel(im,h['rambut'],dy=dy,**kw); tempel(im,h['kiri'],dy=dy,**kw); tempel(im,h['kanan'],dx=9,dy=dy+26,**{**kw,'rot':.10+.05}); tempel(im,h['mulut'],dy=dy+6,**{**kw,'rot':.10-.07,'p':(642,1000)}); tempel(im,h['poni'],dy=dy,**kw)
        tempel(im,S['n_badan'],cam=cam)
        for k in ('n_kepala','n_pki','n_pka','n_kki','n_kka'): tempel(im,S[k],cam=cam)
        tempel(im,tangan(470,1090,.92,1,-.55),cam=(1,540,960,540,960))
    c2=(1.04,540,985,540,960); tempel(im,S['ranjang'],cam=c2); tempel(im,tangan(250,1430,.95,-1,.08),cam=(1,540,960,540,960))
    lilin=[(1010,760,620,1.02,(.42,.74,1.05)),(620,900,420,.42,(.55,.70,.80)),(230,420,520,.42,(1.0,.72,.45)),(300,1000,480,.40,(.55,.66,.74))]
    return grading(im,lilin,.62,.78)
if __name__=='__main__':
    t0=time.time(); siap(); o=[hias(l) for l in (1,2,3)]
    for i,a in enumerate(o): cv2.imwrite(f'h{i+1}.png',a); print(i+1,'terang',round(cv2.cvtColor(a,cv2.COLOR_BGR2LAB)[:,:,0].mean()/2.55))
    W3=np.hstack([cv2.resize(a,(540,960),interpolation=cv2.INTER_AREA) for a in o]); cv2.imwrite('h123.jpg',W3,[1,90]); print(round(time.time()-t0,1))
