"""Bingkai pembuka Cerita 8 (dipakai di adegan.py; uji: python3 bingkai_awal.py 0 0.9 1.6)"""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parents[4]/'studio-aset/kertas'))
from gelas import *
import cv2
def awal(u):
    cam=jaga((1.0+.02*u,540,960,540,960),(0,0,W,H)); im=kosong('bg_kamar',(1.55,430,880,540,900)); im=(im*.60).astype(np.uint8); y=1500; m=topeng(kotak(-40,y,1160,460),.8)[...,None]; im=(im*(1-m)+kertas('#5b3d29',.08,.14)*255/1.6*m).astype(np.uint8); e=topeng(kotak(-40,y,1160,18),.8)[...,None]; im=(im*(1-e)+kertas('#8a6242',.06)*255/1.6*e).astype(np.uint8)
    q=eio(u/2.6); isi=1.0-.34*q; yb=1150+46*q; sr=.5+.5*math.sin(u*9)
    buyut(im,cam,(540,yb),1.62,u,lirik=(0,-13),m=.30+.14*sr,rot=.0,sipit=.35)
    gelas(im,cam,(540,1560),1.18,isi,u)
    return cahaya(im,u,[(900,760,900,1.00,HANGAT),(540,760,560,.52,FOTO)],biru=.74,jenuh=.70,terang=1.06)
if __name__=='__main__':
    for i,t in enumerate([float(x) for x in sys.argv[1:]] or [0]): cv2.imwrite(f'/tmp/c8_{i}.jpg',awal(t),[1,90])
