"""Kiki - padatkan celah hening narasi TANPA mempercepat suara (tebe-inti: suara tidak dipercepat) dan tanpa bayar kredit lagi.
Pemakaian: python scripts/padatkan_narasi.py antrean/<folder> [--sisa 0.15] [--ambang -38]
Mencari hening (ffmpeg silencedetect, ambang dB, min 0,12 dtk), memotong bagian tengahnya sampai tersisa --sisa detik,
sambungan crossfade 15 ms (tidak ada klik). Waktu kata di audio/waktu_kata.json digeser sesuai potongan.
Asli disimpan sekali sebagai audio/narasi_asli.mp3 + audio/waktu_kata_asli.json (dipakai ulang bila skrip dijalankan lagi)."""
import argparse, json, re, shutil, subprocess
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("folder"); ap.add_argument("--sisa", type=float, default=0.15)
ap.add_argument("--ambang", type=float, default=-38); a = ap.parse_args()
au = Path(a.folder) / "audio"
asli, wasli = au / "narasi_asli.mp3", au / "waktu_kata_asli.json"
if not asli.exists():
    shutil.copy(au / "narasi.mp3", asli); shutil.copy(au / "waktu_kata.json", wasli)
SR = 44100
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(asli), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                                 capture_output=True, check=True).stdout, np.int16).astype(np.float32)
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(asli), "-af", f"silencedetect=noise={a.ambang}dB:d=0.12", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
mulai = [float(v) for v in re.findall(r"silence_start: ([0-9.]+)", log)]
akhir = [float(v) for v in re.findall(r"silence_end: ([0-9.]+)", log)]
D = len(x) / SR
potong = []  # (awal, akhir) bagian yang dibuang, detik rekaman asli
for s, e in zip(mulai, akhir):
    if s < 0.3 or e > D - 0.05 or e - s <= a.sisa: continue  # jangan sentuh awal & ekor
    tengah, buang = (s + e) / 2, (e - s) - a.sisa
    potong.append((tengah - buang / 2, tengah + buang / 2))
XF = int(0.015 * SR)
keluar, pos = [], 0
for s, e in potong:
    i, j = int(s * SR), int(e * SR)
    seg = x[pos:i + XF // 2].copy()
    if keluar:  # crossfade dengan ekor potongan sebelumnya
        prev = keluar[-1]; n = min(XF, len(prev), len(seg)); w = np.linspace(0, 1, n, dtype=np.float32)
        prev[-n:] = prev[-n:] * (1 - w) + seg[:n] * w; seg = seg[n:]
    keluar.append(seg); pos = j - XF // 2
seg = x[pos:].copy()
if keluar:
    prev = keluar[-1]; n = min(XF, len(prev), len(seg)); w = np.linspace(0, 1, n, dtype=np.float32)
    prev[-n:] = prev[-n:] * (1 - w) + seg[:n] * w; seg = seg[n:]
keluar.append(seg)
y = np.concatenate(keluar).clip(-32768, 32767).astype(np.int16)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k", str(au / "narasi.mp3")],
               input=y.tobytes(), check=True)
def geser(t):
    o = 0.0
    for s, e in potong:
        if t >= e: o += e - s
        elif t > s: o += t - s
    return round(t - o, 3)
w = json.loads(wasli.read_text(encoding="utf-8"))
for k in w["kata"]: k["mulai"], k["selesai"] = geser(k["mulai"]), geser(k["selesai"])
w["dipadatkan"] = {"sisa_hening": a.sisa, "ambang_db": a.ambang, "potongan": len(potong), "hemat_dtk": round(sum(e - s for s, e in potong), 2)}
(au / "waktu_kata.json").write_text(json.dumps(w, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(potong)} celah dipadatkan, hemat {sum(e - s for s, e in potong):.2f} dtk: {D:.2f} -> {len(y) / SR:.2f} dtk")
