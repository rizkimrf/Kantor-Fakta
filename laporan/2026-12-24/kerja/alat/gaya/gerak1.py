from mesin2 import *
import sys,subprocess,os,multiprocessing as mp
kul='#a9785a'; kr='#c08c66'; LX,LY=905,560
def latar():
    K=Kanvas(np.broadcast_to(kertas('#1d3f45',.07,.05),(H,W,3)).copy())
    for i in range(8):
        x=i*140-20; K.lapis(P(('M',x,-40),('L',x+136,-40),('L',x+134,1300),('L',x+2,1300),('Z',)),kertas(['#23494e','#1f4349','#274f53','#1c3d43'][i%4],.07,.09),by=8,bl=9,ba=.55,tepi=.16,dalam=.18)
    K.lapis(P(('M',96,190),('L',420,180),('L',428,640),('L',90,648),('Z',)),kertas('#5b3a2a',.06,.12),by=16,bl=18)
    K.lapis(P(('M',126,222),('L',392,214),('L',398,608),('L',122,614),('Z',)),kertas('#0f2433',.05),by=0,ba=0,tepi=0,dalam=.35)
    K.lapis(E(312,318,52,52),kertas('#e9dfbd',.05),ba=0,tepi=.1,dalam=.1)
    K.lapis(banyak(G(16,(150,640),(170,520),(205,440)),G(12,(190,640),(240,520),(300,470)),G(10,(140,640),(135,560),(118,500))),kertas('#0a1820'),by=5,bl=6)
    K.lapis(banyak(G(20,(258,214),(260,612)),G(20,(122,410),(396,406))),kertas('#5b3a2a',.06,.12),by=8,bl=8)
    K.lapis(P(('M',760,1010),('L',1120,1000),('L',1120,1500),('L',770,1500),('Z',)),kertas('#4a2f24',.07,.14),by=16,bl=20)
    K.lapis(P(('M',LX-22,1005),('L',LX-13,700),('L',LX+13,700),('L',LX+22,1005),('Z',)),kertas('#8a6234',.06,.05),by=8,bl=8); K.lapis(E(LX,1004,74,20),kertas('#6e4a27'),by=6,bl=8)
    K.lapis(P(('M',LX-78,470),('L',LX+78,470),('L',LX+142,716),('L',LX-142,716),('Z',)),kertas('#f3c87a',.05,.04),by=10,bl=14,dalam=.05,tepi=.5)
    return K.im
S={}
def nenek():
    K=Sprite(); K.lapis(P(('M',40,1400),('C',50,1120,150,1010,300,985),('C',470,1005,590,1100,620,1400),('Z',)),pola('#6d2430',parang(76),'#5a1d28','#a3543f'),by=16,bl=20)
    K.lapis(P(('M',272,860),('L',392,860),('L',402,1040),('L',332,1090),('L',262,1040),('Z',)),kertas('#8f6248'),by=8,bl=10)
    K.lapis(P(('M',300,985),('L',338,1130),('L',384,985),('L',430,1010),('L',344,1240),('L',250,1010),('Z',)),kertas('#d9b26a',.05),by=5,bl=6); S['n_badan']=K.jadi((330,1330))
    K=Sprite(); K.lapis(banyak(E(410,470,74,60,.3)),kertas('#cfc9bb',.07,.05),by=10,bl=12)
    K.lapis(P(('M',182,690),('C',176,560,250,500,336,500),('C',424,500,496,560,490,694),('C',486,800,440,905,336,936),('C',236,908,188,800,182,690),('Z',)),kertas(kul,.06,.03),by=14,bl=16,dalam=.34)
    K.lapis(P(('M',172,690),('C',150,520,240,452,338,452),('C',440,452,522,520,500,694),('C',478,600,430,560,340,566),('C',250,560,200,604,172,690),('Z',)),kertas('#ddd8cc',.07,.06),by=9,bl=9)
    for a in ((210,640,250,560,320,540),(462,640,426,566,352,540)): K.lapis(G(5,(a[0],a[1]),(a[2],a[3],a[4],a[5],a[4],a[5])),kertas('#b3ada0'),ba=0,tepi=0,dalam=0)
    for cx in (262,412): K.lapis(E(cx,722,57,54),kertas('#7a4f45',.05),ba=0,tepi=0,dalam=0,alpha=.55); K.lapis(E(cx,716,37,34),kertas('#efe8d6',.035),by=5,bl=5,ba=.6,tepi=.25,dalam=.3)
    for y,l in ((602,120),(630,136)): K.lapis(G(5,(336-l/2,y+6),(336-l/4,y-6,336+l/4,y-6,336+l/2,y+6)),kertas('#7d5440'),ba=0,tepi=0,dalam=0,alpha=.8)
    K.lapis(P(('M',330,730),('C',318,780,300,800,312,816),('C',326,826,350,826,362,814),('C',370,800,352,780,346,730),('Z',)),kertas('#9a6a4f'),by=5,bl=6,ba=.5,dalam=.1); K.lapis(G(7,(286,866),(312,858,362,858,388,866)),kertas('#4d2a26'),ba=0,tepi=0,dalam=0)
    for s in (-1,1): K.lapis(G(5,(336+s*44,800),(336+s*70,826,336+s*74,850,336+s*66,880)),kertas('#7d5440'),ba=0,tepi=0,dalam=0,alpha=.8); K.lapis(G(4,(336+s*50,762),(336+s*80,776,336+s*100,772,336+s*112,760)),kertas('#7d5440'),ba=0,tepi=0,dalam=0,alpha=.7)
    S['n_kepala']=K.jadi((334,930))
    for k,cx in (('n_pki',262),('n_pka',412)): K=Sprite(); K.lapis(E(cx,720,10,10),kertas('#120d10',.03),ba=0,tepi=0,dalam=0,kasar=.4); S[k]=K.jadi((cx,720))
    for k,cx in (('n_kki',262),('n_kka',412)):
        K=Sprite(); K.lapis(P(('M',cx-43,672),('L',cx+43,672),('L',cx+41,706),('C',cx+20,716,cx-20,716,cx-41,706),('Z',)),kertas('#9d6e52',.06),by=5,bl=5,ba=.5); S[k]=K.jadi((cx,672))
def rara():
    K=Sprite(); K.lapis(P(('M',392,1460),('C',400,1230,470,1140,640,1120),('C',810,1140,880,1230,890,1460),('Z',)),pola('#c8902e',kawung(70),'#c48a2b','#8f5f1c'),by=18,bl=22)
    K.lapis(P(('M',592,1020),('L',692,1020),('L',700,1150),('L',642,1186),('L',584,1150),('Z',)),kertas('#a87553'),by=8,bl=10)
    K.lapis(P(('M',560,1128),('C',590,1190,620,1196,642,1186),('L',610,1238),('C',560,1220,530,1180,528,1146),('Z',)),kertas('#e6d3a4'),by=6,bl=7); K.lapis(P(('M',724,1128),('C',694,1190,664,1196,642,1186),('L',674,1238),('C',724,1220,754,1180,756,1146),('Z',)),kertas('#e6d3a4'),by=6,bl=7); S['r_badan']=K.jadi((642,1400))
    K=Sprite(); K.lapis(P(('M',440,840),('C',420,1010,440,1110,470,1130),('C',520,1140,540,1090,540,1060),('L',744,1060),('C',744,1090,764,1140,814,1130),('C',844,1110,864,1010,844,840),('Z',)),kertas('#1b1518',.12,.12),by=14,bl=16); S['r_rambut']=K.jadi((642,1050))
    K=Sprite(); K.lapis(P(('M',470,850),('C',464,720,540,650,642,650),('C',744,650,820,720,814,852),('C',812,980,744,1082,642,1090),('C',540,1082,472,980,470,850),('Z',)),kertas(kr,.055,.03),by=14,bl=16,dalam=.30)
    for cx in (566,718): K.lapis(E(cx,878,70,74),kertas('#8a5a62',.05),ba=0,tepi=0,dalam=0,alpha=.55); K.lapis(E(cx,872,50,54),kertas('#efe8d6',.035),by=5,bl=5,ba=.6,tepi=.25,dalam=.3,kasar=.6)
    K.lapis(P(('M',636,890),('C',628,930,616,946,624,956),('C',636,964,652,964,662,955),('C',668,945,654,930,650,890),('Z',)),kertas('#ad7a57'),by=4,bl=5,ba=.45,dalam=.05); S['r_wajah']=K.jadi((642,1080))
    for k,cx in (('r_pki',560),('r_pka',712)): K=Sprite(); K.lapis(E(cx,878,11.5,11.5),kertas('#120d10',.03),ba=0,tepi=0,dalam=0,kasar=.4); S[k]=K.jadi((cx,878))
    for k,cx in (('r_kki',566),('r_kka',718)):
        K=Sprite(); K.lapis(P(('M',cx-54,812),('C',cx-30,800,cx+30,800,cx+54,812),('L',cx+54,872),('C',cx+40,926,cx-40,926,cx-54,872),('Z',)),kertas('#b07d59',.06),by=4,bl=5,ba=.5); S[k]=K.jadi((cx,812))
    K=Sprite(); K.lapis(G(9,(520,790),(545,772,585,772,606,784)),kertas('#241a1c'),by=3,bl=3,ba=.4,tepi=0,dalam=0); K.lapis(G(9,(678,784),(700,772,740,772,764,790)),kertas('#241a1c'),by=3,bl=3,ba=.4,tepi=0,dalam=0); S['r_alis']=K.jadi((642,790))
    K=Sprite(); K.lapis(P(('M',446,880),('C',420,690,520,604,642,604),('C',770,604,862,690,838,880),('C',826,800,800,752,770,742),('L',742,800),('L',706,738),('L',668,806),('L',628,738),('L',588,802),('L',556,742),('L',520,800),('C',480,770,456,810,446,880),('Z',)),kertas('#241b1f',.12,.14),by=11,bl=11)
    for a in ((500,700,560,640,620,628),(790,700,730,640,664,628),(642,618,640,660,634,720)): K.lapis(G(4,(a[0],a[1]),(a[2],a[3],a[2],a[3],a[4],a[5])),kertas('#43343a'),ba=0,tepi=0,dalam=0)
    K.lapis(banyak(P(('M',806,690),('C',850,640,900,650,884,700),('C',876,724,840,722,806,700),('Z',)),P(('M',806,694),('C',780,640,730,632,740,680),('C',746,706,780,712,806,700),('Z',)),E(808,694,17,17)),kertas('#a5262c',.05),by=6,bl=7); S['r_poni']=K.jadi((642,1080))
    K=Sprite(); K.lapis(G(7,(612,1012),(630,1008,656,1008,674,1012)),kertas('#5a2b2a'),ba=0,tepi=0,dalam=0,kasar=.5); S['r_m0']=K.jadi((642,1010))
    K=Sprite(); K.lapis(E(642,1012,30,24),kertas('#7a3a35'),by=3,bl=3,ba=.4,tepi=.2,dalam=0,kasar=.5); K.lapis(E(642,1013,24,18),kertas('#1c0a0c'),ba=0,tepi=0,dalam=0,kasar=.5); K.lapis(P(('M',624,998),('L',660,998),('L',657,1004),('L',627,1004),('Z',)),kertas('#e9e0cc'),ba=0,tepi=0,dalam=0,kasar=.3); S['r_m1']=K.jadi((642,1000))
def depan():
    K=Sprite(); K.lapis(P(('M',-60,1310),('C',200,1284,420,1306,620,1296),('C',820,1284,980,1304,1140,1290),('L',1140,1530),('L',-60,1530),('Z',)),pola('#cfc6ad',kawung(96),'#cbbfa2','#9fa98f'),by=16,bl=20)
    K.lapis(P(('M',-60,1506),('L',1140,1492),('L',1140,1600),('L',-60,1612),('Z',)),kertas('#54331f',.07,.16),by=14,bl=18); K.lapis(P(('M',-60,1600),('L',1140,1588),('L',1140,1990),('L',-60,1990),('Z',)),kertas('#0b0d12',.05),ba=0,tepi=0,dalam=0)
    for i in range(5): K.lapis(P(('M',-60,1700+i*62),('L',1140,1692+i*62),('L',1140,1698+i*62),('L',-60,1707+i*62),('Z',)),kertas('#1d1612',.1),ba=0,tepi=0,dalam=0,alpha=.8)
    S['ranjang']=K.jadi((540,1500))
    for n,ex in (('k_ki',560),('k_ka',664)):
        K=Sprite(); K.lapis(E(ex,1742,25,27),kertas('#d9d6c2',.05),ba=0,tepi=.2,dalam=.35,kasar=.5); S[n]=K.jadi((ex,1742)); K=Sprite(); K.lapis(E(ex,1742,5.8,5.8),kertas('#060606'),ba=0,tepi=0,dalam=0,kasar=.2); S[n+'p']=K.jadi((ex,1742))
    w=25
    for i,(x,y,p,r) in enumerate(((196,1388,262,-.13),(262,1346,304,-.05),(330,1350,300,.03),(394,1392,258,.12))):
        c=math.cos(r); s=math.sin(r); q=lambda a,b:(x+a*c-b*s,y+a*s+b*c)
        for j,(y0,y1,w0) in enumerate(((p*.55,p+30,w*1.08),(p*.26,p*.6,w),(0,p*.32,w*.92))):
            K=Sprite(); a=[q(-w0,y1),q(-w0*.94,y0+w0*.7),q(-w0*.8,y0),q(w0*.8,y0),q(w0*.94,y0+w0*.7),q(w0,y1)]; K.lapis(P(('M',*a[0]),('L',*a[1]),('C',*a[2],*a[3],*a[4]),('L',*a[5]),('Z',)),kertas('#9fb0ae',.06),by=7,bl=8,ba=.6,dalam=.28)
            if j==2: K.lapis(P(('M',*q(-w*.5,p*.16)),('C',*q(-w*.56,-w*.1),*q(w*.56,-w*.1),*q(w*.5,p*.16)),('C',*q(w*.3,p*.22),*q(-w*.3,p*.22),*q(-w*.5,p*.16)),('Z',)),kertas('#7e2b33',.04),by=2,bl=2,ba=.4,tepi=.5,kasar=.5)
            S[f'j{i}{j}']=K.jadi(q(0,y1-14))
d=np.sqrt((XX-LX)**2+((YY-600)/1.15)**2); HGT=np.exp(-(d/760)**2); INTI=np.exp(-(np.sqrt((XX-LX)**2+(YY-600)**2)/210)**2); VIN=np.clip(1.12-.42*(((XX-540)/760)**2+((YY-900)/1250)**2),.35,1.05)
def _peta(z): return cv2.resize(z.astype(np.float32),(W,H))
BUTIR=[(np.random.default_rng(i).standard_normal((H//2,W//2)).astype(np.float32)*4.2) for i in range(6)]
def cahaya(im,t,cam):
    f=1+.035*halus(t,7.1)+.02*halus(t,19.0,2); z,cx,cy,ox,oy=cam; M=np.float32([[z,0,ox-z*cx],[0,z,oy-z*cy]]); q=cv2.warpAffine(PETA,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    g=im.astype(np.float32)*(1.6/255); hg=q[:,:,0:1]*f; out=g*(.27+1.42*hg*np.array([.62,.88,1.12],np.float32))+hg*np.array([.023,.063,.109],np.float32)+q[:,:,1:2]*f*np.array([.055,.154,.231],np.float32); out*=VIN[...,None]; np.clip(out,0,1,out=out); out=cv2.pow(out,.92)*255
    b=cv2.resize(BUTIR[int(t*15)%6],(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return np.clip(out+b,0,255).astype(np.uint8)
PETA=np.dstack([HGT,INTI]).astype(np.float32)
def bingkai(t,mulut=lambda t:0):
    z=1.0+.05*eio(t/5.5)+.004*t; cam=(z,540+18*eio(t/5.5),960-20*eio(t/5.5),540,960); im=np.zeros((H,W,3),np.uint8)
    tempel(im,BG,cam=(1+.6*(z-1),540+10*eio(t/5.5),960,540,960))
    n=.012*halus(t,1.1,3); nf=1+.006*math.sin(t*1.9); tempel(im,S['n_badan'],sx=1,sy=nf,cam=cam); nk=dict(rot=n+.02*eio((t-1.2)/1.2),dy=-(nf-1)*330,cam=cam,p=(334,930)); tempel(im,S['n_kepala'],**nk)
    gx,gy=10*eio((t-.5)/.35)-4*eio((t-2.6)/.4),4*eio((t-2.6)/.4); b=kedip(t,1,3.1)
    for k in ('n_pki','n_pka'): tempel(im,S[k],**{**nk,'dx':gx,'dy':nk['dy']+gy})
    for k in ('n_kki','n_kka'): tempel(im,S[k],**{**nk,'p':S[k]['p']},sy=1+1.05*b,sx=1) if 0 else tempel(im,S[k],rot=nk['rot'],dx=0,dy=nk['dy'],sy=1+1.05*b,sx=1,cam=cam)
    f2=1+.007*math.sin(t*2.2+1); a=mulut(t); tempel(im,S['r_badan'],sx=1,sy=f2,cam=cam); lirik=eio((t-1.9)/.4)-eio((t-3.6)/.35); kp=dict(rot=-.018+.014*halus(t,1.3)-.03*lirik,dy=-(f2-1)*330-1.5*a*4,cam=cam,p=(642,1080))
    tempel(im,S['r_rambut'],**{**kp,'rot':kp['rot']*.8+.006*halus(t,1.7,5)}); tempel(im,S['r_wajah'],**kp); px,py=-3*halus(t,.8,7)-24*lirik,3+22*lirik; c,s_=math.cos(kp['rot']),math.sin(kp['rot'])
    for k in ('r_pki','r_pka'): tempel(im,S[k],**{**kp,'dx':px,'dy':kp['dy']+py})
    kb=max(kedip(t,0,2.7),0)
    if kb>.02:
        for k in ('r_kki','r_kka'): tempel(im,S[k],rot=kp['rot'],dy=kp['dy'],sx=1,sy=kb,cam=cam)
    tempel(im,S['r_alis'],**{**kp,'dy':kp['dy']-7*lirik-3*a}); tempel(im,S['r_poni'],**kp)
    if a>.06: tempel(im,S['r_m1'],rot=kp['rot'],dy=kp['dy'],sx=.72+.28*a,sy=.25+.95*a,cam=cam)
    else: tempel(im,S['r_m0'],**kp)
    c2=(z*1.02,540+20*eio(t/5.5),960-16*eio(t/5.5),540,960); tempel(im,S['ranjang'],cam=c2)
    bk=kedip(t,2,4.4,.3)
    for k in ('k_ki','k_ka'): tempel(im,S[k],sy=max(.05,1-bk),sx=1,cam=c2); tempel(im,S[k+'p'],dx=-7+5*eio((t-2.2)/.5),dy=-8,sy=max(.05,1-bk),sx=1,cam=c2)
    for i in range(4):
        ph=t*2.6-i*.42; ang=.10*max(0,math.sin(ph))**2*eio((t-.3)/.8); n0=eio((t+.55-i*.12)/.6); up=(1-n0)*300
        for j in range(3): tempel(im,S[f'j{i}{j}'],dy=up-(0,3,8)[j]*ang*30/3,rot=(0,ang*.35,ang*.9)[j],cam=c2)
    return cahaya(im,t,cam)
def siap():
    global BG
    nenek(); rara(); depan(); bg=latar(); BG=dict(im=np.dstack([(np.clip(bg,0,1.6)/1.6*255).astype(np.uint8),np.full((H,W),255,np.uint8)]),x=0,y=0,p=(540,960))
if __name__=='__main__':
    t0=time.time(); siap(); print('sprite siap',round(time.time()-t0,1),flush=True); T=float(sys.argv[2]) if len(sys.argv)>2 else 5.0
    suara=lambda t: max(0,math.sin(t*11.5))**1.2*(.55+.45*math.sin(t*3.1+1))*(1 if .25<t<1.9 or 2.6<t<3.5 else 0)
    if len(sys.argv)>3: t1=time.time(); cv2.imwrite(sys.argv[1],bingkai(float(sys.argv[3]),suara)); print('1 bingkai',round(time.time()-t1,2)); sys.exit()
    os.makedirs('f',exist_ok=True); [os.remove('f/'+q) for q in os.listdir('f')]; NF=int(T*30)
    def kerja(k,n):
        for i in range(k,NF,n): cv2.imwrite(f'f/{i:04d}.jpg',bingkai(i/30,suara),[1,93])
    ps=[mp.get_context('fork').Process(target=kerja,args=(k,2)) for k in range(2)]; [q.start() for q in ps]; [q.join() for q in ps]; print('bingkai',round(time.time()-t0,1),flush=True)
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','f/%04d.jpg','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],check=True); print('selesai',round(time.time()-t0,1))
