"""Cek RESEP VIRAL pada naskah Shorts (batas terukur, bukan skor buatan sendiri).
Pakai: python scripts/cek_standar.py antrean/<folder>
Aturan lengkap: .claude/skills/naskah-viral/referensi/resep-viral.md (keputusan Bos 28 Nov 2026)
naskah.json wajib punya "format_resep": "kamu-yang-bikin" (format A) atau "katanya-ternyata" (format B).
RADIO KENTONGAN (Bos 5 Des 2026): format horor "pendengar-terakhir" (fiksi bersambung), "telepon-masuk" (kiriman penonton),
"belum-terjawab" (misteri nyata, tetap wajib tabel klaim). Aturan: .claude/skills/kentongan-inti/SKILL.md
DNA 13 Des (Bos): format utama "satu-kasus" = Satu Malam, Satu Kasus (gerbang S1-S11, skill kentongan-inti §DNA 13 DES).
STANDAR 24 DES: naskah.json "pembuka": "kejadian" = kejadian aneh di detik 0, latar paling cepat detik 12, 45-60 dtk (16/16 video horor kita bocor terbesar di detik 5-8 saat perkenalan). Wajib untuk semua kasus mulai K04 versi 2.
Dokumen DNA: https://claude.ai/artifact/WdH2y5TbUav1JFmDsKUBUw
"""
import json, re, sys, pathlib

KATA_PER_DTK = {"kamu-yang-bikin": 2.4, "katanya-ternyata": 2.4, "pendengar-terakhir": 2.2, "telepon-masuk": 2.1, "belum-terjawab": 2.1,
                "satu-kasus": 2.1}  # DNA 13 Des: Ratih 2,0-2,4 kata/dtk + jeda sebelum kata kunci
HOROR = ("pendengar-terakhir", "telepon-masuk", "belum-terjawab", "satu-kasus")
FIKSI = ("pendengar-terakhir", "telepon-masuk", "satu-kasus")
DNA = ("satu-kasus", "telepon-masuk", "belum-terjawab")  # Bos 13 Des 22.53: DNA jadi format utama SEMUA serial  # diukur dari 3 video viral: 2,7 / 1,8 / 2,2 kata per dtk
CELAH_MAKS_DTK = 18  # video viral: masalah/celah baru tiap 8-18 dtk
DURASI_MAKS_DTK = 58     # 29 Nov: pemenang 0:53-1:00
TEMPO_MIN = 2.2          # kata/dtk; T-07 2,0 kata/dtk terasa lambat/ngantuk, pemenang ±2,3-2,4
RAGU = r"\b(umumnya|biasanya|tergantung|ada yang|kira-kira|dugaan|diduga|menduga|mungkin|sebagian|kadang|tiap hp beda|bisa jadi)\b"
TERLARANG = r"\b(subscribe|like|follow|komen|komentar|kirim ke|share|bagikan|kirim cerita|kirim ceritamu|jangan lewatkan|easter egg|perhatikan petunjuk|part selanjutnya|tonton sampai habis)\b"
BELOKAN = ("malam", "pelan", "sejak", "lalu", "pagi", "sampai", "dari", "...", "tapi", "terus", "masalahnya", "padahal", "anehnya", "kenapa", "gimana", "bukan", "ternyata", "makanya", "kok", "lho", "eh", "tiba-tiba")
FORMAT = {
    # Data Studio 29 Nov (25 Shorts, 28 hari): rata-rata DITONTON ±38 dtk di semua video.
    # Video <=1:00 median 64% (5 dari 5 video >70% ada di sini); video >=1:08 median 51%, tidak ada yang >66%.
    # Pemenang (pintu minimarket 81%, barcode 77%, jari keriput 74%) = 124-126 kata, 53-60 dtk. Batas lama 170-300 kata DICABUT.
    "kamu-yang-bikin": {"kata": (105, 300), "nama": "A KAMU YANG BIKIN"},  # >130 kata hanya sah dengan rantai kegagalan (A5),
    "katanya-ternyata": {"kata": (105, 130), "nama": "B KATANYA vs TERNYATA"},
    # Bedah 10 video viral horor (Bos 5 Des): pemenang niche cerita 85-177 dtk -> cerita 150-260 kata (70-120 dtk)
    "pendengar-terakhir": {"kata": (150, 260), "nama": "PENDENGAR TERAKHIR (fiksi bersambung)"},
    "telepon-masuk": {"kata": (120, 220), "nama": "TELEPON MASUK (kiriman penonton, DNA 13 Des)"},
    "belum-terjawab": {"kata": (120, 220), "nama": "BELUM TERJAWAB (misteri nyata, DNA 13 Des)"},
    # DNA 13 Des: bagian 70-90 dtk. Pemenang niche: Kelir Malam bagian 73-86 dtk; contoh Kasus 01 = 126 kata ±68 dtk
    # 24 Des: pembuka "kejadian" 45-60 dtk = 90-130 kata (dulu 120-220)
    "satu-kasus": {"kata": (90, 220), "nama": "SATU MALAM, SATU KASUS (DNA 13 Des)"},
}
# ---- DNA 13 Des (format satu-kasus) ----
KASUS_CELAH_DTK = 10      # kata belokan / pergantian suara paling lambat tiap 10 dtk
KASUS_DURASI_MAKS = 90
KASUS_TEMPO = (1.7, 2.6)  # kata/dtk video jadi (Ratih 2,0-2,4 + jeda & kartu tanpa suara)
PANTANGAN = r"\b(jangan|pantang|pamali|tidak boleh|nggak boleh|gak boleh|ndak boleh|dilarang|kalau|kalo|satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|sebelas|belas|puluh|ratus|ribu)\b|\d"
MASA_LALU = r"\b(semalam|tadi|kemarin|(?<!cek )(?<!minum )(?<!tunggu )dulu|dahulu|biasanya|ceritanya|waktu itu|sejak|konon|suatu hari|suatu malam|pada suatu)\b"
# 24 Des: kalimat latar/perkenalan yang tidak boleh terdengar sebelum detik 12 bila pembuka = "kejadian"
LATAR_AWAL = r"\b(malam ini,|namanya|namaku|perkenalkan|tinggal (di|bersama|sendiri)|kerja (malam|di)|bekerja|di (sebuah|kota|desa|kampung|rumah cuma)|baru (pindah|dimakamkan|menikah)|umur\w*|sudah (setahun|sebulan|seminggu|lama)|suatu)\b"
LATAR_MIN_DTK = 12
# 24 Des riset akar masalah (laporan/2026-12-24/akar-masalah-youtube.md): naskah sudut "aku"
AKU_KATA, AKU_TEMPO, AKU_DURASI = (60, 100), (1.45, 2.6), 48
KELUARGA = {"ibu", "bapak", "ayah", "nenek", "kakek", "kakak", "adik", "mama", "papa", "mbah", "nak", "bu", "pak", "padahal"}
POTRET = ("ratih", "dodi", "nek", "upik", "lebar", "lampustudio", "onairlampu", "putarsiar", "pemancar", "rencanasiar", "jam", "jam12", "jam14", "akhir")


def kalimat(teks):
    return [k.strip() for k in re.split(r"(?<=[.?!…])\s+", teks) if k.strip()]


def kata(t):
    return re.findall(r"[\w'’-]+", t)


def gerbang_kasus(f, n, adegan, narasi_semua, ks, w, total, kpd, tsuara, durasi_nyata, cek, tunda, fmt="satu-kasus"):
    """DNA 13 Des (Bos): gerbang S1-S12 untuk semua serial DNA. Sumber: dokumen DNA §Gerbang mutu baru & §Audit suara."""
    produksi = (f / "final.mp4").exists()
    def perlu(path, kode):
        if path.exists(): return True
        if produksi: cek(kode, False, f"{path.name} tidak ada")
        else: tunda.append((kode, f"menunggu {path.name} (tahap produksi)"))
        return False
    K = n.get("kasus") or {}
    k1 = ks[0] if ks else ""
    bagian = int(K.get("bagian") or 1)
    kejadian = n.get("pembuka") == "kejadian"
    if kejadian:
        kp, ld = K.get("kejadian_pertama") or {}, K.get("latar_detik")
        cek("S1 detik 0 = kejadian aneh, bukan larangan/perkenalan (<= 12 kata)", kp.get("apa") and float(kp.get("detik", 99)) <= 1 and len(kata(k1)) <= 12 and not re.match(r"(jangan|kalau|konon|katanya|malam ini)\b", k1.lower()), f"\"{k1}\"")
        awal12 = " ".join(w[:int(LATAR_MIN_DTK * kpd)]).lower(); la = re.findall(LATAR_AWAL, awal12)
        cek(f"S14 latar (siapa, di mana, kenapa) paling cepat detik {LATAR_MIN_DTK}", not la and ((ld is None and K.get("tanpa_latar") is True) or (ld is not None and float(ld) >= LATAR_MIN_DTK)), f"latar_detik {ld}{' (tanpa_latar)' if K.get('tanpa_latar') else ''}; kata latar di awal: {la[:3] or '-'}")
        cek("S15 kalimat terakhir pernyataan yang bisa dikutip, bukan pertanyaan", ks and not ks[-1].strip().endswith("?"), f"\"{ks[-1] if ks else ''}\"")
        if K.get("sudut") in ("aku", "kamu"):   # orang asing harus paham kalimat 1: benda/keluarga + hal mustahil, tanpa nama tokoh
            tiga = " ".join(ks[:4]); nama = [x for i, x in enumerate(re.findall(r"(?<![.?!…] )(?<!^)\b[A-Z][a-z]+", tiga)) if x.lower() not in KELUARGA]
            cek("S17 4 kalimat pertama tanpa nama tokoh (43 video: horor bernama 35,9% bertahan, tanpa nama 45,3%)", not nama and not K.get("nama_tokoh"), f"nama: {nama or '-'}")
            pola = r"\b(kamu|\w+mu)\b" if K["sudut"] == "kamu" else r"\b(aku|\w+ku)\b"
            cek(f"S18 sudut \"{K['sudut']}\" + hal mustahil di 2 kalimat pertama", re.search(pola, " ".join(ks[:2]).lower()), f"\"{' '.join(ks[:2])}\"")
            cek(f"S19 durasi <= {AKU_DURASI} dtk", (durasi_nyata or total / 1.75) <= AKU_DURASI, f"{durasi_nyata or total / 1.75:.1f} dtk")
        cek("S16 emosi utama & calon penerima kiriman dicatat (kasus.emosi, kasus.dikirim_ke)", K.get("emosi") and K.get("dikirim_ke"), f"{K.get('emosi')} -> {K.get('dikirim_ke')}")
    else:
        cek("S1 kalimat 1 = pantangan atau keanehan berangka (<= 12 kata)", re.search(PANTANGAN, k1.lower()) and len(kata(k1)) <= 12, f"\"{k1}\"")
    # S2: 10 dtk pertama tanpa latar/masa lalu. Bagian 2 dst.: kalimat rekap pertama boleh ("Kemarin Salma memeluk ...")
    mulai = len(kata(k1)) if bagian > 1 else 0
    jendela = " ".join(w[mulai:int(10 * kpd)]).lower()
    if kejadian: jendela = re.sub(r"\byang tadi\b", "yang", jendela)   # menunjuk benda ("kuku yang tadi ia buang"), bukan kilas balik
    ml = re.findall(MASA_LALU, jendela)
    cek(f"S2 detik 0-10 tanpa latar & masa lalu{' (setelah kalimat rekap)' if bagian > 1 else ''}", not ml, f"{ml[:4]}" if ml else "ok")
    # S3: Ratih satu-satunya narator; maks 2 suara lain, masing-masing maks 2 baris
    konf = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data/suara_tokoh.json").read_text(encoding="utf-8"))
    alias = sorted(konf["alias"].items(), key=lambda x: -len(x[0]))
    hitung, baris_ = {}, {}
    for b in [b for b in tsuara.splitlines() if b.strip()]:
        siapa, isi = konf["bawaan"], b.strip()
        for a, kode in alias:
            m = re.match(rf"\s*{re.escape(a)}\s*:\s*(.*)", b, re.I)
            if m: siapa, isi = kode, m.group(1); break
        hitung[siapa] = hitung.get(siapa, 0) + len(kata(re.sub(r"\[[^\]]*\]", "", isi)))
        baris_[siapa] = baris_.get(siapa, 0) + 1
    semua = sum(hitung.values()) or 1
    lain = {k: v for k, v in baris_.items() if k != "ratih"}
    porsi = hitung.get("ratih", 0) / semua
    cek("S3 Ratih >= 80% kata; maks 2 suara lain x 2 baris", tsuara and porsi >= .8 and len(lain) <= 2 and all(v <= 2 for v in lain.values()),
        f"Ratih {porsi:.0%}; suara lain {lain or '-'}" if tsuara else "naskah_suara.txt belum ada")
    # S7-S10 dari naskah.json
    pk = K.get("pemicu_komentar") or []
    cek("S7 minimal 3 pemicu komentar tercatat (kasus.pemicu_komentar)", len(pk) >= 3, f"{len(pk)}: {pk[:3]}")
    dtk = [a.get("dtk") for a in adegan]
    rencana = all(isinstance(x, (list, tuple)) and len(x) == 2 for x in dtk) and bool(dtk)
    dur = durasi_nyata or (float(dtk[-1][1]) if rencana else total / kpd)
    dj = (K.get("detail_janggal") or {})
    pos = float(dj.get("detik", -1)) / dur if dur else -1
    lo8, hi8 = (.15, .75) if kejadian else (.35, .65)   # 24 Des: kebocoran terbesar di detik 5-10, jadi detail boleh ditanam lebih awal
    cek(f"S8 detail janggal tercatat di {lo8:.0%}-{hi8:.0%} durasi", dj.get("deskripsi") and lo8 <= pos <= hi8, f"detik {dj.get('detik')} = {pos:.0%} dari {dur:.0f} dtk")
    it = [i for i, a in enumerate(adegan) if a.get("twist")]
    if not it:
        cek("S9 twist ditandai (adegan \"twist\": true)", False, "tidak ada adegan twist")
    else:
        i = it[0]
        if rencana:
            awal, ekor = float(dtk[i][0]) / float(dtk[-1][1]), float(dtk[-1][1]) - float(dtk[i][1])
            bukti = f"twist mulai detik {dtk[i][0]} ({awal:.0%}), ekor {ekor:.1f} dtk (rencana dtk adegan)"
        else:
            sebelum = sum(len(kata(t)) for _, t in narasi_semua[:i]); sesudah = sum(len(kata(t)) for _, t in narasi_semua[i + 1:])
            awal, ekor = sebelum / max(total, 1), sesudah / kpd
            bukti = f"twist di kata ke-{sebelum} ({awal:.0%}), ekor ±{ekor:.1f} dtk (perkiraan dari jumlah kata)"
        cek("S9 twist setelah 70% dan ekor <= 8 dtk", awal >= .70 and ekor <= 8, bukti)
    total_bagian = int(K.get("total_bagian") or 1)
    if bagian < total_bagian:
        bb = (K.get("bagian_berikut") or "").strip()
        cek("S10 kartu akhir menyebut judul bagian berikutnya (2-6 kata)", 2 <= len(kata(bb)) <= 6, f"\"{bb}\"")
    # S4-S6 dari linimasa.json (dibuat Kiki di tahap produksi)
    lp = f / "linimasa.json"
    if perlu(lp, "S4-S6, S12, S13 linimasa DNA"):
        _cek_linimasa(f, json.loads(lp.read_text(encoding="utf-8")), cek)   # 14 Des: satu sumber untuk kasus & susun ulang
    # S11: keterangan wajib di deskripsi per serial (paket unggah dibuat Rudi di tahap review)
    wajib = {"satu-kasus": ("cerita fiksi",), "telepon-masuk": ("diadaptasi", "izin"), "belum-terjawab": ("sumber",)}[fmt]
    pu = next((x for x in (f / "paket_unggah.md", f / "seo.md") if x.exists()), f / "paket_unggah.md")
    if perlu(pu, "S11 keterangan deskripsi"):
        isi = pu.read_text(encoding="utf-8").lower()
        cek(f"S11 deskripsi memuat {' + '.join(wajib)}", all(x in isi for x in wajib), pu.name)


def gerbang_suntingan(folder):
    """14 Des (Bos: video stok disusun ulang dengan DNA TANPA kredit). Hanya gerbang yang bisa dipenuhi tanpa suara baru:
    S2, S4, S5, S6, S12, S13, D1, D2 + C5 sampul. S1 (kalimat 1 berangka/pantangan) = SARAN karena kalimat suara asli tidak
    bisa diganti tanpa kredit; S3 (Ratih >= 80% kata) tidak dinilai (suara tokoh lain sudah terekam)."""
    f = pathlib.Path(folder)
    L = json.loads((f / "linimasa.json").read_text(encoding="utf-8"))
    hasil, saran = [], []
    def cek(kode, ok, bukti): hasil.append((kode, bool(ok), bukti))
    konf = json.loads((pathlib.Path(__file__).resolve().parent.parent / "data/suara_tokoh.json").read_text(encoding="utf-8"))
    alias = sorted(konf["alias"].items(), key=lambda x: -len(x[0]))
    teks = []
    for b in [b for b in (f / "naskah_suara.txt").read_text(encoding="utf-8").splitlines() if b.strip()]:
        isi = b.strip()
        for a, _ in alias:
            m = re.match(rf"\s*{re.escape(a)}\s*:\s*(.*)", b, re.I)
            if m: isi = m.group(1); break
        teks.append(re.sub(r"\[[^\]]*\]", "", isi).strip())
    ks = kalimat(" ".join(teks)); k1 = ks[0] if ks else ""
    ok1 = re.search(PANTANGAN, k1.lower()) and len(kata(k1)) <= 12
    (hasil if ok1 else saran).append(("S1 kalimat 1 = pantangan atau keanehan berangka (<= 12 kata)", bool(ok1), f"\"{k1}\""))
    # S2 memakai waktu nyata dari mesin (_kerja/linimasa_hasil.json) bila ada: kata yang terdengar di detik 0-10
    lh = f / "_kerja/linimasa_hasil.json"
    w10 = []
    if lh.exists():
        H = json.loads(lh.read_text(encoding="utf-8"))
        for t_, b in zip(teks, H["baris"]):
            if b["mulai"] < 10: w10 += kata(t_)
    else:
        w10 = kata(" ".join(teks))[:21]
    ml = re.findall(MASA_LALU, " ".join(w10).lower())
    cek("S2 detik 0-10 tanpa latar & masa lalu", not ml, f"{ml[:4]}" if ml else "ok")
    # S4-S6, S12, S13: blok linimasa yang sama dengan gerbang_kasus
    _cek_linimasa(f, L, cek)
    S = L.get("sampul") or {}
    ja = (L.get("judul_awal") or {}).get("teks", "")
    cek("C5 judul pembuka = teks sampul (janji sampul ditepati di detik 0)", S.get("gaya") == "dna" and re.sub(r"\W", "", ja).lower() == re.sub(r"\W", "", S.get("teks", "")).lower(),
        f"sampul \"{S.get('teks', '-')}\" · judul pembuka \"{ja}\"")
    import subprocess
    d = None
    if (f / "final.mp4").exists():
        d = float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", str(f / "final.mp4")], capture_output=True, text=True).stdout.strip())
    elif lh.exists():
        d = json.loads(lh.read_text(encoding="utf-8"))["durasi"]
    if d:
        total = len(kata(" ".join(teks)))
        cek(f"D1 durasi <= {KASUS_DURASI_MAKS} dtk", d <= KASUS_DURASI_MAKS, f"{d:.1f} dtk")
        cek(f"D2 tempo {KASUS_TEMPO[0]}-{KASUS_TEMPO[1]} kata/dtk", KASUS_TEMPO[0] <= total / d <= KASUS_TEMPO[1], f"{total / d:.2f} kata/dtk")
    gagal = [h for h in hasil if not h[1]]
    for kode, ok, bukti in hasil: print(f"{'LULUS' if ok else 'GAGAL'}  {kode}  — {bukti}")
    for kode, ok, bukti in saran: print(f"SARAN  {kode}  — {bukti} (suara asli dipertahankan, 0 kredit)")
    print("\nHASIL SUSUN ULANG:", "LULUS" if not gagal else f"GAGAL ({len(gagal)} batas)")
    return 0 if not gagal else 1


def _cek_linimasa(f, L, cek):
    """S4-S6, S12, S13 dari linimasa (dipakai gerbang_kasus & gerbang_suntingan)."""
    bs = L.get("baris") or [{}]
    A0 = (bs[0].get("sisip") or [bs[0]])[0]
    nama0 = str(A0.get("adegan", ""))
    potret = nama0 in POTRET or nama0.startswith(("ratih", "dodi", "nek", "upik"))
    ancaman = (bs[0].get("ancaman") or A0.get("ancaman") or "").strip()
    cek("S4 adegan pertama = ancaman (bukan potret/studio, bergerak, kolom \"ancaman\" diisi)",
        nama0 and not potret and A0.get("gerak", "dorong") != "diam" and ancaman, f"adegan \"{nama0}\", gerak {A0.get('gerak', 'dorong')}, ancaman \"{ancaman[:50]}\"")
    cepat = [L.get("cepat", 1.0)] + [b.get("cepat") for b in bs if b.get("cepat") is not None]
    cek("S5 kecepatan audio <= 1,05 (suara bercerita, bukan dipercepat)", max(cepat) <= 1.05, f"cepat maks {max(cepat)}")
    lab = L.get("label", ""); ja = L.get("judul_awal") or {}
    ok6 = ("bagian" not in lab.lower() and (not lab or L.get("label_mulai", 0) >= 3) and 2 <= len(kata(ja.get("teks", ""))) <= 4
           and ja.get("sampai", 3) <= 3.5 and L.get("gaya_sub") == "dna")
    cek("S6 tampilan DNA: label tanpa \"Bagian\" muncul >= detik 3, judul 2-4 kata di detik 0-3, teks bawah gaya dna",
        ok6, f"label \"{lab}\" mulai {L.get('label_mulai', 0)} dtk; judul \"{ja.get('teks', '')}\" s.d. {ja.get('sampai', 3)} dtk; gaya_sub {L.get('gaya_sub', '-')}")
    sfx = L.get("sfx") or []
    utama = [E for E in sfx if E.get("jenis") == "dentum" and isinstance(E.get("baris"), int) and E.get("kata") in ("awal", 0)
             and E["baris"] < len(bs) and (bs[E["baris"]].get("jeda") or 0) >= .6
             and any(J.get("jenis") == "jeda" and J.get("baris") == E["baris"] and J.get("sisa", .3) <= .12 for J in sfx)]
    jd, jn = L.get("jeda", .1), L.get("jeda_napas_maks", .18)
    cek("S12 ruang hening: jeda antar baris >= 0,3, napas >= 0,5, minimal 1 hantaman sesudah hening >= 0,6 dtk (latar sisa <= 0,12)",
        jd >= .3 and jn >= .5 and utama, f"jeda {jd}, jeda_napas_maks {jn}, hantaman sesudah hening {len(utama)}")
    bid = []
    PD = {k: L[k2] for k, k2 in (("tr", "potong_tr"), ("gerak", "potong_gerak")) if k2 in L}
    for b in bs:
        bid += list(b.get("sisip") or []) + [b] + [{**PD, **p} for p in (b.get("potong") or [])]
    bid += list(L.get("penutup") or [])
    gerak = [x.get("gerak", "dorong") for x in bid]
    dorong = gerak.count("dorong") / max(1, len(gerak))
    keras = sum(1 for x in bid[1:] if float(x.get("tr", .3)) <= .05) / max(1, len(bid) - 1)
    ok13 = (dorong <= .5 and "diam" in gerak and any(g in gerak for g in ("tajam", "guncang")) and keras >= .4 and L.get("gaya_visual") == "noir")
    cek("S13 ritme editing: zoom pelan <= 50%, ada bidikan diam & sentakan, potong keras >= 40%, gaya_visual noir",
        ok13, f"{len(bid)} bidikan: zoom pelan {dorong:.0%}, diam {gerak.count('diam')}, sentak {gerak.count('tajam') + gerak.count('guncang')}, "
              f"potong keras {keras:.0%}, gaya_visual {L.get('gaya_visual', '-')}")


def main(folder):
    f = pathlib.Path(folder)
    n = json.loads((f / "naskah.json").read_text(encoding="utf-8"))
    if (n.get("kasus") or {}).get("sudut") == "dialog":   # 24 Des siang (riset 489 Shorts): gaya RUMAH NENEK punya gerbang sendiri; aturan S1-S19 (siluet, satu narator) tidak berlaku
        sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import cek_rumah
        return 0 if cek_rumah.periksa(f) else 1
    try:
        status = json.loads((f / "status.json").read_text(encoding="utf-8"))
    except Exception:
        status = {}
    if (status.get("format") or n.get("format")) == "panjang":
        print("Video panjang: resep Shorts tidak berlaku."); return 0
    fmt = n.get("format_resep") or status.get("format_resep")
    hasil = []
    tunda = []  # gerbang yang menunggu berkas tahap produksi (linimasa.json / paket unggah)

    def cek(kode, ok, bukti):
        hasil.append((kode, bool(ok), bukti))

    cek("F0 format_resep diisi", fmt in FORMAT, f"\"{fmt}\" (pilihan: {', '.join(FORMAT)})")
    adegan = n.get("adegan") or n.get("scenes") or []
    narasi_semua = [(a.get("pembicara") or "narator", (a.get("narasi") or a.get("teks") or "").strip()) for a in adegan]
    narasi = " ".join(t for _, t in narasi_semua)
    ks = kalimat(narasi)
    w = kata(narasi)
    total = len(w)

    kpd = KATA_PER_DTK.get(fmt, 2.2)
    aku = (n.get("kasus") or {}).get("sudut") in ("aku", "kamu")
    if fmt in FORMAT:
        lo, hi = FORMAT[fmt]["kata"]
        if aku: lo, hi = AKU_KATA   # 24 Des (riset akar masalah): 35-45 dtk, puncak sebelum detik 32
        cek(f"U10 panjang {lo}-{hi} kata", lo <= total <= hi, f"{total} kata (±{total / kpd:.0f} dtk)")
    k1 = ks[0] if ks else ""
    cek("U2 kalimat pertama <= 12 kata", 0 < len(kata(k1)) <= 12, f"{len(kata(k1))} kata: \"{k1}\"")
    cek("U1 tanpa salam/intro di awal", not re.match(r"(halo|hai|assalam|selamat datang|di video ini|tahukah|jadi,|nah,)", k1.lower()), f"\"{k1[:40]}\"")
    panjang = [k for k in ks if len(kata(k)) > 14]
    cek("U3 tiap kalimat <= 14 kata", not panjang, "; ".join(f"{len(kata(k))} kata: \"{k[:45]}…\"" for k in panjang[:3]) or "ok")
    cek("U8 tanpa perintah like/subscribe/komen/kirim", not re.search(TERLARANG, narasi.lower()), (re.search(TERLARANG, narasi.lower()) or [""])[0] or "ok")
    angka = re.findall(r"\d+(?:[.,]\d+)?", narasi)
    cek("U11 angka maks 3", len(angka) <= 3, f"{len(angka)} angka: {angka[:6]}")
    # U6: celah baru paling lambat tiap 18 dtk (kecepatan bicara per format)
    posisi = [i for i, x in enumerate(w) if x.lower().strip(",") in BELOKAN]
    # "..." ada di BELOKAN tapi kata() membuang titik, jadi jeda menggantung tidak pernah terhitung (perbaikan 13 Des)
    n_kata = 0
    for tok in re.findall(r"[\w'’-]+|\.\.\.|…", narasi):
        if tok in ("...", "…"): posisi.append(n_kata)
        else: n_kata += 1
    posisi = sorted(set(posisi))
    if fmt in HOROR:  # horor: pergantian pembicara juga celah baru
        i0, prev = 0, None
        for p_, t_ in narasi_semua:
            if prev is not None and p_ != prev: posisi.append(i0)
            prev = p_; i0 += len(kata(t_))
        posisi = sorted(set(posisi))
    titik = [0] + posisi + [total]
    jarak = max((b - a for a, b in zip(titik, titik[1:])), default=total)
    celah = KASUS_CELAH_DTK if fmt in DNA else CELAH_MAKS_DTK
    cek(f"U6 celah baru tiap <= {celah} dtk", jarak / kpd <= celah, f"jarak terpanjang {jarak} kata (±{jarak / kpd:.0f} dtk), {len(posisi)} belokan")
    # 29 Nov (keluhan Bos: ambigu & bikin ngantuk)
    ragu = re.findall(RAGU, narasi.lower()) if fmt not in FIKSI else []
    cek("J1 kata ragu maks 2 (jawaban harus tegas)", len(ragu) <= 2, f"{len(ragu)}: {ragu[:6]}")
    kapital = re.findall(r"\b[A-Z]{3,}\b", narasi)
    cek("J4 penekanan KAPITAL maks 1 per 2 kalimat (anti monoton)", len(kapital) <= max(2, len(ks) // 2), f"{len(kapital)} kapital di {len(ks)} kalimat")
    jargon = [] if fmt in HOROR else re.findall(r"\b(hukum \w+|prinsip \w+|titik \w+|efek \w+|teori \w+)\b", narasi.lower())
    cek("J5 tanpa nama hukum/prinsip/teori", not jargon, f"{jargon[:3]}" if jargon else "ok")
    guru = re.findall(r"\b(adalah|merupakan|disebut|perlu diketahui|secara ilmiah|prinsipnya|kesimpulannya|hal ini|dengan kata lain|proses ini|berfungsi|fungsinya untuk|yaitu|yakni)\b", narasi.lower())
    cek("J6 nada KAWAN, bukan guru (Bos 29 Nov)", len(guru) == 0, f"{guru[:5]}" if guru else "ok")
    tahun = [] if fmt in HOROR else re.findall(r"\b(seribu|dua ribu|1[5-9]\d\d|20\d\d)\b", narasi.lower())
    cek("J3 tanpa tahun/nama sejarah (pelajaran, bukan cerita)", not tahun, f"{tahun[:3]}" if tahun else "ok")
    import subprocess, glob
    aud = sorted(glob.glob(str(f / "audio" / "*.mp3")) + glob.glob(str(f / "audio" / "*.wav")), key=lambda x: pathlib.Path(x).stat().st_size)
    vid = f / "final.mp4"
    sumber = str(vid) if vid.exists() else (aud[-1] if aud else None)
    durasi_nyata = None
    if sumber:
        try:
            d = float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", sumber], capture_output=True, text=True).stdout.strip())
            batas = 125 if (fmt == "kamu-yang-bikin" and total > 130) else KASUS_DURASI_MAKS if fmt in DNA else 120 if fmt in HOROR else DURASI_MAKS_DTK
            cek(f"D1 durasi <= {batas} dtk", d <= batas, f"{d:.0f} dtk ({pathlib.Path(sumber).name})")
            if fmt in DNA:  # DNA 13 Des: pelan & jelas, bukan secepat mungkin (pemenang niche 1,3-2,2 kata/dtk)
                lo_, hi_ = AKU_TEMPO if aku else KASUS_TEMPO
                cek(f"D2 tempo {lo_}-{hi_} kata/dtk", lo_ <= total / d <= hi_, f"{total / d:.2f} kata/dtk")
            else:
                cek(f"D2 tempo >= {TEMPO_MIN} kata/dtk", total / d >= TEMPO_MIN, f"{total / d:.2f} kata/dtk")
            durasi_nyata = d
        except Exception as e:
            cek("D1 durasi terbaca", False, str(e)[:60])
    layar0 = (adegan[0].get("teks_layar") or "") if adegan else ""
    cek("U7 chip bab di adegan 1 (<= 6 kata)", 0 < len(kata(layar0)) <= 6, f"\"{layar0}\"")
    akhir = " ".join(ks[-2:]).lower()

    if fmt == "kamu-yang-bikin":
        cek("A1 buka 'kalau kamu … kamu udah …'", re.search(r"\bkal(au|o) kamu\b", k1.lower()) and re.search(r"kamu (udah|baru aja|sudah)", " ".join(ks[:2]).lower()), f"\"{' '.join(ks[:2])[:80]}\"")
        tapi = len(re.findall(r"\btapi\b", narasi.lower())); jadi = len(re.findall(r"\bjadi\b", narasi.lower()))
        cek("A2 rantai >= 4 'tapi' & >= 4 'jadi'", tapi >= 4 and jadi >= 4, f"tapi {tapi}x, jadi {jadi}x")
        gagal_kata = re.findall(r"\b(jatuh|patah|bocor|meledak|nyemplung|terguling|tergelincir|ambles|amblas|jebol|retak|melendut|kepanasan|kebakar|terbakar|hancur|roboh|nabrak|kecebur|basah|lecet|mati|copot|lepas|tumpah|anjlok|oleng|goyang)\b", narasi.lower())
        perlu = max(2, total // 35)
        cek("A5 rantai KEGAGALAN yang bisa digambar (1 per ±15 dtk)", len(gagal_kata) >= perlu, f"{len(gagal_kata)} kegagalan (perlu {perlu}): {gagal_kata[:8]}")
        cek("A3 sambungan dunia nyata ('makanya …')", "makanya" in narasi.lower(), "ada" if "makanya" in narasi.lower() else "tidak ada kalimat 'makanya'")
        cek("A4 penutup 'selamat …' + pertanyaan", "selamat" in akhir and (ks[-1].endswith("?") if ks else False), f"\"{' '.join(ks[-2:])[:90]}\"")
    elif fmt == "katanya-ternyata":
        awal = " ".join(ks[:3]).lower()
        cek("B1 pertanyaan/katanya di kalimat pertama", k1.endswith("?") or k1.lower().startswith("katanya"), f"\"{k1}\"")
        cek("B2 mitos dibantah & dijawab <= 6 dtk", "bukan" in awal and len(kata(" ".join(ks[:3]))) <= 18, f"{len(kata(' '.join(ks[:3])))} kata: \"{awal[:80]}\"")
        terus = [i for i, x in enumerate(w) if x.lower() in ("terus", "terus,")]
        tengah = [i for i in terus if 0.3 * total <= i <= 0.7 * total]
        cek("B3 pertanyaan kedua 'terus …?' di tengah", bool(tengah), f"posisi 'terus': {[round(i / max(total, 1) * 100) for i in terus]}% ")
        cek("B6 penutup janji seri ('besok' / 'video berikutnya')", re.search(r"(besok|video berikutnya)", akhir), f"\"{akhir[:90]}\"")
        if n.get("topik_tubuh") or status.get("topik_tubuh"):
            cek("B5 kalimat batas aman (topik tubuh)", re.search(r"hati-hati", narasi.lower()), "ada" if "hati-hati" in narasi.lower() else "tidak ada")

    elif fmt in HOROR:
        ak = ks[-1] if ks else ""
        cek("H1 kalimat terakhir pendek & menggantung (<= 10 kata)", 0 < len(kata(ak)) <= 10, f"\"{ak}\"")
        hening = any(a.get("jeda") or "(hening)" in (a.get("narasi") or "").lower() or "[pause]" in (a.get("suara") or "").lower() for a in adegan)
        cek("H2 ada jeda hening sebelum kejutan (adegan \"jeda\": true)", hening, "ada" if hening else "tidak ada")
        latar = n.get("latar") or status.get("latar") or ""
        ns = f / "naskah_suara.txt"
        tsuara = ns.read_text(encoding="utf-8") if ns.exists() else ""
        tag = re.findall(r"\[([a-z ]+)\]", tsuara.lower())
        kaget = any(t in ("shouting", "gasps", "scared", "screams", "trembling", "panicked", "nervous") for t in tag)
        cek("H8 SUARA EMOSI: >= 4 tag, ada tag takut/kaget", len(tag) >= 4 and kaget, f"{len(tag)} tag: {sorted(set(tag))[:8]}" if ns.exists() else "naskah_suara.txt belum ada")
        # H9 KEJELASAN (Ken, bedah performa 10 Des): kalimat kunci tidak boleh dibisikkan. Uji transkripsi PT-01/PT-02:
        # baris bisikan hanya 68-76% kata tertangkap, penutup "Laila... titip salam" 33%.
        bs = [b.strip() for b in tsuara.splitlines() if b.strip()]
        def _bisik(b): return bool(re.search(r"\[(whispers|whispering)\]", b.lower()))
        def _isi(b): return re.sub(r"\[[^\]]*\]", "", b.split(":", 1)[-1]).split()
        wb = [b for b in bs if _bisik(b)]
        kunci_bisik = bool(bs) and (_bisik(bs[0]) or _bisik(bs[-1]))
        panjang = [b for b in wb if len(_isi(b)) > 6]
        cek("H9 KEJELASAN: baris pertama & terakhir tidak berbisik, maks 2 baris bisik, tiap bisikan <= 6 kata",
            bool(bs) and not kunci_bisik and len(wb) <= 2 and not panjang,
            f"bisik {len(wb)} baris; pembuka/penutup bisik: {kunci_bisik}; bisikan > 6 kata: {len(panjang)}" if ns.exists() else "naskah_suara.txt belum ada")
        cek("H6 latar Indonesia diisi (kota/kampung/tempat)", bool(latar.strip()), f"\"{latar}\"")
        if fmt == "pendengar-terakhir":
            ee = n.get("easter_egg") or {}
            cek("H5 easter egg ditanam & dicatat (naskah.json easter_egg.tanam)", bool(ee.get("tanam")), f"tanam {ee.get('tanam')}, bayar {ee.get('bayar')}")
        if fmt == "telepon-masuk":
            cek("H7 izin penelepon tercatat (status.json izin_penelepon: true)", status.get("izin_penelepon") is True, str(status.get("izin_penelepon")))
        if fmt in DNA:
            gerbang_kasus(f, n, adegan, narasi_semua, ks, w, total, kpd, tsuara, durasi_nyata, cek, tunda, fmt)

    # Klaim: setiap fakta di naskah menunjuk ke tabel klaim riset.md yang terverifikasi (28 Nov, dari paket skill ChatGPT)
    riset = f / "riset.md"
    if fmt in FIKSI:
        pass  # fiksi/kiriman: tidak ada klaim fakta; Ken tetap cek latar & sopan santun
    elif riset.exists():
        rt = riset.read_text(encoding="utf-8")
        m = re.search(r"Status riset:\s*`?([A-Z_]+)", rt)
        cek("K0 riset berstatus READY", m and m.group(1) == "READY", m.group(1) if m else "baris 'Status riset:' tidak ada")
        tabel = {}
        for baris in rt.splitlines():
            sel = [s.strip() for s in baris.strip().strip("|").split("|")]
            if len(sel) >= 3 and re.fullmatch(r"K\d+[a-z]?", sel[0]):
                tabel[sel[0]] = sel[2].strip("` ").upper()
        cek("K1 tabel klaim ada di riset.md", bool(tabel), f"{len(tabel)} klaim: " + ", ".join(f"{k}={v}" for k, v in list(tabel.items())[:6]))
        dipakai = [(i + 1, k) for i, a in enumerate(adegan) for k in (a.get("klaim") or [])]
        cek("K2 naskah menyebut ID klaim", bool(dipakai), f"{len(dipakai)} rujukan di {len({i for i, _ in dipakai})} adegan")
        buruk = [f"adegan {i}: {k} ({tabel.get(k, 'tidak ada di tabel')})" for i, k in dipakai if tabel.get(k) not in ("VERIFIED", "PARTIALLY_SUPPORTED")]
        cek("K3 semua klaim yang dipakai VERIFIED/PARTIALLY_SUPPORTED", not buruk, "; ".join(buruk[:4]) or "ok")
    else:
        cek("K0 riset.md ada", False, "riset.md tidak ditemukan")

    pend = [t for p, t in narasi_semua if p == "pendamping"]
    if pend:
        cek("U13 pendamping maks 3 kalimat", len(kalimat(" ".join(pend))) <= 3, f"{len(kalimat(' '.join(pend)))} kalimat")
        cek("U13 kalimat pendamping <= 8 kata", all(len(kata(k)) <= 8 for k in kalimat(" ".join(pend))), " | ".join(pend)[:90])

    gagal = [h for h in hasil if not h[1]]
    for kode, ok, bukti in hasil:
        print(f"{'LULUS' if ok else 'GAGAL'}  {kode}  — {bukti}")
    for kode, bukti in tunda:
        print(f"TUNDA  {kode}  — {bukti}")
    print("\nHASIL:", ("LULUS" if not gagal else f"GAGAL ({len(gagal)} batas)") + (f" · {len(tunda)} gerbang menunggu tahap produksi" if tunda else ""))
    print("Cek manual Ken/Kiki: U1 frame 0 beraksi, U4 satu cerita, U5 peragaan persis, U7 teks tidak menutupi, U9, U12, T1-T3, R1.")
    return 0 if not gagal else 1


if __name__ == "__main__":
    sys.exit(gerbang_suntingan(sys.argv[1]) if "--suntingan" in sys.argv else main(sys.argv[1]))
