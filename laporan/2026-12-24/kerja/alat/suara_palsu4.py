#!/usr/bin/env python3
"""suara_palsu4.py <folder kerja> <folder uji>: suara pengganti (dengung) per tokoh dengan waktu kata perkiraan, menguji gambar SEBELUM kredit dipakai."""
import sys, json, re, shutil, pathlib, subprocess, numpy as np, wave
s, u = map(pathlib.Path, sys.argv[1:3]); SR = 44100
if u.exists(): shutil.rmtree(u)
shutil.copytree(s, u); (u/"audio").mkdir(exist_ok=True); K, t = [], .12
T = {"TAMU ANAK": ("tamu_anak", 300, .95), "TAMU TUA": ("tamu_tua", 190, 1.15), "RATIH": ("ratih", 215, 1.08)}
for b in [x for x in (u/"naskah_suara.txt").read_text().splitlines() if x.strip()]:
    n, isi = b.split(":", 1); id_, f0, pl = T[n.strip()]
    for w in re.sub(r"\[[^\]]*\]\s*", "", isi).split():
        d = (.15 + .055 * len(re.sub(r"\W", "", w))) * pl; K.append({"kata": w, "mulai": round(t, 3), "selesai": round(t + d, 3), "pembicara": id_, "f": f0}); t += d + (.55 if w.endswith("...") else .42 if w[-1] in ".?!" else .2 if w.endswith(",") else .05)
    t += .2
n = int((t + .5) * SR); x = np.zeros(n)
for k in K:
    a, e = int(k["mulai"] * SR), int(k["selesai"] * SR); q = np.arange(e - a) / SR; x[a:e] += .12 * np.sign(np.sin(2 * np.pi * k.pop("f") * q)) * np.abs(np.sin(np.pi * np.linspace(0, 1, e - a) * 1.5)) ** .5
with wave.open(str(u/"audio/n.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32000).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(u/"audio/n.wav"), "-b:a", "128k", str(u/"audio/narasi.mp3")], check=True); (u/"audio/n.wav").unlink()
(u/"audio/waktu_kata.json").write_text(json.dumps({"kata": K}, ensure_ascii=False)); print(u.name, len(K), "kata", round(t, 1), "dtk")
