"""Ukur campuran suara video gaya kertas terhadap patokan niche (4 video teratas, 24 Des 2026).
Pakai: python studio-aset/cetakan-horor/mesin.py <folder> --suara-ke /tmp/x.wav && python scripts/ukur_suara.py /tmp/x.wav
Patokan: suara pertama 0,00 dtk; hentakan 0,1 dtk pertama +5..+7 dB; latar di sela kata -11..-14 dB; selisih antar tokoh <= 3 dB; efek jelas 2-7 per menit; p90 sela kata <= -3 dB."""
import sys, json, numpy as np, scipy.io.wavfile as wf, scipy.signal as sg
def ukur(f):
    sr, x = wf.read(f); m = (x.astype(np.float32) / 32768).mean(1); W = json.load(open(f + ".json")); D = len(m) / sr; n = int(.03 * sr); F = len(m) // n
    db = lambda y: 20 * np.log10(np.array([np.sqrt((y[i * n:(i + 1) * n] ** 2).mean()) + 1e-6 for i in range(F)])); r = db(m); s, l = np.zeros(F, bool), np.zeros(F, bool)
    for a, b, _ in W: s[int(a / .03):int(b / .03) + 1] = True; l[max(0, int((a - .12) / .03)):int((b + .15) / .03) + 1] = True
    sp = np.median(r[s]); g = r[~l] - sp; e = [np.median(r[int(a / .03):int(b / .03) + 1]) - sp for a, b, _ in W]; tk = {q: round(float(np.median([v for v, w in zip(e, W) if w[2] == q])), 1) for q in {w[2] for w in W}}
    ry = db(sg.lfilter(*sg.butter(2, [300 / (sr / 2), 6000 / (sr / 2)], "band"), m)); on = [i for i in range(3, F) if not l[i] and ry[i] - np.median(ry[max(0, i - 12):i]) > 9]; ev = [i for k, i in enumerate(on) if k == 0 or i - on[k - 1] > 10]; gp = [b0 - a1 for (a0, a1, _), (b0, b1, _) in zip(W, W[1:])]
    return {"durasi": round(D, 1), "suara_pertama": W[0][0], "hentakan_db": round(float(20 * np.log10(np.sqrt((m[:int(.1 * sr)] ** 2).mean()) + 1e-9) - sp), 1), "latar_db": round(float(np.median(g)), 1), "sela_p90_db": round(float(np.percentile(g, 90)), 1), "jeda_0,6_per_menit": round(60 * sum(q >= .6 for q in gp) / D, 1), "efek_jelas_per_menit": round(60 * len(ev) / D, 1), "tokoh_db": tk, "selisih_tokoh_db": round(max(tk.values()) - min(tk.values()), 1)}
if __name__ == "__main__":
    for f in sys.argv[1:]: print(f.split("/")[-1], json.dumps(ukur(f), ensure_ascii=False))
