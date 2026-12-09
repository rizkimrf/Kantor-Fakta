import re, difflib, json
def norm(s):
    s=s.lower(); s=re.sub(r"\[[^\]]*\]","",s)
    s=s.replace("1 lewat 13","satu lewat tiga belas").replace("gak","nggak").replace("tau","tahu").replace("sampe","sampai").replace("pake","pakai").replace("nafas","napas")
    return re.findall(r"[a-z]+",s)
naskah={}
for k,f in [("PT-01","/home/claude/repo-kantor/antrean/2026-12-10_pt-01-penelepon-0113/naskah_suara.txt"),("PT-02","/home/claude/repo-kantor/antrean/2026-12-11_pt-02-log-kosong/naskah_suara.txt")]:
    naskah[k]=[l.split(":",1) for l in open(f).read().splitlines() if l.strip()]
asr={"PT-01":"""Jarum jam cleaning studio berhenti lagi, 1 lewat 13, persis kayak kemarin.
Masih ada yang belum tidur? Hujan begini biasanya yang nelpon cuma bapak-bapak ronda.
Radio Kentongan, selamat malam, dengan siapa ini?
Ratih, suaramu malam ini lebih pelan dari biasanya.
Maaf pak, saya belum sebut nama loh.
Aku selalu dengar kamu, dari dulu.
Paling iseng, rat. Pendengar lama suka hafal nama penyiar, tapi nomornya gak masuk log, kolomnya kosong.
Pak, nelpon dari mana? Suaranya kok dekat sekali.
Dari jam yang berhenti itu. Aku nunggu kamu di sana.
Ratih, wedang jahe. Jaran sambil melamun, nanti masuk angin.
Dia juga, mukamu pucat kayak tahu basi.
Radio Ubi nyala sendiri, suara Kak Ratih.
Tapi Kak Ratih kan dari tadi diam.
Bing, ayo itu belum ada kesempatan.
Kan Bing, sekarang. Teleronnya masih ngambung, kan kabelnya baru kucabut dari tadi.
Tolong, Mbaknya siapa? Kok tau nama saya?
Hai, pipip salam.""","PT-02":"""Rekaman semalam masih ada di laptop, jam 1 lewat 13.
Tapi di buku log gak ada nomor masuk, Dot.
Kolomnya kosong melompong. Makanya, aku penasaran.
Semua teleponku rekam otomatis. Dengar baik-baik ya.
Tati, suaramu malam ini lebih pelan dari biasanya.
Itu dia, suaranya datar banget, kayak orang gak nafas.
Bukan itu, Rat. Dengar yang di belakangnya.
Suaranya aku kecilkan. Desis di belakangnya, aku besarkan.
Api, Kak Rati, jangan diangkat.
Itu bukan buat kakak. Suara upik.
Upik dari tadi di warung, Rat. Sama Nek Ijah.
Pintu studio juga aku tutup rapat. Upik tidurnya kayak kerbau habis bajak sawah.
Nenek sampe selimuti pake sarung. Tapi radionya kok ada bedanya?
Ini sudah nenek simpan di laci. Putar lagi, bagian paling akhir, yang tadi kepotong.
Rekamannya lebih panjang dari teleponnya. Teleponnya sudah putus.
Rekamannya jalan terus. Ada suara orang dari kertas.
Banget. Alamat kainnya mana?
Si untuh! Sobekannya ada di tanganku!"""}
out={}
for k in naskah:
    ref=[]; owner=[]
    for i,(sp,tx) in enumerate(naskah[k]):
        w=norm(tx); ref+=w; owner+=[i]*len(w)
    hyp=norm(asr[k])
    sm=difflib.SequenceMatcher(a=ref,b=hyp,autojunk=False)
    ok=[False]*len(ref)
    for a,b,n in sm.get_matching_blocks():
        for j in range(n): ok[a+j]=True
    per=[]
    for i,(sp,tx) in enumerate(naskah[k]):
        idx=[j for j,o in enumerate(owner) if o==i]; acc=sum(ok[j] for j in idx)/len(idx)
        per.append((i+1,sp.strip(),"bisik" if "whisper" in tx else "", round(acc*100), tx.split("]")[-1].strip()[:60]))
    tot=sum(ok)/len(ref)
    w=[p for p in per if p[2]=="bisik"]; nw=[p for p in per if p[2]!="bisik"]
    import statistics as st
    print(k, "total kata benar", round(tot*100,1), "| bisik", round(st.mean([p[3] for p in w]),1), "n", len(w), "| biasa", round(st.mean([p[3] for p in nw]),1), "n", len(nw))
    for p in per:
        if p[3]<80: print("   ", p)
    out[k]=dict(total=round(tot*100,1),bisik=round(st.mean([p[3] for p in w]),1),biasa=round(st.mean([p[3] for p in nw]),1),baris=per)
json.dump(out,open("akurasi.json","w"),ensure_ascii=False,indent=1)
