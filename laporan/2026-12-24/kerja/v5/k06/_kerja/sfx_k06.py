import json
p='linimasa.json'; L=json.load(open(p)); B=L['baris']
for k in range(len(B)): B[k].pop('jeda_kata',None)
for k,v in {3:{"18":.95},4:{"11":.50},8:{"10":.55,"12":.75},9:{"2":.45,"4":.60},10:{"11":.85},12:{"1":.85},13:{"4":.45,"5":.45}}.items(): B[k]['jeda_kata']=v
L['nada']={"ratih":-1.2}; L['latar']={"jangkrik":None,"kodok":None,"angin":-36,"drone":None,"derit":-34}; L['mengalah']=.12; L['dengung']=-13; L['batas_lapis']=-10.5
def S(j,b,w,ge=0,**k): return {"jenis":j,"baris":b,"kata":w,"geser":ge,**k}
L['sfx']=[
 S('kotakmusik',0,'awal',.4,sampai={"baris":3,"kata":15,"geser":.3},g=.75,pudar=2.5),
 S('dawai',0,7,-.75,dur=2.3,naik=.45,g=1.1,benih=3), S('garuk',0,7,-.35,n=2,pjg=.5,jarak=.55,g=.55), S('napas',0,7,.15,g=.8,pan=.5), S('cetik',0,8,-.25,g=.6),
 S('detak',2,2,0,n=3,jarak=.7,serang=.03,g=.5), S('garuk',2,3,.35,n=2,pjg=.4,jarak=.5,g=.5),
 S('cungkil',3,18,-.90,dur=.32,g=1.25), S('cungkil',3,18,-.38,dur=.34,g=1.4), S('dawai',3,18,-1.5,dur=2.9,naik=.62,g=1.0,benih=5), S('dentum',3,18,.02,lihat=0,g=.40),
 S('bisik',4,3,0,dur=2.6,pan=.5,g=1.1), S('garuk',4,4,.2,n=3,pjg=.5,jarak=.62,g=.5), S('detak',4,8,0,n=4,jarak=.72,serang=.03,g=.5), S('dentum',4,12,0,lihat=0,g=.26),
 S('dawai',5,0,-.45,dur=4.3,naik=.90,g=1.9,benih=11,geser_nada=.12,terang=2600), S('napas',5,1,.1,g=1.3,pan=-.4), S('napas',5,4,-.2,g=1.6,pan=.45), S('garuk',5,2,0,n=2,pjg=.42,jarak=.6,g=.5), S('terkam',5,'akhir',.02,puncak=2.0,g=1.0),
 S('langkah',6,'awal',.25,n=3,jarak=.62,g=.8), S('garuk',6,13,0,n=4,pjg=.6,jarak=.72,g=1.1), S('dawai',6,11,0,dur=3.2,naik=.7,g=.8,benih=8),
 S('dawai',6,7,.10,dur=2.0,naik=.55,g=1.35,benih=31), S('napas',6,8,-.05,g=1.1,pan=.4), S('dentum',6,7,.42,lihat=0,g=.36),
 S('kunci',7,0,-.1,g=.5), S('kunci',7,'akhir',.12,g=.4),
 S('dobrak',8,1,-.47,g=.55), S('dobrak',8,1,-.03,g=1.1), S('derit',8,1,.18,g=1.0), S('garuk',8,7,.1,n=1,pjg=.8,g=.35), S('jeda',8,12,-1.0,dur=1.0,sisa=.4), S('dawai',8,12,.35,dur=3.6,naik=.55,g=1.35,benih=13), S('napas',8,14,0,g=1.2,pan=-.55), S('dentum',8,'akhir',.05,lihat=0,g=.36),
 S('kotakmusik',9,'awal',-.1,sampai={"baris":10,"kata":0,"geser":0},g=.8,pudar=1.2), S('cetik',9,3,0,g=1.0), S('tik',9,3,.55,g=.8), S('cetik',9,3,.95,g=.9), S('dawai',9,4,-.2,dur=2.4,naik=.6,g=.9,benih=17), S('napas',9,5,.1,g=1.0,pan=.4),
 S('dawai',10,1,-.2,dur=2.2,naik=.35,g=1.5,benih=19), S('dentum',10,2,.05,lihat=0,g=.45), S('kunci',10,6,0,g=.6), S('dawai',10,8,0,dur=1.9,naik=.5,g=1.3,benih=37), S('napas',10,9,0,g=1.0,pan=-.4), S('garuk',10,11,-.62,n=1,pjg=.5,g=.9), S('garuk',10,13,.05,n=3,pjg=.6,jarak=.68,g=1.05),
 S('garuk',11,1,0,n=2,pjg=.5,jarak=.9,g=.5), S('porselen',12,0,-.28,g=1.0), S('dawai',12,1,-1.05,dur=3.0,naik=.62,g=1.9,benih=23,geser_nada=.10,terang=2500), S('napas',12,1,-.55,g=1.5,pan=.35), S('dentum',12,1,.45,lihat=0,g=.40),
 S('kunci',13,0,.45,g=.6), S('garuk',13,'akhir',.55,n=1,pjg=.7,g=.9), S('dawai',13,'akhir',.55,dur=2.0,naik=.75,g=1.6,benih=29), S('dentum',13,'akhir',1.45,lihat=0,g=.40)]
for P in L['penutup']: P['durasi']=2.0
for i in (4,9,11): B[i].pop('sobek',None)
B[10]['potong'][0].pop('sobek',None)
json.dump(L,open(p,'w'),ensure_ascii=False,indent=1)
