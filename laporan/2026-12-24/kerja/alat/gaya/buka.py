# buka.py <folder> : laten -> gambar, dipotong ubin supaya hemat memori
import sys,glob,os,time,numpy as np,openvino as ov
from PIL import Image
M='/tmp/ev/lukis/m/ds/'; core=ov.Core(); V=core.compile_model(M+'vae_decoder/openvino_model.xml','CPU',{'INFERENCE_PRECISION_HINT':'bf16','INFERENCE_NUM_THREADS':2})
for f in sorted(glob.glob(sys.argv[1]+'/*.npy')):
    g=f[:-3]+'png'
    if os.path.exists(g): continue
    t=time.time(); z=np.load(f); _,_,h,w=z.shape; T,L=64,20; S=T-L; O=np.zeros((h*8,w*8,3),np.float32); B=np.zeros((h*8,w*8,1),np.float32)
    ys=sorted({min(y,max(0,h-T)) for y in range(0,max(1,h-L),S)}); xs=sorted({min(x,max(0,w-T)) for x in range(0,max(1,w-L),S)})
    r=np.minimum(1,(np.arange(T*8)+1)/(L*8)); r=np.minimum(r,r[::-1])
    for y in ys:
        for x in xs:
            q=z[:,:,y:y+T,x:x+T]; o=list(V({0:q}).values())[0][0].transpose(1,2,0); m=(r[:o.shape[0]][:,None]*r[:o.shape[1]][None])[...,None]; m=np.maximum(m,1e-3); O[y*8:y*8+o.shape[0],x*8:x*8+o.shape[1]]+=o*m; B[y*8:y*8+o.shape[0],x*8:x*8+o.shape[1]]+=m
    Image.fromarray((((O/B).clip(-1,1)+1)*127.5).astype(np.uint8)).save(g); print(os.path.basename(g),round(time.time()-t,1),'dtk',flush=True)
