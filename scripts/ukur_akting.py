"""Ukur AKTING SUARA hasil rekaman (Bos 25 Des 02.39: "cek ulang sound akting karakternya"). Hanya membaca, tanpa kredit.
Pakai: python scripts/ukur_akting.py <folder berisi audio/narasi.mp3 + audio/waktu_kata.json>   (butuh praat-parselmouth; dipasang sendiri bila belum ada)
Patokan (laporan/2026-12-25/riset-naskah-suara-emosi.md, 13 video ramai): panjang satu tarikan ucapan 1,4-2,7 dtk; ayunan nada 2,5-3,5 setengah nada; bisikan <= 10% ucapan. Cerita 5-7: 1,0-1,2 dtk; 2,0-2,7; 7-12%."""
import sys, json, subprocess, pathlib, tempfile, numpy as np, scipy.io.wavfile as wf
try: import parselmouth
except ImportError: subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "praat-parselmouth"], check=True); import parselmouth
def ukur(f):
    f = pathlib.Path(f); K = json.loads((f / "audio/waktu_kata.json").read_text())["kata"]; t = pathlib.Path(tempfile.mkdtemp()) / "n.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f / "audio/narasi.mp3"), "-ac", "1", "-ar", "16000", str(t)], check=True); sr, x = wf.read(t); x = x.astype(np.float64) / 32768
    p = parselmouth.Sound(x, sr).to_pitch_ac(time_step=.01, pitch_floor=75, pitch_ceiling=520); fr, tt = p.selected_array["frequency"], p.xs(); F = []
    for k in K:
        if F and F[-1]["siapa"] == k["pembicara"] and k["mulai"] - F[-1]["b"] < .22: F[-1]["b"] = k["selesai"]; F[-1]["teks"] += " " + k["kata"]
        else: F.append(dict(siapa=k["pembicara"], a=k["mulai"], b=k["selesai"], teks=k["kata"]))
    for q in F:
        v = fr[(tt >= q["a"]) & (tt <= q["b"])]; w = v[v > 0]; q["dtk"] = q["b"] - q["a"]; q["bersuara"] = len(w) / max(1, len(v)); q["ayun"] = float((12 * np.log2(w / np.median(w))).std()) if len(w) > 8 else None; q["hz"] = float(np.median(w)) if len(w) > 8 else None
    m = lambda s: float(np.median(s)) if len(s) else 0; o = dict(ucapan=len(F), panjang_dtk=round(m([q["dtk"] for q in F]), 2), ayun=round(m([q["ayun"] for q in F if q["ayun"]]), 2), bisik_persen=round(100 * np.mean([q["bersuara"] < .35 for q in F])), jeda_dtk=round(m([b["a"] - a["b"] for a, b in zip(F, F[1:])]), 2))
    o["tokoh"] = {s: dict(ayun=round(m([q["ayun"] for q in F if q["siapa"] == s and q["ayun"]]), 2), hz=round(m([q["hz"] for q in F if q["siapa"] == s and q["hz"]]))) for s in dict.fromkeys(q["siapa"] for q in F)}
    o["saran_ayun"] = {s: round(min(1.3, max(1.0, 3.0 / max(1.5, v["ayun"]))), 2) for s, v in o["tokoh"].items() if v["ayun"]}   # isi "ayun" di linimasa.json supaya mendekati 3,0
    return o, F
if __name__ == "__main__":
    for a in sys.argv[1:]:
        o, F = ukur(a); print(pathlib.Path(a).name, json.dumps(o, ensure_ascii=False))
        for q in sorted((q for q in F if q["ayun"]), key=lambda q: q["ayun"])[:3]: print(f"   paling datar: {q['ayun']:.1f}  {q['siapa']}: {q['teks'][:70]}")
