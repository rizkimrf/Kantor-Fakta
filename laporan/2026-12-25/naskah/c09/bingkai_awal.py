"""Bingkai pembuka Cerita 9 (dipakai di adegan.py; uji: python3 bingkai_awal.py 0 0.9 1.6)"""
import sys; from pathlib import Path; sys.path.insert(0,str(Path(__file__).resolve().parents[4]/'studio-aset/kertas'))
from sumur import *
import cv2
def awal(u):
    cam=jaga((1.0+.02*u,540,960,540,960),(0,0,W,H)); im=np.zeros((H,W,3),np.uint8); tempel(im,S['luar'],cam=cam); im=(im*.80).astype(np.uint8)
    tempel(im,S['sm_tiang'],cam=cam); tempel(im,S['kabel_atas'],dx=880-540,dy=130-200,sx=.92,rot=.03*halus(u,1.1,2),cam=cam); tempel(im,S['sm_dalam'],cam=cam)
    s=1.52; xy=(540,1062); g=2.2*halus(u,2.1,4)
    abang(im,cam,xy,s,u,kepala=False)
    for q in ('ab_lki','ab_lka'): tempel(im,S[q],dx=0,dy=1300-1300+18+g,sx=1.12,cam=cam)
    tempel(im,S['sm_depan'],cam=cam)
    abang(im,cam,xy,s,u,badan=False,lirik=(0,4),alis=.4,m=0)
    bohlam_putus(im,cam,(540,1322+g),1.04,u); tempel(im,S['ab_jari'],dx=0,dy=22+g,sx=1.12,cam=cam)
    tetes(im,cam,u+.55,((258,716,.10,330),(823,706,1.05,360)),1.0)
    n=1+.05*halus(u,13,1); o=cahaya(im,u,[(540,1230,520,.62*n,FOTO),(540,1230,250,.20*n,HANGAT),(540,1640,560,.42,HANGAT),(180,300,700,.34,DINGIN),(900,330,420,.34,DINGIN)],biru=.86,jenuh=.74,terang=1.04)
    return silau(o,540,1190,250,.60*n)
if __name__=='__main__':
    for i,t in enumerate([float(x) for x in sys.argv[1:]] or [0]): cv2.imwrite(f'/tmp/c9_{i}.jpg',awal(t),[1,90])
