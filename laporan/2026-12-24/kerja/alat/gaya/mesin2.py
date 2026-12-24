# mesin2.py: potongan kertas & batik sebagai lapisan (sprite) yang digerakkan halus
from k import *
import time
cv2.setNumThreads(0)
class Sprite:                       # kanvas tembus pandang; warna sudah dikali alfa
    def __init__(s): s.C=np.zeros((H,W,3),np.float32); s.A=np.zeros((H,W),np.float32); s.cahaya=(-.55,.8)
    def _atas(s,c,a): s.C=s.C*(1-a[...,None])+c*a[...,None]; s.A=s.A+a*(1-s.A)
    def lapis(s,f,tex,by=14,bl=16,ba=.6,tepi=.35,dalam=.25,kasar=1.0,alpha=1.0):
        m=topeng(f,kasar)
        if ba: M=np.float32([[1,0,s.cahaya[0]*by],[0,1,s.cahaya[1]*by]]); sh=cv2.GaussianBlur(cv2.warpAffine(m,M,(W,H)),(0,0),bl)*ba*(1-m); s._atas(np.zeros(3,np.float32),sh)
        t=np.broadcast_to(tex,(H,W,3)).copy()
        if dalam: g=cv2.GaussianBlur(m,(0,0),26); t*=(1-dalam*(1-np.clip(g*1.25,0,1)))[...,None]
        if tepi: M=np.float32([[1,0,s.cahaya[0]*3.2],[0,1,s.cahaya[1]*3.2]]); q=np.clip(m-cv2.warpAffine(m,M,(W,H)),0,1); t+=(q*tepi)[...,None]*np.array([.75,.9,1.0],np.float32)
        s._atas(t,m*alpha); return m
    def jadi(s,pivot=(0,0)):
        ys,xs=np.where(s.A>.004); y0,y1,x0,x1=max(0,ys.min()-3),min(H,ys.max()+4),max(0,xs.min()-3),min(W,xs.max()+4)
        im=np.dstack([np.clip(s.C[y0:y1,x0:x1],0,1.6)/1.6,s.A[y0:y1,x0:x1]]).astype(np.float32); return dict(im=(im*255+.5).astype(np.uint8),x=x0,y=y0,p=pivot)
def tempel(dst,sp,dx=0,dy=0,rot=0,sx=1,sy=None,cam=(1,W/2,H/2,W/2,H/2),alpha=1.0,p=None):
    """tempel sprite ke dst (float32 0..1.6 skala) dengan putaran/skala di sekitar poros + kamera (z, pusat dunia, pusat layar)"""
    sy=sx if sy is None else sy; px,py=p or sp['p']; z,cx,cy,ox,oy=cam; c,s_=math.cos(rot),math.sin(rot)
    A=np.array([[c*sx,-s_*sy,px+dx-(c*sx*px-s_*sy*py)],[s_*sx,c*sy,py+dy-(s_*sx*px+c*sy*py)],[0,0,1]]); K=np.array([[z,0,ox-z*cx],[0,z,oy-z*cy],[0,0,1]]); T=np.array([[1,0,sp['x']],[0,1,sp['y']],[0,0,1]]); M=K@A@T
    h,w=sp['im'].shape[:2]; q=(M@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1]]))[:2]; x0,y0=np.floor(q.min(1)).astype(int)-1; x1,y1=np.ceil(q.max(1)).astype(int)+2; x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return
    M2=np.array([[1,0,-x0],[0,1,-y0],[0,0,1]])@M; r=cv2.warpAffine(sp['im'],M2[:2],(x1-x0,y1-y0),flags=cv2.INTER_LINEAR if z*max(sx,sy)>=.75 else cv2.INTER_AREA); d=dst[y0:y1,x0:x1]
    a=cv2.cvtColor(r[:,:,3],cv2.COLOR_GRAY2BGR); c3=r[:,:,:3]
    if alpha<1: a=cv2.convertScaleAbs(a,alpha=alpha); c3=cv2.convertScaleAbs(c3,alpha=alpha)
    dst[y0:y1,x0:x1]=cv2.add(cv2.multiply(d,255-a,scale=1/255),c3)
eio=lambda u:(lambda v:v*v*(3-2*v))(min(1,max(0,u)))
def halus(t,f,seed=0): return math.sin(t*f+seed*1.7)*.6+math.sin(t*f*.53+seed*2.9)*.4
def kedip(t,seed=0,p=3.7,d=.22):
    u=(t+seed*1.3)%p; return math.sin(min(1,u/d)*math.pi)**2 if u<d else 0.0
