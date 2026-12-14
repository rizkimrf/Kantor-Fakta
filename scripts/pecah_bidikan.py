"""Ken 14 Des 2026 — pecah bidikan panjang supaya cek_mulus tidak menemukan "layar monoton > 3 dtk".

Susun ulang DNA memakai `cepat` 1,0 (suara asli), jadi kalimat lebih panjang dan bidikan bisa > 3 dtk dengan gerak `geser` pelan.
Skrip ini menambah `potong` (benda yang sama, gerak bergantian tajam/geser) di kata terdekat sehingga tiap bidikan <= MAKS dtk.
Waktu diambil dari `_kerja/linimasa_hasil.json` hasil `mesin.py --hitung-saja` (beberapa detik, tanpa render).

Pakai: python3 studio-aset/cetakan-horor/mesin.py antrean/<f> --hitung-saja && python3 scripts/pecah_bidikan.py antrean/<f> [--maks 2.5]
"""
import json, math, sys
from pathlib import Path

F = Path(sys.argv[1])
MAKS = float(sys.argv[sys.argv.index("--maks") + 1]) if "--maks" in sys.argv else 2.5
L = json.loads((F / "linimasa.json").read_text())
H = json.loads((F / "_kerja/linimasa_hasil.json").read_text())
seg, B, DUR = H["adegan"], H["baris"], H["durasi"]
akhir_suara = B[-1]["t1"]
GERAK = ["tajam", "geser"]
TAKUT = {"ratih": "takut", "dodi": "takut", "nek": "takut", "upik": "takut", "upikx": "takut"}
kata = [(k, w, ln["mulai"] + off - .12) for k, ln in enumerate(B) for w, off in enumerate(ln["kw"])]
tambah, sisa = [], []
for i, s in enumerate(seg):
    a = s["a"]; b = seg[i + 1]["a"] if i + 1 < len(seg) else DUR
    maks = max(MAKS, 3.3) if a <= .01 else MAKS      # bidikan pembuka bercahaya sampul (janji sampul) jangan dipotong bila <= 3,3 dtk
    if a >= akhir_suara - .3 or b - a <= maks:
        continue
    n = math.ceil((b - a) / MAKS)
    batas = [a]
    for j in range(1, n):
        target = a + j * (b - a) / n
        calon = [c for c in kata if batas[-1] + .9 < c[2] < b - .9]
        if not calon:
            break
        k, w, t = min(calon, key=lambda c: abs(c[2] - target))
        P = L["baris"][k].setdefault("potong", [])
        if any(p["kata"] == w for p in P):
            continue
        g = GERAK[len(tambah) % 2]
        if g == s.get("gerak"):
            g = GERAK[(len(tambah) + 1) % 2]
        A = {"kata": w, "adegan": s["n"], "gerak": g}
        for kk in ("eks", "tegang"):   # QC Dimas 14 Des: potongan kedua harus mewarisi ekspresi (wajah takut tidak kembali tenang)
            if kk in L["baris"][k]: A[kk] = L["baris"][k][kk]
        A.setdefault("eks", TAKUT)     # tanpa eks = wajah bawaan tersenyum (QC Dimas putaran 3)
        P.append(A)
        P.sort(key=lambda p: p["kata"])
        tambah.append(f"{t:.1f}s {s['n']} {g}"); batas.append(t)
    if b - batas[-1] > MAKS + .6:
        sisa.append(f"{batas[-1]:.1f}-{b:.1f}s {s['n']}")
L.setdefault("susun_ulang", {})["pecah_bidikan"] = {"maks": MAKS, "tambah": len(tambah)}
(F / "linimasa.json").write_text(json.dumps(L, ensure_ascii=False, indent=1))
print(f"{F.name}: +{len(tambah)} potong (bidikan <= {MAKS} dtk): " + ", ".join(tambah))
if sisa:
    print("  masih panjang (tanpa kata untuk dipotong, cek manual): " + ", ".join(sisa))
