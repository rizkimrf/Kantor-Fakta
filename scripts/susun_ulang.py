"""Kiki — SUSUN ULANG video yang sudah punya suara, TANPA kredit ElevenLabs (Bos 14 Des 2026 01.06).

Rekaman `audio/narasi.mp3` + `audio/waktu_kata.json` (waktu tiap kata) dipotong per baris lalu disusun ulang:
urutan baris diganti, kalimat dibuang/dipotong di batas kata, baris boleh dipakai dua kali. Tidak ada suara baru.
Hasil ditulis ke folder yang sama: naskah_suara.txt, audio/narasi.mp3, audio/waktu_kata.json, linimasa.json.
Versi lama tetap ada di riwayat git (commit dicatat di status.json → versi_lama).

Rencana: <folder>/susun_ulang.json
{
  "urutan": [ {"dari": 10}, {"dari": 0}, {"dari": 1, "kata": [6, null]}, ... ],   # baris sumber + rentang kata [awal, akhir)
  "linimasa": { ... kolom linimasa yang diganti/ditambah: label, judul_awal, sampul, jeda, cepat, gaya_visual ... },
  "baris": { "0": {"adegan": "noseri", "gerak": "tajam", "tr": 0, "ancaman": "...", "potong": [...]}, ... },  # timpa per baris HASIL
  "hapus_sfx": [["dentum", 3]],         # [jenis, baris hasil] yang dibuang setelah pemetaan
  "sfx_tambah": [ {...} ],              # sfx baru (indeks baris HASIL)
  "penutup": [ ... ]                    # opsional: ganti penutup
}
Pemakaian: python scripts/susun_ulang.py antrean/<folder> [--uji]   (--uji: tulis ke <folder>/_susun/ saja)
"""
import copy, json, re, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
import scipy.io.wavfile as wf

R = Path(__file__).resolve().parents[1]
SR = 44100
KONF = json.loads((R / "data/suara_tokoh.json").read_text())
ALIAS = sorted(KONF["alias"].items(), key=lambda x: -len(x[0]))


def urai(baris):
    """'RATIH: [nervous] teks' -> (awalan 'RATIH:', tag '[nervous] ', kata[])"""
    awalan, isi = "", baris.strip()
    for a, _ in ALIAS:
        m = re.match(rf"\s*({re.escape(a)}\s*:)\s*(.*)", baris, re.I)
        if m:
            awalan, isi = m.group(1).strip(), m.group(2).strip(); break
    tag = "".join(re.findall(r"\[[^\]]*\]\s*", isi[:60]) if isi.startswith("[") else [])
    kata = re.sub(r"\[[^\]]*\]", "", isi).split()
    return awalan, tag, kata


def sunyi(a, t0, t1, akhir=False):
    """detik paling sunyi (RMS 14 ms) di antara t0 dan t1; bila sama sunyinya: yang paling awal, atau paling akhir bila akhir=True"""
    if t1 - t0 < .02: return max(0, (t0 + t1) / 2)
    n = int(.014 * SR); ts = np.arange(max(0, t0), t1, .004); e = np.array([np.sqrt(np.mean(a[max(0, int(t * SR) - n // 2):int(t * SR) + n // 2] ** 2) + 1e-12) for t in ts])
    ok = np.where(e <= e.min() * 1.25 + 1e-5)[0]; return float(ts[ok[-1] if akhir else ok[0]])


def main(folder, uji=False):
    f = Path(folder)
    P = json.loads((f / "susun_ulang.json").read_text())
    LIN = json.loads((f / "linimasa.json").read_text())
    if LIN.get("susun_ulang"):
        sys.exit("linimasa sudah hasil susun ulang — kembalikan versi lama dari git dulu (lihat status.json versi_lama)")
    naskah = [b for b in (f / "naskah_suara.txt").read_text().splitlines() if b.strip()]
    WK = json.loads((f / "audio/waktu_kata.json").read_text())
    kata = WK["kata"]
    src = []
    i = 0
    for b in naskah:
        aw, tag, kt = urai(b)
        src.append({"awalan": aw, "tag": tag, "kata": kt, "i0": i}); i += len(kt)
    assert i == len(kata), f"jumlah kata naskah {i} != audio {len(kata)}"
    assert len(src) == len(LIN["baris"]), "linimasa tidak sejajar dengan naskah"
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f / "audio/narasi.mp3"), "-ac", "1", "-ar", str(SR), str(tmp / "n.wav")], check=True)
    _, a = wf.read(tmp / "n.wav"); a = a.astype(np.float64) / 32768
    JEDA = .25
    keluar, kata_baru, naskah_baru, baris_baru, peta = [], [], [], [], {}
    t = 0.0
    for o, U in enumerate(P["urutan"]):
        s = src[U["dari"]]
        k0, k1 = (U.get("kata") or [0, None])
        k1 = len(s["kata"]) if k1 is None else k1
        g0, g1 = s["i0"] + k0, s["i0"] + k1 - 1                 # indeks kata global (inklusif)
        w0, w1 = kata[g0], kata[g1]
        kiri = (kata[g0 - 1]["selesai"] + w0["mulai"]) / 2 if g0 > 0 else max(0, w0["mulai"] - .08)
        kanan = (w1["selesai"] + kata[g1 + 1]["mulai"]) / 2 if g1 + 1 < len(kata) else w1["selesai"] + .3
        # 24 Des (QC): potong di titik PALING SUNYI antara dua kata, bukan di tengah jarak waktunya (dulu awal kata berikutnya ikut terdengar)
        c0 = sunyi(a, max(kata[g0 - 1]["selesai"] - .02 if g0 > 0 else 0, w0["mulai"] - .18), w0["mulai"] + .01, akhir=True)
        c1 = sunyi(a, w1["selesai"] - .05, min(kata[g1 + 1]["mulai"] + .02, w1["selesai"] + .24)) if g1 + 1 < len(kata) else w1["selesai"] + .3
        c0 += U.get("geser0", 0)                               # QC 14 Des: buang ekor kata sebelumnya yang ikut terpotong
        seg = a[int(c0 * SR):int(c1 * SR)].copy()
        fd = int(.008 * SR); seg[:fd] *= np.linspace(0, 1, fd); fk = min(len(seg) // 4, int(.03 * SR)); seg[-fk:] *= np.linspace(1, 0, fk)
        for w in kata[g0:g1 + 1]:
            kata_baru.append({**w, "mulai": round(t + w["mulai"] - c0, 3), "selesai": round(t + w["selesai"] - c0, 3)})
        keluar += [seg, np.zeros(int(JEDA * SR))]
        t += len(seg) / SR + JEDA
        naskah_baru.append(f"{s['awalan']} {s['tag']}{' '.join(s['kata'][k0:k1])}".strip())
        B = copy.deepcopy(LIN["baris"][U["dari"]])
        B.pop("cepat", None)
        if B.get("lanjut") and not (o and P["urutan"][o - 1]["dari"] == U["dari"] - 1):
            B.pop("lanjut")
        pot = []
        for p in B.get("potong", []):
            q = dict(p); q["kata"] = p["kata"] - k0
            if 0 < q["kata"] < (k1 - k0): pot.append(q)
        B["potong"] = pot
        if not pot: B.pop("potong")
        B.update(P.get("baris", {}).get(str(o), {}))
        baris_baru.append(B)
        peta.setdefault(U["dari"], (o, k0, k1))
    # sfx: dipetakan dari baris sumber (kemunculan pertama), indeks kata digeser
    sfx = []
    for E in LIN.get("sfx", []):
        if "baris" in E:
            if E["baris"] not in peta: continue
            o, k0, k1 = peta[E["baris"]]
            E2 = dict(E, baris=o); w = E.get("kata", "awal")
            if isinstance(w, int):
                if not (k0 <= w < k1): continue
                E2["kata"] = w - k0
            sfx.append(E2)
        elif "sisip" in E:
            if E["sisip"][0] not in peta: continue
            sfx.append(dict(E, sisip=[peta[E["sisip"][0]][0], E["sisip"][1]]))
        else:
            sfx.append(dict(E))
    buang = {tuple(x) for x in P.get("hapus_sfx", [])}
    sfx = [E for E in sfx if (E["jenis"], E.get("baris")) not in buang and not (E["jenis"] == "jeda" and "baris" in E)]
    sfx += P.get("sfx_tambah", [])
    L2 = {k: v for k, v in LIN.items() if k not in ("baris", "sfx")}
    L2.update(P.get("linimasa", {}))
    if "penutup" in P: L2["penutup"] = P["penutup"]
    L2["baris"] = baris_baru; L2["sfx"] = sfx
    L2["susun_ulang"] = {"tanggal": "2026-12-14", "dari_baris": [U["dari"] for U in P["urutan"]], "catatan": "tanpa suara baru (0 kredit ElevenLabs)"}
    out = f / "_susun" if uji else f
    (out / "audio").mkdir(parents=True, exist_ok=True)
    y = np.concatenate(keluar); wf.write(tmp / "b.wav", SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "b.wav"), "-c:a", "libmp3lame", "-b:a", "192k", str(out / "audio/narasi.mp3")], check=True)
    (out / "audio/waktu_kata.json").write_text(json.dumps({"model": WK.get("model", "") + " · susun ulang 14 Des (tanpa suara baru)", "kata": kata_baru}, ensure_ascii=False, indent=1))
    (out / "naskah_suara.txt").write_text("\n".join(naskah_baru) + "\n")
    (out / "linimasa.json").write_text(json.dumps(L2, ensure_ascii=False, indent=1))
    print(f"{f.name}: {len(naskah_baru)} baris, {len(kata_baru)} kata, suara {t:.1f} dtk (mentah, sebelum jeda & cepat) -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], "--uji" in sys.argv)
