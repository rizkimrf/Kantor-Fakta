"""Ukur campuran suara video gaya kertas terhadap patokan niche (4 video teratas, 24 Des 2026).
Pakai: python studio-aset/cetakan-horor/mesin.py <folder> --suara-ke /tmp/x.wav && python scripts/ukur_suara.py /tmp/x.wav
Patokan: suara pertama 0,00 dtk; hentakan 0,1 dtk pertama +5..+7 dB; latar di sela kata -11..-14 dB; selisih antar tokoh <= 3 dB; efek jelas 2-7 per menit; p90 sela kata <= -3 dB."""
import sys, os, json, numpy as np, scipy.io.wavfile as wf, scipy.signal as sg
def ukur(f):
    sr, x = wf.read(f); m = (x.astype(np.float32) / 32768).mean(1); W = json.load(open(f + ".json")); D = len(m) / sr; n = int(.03 * sr); F = len(m) // n
    db = lambda y: 20 * np.log10(np.array([np.sqrt((y[i * n:(i + 1) * n] ** 2).mean()) + 1e-6 for i in range(F)])); r = db(m); s, l = np.zeros(F, bool), np.zeros(F, bool)
    for a, b, _ in W: s[int(a / .03):int(b / .03) + 1] = True; l[max(0, int((a - .12) / .03)):int((b + .15) / .03) + 1] = True
    sp = np.median(r[s]); g = r[~l] - sp; e = [np.median(r[int(a / .03):int(b / .03) + 1]) - sp for a, b, _ in W]; tk = {q: round(float(np.median([v for v, w in zip(e, W) if w[2] == q])), 1) for q in {w[2] for w in W}}
    ry = db(sg.lfilter(*sg.butter(2, [300 / (sr / 2), 6000 / (sr / 2)], "band"), m)); on = [i for i in range(3, F) if not l[i] and ry[i] - np.median(ry[max(0, i - 12):i]) > 9]; ev = [i for k, i in enumerate(on) if k == 0 or i - on[k - 1] > 10]; gp = [b0 - a1 for (a0, a1, _), (b0, b1, _) in zip(W, W[1:])]
    return {"durasi": round(D, 1), "suara_pertama": W[0][0], "hentakan_db": round(float(20 * np.log10(np.sqrt((m[:int(.1 * sr)] ** 2).mean()) + 1e-9) - sp), 1), "latar_db": round(float(np.median(g)), 1), "sela_p90_db": round(float(np.percentile(g, 90)), 1), "jeda_0,6_per_menit": round(60 * sum(q >= .6 for q in gp) / D, 1), "efek_jelas_per_menit": round(60 * len(ev) / D, 1), "tokoh_db": tk, "selisih_tokoh_db": round(max(tk.values()) - min(tk.values()), 1)}
def ukur_lapis(f):
    """Latar & efek diukur dari lapisan mesin sendiri dengan cara yang sama seperti 13 video niche (25 Des 2026, suara dipisah dari latar). Niche ramai: latar di sela ucapan -16 dB, efek jelas +-10 per menit."""
    L = np.load(f + ".lapis.npz"); sr, y = wf.read(f); y = (y.astype(np.float32) / 32768).mean(1); v, a = L["suara"], L["semua"]; n = min(len(y), len(a)); v, a, y = v[:n], a[:n], y[:n]
    h = lambda x: np.sqrt(np.convolve(x ** 2, np.ones(882) / 882, "same") + 1e-10); g = h(y) / h(a); v = v * g; l = a * g - v   # penguatan kompresor ikut dihitung
    R = []
    for p, q, _ in json.load(open(f + ".json")):
        if R and p - R[-1][1] < .22: R[-1][1] = q
        else: R.append([p, q])
    db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); ref = np.median([db(v[int(p * sr):int(q * sr)]) for p, q in R if q - p >= .18]); F = int(.05 * sr); K = range(0, n - F, F)
    hf = sg.sosfilt(sg.butter(4, [1500, 9000], "band", fs=sr, output="sos"), l); E = np.array([db(l[i:i + F]) for i in K]) - ref; H = np.array([db(hf[i:i + F]) for i in K]) - ref; t = np.arange(len(E)) * .05
    diam = np.array([not any(p - .05 <= x <= q + .05 for p, q in R) for x in t]); ef = []
    for i in range(6, len(E) - 1):
        naik = max(E[i] - np.median(E[max(0, i - 12):i]), H[i] - np.median(H[max(0, i - 12):i])); atas = E[i:i + 4].max()
        if naik > 8 and E[i] > -24 and (not ef or t[i] - ef[-1][0] > .45): ef.append((round(float(t[i]), 2), round(float(atas), 1)))
    return {"latar_sela_db": round(float(np.median(E[diam])), 1), "latar_bawah_suara_db": round(float(np.median(E[~diam])), 1), "efek_per_menit": round(60 * sum(e[1] > -12 for e in ef) / (n / sr), 1), "efek": [e for e in ef if e[1] > -12]}
if __name__ == "__main__":
    for f in sys.argv[1:]: print(f.split("/")[-1], json.dumps(ukur(f), ensure_ascii=False))
    for f in sys.argv[1:]:
        if os.path.exists(f + ".lapis.npz"): print("  lapisan", f.split("/")[-1], json.dumps(ukur_lapis(f)))
