"""Gerbang gaya RUMAH NENEK (kasus.sudut = "dialog"), dari riset 24 Des 2026 siang: laporan/2026-12-24/riset-lengkap.md.
Pakai: python scripts/cek_rumah.py antrean/<folder>   (juga dipanggil otomatis oleh cek_standar.py bila sudut = dialog)
Batas dari data: R2 & R14 (panjang), R3 (porsi dialog 9 naskah teratas: 35-49%), R13 (judul), R16 & R18 (terang gambar 302-316 video).
Batas pilihan kami sendiri (belum terbukti): R1, R4-R6, R11, R15, R17. LULUS berarti sesuai pola yang tembus, BUKAN jaminan viral."""
import json, re, sys, pathlib, subprocess

def kata(t): return re.findall(r"[\w'’-]+", t)
def kalimat(t): return [k.strip() for k in re.split(r"(?<=[.?!…])\s+", t) if k.strip()]
TERLARANG = r"\b(subscribe|like|follow|komen|komentar|share|bagikan|jangan lewatkan|tonton sampai habis|part selanjutnya)\b"
MENJELASKAN = r"\b(ternyata|jadi sebenarnya|artinya|pesan moral|itulah|maka dari itu|sejak saat itu|hikmah|pelajaran)\b"

def periksa(f):
    f = pathlib.Path(f); H = []; T = []
    def cek(k, ok, b=""): H.append((k, bool(ok), b))
    n = json.loads((f / "naskah.json").read_text()); K = n["kasus"]; L = json.loads((f / "linimasa.json").read_text())
    B = [b for b in (f / "naskah_suara.txt").read_text().splitlines() if b.strip()]
    siapa = [b.split(":", 1)[0].strip() for b in B]; teks = [re.sub(r"\[[^\]]*\]\s*", "", b.split(":", 1)[1]).strip() for b in B]
    ks0 = kalimat(teks[0])[0]; w = [len(kata(t)) for t in teks]; total = sum(w); dialog = sum(a for a, s in zip(w, siapa) if s != "RATIH")
    cek("R1 suara pertama = tokoh berbicara, bukan narator; kalimat pertama <= 12 kata", siapa[0] != "RATIH" and len(kata(ks0)) <= 12, f"{siapa[0]}: \"{ks0}\" ({len(kata(ks0))} kata)")
    cek("R2 50-110 kata (naskah yang tembus 69-109; makin sedikit makin banyak ditonton)", 50 <= total <= 110, f"{total} kata")
    cek("R3 dialog >= 35% kata dan minimal 2 tokoh (naskah teratas 35-49%)", dialog / total >= .35 and len({s for s in siapa if s != "RATIH"}) >= 2, f"{100 * dialog / total:.0f}% dialog, {sorted(set(siapa))}")
    panjang = [t for t, s in zip(teks, siapa) if s == "RATIH" and len(kata(t)) > 18]
    cek("R4 baris narator <= 18 kata", not panjang, "; ".join(panjang)[:120] or "ok")
    ak = teks[-1]; cek("R5 ucapan terakhir = tokoh, <= 10 kata, bukan pertanyaan/nasihat", siapa[-1] != "RATIH" and len(kata(ak)) <= 10 and not ak.endswith("?"), f"{siapa[-1]}: \"{ak}\"")
    semua = " ".join(teks); g = K.get("gema") or []
    cek("R6 kata di awal bergema di akhir (kasus.gema ada di naskah)", len(g) == 2 and all(q.lower() in semua.lower() for q in g), str(g))
    cek("R7 tidak menjelaskan & tidak mengajak", not re.search(MENJELASKAN, semua.lower()) and not re.search(TERLARANG, semua.lower()), (re.search(MENJELASKAN, semua.lower()) or re.search(TERLARANG, semua.lower()) or ["ok"])[0])
    cek("R8 emosi, penerima kiriman, >= 3 pemicu, makhluk, orisinalitas dicatat", all(K.get(x) for x in ("emosi", "dikirim_ke", "makhluk", "orisinal")) and len(K.get("pemicu_komentar") or []) >= 3, "")
    cek("R9 gambar gaya rumah + keanehan di bidikan pertama dicatat", L.get("gaya_visual") == "rumah" and L["baris"][0].get("ancaman"), str(L["baris"][0].get("ancaman"))[:90])
    sy = [b.get("sub_y", 0) for b in L["baris"]] + [p.get("sub_y", 0) for b in L["baris"] for p in b.get("potong", [])]
    cek("R10 teks bawah di zona aman (sub_y 0-265)", all(0 <= y <= 265 for y in sy), f"maks {max(sy)}")
    cek("R11 hening >= 0,6 dtk sebelum ucapan terakhir", any(s["jenis"] == "jeda" and s.get("baris") == len(B) - 1 and s.get("dur", 0) >= .6 for s in L.get("sfx", [])), "")
    cek("R12 kecepatan suara tidak dipaksa (cepat <= 1,08)", max([L.get("cepat", 1)] + [b.get("cepat", 1) for b in L["baris"]]) <= 1.08, "")
    try:
        J = json.loads((f / "unggah.json").read_text())["youtube"]["judul"]; j0 = re.sub(r"#\S+", "", J).strip()
        hb = sum(c.isupper() for c in j0) / max(1, sum(c.isalpha() for c in j0)); cek("R13 judul <= 60 huruf (tanpa tagar), bukan huruf besar semua, tidak dibuka 'jangan'", len(j0) <= 60 and hb < .5 and not j0.lower().startswith("jangan"), f"\"{j0}\" ({len(j0)})")
    except Exception as e: T.append(("R13", str(e)[:60]))
    v = f / "final.mp4"
    if v.exists():
        import numpy as np, cv2
        c = cv2.VideoCapture(str(v)); N = int(c.get(7)); fps = c.get(5); D = N / fps
        cek("R14 durasi 28-50 dtk (35-50 dtk tembus 37%, lainnya 22%)", 28 <= D <= 50, f"{D:.1f} dtk"); cek("R15 tempo 1,4-2,3 kata/dtk", 1.4 <= total / D <= 2.3, f"{total / D:.2f}")
        X = []
        for i in range(0, N, max(1, int(fps / 2))):
            c.set(1, i); ok, im = c.read()
            if ok: q = cv2.cvtColor(cv2.resize(im, (108, 192), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB)[:, :, 0].astype(float) / 2.55; X.append(q.mean())
        cek("R16 terang gambar rata-rata >= 28 (yang tembus median 30; video lama kita 11-21)", np.mean(X) >= 28, f"rata-rata {np.mean(X):.0f}, 3 dtk pertama {np.mean(X[:6]):.0f}")
        cek("R17 tidak ada bagian lebih gelap dari 18", min(X) >= 18, f"paling gelap {min(X):.0f} di {X.index(min(X)) / 2:.1f} dtk")
        cek("R18 3 detik pertama terang >= 30", np.mean(X[:6]) >= 30, f"{np.mean(X[:6]):.0f}")
    else: T.append(("R14-R18", "menunggu final.mp4"))
    gagal = [h for h in H if not h[1]]
    print(f"CEK RUMAH NENEK (dialog) — {f.name}: {'LULUS' if not gagal else 'TIDAK LULUS'} ({len(H) - len(gagal)}/{len(H)})")
    for k, ok, b in H: print(f"  [{'OK' if ok else 'X '}] {k}" + (f" — {b}" if b else ""))
    for k, b in T: print(f"  [..] {k}: {b}")
    return not gagal

if __name__ == "__main__": sys.exit(0 if periksa(sys.argv[1]) else 1)
