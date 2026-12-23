"""Tetap menonton (tangkapan layar Studio Bos) lawan jenis kalimat pertama. Sumber: laporan/2026-12-19/bedah-total.md, CLAUDE.md, data/snapshot_youtube.csv."""
import statistics as st, itertools
D=[("Surat tua itu tahu semua lagu yang kami putar malam ini.",76.7,"A"),("Ada surat untuk radio kami. Dikirim sebelum radio ini ada.",63.6,"A"),
("Radio kakek itu pernah dijual adikku, tujuh tahun lalu.",55.2,"A"),("Semua telepon di studio berdering. Termasuk yang kabelnya sudah dicabut.",52.1,"A"),
("Kursi siaranku penuh goresan angka. Malam ini goresannya bertambah sendiri.",50.4,"A"),("Jam studio kami macet di 1.13. Malam ini jarumnya jalan sendiri.",50.1,"A"),
("Jangan bersiul setelah magrib. Yang membalas... akan datang.",51.2,"D"),
("Malam itu jam studio berhenti di 1.13. Padahal kami belum mulai siaran.",42.7,"B"),("Jarum jam dinding studio berhenti lagi. Persis kayak kemarin.",40.5,"B"),("Rekaman semalam masih ada di laptop. Jam 1.13.",39.8,"B"),
("Suara Upik datang dari bawah lantai studio kami.",47.7,"C"),("Kakek di pintu studio membawa radio milik Upik.",43.0,"C"),("Radio saku Upik memutar suaraku. Kalimat yang belum kuucapkan.",36.3,"C"),("Jam satu kurang lima, Upik hilang.",27.1,"C")]
N={"A":"benda biasa + hal mustahil, tanpa nama","B":"suasana/waktu dulu, keanehan belakangan","C":"memakai nama tokoh yang belum dikenal","D":"larangan (pamali)"}
for k in "ADBC":
    v=[x[1] for x in D if x[2]==k]; print(N[k],'|',len(v),'video | rata-rata',round(st.mean(v),1),'| rentang',min(v),'-',max(v))
a=[x[1] for x in D if x[2]=="A"]; b=[x[1] for x in D if x[2] in "BC"]
s=a+b; o=st.mean(a)-st.mean(b); c=0;n=0
for idx in itertools.combinations(range(len(s)),len(a)):
    g=[s[i] for i in idx]; h=[s[i] for i in range(len(s)) if i not in idx]; n+=1; c+=(st.mean(g)-st.mean(h))>=o-1e-9
print(f"A lawan B+C: selisih {o:.1f} poin; peluang kebetulan (uji acak {n} susunan) {c/n:.4f}")
