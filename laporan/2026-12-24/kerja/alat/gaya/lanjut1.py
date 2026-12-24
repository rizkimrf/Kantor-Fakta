# contoh bersambung (tanpa potongan): Nenek memotong kuku Rara -> potongan kuku jatuh, kamera ikut turun ke kolong -> tangan pucat menariknya -> wajah "salah tempel" muncul
from hantu1 import *
import hantu1 as h1, gerak1 as g1
HH=3400                                                     # dunia lebih tinggi dari layar: ranjang di atas, kolong di bawah
def lapis_dunia():
    # latar atas sudah ada (g1.BG). bagian bawah: tepi ranjang + kolong + lantai
    K=Sprite(); K.lapis(P(('M',-80,40),('L',1160,30),('L',1160,1960),('L',-80,1960),('Z',)),kertas('#12161b',.07,.05),ba=0,tepi=0,dalam=0); S['kolong_dalam']=K.jadi((540,960))
    K=Sprite()
    for i in range(7): y=60+i*150+i*i*9; K.lapis(P(('M',-80,y),('L',1160,y-14),('L',1160,y+140+i*18),('L',-80,y+156+i*18),('Z',)),kertas(['#4a3222','#553a28','#432d1f'][i%3],.08,.17),by=6,bl=6,ba=.5,tepi=.12,dalam=.12)
    S['lantai']=K.jadi((540,900))
    K=Sprite(); K.lapis(P(('M',-80,-10),('L',1160,-10),('L',1160,92),('L',-80,104),('Z',)),kertas('#54331f',.07,.16),by=30,bl=34,ba=.8); S['papan']=K.jadi((540,60))
    for k,x in (('kaki_ki',40),('kaki_ka',1010)):
        K=Sprite(); K.lapis(P(('M',x-46,-10),('L',x+46,-10),('L',x+40,1120),('L',x-40,1126),('Z',)),kertas('#4b2d1c',.07,.16),by=20,bl=22,ba=.7); S[k]=K.jadi((x,0))
    K=Sprite(); K.lapis(P(('M',-60,1310),('C',200,1284,420,1306,620,1296),('C',820,1284,980,1304,1140,1290),('L',1140,1540),('L',-60,1540),('Z',)),pola('#cfc6ad',kawung(96),'#cbbfa2','#9fa98f'),by=16,bl=20); S['kasur']=K.jadi((540,1400))
def alat():
    # tangan Rara (kecil) terulur, tangan Nenek memegang gunting kuku. Ukuran: tangan < wajah
    S['t_rara']=tangan_kulit(560,1150,.62,-1,-1.18,'#c08c66','#e58aa6'); S['t_nenek']=tangan_kulit(420,1170,.74,1,1.05,'#a9785a','#d8b08c')
    K=Sprite(); K.lapis(P(('M',402,1206),('L',486,1176),('L',492,1188),('L',408,1222),('Z',)),kertas('#b9c0c2',.05),by=5,bl=5,tepi=.5,dalam=0); S['g_atas']=K.jadi((404,1214)); K=Sprite(); K.lapis(P(('M',402,1220),('L',488,1204),('L',490,1216),('L',406,1234),('Z',)),kertas('#8f989b',.05),by=5,bl=5,tepi=.5,dalam=0); S['g_bawah']=K.jadi((404,1224))
    K=Sprite(); K.lapis(P(('M',518,980),('C',526,946,562,944,572,978),('C',560,962,532,962,518,980),('Z',)),kertas('#f2a9bd',.03),by=4,bl=4,ba=.5,tepi=.6,dalam=0,kasar=.3); S['kuku']=K.jadi((545,968))
def tangan_kulit(x0,y0,s,cermin,r0,wr,wk):
    t=h1.tangan(x0,y0,s,cermin,r0,wr); return t
def grade2(im,sinar,biru,jenuh,terang,t):
    g=im.astype(np.float32)*(1.6/255); L=np.zeros((H,W,3),np.float32)+np.array([.30,.235,.17],np.float32)*biru
    for G0,k,w in sinar: L+=G0[...,None]*(k*np.array(w,np.float32))
    o=g*L*terang; m=o.mean(2,keepdims=True); o=m+(o-m)*jenuh; o*=VIN[...,None]; np.clip(o,0,1,out=o); o=cv2.pow(o,.90)*255
    return np.clip(o+cv2.resize(BUTIR[int(t*15)%6],(W,H),interpolation=cv2.INTER_LINEAR)[...,None],0,255).astype(np.uint8)
_g={}
def bulat(x,y,r):   # cahaya bulat (disimpan per 8 px supaya cepat)
    k=(round(x/8),round(y/8),round(r/8))
    if k not in _g:
        if len(_g)>60: _g.clear()
        xs=np.arange(0,W,4,dtype=np.float32); ys=np.arange(0,H,4,dtype=np.float32); q=np.exp(-(((xs[None]-x)**2+((ys[:,None]-y)/1.12)**2)/(r*r))); _g[k]=cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR)
    return _g[k]
T_POTONG=1.75; T_LANTAI=3.05; T_TARIK=4.35; T_WAJAH=5.55; T_AKHIR=8.2
def kam(t):   # y dunia pusat layar & zoom: satu gerak menerus (dekat wajah -> tangan -> turun -> kolong -> wajah hantu)
    a=eio((t-.75)/.8); b=eio((t-T_POTONG-.02)/(T_LANTAI-T_POTONG+.05)); c=eio((t-T_WAJAH+.2)/.9)
    z=1.62-.22*a+.02*t; x=600-90*a; y=800+300*a
    z=z+(1.22-z)*b; x=x+(560-x)*b; y=y+(2240-y)*b
    z=z+(1.55-z)*c; x=x+(610-x)*c; y=y+(2020-y)*c
    return z+.006*halus(t,1.0),x+4*halus(t,.7,3),y+4*halus(t,.8,5),b,c
def kuku_pos(t):
    u=(t-T_POTONG)
    if u<0: return None
    ty=2496; y0=1130; g0=2*(ty-y0)/((T_LANTAI-T_POTONG)**2)
    if t<T_LANTAI: return 520+58*u,y0-120*u*0+.5*g0*u*u,7.5*u
    v=t-T_LANTAI; x=520+58*(T_LANTAI-T_POTONG)
    if v<.34: return x+60*v,ty-4*92*(v/.34)*(1-v/.34),7.5*1.3+6*v
    if v<.54: w=v-.34; return x+60*.34+40*w,ty-4*26*(w/.2)*(1-w/.2),11.8+3*w
    return x+60*.34+8,ty,12.4
def dunia(t):
    z,cx,cy,b,c=kam(t); cam=(z,cx,cy,540,960); im=np.zeros((H,W,3),np.uint8); atas=cy-960/z<1640; bawah=cy+960/z>1560
    if atas:
        tempel(im,g1.BG,cam=(1+(z-1)*.72,540+(cx-540)*.7,960+(cy-960)*.86,540,960))
        lirik=eio((t-.55)/.4); n=.012*halus(t,1.1,3); nf=1+.006*math.sin(t*1.9); tempel(im,S['n_badan'],sx=1,sy=nf,cam=cam); nk=dict(rot=n+.055*lirik,dy=-(nf-1)*330+6*lirik,cam=cam,p=(334,930)); tempel(im,S['n_kepala'],**nk); gx,gy=11*lirik,9*lirik; bk=kedip(t,1,3.1)
        for k in ('n_pki','n_pka'): tempel(im,S[k],**{**nk,'dx':gx,'dy':nk['dy']+gy})
        for k in ('n_kki','n_kka'): tempel(im,S[k],rot=nk['rot'],dy=nk['dy'],sy=1.12+.95*bk,sx=1,cam=cam)
        f2=1+.007*math.sin(t*2.2+1); tempel(im,S['r_badan'],sx=1,sy=f2,cam=cam); l2=eio((t-.95)/.35); kp=dict(rot=-.02+.012*halus(t,1.3)-.045*l2,dy=-(f2-1)*330,cam=cam,p=(642,1080)); a=mulut1(t)
        tempel(im,S['r_rambut'],**{**kp,'rot':kp['rot']*.8+.006*halus(t,1.7,5)}); tempel(im,S['r_wajah'],**kp); px,py=-2*halus(t,.8,7)-20*l2,2+26*l2
        for k in ('r_pki','r_pka'): tempel(im,S[k],**{**kp,'dx':px,'dy':kp['dy']+py})
        kb=kedip(t,.62,2.4)
        if kb>.02:
            for k in ('r_kki','r_kka'): tempel(im,S[k],rot=kp['rot'],dy=kp['dy'],sx=1,sy=kb,cam=cam)
        tempel(im,S['r_alis'],**{**kp,'dy':kp['dy']-9*l2-3*a}); tempel(im,S['r_poni'],**kp)
        if a>.06: tempel(im,S['r_m1'],rot=kp['rot'],dy=kp['dy'],sx=.72+.28*a,sy=.25+.95*a,cam=cam)
        else: tempel(im,S['r_m0'],**kp)
    if bawah:
        B0=1600; c3=(z,cx,cy-B0,540,960)
        tempel(im,S['kolong_dalam'],cam=c3); tempel(im,S['lantai'],dy=700,cam=c3)
        # wajah salah tempel merayap keluar dari gelap
        w=eio((t-T_WAJAH+.35)/1.0); hc=dict(cam=c3)
        if t>T_WAJAH-.6:
            dy=-585+(1-w)*60; sk=.80+.10*w+.012*(t-T_WAJAH); kw=dict(rot=.24-.10*w+.012*halus(t,1.6),p=(642,1080),sx=sk,alpha=min(1,max(0,(t-T_WAJAH+.55)/.45)),**hc); q=eio((t-6.75)/.10)   # sentakan: mata yang satu berputar menatap penonton
            tempel(im,HTU['badan'],dy=dy+70,sx=sk,alpha=kw['alpha'],p=(642,1080),**hc); tempel(im,HTU['rambut'],dy=dy,**kw); tempel(im,HTU['kiri'],dy=dy,**kw); tempel(im,HTU['kanan'],dx=9,dy=dy+24,**{**kw,'rot':kw['rot']+.05}); tempel(im,HTU['mulut'],dy=dy+6,**{**kw,'rot':kw['rot']-.07}); tempel(im,HTU['poni'],dy=dy,**kw)
        # tangan pucat: merayap, mengetuk, menjepit kuku, menarik
        m=eio((t-T_LANTAI-.45)/.7); r=eio((t-T_TARIK)/.75); X=560+12*halus(t,1.1)-24*m; Y=1010-150*m-0; tr=230*r
        tempel(im,TG[0],dx=X-300-60*(1-m)+40*r,dy=Y-560-tr-260*(1-m),rot=.05*halus(t,1.7),sx=1,cam=c3,alpha=min(1,m*3))
    if atas or bawah: tempel(im,S['kasur'],cam=cam) if atas else None; tempel(im,S['papan'],dy=1506,cam=cam); [tempel(im,S[k],dy=1590,cam=cam) for k in ('kaki_ki','kaki_ka')] if bawah else None
    if atas:
        ge=eio((t-1.15)/.35)*(1-eio((t-T_POTONG-.25)/.4)); jep=math.exp(-((t-T_POTONG)/.07)**2); tempel(im,S['t_rara'],dx=-20,dy=40+3*halus(t,1.4),cam=cam); 
        for k,rr in (('g_atas',-.10*(1-jep)),('g_bawah',.10*(1-jep))): tempel(im,S[k],dx=36+8*ge,dy=2+3*halus(t,1.2,2),rot=rr,sx=1.0,cam=cam)
        tempel(im,S['t_nenek'],dx=-30+8*ge,dy=52+3*halus(t,1.2,2),rot=.03*ge,cam=cam)
    kp_=kuku_pos(t)
    if kp_:
        x,y,rt=kp_; r=eio((t-T_TARIK)/.75); y-=150*r; x+=-26*r; al=1-eio((t-T_TARIK-.35)/.4); tempel(im,S['kuku'],dx=x-545,dy=y-968,rot=rt,sx=.95,cam=cam,alpha=max(0,al))
    # cahaya: lampu hangat di atas, biru gelap di kolong, sinar tipis dari celah
    def lyr(X,Y): return 540+(X-cx)*z,960+(Y-cy)*z
    lx,ly=lyr(LX,600); f=1+.035*halus(t,7.1)+.02*halus(t,19,2); hx,hy=lyr(560,2470); gx,gy=lyr(620,2060); sk=.0+eio((t-T_WAJAH+.3)/.8)
    s=[(bulat(lx,ly,760*z),1.42*f*(1-.6*b),(.62,.88,1.12)),(bulat(hx,hy,520*z),.95*b,(.86,.74,.60)),(bulat(gx,gy,360*z),.95*sk,(.78,.86,.84))]
    return grade2(im,s,.62+.35*b,.80,1.0,t)
def mulut1(t): return max(0,math.sin(t*12.5))**1.2*(.6+.4*math.sin(t*3.3+1)) if .12<t<.85 else 0
def siap2():
    global HTU,TG
    g1.siap(); lapis_dunia(); alat(); HTU=h1.hantu(2); TG=[h1.tangan(300,560,1.0,1,math.pi)]
if __name__=='__main__':
    t0=time.time(); siap2(); print('siap',round(time.time()-t0,1),flush=True)
    if sys.argv[1]=='cek':
        ts=[float(q) for q in sys.argv[2].split(',')]; W2=np.zeros((((len(ts)+4)//5)*640,5*360,3),np.uint8)
        for i,q in enumerate(ts): W2[(i//5)*640:(i//5+1)*640,(i%5)*360:(i%5+1)*360]=cv2.resize(dunia(q),(360,640),interpolation=cv2.INTER_AREA)
        cv2.imwrite('l1.jpg',W2,[1,88]); print(round(time.time()-t0,1)); sys.exit()
    os.makedirs('f2',exist_ok=True); [os.remove('f2/'+q) for q in os.listdir('f2')]; NF=int(T_AKHIR*30)
    def kerja(k,n):
        for i in range(k,NF,n): cv2.imwrite(f'f2/{i:04d}.jpg',dunia(i/30),[1,93])
    ps=[mp.get_context('fork').Process(target=kerja,args=(k,2)) for k in range(2)]; [q.start() for q in ps]; [q.join() for q in ps]
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','f2/%04d.jpg','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],check=True); print('selesai',round(time.time()-t0,1))
