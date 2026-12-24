import json
p='linimasa.json'; L=json.load(open(p)); B=L['baris']; Q=json.load(open('../k06/linimasa.json'))
for k in ('fps','maxrate','nada','latar','mengalah','dengung','batas_lapis','jeda_napas_maks'): L[k]=Q[k]
for b in B: b.pop('jeda_kata',None); b.pop('sobek',None); [c.pop('sobek',None) for c in b.get('potong',[])]
B[4]['sobek']=.45; B[9]['sobek']=.45
for k,v in {1:{"1":.40},4:{"12":.35},6:{"17":.40},8:{"7":.80},11:{"2":.60},12:{"6":.40}}.items(): B[k]['jeda_kata']=v
B[6]['p']={'depan':'k:6','kata':'k:8','jangan':'k:17'}; B[9]['jeda']=1.30
def S(j,b,w,ge=0,**k): return {"jenis":j,"baris":b,"kata":w,"geser":ge,**k}
L['sfx']=[
 S('kotakmusik',0,'awal',.3,sampai={"baris":1,"kata":0,"geser":0},g=.72,pudar=1.6), S('garis',0,2,0,g=.7), S('dawai',0,5,-.45,dur=2.8,naik=.55,g=1.3,benih=41), S('garis',0,6,.05,g=1.0), S('napas',0,6,-.1,g=1.0,pan=.45),
 S('dawai',1,3,-.5,dur=2.4,naik=.7,g=1.1,benih=43), S('dentum',1,4,.42,lihat=0,g=.42),
 S('bisik',2,2,-.1,dur=1.8,pan=.5,g=1.0), S('dawai',2,1,-.1,dur=2.4,naik=.75,g=1.2,benih=45),
 S('garuk',3,3,.05,n=3,pjg=.42,jarak=.5,g=.85), S('dawai',3,6,-.25,dur=2.0,naik=.45,g=1.5,benih=47), S('napas',3,6,.1,g=1.2,pan=-.4),
 S('kotakmusik',4,3,-.3,sampai={"baris":4,"kata":9,"geser":.1},g=.9), S('jarum',4,5,0,dur=2,g=.6), S('dentum',4,14,.10,lihat=0,g=.36),
 S('jarum',5,2,.1,dur=2,g=.8), S('dawai',5,2,.25,dur=1.9,naik=.5,g=1.5,benih=51), S('napas',5,2,.5,g=1.1,pan=.4),
 S('langkah',6,'awal',.15,n=4,jarak=.46,g=.8), S('detak',6,4,0,n=4,jarak=.8,serang=.03,g=.5), S('sisir',6,8,.1,n=3,pjg=.75,jarak=.95,g=1.1), S('dawai',6,12,0,dur=3.6,naik=.85,g=1.4,benih=53), S('napas',6,14,0,g=1.3,pan=.5),
 S('sapu',7,2,0,n=1,pjg=.95,g=1.0), S('sisir',7,4,0,n=2,pjg=.7,jarak=.9,g=.9), S('jarum',7,8,0,dur=2,g=.8), S('dawai',7,8,0,dur=3.2,naik=.85,g=1.5,benih=57,geser_nada=.08),
 S('jeda',8,7,-.85,dur=.85,sisa=.4), S('detak',8,1,0,n=5,jarak=.68,serang=.03,g=.6), S('dawai',8,2,0,dur=3.0,naik=.88,g=1.3,benih=59,geser_nada=.12,terang=2600), S('dawai',8,7,.75,dur=1.0,naik=.80,g=1.6,benih=58,geser_nada=.10,terang=2600), S('napas',8,4,0,g=1.4,pan=-.45), S('napas',8,7,.75,g=1.5,pan=.45), S('terkam',9,'awal',-.46,dur=.66,puncak=1.5,g=.9),
 S('kotakmusik',9,1,0,sampai={"baris":9,"kata":7,"geser":.2},g=.75), S('jarum',9,1,.2,dur=2,g=.6), S('dawai',9,9,-.1,dur=2.6,naik=.7,g=1.3,benih=61), S('napas',9,10,0,g=1.0,pan=.4), S('dentum',9,'akhir',.02,lihat=0,g=.34),
 S('detak',10,2,0,n=3,jarak=.7,serang=.03,g=.45), S('dawai',11,1,.1,dur=3.6,naik=.72,g=1.9,benih=63,geser_nada=.10,terang=2500), S('garis',11,2,.1,g=1.0), S('garis',11,4,.05,g=1.0), S('napas',11,3,-.1,g=1.4,pan=.4),
 S('kotakmusik',12,0,0,sampai={"baris":12,"kata":6,"geser":0},g=.7), S('dawai',12,'akhir',.45,dur=2.1,naik=.75,g=1.7,benih=67), S('napas',12,'akhir',.5,g=1.2,pan=.4), S('dentum',12,'akhir',1.45,lihat=0,g=.40)]
for P in L['penutup']: P['durasi']=2.05
json.dump(L,open(p,'w'),ensure_ascii=False,indent=1)
