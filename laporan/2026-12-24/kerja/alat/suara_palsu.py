#!/usr/bin/env python3
"""suara_palsu.py <folder kerja> <folder uji>: salin folder kerja + suara pengganti (dengung) dengan waktu kata perkiraan, untuk menguji gambar SEBELUM kredit suara dipakai."""
import sys, json, re, shutil, pathlib, subprocess, numpy as np, wave
s, u = map(pathlib.Path, sys.argv[1:3]); SR = 44100
if u.exists(): shutil.rmtree(u)
shutil.copytree(s, u); (u/"audio").mkdir(exist_ok=True); K, t = [], .12
for b in [x for x in (u/"naskah_suara.txt").read_text().splitlines() if x.strip()]:
    pelan = 1.12 if "[slowly]" in b else 1.0
    for w in re.sub(r"\[[^\]]*\]\s*", "", b).split():
        d = (.13 + .052 * len(re.sub(r"\W", "", w))) * pelan; K.append({"kata": w, "mulai": round(t, 3), "selesai": round(t + d, 3), "pembicara": "ratih"}); t += d + (.5 if w.endswith("...") else .38 if w[-1] in ".?!" else .16 if w.endswith(",") else .045)
    t += .22
n = int((t + .5) * SR); x = np.zeros(n)
for k in K:
    a, e = int(k["mulai"] * SR), int(k["selesai"] * SR); q = np.arange(e - a) / SR; x[a:e] += .3 * np.sign(np.sin(2 * np.pi * 170 * q)) * np.sin(np.pi * np.linspace(0, 1, e - a)) ** .5 * .4
with wave.open(str(u/"audio/n.wav"), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x * 32000).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(u/"audio/n.wav"), "-b:a", "128k", str(u/"audio/narasi.mp3")], check=True); (u/"audio/n.wav").unlink()
(u/"audio/waktu_kata.json").write_text(json.dumps({"kata": K}, ensure_ascii=False)); print(u.name, len(K), "kata", round(t, 1), "dtk")
