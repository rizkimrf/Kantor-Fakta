import json
Q=json.load(open('/home/claude/repo-kantor/laporan/2026-12-24/kerja/v5/k07/linimasa.json')); L={k:Q[k] for k in ('label','label_mulai','gaya_sub','gaya_visual','hook_penuh','nama_tamu','cepat','jeda','jeda_napas_maks','maxrate','nada','fps','mengalah','dengung','batas_lapis')}
L['seed']=51; L['latar']=dict(Q['latar'],hujan=-31,angin=-35,derit=None); L['penutup']=[{"adegan":"radio","lanjut":True,"durasi":2.05,"jeda":.25,"tegang":.25}]
def B(ad,teg,jd,p,sub,**k): return {"adegan":ad,"tegang":teg,"jeda":jd,"p":p,"sub_akhir":sub,"sub_y":1400,"tr":0,"gerak":"diam",**k}
L['baris']=[
 B('panggil',.15,0,{"manggil":"k:3","pagar":"k:5"},[4,7]),
 B('larang',.25,.16,{"jangan":"k:3","itu":"k:5"},[4,7]),
 B('suara',.3,.22,{"ibu":"k:3"},[3]),
 B('hujan_lagi',.4,.34,{"suara":"k:3","kali":"k:6"},[2,5,7,9],keras_kata={'6-7':4,'8-9':8}),
 B('jawab',.5,.30,{},[1]),
 B('yogya',.1,1.30,{"kata":"k:3","tidak":"k:7","tapi":"k:11","nama":"k:16","panggil":"k:18"},[2,6,10,15,18,20],cepat=1.04,sobek=.45),
 B('angin',.2,.24,{"tidur":"k:3"},[2,3]),
 B('jejak',.4,.34,{"buka":"k:1","cuma":"k:6","gudang":"k:11"},[2,5,9,11],cepat=1.04),
 B('gudang',.35,.30,{"basah":"k:6","kado":"k:9"},[1,4,6,8,12],cepat=1.04),
 B('pulang',.3,.26,{"pulang":"k:3"},[3]),
 B('setahun',.45,.42,{"ibu":"k:5","manggil":"k:6","bapak":"k:10","tapi":"k:12","tidak":"k:14"},[1,4,9,11,15],cepat=1.04,sobek=.45),
 B('semalam',.4,.34,{"tadi":"k:9","bapak":"k:14"},[3,8,12,14,16],cepat=1.04,keras_kata={'9-12':3,'15-16':2.5}),
 B('cuma_angin',.5,.32,{},[1]),
 B('radio',.3,.45,{"tanya":"k:4"},[3,5],jeda_kata={"4":.35})]
def S(j,b,w,ge=0,**k): return {"jenis":j,"baris":b,"kata":w,"geser":ge,**k}
D=lambda b,w,ge,dur,naik,g,benih,**k: S('dawai',b,w,ge,dur=dur,naik=naik,g=g,benih=benih,**k); N=lambda b,w,ge,g,pan: S('napas',b,w,ge,g=g,pan=pan)
L['sfx']=[S('dentum',0,'awal',0,lihat=0,g=.40),S('bisik',0,3,-.2,dur=1.6,pan=.5,g=1.0),D(0,5,-.3,2.6,.6,1.2,81),N(0,6,.1,1.0,.4),
 D(1,5,-.2,2.6,.7,1.3,83),S('dentum',1,'akhir',.02,lihat=0,g=.34),S('bisik',2,1,0,dur=1.8,pan=-.5,g=1.0),D(2,1,0,2.2,.7,1.1,85),
 S('guntur',3,0,.1,g=.8),S('bisik',3,3,.2,dur=1.6,pan=.5,g=1.0),D(3,6,0,3.4,.85,1.1,87,geser_nada=.08),N(3,8,0,.8,.45),
 S('jeda',4,'akhir',0,dur=.55,sisa=.5),S('terkam',5,'awal',-.52,dur=.70,puncak=1.5,g=.9),D(4,'akhir',.05,1.1,.8,1.5,88,geser_nada=.1,terang=2600),
 S('kotakmusik',5,3,-.3,sampai={"baris":5,"kata":10,"geser":.1},g=.8),S('jarum',5,11,0,dur=2,g=.8),S('detak',5,11,0,n=4,jarak=.75,serang=.03,g=.5),S('bisik',5,18,-.1,dur=1.4,pan=.5,g=1.0),D(5,16,0,3.0,.6,1.1,91),
 S('sapu',6,0,.2,n=1,pjg=.95,g=.8),D(6,3,-.2,1.6,.5,1.3,93),
 S('derit',7,1,-.1,g=1.0),S('langkah',7,7,0,n=6,jarak=.30,g=.7,pan=.3),D(7,6,0,3.4,.8,1.3,95),S('dentum',7,'akhir',.02,lihat=0,g=.34),
 S('detak',8,2,0,n=3,jarak=.7,serang=.03,g=.45),D(8,9,0,2.8,.8,1.3,97),S('kotakmusik',8,9,0,sampai={"baris":9,"kata":0,"geser":0},g=.7),
 S('jeda',10,'awal',-.42,dur=.6,sisa=.4),S('jarum',10,0,.1,dur=2,g=.8),S('jeda',10,14,-.45,dur=.6,sisa=.4),S('guntur',10,5,-.2,g=.7),S('detak',10,10,0,n=6,jarak=.70,serang=.03,g=.6),D(10,12,0,2.6,.7,1.2,99),S('sapu',10,14,-.3,n=1,pjg=.9,g=.8),S('dentum',10,'akhir',.05,lihat=0,g=.40),
 S('kotakmusik',11,0,0,sampai={"baris":11,"kata":8,"geser":.1},g=.7),S('jarum',11,9,.1,dur=2,g=.7),S('bisik',11,14,0,dur=1.4,pan=.5,g=1.1),D(11,12,0,3.4,.85,1.5,101,geser_nada=.1),N(11,15,0,1.2,.4),
 S('jeda',12,'awal',-.32,dur=.5,sisa=.4),D(12,'awal',0,2.0,.7,1.6,103,geser_nada=.1,terang=2500),N(12,1,-.2,1.4,-.45),
 S('kotakmusik',13,0,0,sampai={"baris":13,"kata":4,"geser":0},g=.7),D(13,'akhir',.45,2.1,.75,1.7,105),N(13,'akhir',.5,1.2,.4),S('dentum',13,'akhir',1.45,lihat=0,g=.4)]
json.dump(L,open('/home/claude/repo-kantor/laporan/2026-12-24/kerja/v5/k05/linimasa.json','w'),ensure_ascii=False,indent=1)
