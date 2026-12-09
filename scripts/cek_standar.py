"""Cek RESEP VIRAL pada naskah Shorts (batas terukur, bukan skor buatan sendiri).
Pakai: python scripts/cek_standar.py antrean/<folder>
Aturan lengkap: .claude/skills/naskah-viral/referensi/resep-viral.md (keputusan Bos 28 Nov 2026)
naskah.json wajib punya "format_resep": "kamu-yang-bikin" (format A) atau "katanya-ternyata" (format B).
RADIO KENTONGAN (Bos 5 Des 2026): format horor "pendengar-terakhir" (fiksi bersambung), "telepon-masuk" (kiriman penonton),
"belum-terjawab" (misteri nyata, tetap wajib tabel klaim). Aturan: .claude/skills/kentongan-inti/SKILL.md
"""
import json, re, sys, pathlib

KATA_PER_DTK = {"kamu-yang-bikin": 2.4, "katanya-ternyata": 2.4, "pendengar-terakhir": 2.2, "telepon-masuk": 2.2, "belum-terjawab": 2.3}
HOROR = ("pendengar-terakhir", "telepon-masuk", "belum-terjawab")
FIKSI = ("pendengar-terakhir", "telepon-masuk")  # diukur dari 3 video viral: 2,7 / 1,8 / 2,2 kata per dtk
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
    "telepon-masuk": {"kata": (150, 260), "nama": "TELEPON MASUK (kiriman penonton)"},
    "belum-terjawab": {"kata": (100, 180), "nama": "BELUM TERJAWAB (misteri nyata)"},
}


def kalimat(teks):
    return [k.strip() for k in re.split(r"(?<=[.?!…])\s+", teks) if k.strip()]


def kata(t):
    return re.findall(r"[\w'’-]+", t)


def main(folder):
    f = pathlib.Path(folder)
    n = json.loads((f / "naskah.json").read_text(encoding="utf-8"))
    try:
        status = json.loads((f / "status.json").read_text(encoding="utf-8"))
    except Exception:
        status = {}
    if (status.get("format") or n.get("format")) == "panjang":
        print("Video panjang: resep Shorts tidak berlaku."); return 0
    fmt = n.get("format_resep") or status.get("format_resep")
    hasil = []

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
    if fmt in FORMAT:
        lo, hi = FORMAT[fmt]["kata"]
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
    if fmt in HOROR:  # horor: pergantian pembicara juga celah baru
        i0, prev = 0, None
        for p_, t_ in narasi_semua:
            if prev is not None and p_ != prev: posisi.append(i0)
            prev = p_; i0 += len(kata(t_))
        posisi = sorted(set(posisi))
    titik = [0] + posisi + [total]
    jarak = max((b - a for a, b in zip(titik, titik[1:])), default=total)
    cek(f"U6 celah baru tiap <= {CELAH_MAKS_DTK} dtk", jarak / kpd <= CELAH_MAKS_DTK, f"jarak terpanjang {jarak} kata (±{jarak / kpd:.0f} dtk), {len(posisi)} belokan")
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
    if sumber:
        try:
            d = float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", sumber], capture_output=True, text=True).stdout.strip())
            batas = 125 if (fmt == "kamu-yang-bikin" and total > 130) else 120 if fmt in HOROR else DURASI_MAKS_DTK
            cek(f"D1 durasi <= {batas} dtk", d <= batas, f"{d:.0f} dtk ({pathlib.Path(sumber).name})")
            cek(f"D2 tempo >= {TEMPO_MIN} kata/dtk", total / d >= TEMPO_MIN, f"{total / d:.2f} kata/dtk")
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
    print("\nHASIL:", "LULUS" if not gagal else f"GAGAL ({len(gagal)} batas)")
    print("Cek manual Ken/Kiki: U1 frame 0 beraksi, U4 satu cerita, U5 peragaan persis, U7 teks tidak menutupi, U9, U12, T1-T3, R1.")
    return 0 if not gagal else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
