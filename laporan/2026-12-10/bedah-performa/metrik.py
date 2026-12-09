"""Ukur video pendek secara objektif (sama untuk video kita & referensi).
Keluaran JSON per video: durasi, loudness, LRA, waktu suara pertama, rasio bicara, perkiraan suku kata/dtk,
jarak suara-ke-latar, potongan/menit, gerak gambar, kecerahan."""
import json, subprocess, sys, re
from pathlib import Path
import numpy as np, scipy.signal as sg

def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)

def loud(path):
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"])
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr); L = re.findall(r"LRA:\s+([\d.]+) LU", r.stderr)
    return (float(I[-1]) if I else None, float(L[-1]) if L else None)

def audio(path, sr=16000):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768, sr

def analisis_audio(x, sr):
    hop, win = int(.01 * sr), int(.03 * sr)
    f, t, Z = sg.stft(x, sr, nperseg=win, noverlap=win - hop, boundary=None)
    P = np.abs(Z) ** 2
    band = (f >= 300) & (f <= 3400); hi = (f > 3400)
    eb = 10 * np.log10(P[band].sum(0) + 1e-10)
    tot = 10 * np.log10(P.sum(0) + 1e-10)
    floor = np.percentile(eb, 10); peak = np.percentile(eb, 95)
    # suara bicara kira-kira: energi pita bicara > lantai + 15 dB dan > puncak - 25 dB, dihaluskan 150 ms
    raw = (eb > floor + 15) & (eb > peak - 25)
    k = 15; sm = np.convolve(raw.astype(float), np.ones(k) / k, "same") > .5
    t_first = float(t[np.argmax(sm)]) if sm.any() else None
    ratio = float(sm.mean())
    # perkiraan laju suku kata: puncak selubung pita bicara 2-10 Hz di bagian bicara
    env = 10 ** (eb / 20); env = sg.filtfilt(*sg.butter(2, 10 / (100 / 2)), env)
    pk, _ = sg.find_peaks(env, prominence=np.percentile(env, 60) * .35, distance=8)
    pk = [p for p in pk if sm[p]]
    dur_speech = sm.sum() * .01
    syl = len(pk) / dur_speech if dur_speech > 1 else None
    # jarak bicara vs latar: median energi saat bicara - median saat tidak bicara (dB)
    snr = float(np.median(eb[sm]) - np.median(eb[~sm])) if sm.any() and (~sm).any() else None
    # porsi frekuensi tinggi (desis) saat tidak bicara
    hiss = float(np.median(10 * np.log10(P[hi][:, ~sm].sum(0) + 1e-10) - tot[~sm])) if (~sm).any() else None
    # hening: frame dengan total energi < -60 dB
    sunyi = float((tot < -60).mean())
    return dict(t_suara_pertama=t_first, rasio_bicara=round(ratio, 3), suku_kata_per_dtk=round(syl, 2) if syl else None,
                jarak_bicara_latar_db=round(snr, 1) if snr else None, porsi_desis_db=round(hiss, 1) if hiss else None,
                porsi_hening=round(sunyi, 3))

def video(path, fps=10):
    W, H = 72, 128
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={fps},scale={W}:{H},format=gray", "-f", "rawvideo", "-"], capture_output=True)
    fr = np.frombuffer(r.stdout, dtype=np.uint8).reshape(-1, H, W).astype(np.float32)
    d = np.abs(np.diff(fr, axis=0)).mean((1, 2))
    med = sg.medfilt(d, 9)
    cuts = np.where((d > 18) & (d > 4 * (med + 1)))[0]
    # gabungkan potongan yang berdekatan (< 0,5 dtk)
    c2 = []
    for c in cuts:
        if not c2 or c - c2[-1] > 5: c2.append(c)
    dur = len(fr) / fps
    per_dtk = [d[i:i + fps].mean() for i in range(0, len(d), fps)]
    gerak = float(np.median(per_dtk)); diam = float(np.mean(np.array(per_dtk) < 0.6))
    bright = float(fr.mean())
    # gerak di 3 detik pertama & jumlah ganti gambar di 5 detik pertama
    g3 = float(d[:3 * fps].mean()) if len(d) > 3 * fps else None
    c5 = int(sum(1 for c in c2 if c < 5 * fps))
    return dict(potongan_per_menit=round(len(c2) / dur * 60, 1), gerak_median=round(gerak, 2), porsi_detik_diam=round(diam, 2),
                kecerahan=round(bright, 1), gerak_3dtk_pertama=round(g3, 2) if g3 else None, potongan_5dtk_pertama=c5)

if __name__ == "__main__":
    out = {}
    for p in sys.argv[1:]:
        name, path = p.split("=", 1) if "=" in p else (Path(p).stem, p)
        dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout)
        I, L = loud(path); x, sr = audio(path)
        res = dict(durasi=round(dur, 1), lufs=I, lra=L); res.update(analisis_audio(x, sr)); res.update(video(path))
        out[name] = res; print(name, json.dumps(res, ensure_ascii=False), flush=True)
    json.dump(out, open("/home/claude/audit/metrik_" + str(abs(hash(tuple(sys.argv[1:]))) % 10000) + ".json", "w"), ensure_ascii=False, indent=1)
