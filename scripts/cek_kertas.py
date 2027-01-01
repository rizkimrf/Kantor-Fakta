"""Gerbang DNA TERKUNCI 24 DES (panggung kertas & batik) — kasus.sudut = "panggung". Dasar: laporan/2026-12-24/dna-akun.md (16 akun, 25 naskah, 757 video).
Pakai: python3 scripts/cek_kertas.py <folder video>. naskah.json "bentuk": "pendek" = uji 25 Des "satu kata yang kembali" (Bos 01.32), dasar: laporan/2026-12-25/riset-akun-selalu-ramai.md; tanpa linimasa.json hanya naskah & teks yang diperiksa. LULUS = sesuai pola akun yang terbukti, BUKAN jaminan viral."""
import json, re, sys, pathlib

def kata(t): return re.findall(r"[\w'’-]+", t)
AJAK = r"\b(subscribe|like|follow|komen|komentar|share|bagikan|jangan lewatkan|tonton sampai habis|part selanjutnya)\b"
JELAS = r"\b(jadi sebenarnya|artinya|pesan moral|itulah|maka dari itu|sejak saat itu|hikmah|pelajaran)\b"

def periksa(f):
    f = pathlib.Path(f); H = []; T = []
    def cek(k, ok, b=""): H.append((k, bool(ok), b))
    n = json.loads((f / "naskah.json").read_text()); K = n["kasus"]; ada = (f / "linimasa.json").exists(); L = json.loads((f / "linimasa.json").read_text()) if ada else {}; PUTUS = n.get("bentuk") == "putus"; PENDEK = n.get("bentuk") == "pendek" or PUTUS; PANJANG = n.get("bentuk") == "panjang"   # panjang = video 16:9 di atas 8 menit
    B = [b for b in (f / "naskah_suara.txt").read_text().splitlines() if b.strip()]
    siapa = [b.split(":", 1)[0].strip() for b in B]; teks = [re.sub(r"\[[^\]]*\]\s*", "", b.split(":", 1)[1]).strip() for b in B]
    w = [len(kata(t)) for t in teks]; total = sum(w); dialog = sum(a for a, s in zip(w, siapa) if s != "RATIH"); semua = " ".join(teks); hrf = len(semua)
    k0 = re.split(r"(?<=[?!])\s|(?<=[^.]\.)\s", teks[0])[0]
    cek("P1 kalimat pertama diucapkan tokoh (video panjang: langsung kejadian), <= 14 kata", (PANJANG or siapa[0] != "RATIH") and len(kata(k0)) <= 14, f"{siapa[0]}: \"{k0}\"")
    if PENDEK:
        cek(f"P2 {55 if PUTUS else 65}-92 kata dan <= 620 huruf", (55 if PUTUS else 65) <= total <= 92 and hrf <= 620, f"{total} kata, {hrf} huruf")
        tk = K.get("menerkam", "").lower(); im = next((i for i, x in enumerate(teks) if tk and tk in x.lower()), None)
        cek("P19 menerkam <= 34 kata dari awal (±16 dtk)", im is not None and sum(w[:im]) <= 34, f"\"{K.get('menerkam', '')}\" sesudah {sum(w[:im]) if im is not None else '?'} kata")
        cek("P20 kota & tahun tidak diucapkan", not re.search(r"\b(sembilan|delapan) (puluh )?(satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan)\b|\b19\d\d\b", semua.lower()) and not any(x.lower() in semua.lower() for x in K.get("kota_label", "").split(",")[:1] if x), K.get("kota_label", ""))
        if PUTUS:                                                # Bos 30 Des: dasar laporan/2026-12-30/bedah-tonton-habis.md
            BANTAH = r"\b(cicak|tikus|kucing|angin|benang|bocor|kipas|salah (lihat|hitung|dengar)|cuma mimpi|tidur sana)\b"
            cek("P23 baris 2 = kejadian berikutnya, bukan bantahan orang dewasa", siapa[1] in ("RATIH", "TAMU ANAK") and not any(re.search(BANTAH, t.lower()) for t in teks[:4]), f"{siapa[1]}: \"{teks[1]}\"")
            cek("P24 berakhir di kalimat yang kembali, tanpa penutup radio", siapa[-1] != "RATIH" and w[-1] <= 9, f"{siapa[-1]}: \"{teks[-1]}\"")
            cek("P25 masa lalu lewat dialog, Ratih tidak bercerita 'dulu'", not any(x == "RATIH" and re.search(r"\b(dulu|setahun lalu|minggu lalu|sudah sebulan|seminggu)\b", t.lower()) for x, t in zip(siapa, teks)), "")
            cek("P27 baris 1 <= 8 kata (selesai +-3 dtk)", w[0] <= 8, f"{w[0]} kata")
            cek("P28 ada yang bisa diperdebatkan penonton (kasus.debat)", bool(K.get("debat")), str(K.get("debat")))
            cek("P26 kerangka cerita & bingkai 0 dicatat (beda dari 3 cerita sebelumnya)", bool(K.get("kerangka")) and bool(K.get("bingkai0")), str(K.get("kerangka")))
        else: cek("P21 penutup bisa dijawab satu kata, kata itu diucapkan penonton sehari-hari", w[-1] <= 11 and len(K.get("jawaban_satu_kata") or []) >= 2 and bool(K.get("kata_kembali")), f"{K.get('kata_kembali')} -> {K.get('jawaban_satu_kata')}")
        cek("P22 kalimat 1 punya hal yang bertentangan (bentuk putus: atau larangan/kejadian langsung)", bool(re.search(r"\b(padahal|kok|tapi)\b" + (r"|\b(jangan|ada)\b|\byang .*\bsiapa\b" if PUTUS else ""), teks[0].lower())), f"\"{teks[0]}\"")
    elif PANJANG: cek("P2 700-1.100 kata", 700 <= total <= 1100, f"{total} kata, {hrf} huruf")
    else: cek("P2 100-145 kata dan <= 1.050 huruf", 100 <= total <= 145 and hrf <= 1050, f"{total} kata, {hrf} huruf")
    cek(f"P3 dialog >= {15 if PANJANG else 25}% kata, >= 3 suara", dialog / total >= (.15 if PANJANG else .25) and len(set(siapa)) >= 3, f"{100 * dialog / total:.0f}% dialog, {sorted(set(siapa))}")
    b = K.get("kebohongan", ""); kena = [i for i, t in enumerate(teks) if b and all(q.lower() in t.lower() for q in b.split("|"))]
    awal_ok = kena and (kena[0] <= 1 if K.get("gema_dari") == "awal" else (.1 if PANJANG else .3) <= kena[0] / len(B) <= .7)   # 24 Des malam: K07 memakai kalimat anak di detik 0 yang kembali sebagai jawaban
    TERBUKA = PUTUS and K.get("akhir") == "terbuka"              # Bos 30 Des 12.09: 1 dari 4 cerita, satu hal saja yang tidak dijawab
    if TERBUKA: cek("P29 akhir terbuka: kalimat terakhir pertanyaan tokoh, dua dugaan & gambar akhir dicatat", teks[-1].endswith("?") and siapa[-1] != "RATIH" and " atau " in K.get("debat", "") and bool(K.get("bingkai_akhir")), K.get("debat", ""))
    cek("P4 kalimat/kebohongan yang menghantui kembali di akhir", len(kena) >= 2 and awal_ok and kena[-1] >= len(B) - (len(B) // 4 if PANJANG else 3), f"\"{b}\" di baris {[i + 1 for i in kena]} dari {len(B)}")
    if not PUTUS: cek("P5 penutup Ratih: satu pertanyaan, tanpa ajakan", siapa[-1] == "RATIH" and teks[-1].endswith("?") and w[-1] <= 14 and not re.search(AJAK, semua.lower()), f"\"{teks[-1]}\"")
    cek("P6 tidak menjelaskan / menasihati", not re.search(JELAS, semua.lower()), "")
    cek("P7 emosi, penerima kiriman, >= 3 pemicu, orisinalitas dicatat", all(K.get(x) for x in ("emosi", "dikirim_ke", "makhluk", "orisinal")) and len(K.get("pemicu_komentar") or []) >= 3, "")
    if ada: cek("P8 gaya kertas & batik (terkunci s.d. 24 Jan 2027)", L.get("gaya_visual") == "kertas" and (f / "adegan.py").exists(), str(L.get("gaya_visual")))
    if ada and not PANJANG: sy = [y for b_ in L["baris"] for y in (b_.get("sub_y", 1236), *(b_.get("sub_y_ptg") or {}).values())]; cek("P9 teks bawah di zona aman (tengah 1.100-1.440)", all(1100 <= y <= 1440 for y in sy), f"{min(sy)}-{max(sy)}")
    if ada: cek("P10 ada hening sebelum kebenaran/kebohongan kembali", any(s["jenis"] == "jeda" and s.get("baris", 0) >= len(B) // 2 for s in L.get("sfx", [])), "")
    if ada: cek("P11 kecepatan suara tidak dipaksa (<= 1,08)", max([L.get("cepat", 1)] + [b_.get("cepat", 1) for b_ in L["baris"]]) <= 1.08, "")
    try:
        j0 = re.sub(r"#\S+", "", json.loads((f / "unggah.json").read_text())["youtube"]["judul"]).split("|")[0].strip(); hb = sum(c.isupper() for c in j0) / max(1, sum(c.isalpha() for c in j0))
        cek("P12 judul <= 60 huruf, bukan huruf besar semua", len(j0) <= 60 and hb < .5, f"\"{j0}\" ({len(j0)})")
    except Exception as e: T.append(("P12", str(e)[:60]))
    r = f / "_kerja/rencana.json"
    if r.exists():
        R = json.loads(r.read_text()); t = sorted({0, R["dur"]} | {s["a"] for s in R["seg"]} | {s["a"] + v for s in R["seg"] for v in s.get("p", {}).values() if isinstance(v, (int, float)) and s["a"] + v < R["dur"]})
        j = [round(b_ - a, 1) for a, b_ in zip(t, t[1:])]; bt = 8.5 if PANJANG else 6.5; cek(f"P13 kejadian baru yang terlihat tiap <= {bt} dtk", max(j) <= bt, f"paling lama {max(j)} dtk; {len(R['seg'])} adegan")
    z = f / "_kerja/_lapis.npz"
    if z.exists() and r.exists():
        import numpy as np
        Z = np.load(z); sr = 44100 / 8; db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); V, E = [], []
        for c in R["cap"]:
            a, b_ = int(max(0, c["a"] + .08) * sr), int((c["b"] - .2) * sr)
            if b_ - a > 400: V.append((db(Z["vo"][a:b_, 1]), " ".join(c["kata"]))); E.append((db(Z["vo"][a:b_, 0]) - db(Z["fx"][a:b_, 0]), " ".join(c["kata"])))
        if PANJANG:                                              # 31 Des (Bos 18.54): dengan ±250 potongan, batas 8 dB antar-ujung memaksa suara datar (LRA 2,9); video panjang butuh malam yang pelan dan malam yang keras (LRA 4,5-6)
            m = float(np.median([q[0] for q in V])); cek("P14 semua ucapan terdengar di HP (paling pelan <= 5,5 dB di bawah nilai tengah, paling keras <= 6 dB di atasnya)", min(V)[0] >= m - 5.5 and max(V)[0] <= m + 6, f"nilai tengah {m:.0f} dB; paling pelan {min(V)[0]:.1f} dB \"{min(V)[1]}\"; paling keras {max(V)[0]:.1f} dB \"{max(V)[1]}\"")
        else: cek("P14 semua ucapan terdengar di HP (selisih paling keras-paling pelan <= 8 dB)", max(V)[0] - min(V)[0] <= 8, f"paling pelan {min(V)[0]:.0f} dB \"{min(V)[1]}\"; paling keras {max(V)[0]:.0f} dB")
        cek("P15 efek >= 8 dB di bawah suara tokoh", min(E)[0] >= 8, f"paling dekat {min(E)[0]:.0f} dB \"{min(E)[1]}\"")
    v = f / "final.mp4"
    if v.exists():
        import numpy as np, cv2
        c = cv2.VideoCapture(str(v)); N = int(c.get(7)); fps = c.get(5); D = N / fps
        lo, hi = (34, 54) if PENDEK else (480, 780) if PANJANG else (60, 84); cek(f"P16 durasi {lo}-{hi} dtk", lo <= D <= hi, f"{D:.1f} dtk, {total / D:.2f} kata/dtk"); X = []
        for i in range(0, N, max(1, int(fps / 2 * (4 if PANJANG else 1)))):
            c.set(1, i); ok, im = c.read()
            if ok: X.append(cv2.cvtColor(cv2.resize(im, (108, 192) if im.shape[0] > im.shape[1] else (192, 108), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB)[:, :, 0].astype(float).mean() / 2.55)
        cek("P17 terang rata-rata >= 28, 3 detik pertama >= 30", np.mean(X) >= 28 and np.mean(X[:6]) >= 30, f"rata-rata {np.mean(X):.0f}, 3 dtk pertama {np.mean(X[:6]):.0f}, paling gelap {min(X):.0f} di {X.index(min(X)) / 2:.1f} dtk")
        cek("P18 tidak ada bagian lebih gelap dari 14", min(X) >= 14, f"{min(X):.0f}")
    else: T.append(("P16-P18", "menunggu final.mp4"))
    gagal = [h for h in H if not h[1]]; print(f"CEK KERTAS — {f.name}: {'LULUS' if not gagal else 'TIDAK LULUS'} ({len(H) - len(gagal)}/{len(H)})")
    for k, ok, b in H: print(f"  [{'OK' if ok else 'X '}] {k}" + (f" — {b}" if b else ""))
    for k, b in T: print(f"  [..] {k}: {b}")
    return not gagal

if __name__ == "__main__": sys.exit(0 if periksa(sys.argv[1]) else 1)
