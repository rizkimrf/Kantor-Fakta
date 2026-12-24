"""Pindahkan video gaya kertas dari folder kerja ke antrean/ (24 Des 2026, Ken).
Pakai: python scripts/pasang_antrean.py laporan/<tgl>/kerja/v5/k07 antrean/<folder> "catatan Kiki" ["catatan Bos"]
- menyalin naskah, suara, linimasa, adegan, SEO, paket unggah, sampul
- master.mp4 = video mutu penuh (diunggah Bos; tidak ikut GitHub) · final.mp4 = salinan <= 18 MB untuk Kantor Visual
- mencatat SHA256 dan mengembalikan tahap ke 'review' (persetujuan versi lama tidak berlaku)"""
import datetime, hashlib, json, shutil, subprocess, sys
from pathlib import Path
A, B = Path(sys.argv[1]), Path(sys.argv[2]); catat = sys.argv[3] if len(sys.argv) > 3 else ""; bos = sys.argv[4] if len(sys.argv) > 4 else ""
B.mkdir(parents=True, exist_ok=True)
for n in ("adegan.py", "susun_efek.py", "aset_manifest.md", "cek_fakta.md", "review.md", "linimasa.json", "naskah.json", "naskah_suara.txt", "paket_unggah.md", "seo.md", "thumbnail.png", "unggah.json"):
    if (A / n).exists(): shutil.copy(A / n, B / n)
(B / "audio").mkdir(exist_ok=True)
for n in ("narasi.mp3", "waktu_kata.json"): shutil.copy(A / "audio" / n, B / "audio" / n)
shutil.copy(A / "final.mp4", B / "master.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(B / "master.mp4")], capture_output=True, text=True).stdout)
kb = int(17.2 * 8 * 1024 * 1024 / 1000 / dur - 128)                 # ukuran akhir +-17 MB
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(B / "master.mp4"), "-c:v", "libx264", "-preset", "fast", "-b:v", f"{kb}k", "-maxrate", f"{int(kb * 1.5)}k", "-bufsize", f"{kb * 3}k", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(B / "final.mp4")], check=True)
sha = {n: hashlib.sha256((B / n).read_bytes()).hexdigest() for n in ("master.mp4", "final.mp4")}
p = B / "status.json"; S = json.loads(p.read_text()); S.update(tahap="review", masalah=None, catatan_bos="", sha256=sha); S["judul"] = json.loads((B / "naskah.json").read_text())["judul"]
w = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%dT%H:%M+08:00")
if catat: S["riwayat"].append({"waktu": w, "siapa": "Kiki", "teks": catat})
if bos: S["riwayat"].append({"waktu": w, "siapa": "Bos", "teks": bos})
p.write_text(json.dumps(S, ensure_ascii=False, indent=2)); print(f"{B.name}: {dur:.1f} dtk · final {(B / 'final.mp4').stat().st_size / 1e6:.1f} MB · master {(B / 'master.mp4').stat().st_size / 1e6:.1f} MB\n" + json.dumps(sha))
