"""Uji satu cerita UTUH sebelum suaranya direkam (0 kredit): membuat suara tiruan (dengung per kata), lalu menjalankan mesin sampai rencana & lembar kontak.
python alat/suara_tiruan.py <folder cerita> [jarak detik=1.8]   -> /tmp/uji_cerita/<nama>/ (rencana, cek_*.jpg) + lembar kontak /tmp/uji_cerita/<nama>.jpg
Memakai naskah_suara.txt, linimasa.json, adegan.py. Durasi aslinya biasanya 5-10% lebih pendek."""
import sys, re, json, shutil, subprocess, glob, numpy as np, scipy.io.wavfile as wf, cv2
from pathlib import Path
R = Path(__file__).resolve().parents[1]; A = Path(sys.argv[1]).resolve(); JR = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8; D = Path("/tmp/uji_cerita") / A.name
shutil.rmtree(D, ignore_errors=True); shutil.copytree(A, D, ignore=shutil.ignore_patterns("audio", "__pycache__", "_kerja", "final*")); (D / "audio").mkdir()
q = D / "adegan.py"; q.write_text(re.sub(r"Path\(__file__\)\.resolve\(\)\.parents\[\d\]", f"Path('{R}')", q.read_text()))
AL = json.loads((R / "data/suara_tokoh.json").read_text())["alias"]; HZ = dict(ratih=195, tamu_anak=345, tamu_tua=190, tamu_pria=145, kakek=130, buyut=175, abang=380); SR = 44100; t = .12; K = []; x = np.zeros(SR * 150)
for l in (D / "naskah_suara.txt").read_text().splitlines():
    if ":" not in l: continue
    n, isi = l.split(":", 1); si = AL.get(n.strip(), n.strip().lower().replace(" ", "_"))
    for w in re.sub(r"\[[^\]]*\]", "", isi).split():
        d = .10 + .060 * len(re.sub(r"\W", "", w)); i, m = int(t * SR), int(d * SR); u = np.arange(m) / SR; f = HZ.get(si, 180); e = np.sin(np.pi * np.minimum(1, u / d)) ** .6 * (.7 + .3 * np.sin(2 * np.pi * 7 * u)); x[i:i + m] += sum(np.sin(2 * np.pi * f * j * u) / j for j in range(1, 9)) * e * .16
        K.append(dict(kata=w, mulai=round(t, 3), selesai=round(t + d, 3), pembicara=si)); t += d + (.42 if "..." in w else .36 if re.search(r'[.?!]"?$', w) else .20 if w.endswith(",") else .035)
    t += .25
x = x[:int((t + .3) * SR)]; wf.write(D / "n.wav", SR, (x / np.abs(x).max() * .7 * 32767).astype(np.int16)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(D / "n.wav"), "-b:a", "128k", str(D / "audio/narasi.mp3")], check=True)
(D / "audio/waktu_kata.json").write_text(json.dumps(dict(model="tiruan", kata=K))); (D / "status.json").write_text('{"playlist": "satu-kasus"}')
subprocess.run([sys.executable, str(R / "studio-aset/cetakan-horor/mesin.py"), str(D), "--cek", "0.3"], check=True); dur = json.loads((D / "_kerja/rencana.json").read_text())["dur"]
[Path(f).unlink() for f in glob.glob(str(D / "_kerja/cek_*.jpg"))]; ts = [str(round(JR * i + .15, 2)) for i in range(int(dur / JR) + 1) if JR * i + .15 < dur]; subprocess.run([sys.executable, str(R / "studio-aset/kertas/gambar.py"), str(D), str(D / "_kerja/rencana.json"), str(D / "_kerja"), "--cek", *ts], check=True)
o, L, F = [], [], sorted(glob.glob(str(D / "_kerja/cek_*.jpg")))
for f in F: im = cv2.imread(f); L.append(cv2.cvtColor(cv2.resize(im, (108, 192), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2LAB)[:, :, 0].mean() / 2.55); im = cv2.resize(im, (250, 444), interpolation=cv2.INTER_AREA); cv2.putText(im, Path(f).stem[4:], (6, 18), 0, .5, (255, 255, 255), 1, cv2.LINE_AA); o.append(im)
o += [np.zeros_like(o[0])] * ((-len(o)) % 10); cv2.imwrite(f"/tmp/uji_cerita/{A.name}.jpg", np.vstack([np.hstack(o[j:j + 10]) for j in range(0, len(o), 10)]), [1, 84])
print(f"{A.name}: {len(K)} kata, {dur:.1f} dtk; terang rata-rata {np.mean(L):.0f}, paling gelap {min(L):.0f} di {Path(F[int(np.argmin(L))]).stem[4:]}; lembar kontak /tmp/uji_cerita/{A.name}.jpg")
