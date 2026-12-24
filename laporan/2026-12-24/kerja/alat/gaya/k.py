import numpy as np,cv2,math
try: import cairocffi as cairo
except Exception: import cairo
W,H=1080,1920; rng=np.random.default_rng(7)
def bising(s,seed=0,amp=1.0):
    r=np.random.default_rng(seed); q=r.standard_normal((max(2,H//s+2),max(2,W//s+2))).astype(np.float32); return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)*amp
SERAT=(bising(1,1,.9)+bising(2,2,1.0)+bising(5,3,.8)+bising(24,4,.9)+bising(120,5,1.2)); SERAT=SERAT/SERAT.std()
GARISS=cv2.GaussianBlur(np.random.default_rng(9).standard_normal((H,W)).astype(np.float32),(0,0),.7); GARISS=cv2.blur(GARISS,(41,1)); GARISS/=GARISS.std()
nx,ny=bising(46,11,1.5)+bising(9,13,.55),bising(46,12,1.5)+bising(9,14,.55); XX,YY=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def topeng(f,kasar=1.0):
    s=cairo.ImageSurface(cairo.FORMAT_A8,W,H); c=cairo.Context(s); c.set_source_rgba(1,1,1,1); f(c); s.flush(); st=s.get_stride(); m=np.frombuffer(s.get_data(),np.uint8).reshape(H,st)[:,:W].astype(np.float32)/255
    return cv2.remap(m,XX+nx*kasar,YY+ny*kasar,cv2.INTER_LINEAR) if kasar else m
def warna(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (4,2,0)],np.float32)/255   # BGR
def kertas(h,k=.055,g=0): return warna(h)[None,None]*(1+k*SERAT[...,None]+g*GARISS[...,None])
class Kanvas:
    def __init__(s,dasar): s.im=dasar.copy(); s.cahaya=(-.55,.8)
    def lapis(s,f,tex,by=14,bl=16,ba=.6,tepi=.35,dalam=.25,kasar=1.0,alpha=1.0):
        m=topeng(f,kasar)
        if ba: M=np.float32([[1,0,s.cahaya[0]*by],[0,1,s.cahaya[1]*by]]); sh=cv2.GaussianBlur(cv2.warpAffine(m,M,(W,H)),(0,0),bl)*ba; s.im*=(1-sh*(1-m))[...,None]
        t=np.broadcast_to(tex,(H,W,3)).copy()
        if dalam: g=cv2.GaussianBlur(m,(0,0),26); t*=(1-dalam*(1-np.clip(g*1.25,0,1)))[...,None]
        if tepi: M=np.float32([[1,0,s.cahaya[0]*3.2],[0,1,s.cahaya[1]*3.2]]); q=np.clip(m-cv2.warpAffine(m,M,(W,H)),0,1); t+= (q*tepi)[...,None]*np.array([.75,.9,1.0],np.float32)
        a=(m*alpha)[...,None]; s.im=s.im*(1-a)+t*a; return m
def P(*seg):   # jalur: ('M',x,y) ('L',..) ('C',..) ('Z',)
    def f(c):
        for q in seg:
            k=q[0]
            if k=='M': c.move_to(*q[1:])
            elif k=='L': c.line_to(*q[1:])
            elif k=='C': c.curve_to(*q[1:])
            elif k=='Z': c.close_path()
        c.fill()
    return f
def E(x,y,a,b,r=0):
    def f(c): c.save(); c.translate(x,y); c.rotate(r); c.scale(a,b); c.arc(0,0,1,0,2*math.pi); c.restore(); c.fill()
    return f
def G(lw,*pts):
    def f(c):
        c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*pts[0])
        for q in pts[1:]:
            (c.line_to if len(q)==2 else c.curve_to)(*q)
        c.stroke()
    return f
def banyak(*fs):
    def f(c):
        for q in fs: q(c)
    return f
def pola(dasar,motif,h1,h2,k=.05):   # kain batik: dasar + motif dua warna
    m=topeng(motif,.35)[...,None]; return (warna(h1)[None,None]*(1-m)+warna(h2)[None,None]*m)*(1+k*SERAT[...,None]+.05*GARISS[...,None])
def kawung(s=64,r=.44):
    def f(c):
        for j in range(-1,H//s+2):
            for i in range(-1,W//s+2):
                for a in range(4):
                    c.save(); c.translate(i*s,j*s); c.rotate(math.pi/4+a*math.pi/2); c.translate(s*.36,0); c.scale(s*.27,s*.12); c.arc(0,0,1,0,6.2832); c.restore(); c.fill()
                c.arc(i*s,j*s,s*.05,0,6.2832); c.fill()
    return f
def parang(s=74):
    def f(c):
        for i in range(-30,50):
            for j in range(0,40):
                x=i*s-j*s*.55; y=j*s*.8; c.save(); c.translate(x%(W+200)-100,y); c.rotate(-.9); c.move_to(-s*.42,0); c.curve_to(-s*.2,-s*.3,s*.15,-s*.05,s*.42,-s*.12); c.curve_to(s*.2,s*.25,-s*.1,s*.1,-s*.42,0); c.fill(); c.restore()
    return f
