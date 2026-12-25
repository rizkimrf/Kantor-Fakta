#!/usr/bin/env python3
"""Gerbang monetisasi per video (Bos 24 Des 2026 00.33: "pastikan untuk setiap konten kita bisa di monetisasikan").
Pakai: python3 scripts/cek_monetisasi.py antrean/<folder>
Dasar (dibaca 24 Des 2026, rincian di panduan/kebijakan-monetisasi.md): YouTube "Inauthentic / Unsatisfying content" & Advertiser-friendly guidelines,
Facebook Content Monetization (konten asli, >= 10 dtk), batas 5 tagar TikTok & Instagram.
GAGAL = jangan ditawarkan ke Bos. PERINGATAN = boleh, tapi disebut di review.md. Skrip ini tidak menggantikan QC Dimas."""
import json, pathlib, re, subprocess, sys

AKAR = pathlib.Path(__file__).resolve().parent.parent
# kata yang membuat iklan terbatas/dimatikan bila jadi isi utama (kekerasan grafis, tubuh, seksual, menyakiti diri, umpatan)
RAWAN = r"\b(darah|berdarah|bunuh\w*|dibunuh|membunuh|mayat|bangkai|isi perut|usus|organ|mutilasi|dipotong-potong|disembelih|penggal\w*|gantung diri|bunuh diri|menyayat|sayatan|luka menganga|telanjang|bugil|seks\w*|perkosa\w*|cabul|narkoba|sabu|anjing lo|bangsat|bajingan|kontol|memek|ngentot|tolol|goblok)\b"
UMPAN = r"\b(subscribe|like|follow|komen|tulis di komentar|bagikan|share|tag teman|tonton sampai habis|link di bio|kirim ke)\b"
ANAK = r"\b(bayi\w*|balita|anak kecil|adik\w*|bocah)\b"
ABAIKAN = {"yang", "tidak", "sampai", "lagi", "saja", "cuma", "padahal", "sendiri", "dari", "itu", "jangan", "kalau", "malam", "sebelahnya"}


def main(folder):
    f = pathlib.Path(folder); hasil = []
    def cek(kode, ok, bukti, keras=True): hasil.append(("LULUS" if ok else "GAGAL" if keras else "PERINGATAN", kode, bukti))
    baca = lambda p: json.loads((f / p).read_text(encoding="utf-8")) if (f / p).exists() else {}
    N, U, S = baca("naskah.json"), baca("unggah.json"), baca("status.json"); K = N.get("kasus") or {}
    A = N.get("adegan") or []; narasi = " ".join(a.get("narasi", "") for a in A)
    y = U.get("youtube", {}); cap = {p: (U.get(p) or {}).get("caption", "") for p in ("tiktok", "instagram", "facebook")}
    publik = " ".join([y.get("judul", ""), y.get("deskripsi", ""), y.get("komentar_tersemat", ""), *cap.values()])
    # M1 semua bahan milik sendiri / berlisensi
    man = (f / "aset_manifest.md").read_text(encoding="utf-8").lower() if (f / "aset_manifest.md").exists() else ""
    asing = [p.name for p in (f / "audio").glob("*") if p.suffix in (".mp3", ".wav", ".m4a") and not p.name.startswith("narasi")] if (f / "audio").exists() else []
    cek("M1 bahan milik sendiri (gambar, bunyi, suara, huruf) tercatat", man and "suara" in man and ("tanpa rekaman" in man or "lisensi" in man) and not asing, f"aset_manifest.md {'ada' if man else 'TIDAK ada'}; audio lain: {asing or '-'}")
    # M2 cerita utuh, bukan potongan gambar seram
    cek("M2 cerita utuh: >= 8 adegan, ada kejadian pertama & pengungkapan", len(A) >= 8 and any(a.get("twist") for a in A) and (K.get("kejadian_pertama") or N.get("pembuka") != "kejadian"), f"{len(A)} adegan, {len(narasi.split())} kata")
    # M3 tidak mengulang pola yang sama
    V = json.loads((AKAR / "data/variasi_kasus.json").read_text(encoding="utf-8"))["kasus"]; idk = S.get("id_usulan") or f"K{int(K.get('nomor') or 0):02d}"
    i = next((n for n, v in enumerate(V) if v["id"] == idk), None)
    if i is None: cek("M3 variasi: kasus tercatat di data/variasi_kasus.json", False, f"{idk} belum tercatat")
    else:
        v = V[i]; lalu = V[max(0, i - 3):i]
        kembar = [q["id"] for q in V if q is not v and q["ancaman"] == v["ancaman"]]
        cek("M3a ancaman belum pernah dipakai", not kembar, f"\"{v['ancaman']}\"" + (f" sama dengan {kembar}" if kembar else ""))
        sama = [q["id"] for q in lalu if q["puncak"] == v["puncak"]]
        cek("M3b bentuk puncak beda dari 3 kasus sebelumnya", not sama, f"\"{v['puncak']}\"" + (f" sama dengan {sama}" if sama else ""), keras=False)
    # M4 ramah iklan
    r = re.findall(RAWAN, (narasi + " " + publik).lower()); cek("M4 ramah iklan: tanpa darah, luka, tubuh, kekerasan, seks, umpatan", not r, f"{r[:5]}" if r else "ok")
    # M5 anak
    an = re.findall(ANAK, narasi.lower()); cek("M5 anak/bayi di cerita tidak disakiti (kasus.anak_aman)", not an or K.get("anak_aman") is True, f"{sorted(set(an))[:4]}; anak_aman={K.get('anak_aman')}" if an else "tidak ada anak")
    # M6 judul & sampul jujur
    kt = [w for w in re.findall(r"\w+", y.get("judul", "").lower()) if len(w) >= 4 and w not in ABAIKAN]
    akar = lambda w: re.sub(r"^(me[mn]?|di|ber|ke|pe)", "", w)[:5]
    ada = [w for w in kt if akar(w) in re.sub(r"\W+", " ", (narasi + " " + y.get("deskripsi", "")).lower())]
    cek("M6 judul jujur: isi judul memang ada di cerita", kt and len(ada) >= .6 * len(kt), f"{len(ada)}/{len(kt)} kata kunci: {kt}")
    # M7 label, tagar, tanpa pancingan
    tg = {p: len(re.findall(r"#\w+", c)) for p, c in cap.items()}
    cek("M7a label konten AI nyala, bukan untuk anak, keterangan \"cerita fiksi\"", U.get("label_ai") and U.get("untuk_anak") is False and all("cerita fiksi" in t.lower() for t in [y.get("deskripsi", ""), *cap.values()]), f"label_ai={U.get('label_ai')}, untuk_anak={U.get('untuk_anak')}")
    cek("M7b maks 5 tagar per caption (batas TikTok & Instagram)", all(1 <= n <= 5 for n in tg.values()), str(tg))
    u = re.findall(UMPAN, publik.lower()); cek("M7c tanpa pancingan suka/komentar/bagikan", not u, f"{u[:4]}" if u else "ok")
    # M8 teknis
    mp = f / "final.mp4"
    if mp.exists():
        j = json.loads(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "stream=codec_type,width,height:format=duration", "-of", "json", str(mp)], capture_output=True, text=True).stdout)
        v = next(q for q in j["streams"] if q["codec_type"] == "video"); d = float(j["format"]["duration"]); su = any(q["codec_type"] == "audio" for q in j["streams"])
        cek("M8 teknis: 1080x1920 10-180 dtk atau 1920x1080 minimal 8 menit, bersuara", ((v["width"], v["height"]) == (1080, 1920) and 10 <= d <= 180 or (v["width"], v["height"]) == (1920, 1080) and d >= 480) and su, f"{v['width']}x{v['height']}, {d:.1f} dtk, suara {'ada' if su else 'TIDAK ada'}")
    # M9 jangan mengunggah cerita yang sama dua kali di platform yang sama
    dobel = [p for p, t in (S.get("terbit") or {}).items() if isinstance(t, dict) and t.get("versi_lama")]
    cek("M9 tidak ada versi lama di platform yang sama", not dobel, f"versi lama sudah ada di: {dobel} -> ganti atau lewati, jangan unggah dua kali" if dobel else "ok", keras=False)
    for h, k, b in hasil: print(f"{h:10s} {k}  — {b}")
    g = sum(1 for h in hasil if h[0] == "GAGAL"); w = sum(1 for h in hasil if h[0] == "PERINGATAN")
    print(f"\nHASIL MONETISASI: {'LULUS' if not g else f'GAGAL ({g})'}" + (f" · {w} peringatan" if w else "")); return 1 if g else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1]))
