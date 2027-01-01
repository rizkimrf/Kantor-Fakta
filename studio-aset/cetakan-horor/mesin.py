"""CETAKAN HOROR Radio Kentongan — mesin Shorts 9:16 (Kiki, 6 Des 2026; dibuat dari PT-01, dipakai ulang semua Shorts).
Masukan (folder video):
  naskah_suara.txt            baris "NAMA: [tag] teks" (scripts/suara.py)
  audio/narasi.mp3 + audio/waktu_kata.json
  linimasa.json               rencana gambar & suara per baris (lihat README.md di folder ini)
Keluaran: final.mp4 (1080x1920, 30 fps tetap, ≤ 18 MB), thumbnail.png
Pemakaian: python studio-aset/cetakan-horor/mesin.py antrean/<folder> [--cek 3.0 12.5 ...] [--audio-saja]
Standar Bos 6 Des: tanpa bingkai hitam (kamera lebih besar dari layar), tanpa glitch/patah (goyang frekuensi rendah,
transisi 0,3 dtk ber-easing, statis halus), subtitle per tokoh berwarna, close-up benda saat disebut, SFX tegang benar-benar mencekam.
"""
import base64, json, os, re, subprocess, sys, tempfile, shutil
from pathlib import Path
import numpy as np, scipy.signal as sg, scipy.io.wavfile as wf

R = Path(__file__).resolve().parents[2]
SINI = Path(__file__).resolve().parent
FOLDER = Path(sys.argv[1]).resolve()
CEK = [float(x) for x in sys.argv[sys.argv.index("--cek") + 1:] if not x.startswith("--")] if "--cek" in sys.argv else []
FPS, SR = 30, 44100
KONF = json.loads((R / "data/suara_tokoh.json").read_text())
ALIAS = sorted(KONF["alias"].items(), key=lambda x: -len(x[0]))
LIN = json.loads((FOLDER / "linimasa.json").read_text())
KERTAS = LIN.get("gaya_visual") == "kertas"   # 24 Des (gaya D dikunci): bingkai digambar studio-aset/kertas/gambar.py + <folder>/adegan.py
FPS = int(LIN.get("fps", 30)) if KERTAS else 30   # 24 Des 16.25 (Bos: animasi patah-patah): gaya kertas boleh 60 bingkai per detik
tmp = Path(tempfile.mkdtemp())

# ---------- 1. baris naskah -> potongan suara ----------
baris = []
for b in (FOLDER / "naskah_suara.txt").read_text().splitlines():
    if not b.strip(): continue
    siapa, isi = KONF["bawaan"], b.strip()
    for a, kode in ALIAS:
        m = re.match(rf"\s*{re.escape(a)}\s*:\s*(.*)", b, re.I)
        if m: siapa, isi = kode, m.group(1).strip(); break
    baris.append({"siapa": siapa, "kata": re.sub(r"\[[^\]]*\]", "", isi).split()})
assert len(baris) == len(LIN["baris"]), f"linimasa {len(LIN['baris'])} baris, naskah {len(baris)} baris"
kata = json.loads((FOLDER / "audio/waktu_kata.json").read_text())["kata"]
assert len(kata) == sum(len(b["kata"]) for b in baris), "jumlah kata audio != naskah"
i = 0
for b in baris:
    ws = kata[i:i + len(b["kata"])]; i += len(b["kata"])
    b["src0"], b["src1"] = ws[0]["mulai"], ws[-1]["selesai"]
    b["kw"] = [(w["mulai"] - ws[0]["mulai"], w["selesai"] - ws[0]["mulai"]) for w in ws]
for k, b in enumerate(baris):
    lo = (baris[k - 1]["src1"] + b["src0"]) / 2 if k else max(0, b["src0"] - .1)
    b["cut0"] = max(lo, b["src0"] - LIN.get("tepi_awal", .08))
    hi = (b["src1"] + baris[k + 1]["src0"]) / 2 if k + 1 < len(baris) else b["src1"] + .35
    b["cut1"] = min(hi, b["src1"] + LIN.get("tepi_akhir", .14))

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(FOLDER / "audio/narasi.mp3"), "-ac", "1", "-ar", str(SR), str(tmp / "n.wav")], check=True)
_, suara = wf.read(tmp / "n.wav"); suara = suara.astype(np.float64) / 32768
def tepi_bunyi():
    """31 Des (cek ulang Bos 18.54): waktu kata ElevenLabs terlambat 60-300 ms dari bunyinya. Akibatnya huruf pertama kalimat terpotong ("Paginya" jadi "aginya") dan potongan itu menempel di ujung kalimat sebelumnya ("...berdua. Te").
    Batas potongan sekarang dicari dari hening di antara dua kalimat pada rekamannya sendiri, bukan dari waktu kata."""
    n = int(.004 * SR); f = lambda q: np.sqrt(np.convolve(q ** 2, np.ones(n) / n, "same") + 1e-14); e = np.maximum(f(suara), 1.5 * f(sg.sosfilt(sg.butter(2, 1500, "high", fs=SR, output="sos"), suara))); geser = []
    for k, b in enumerate(baris):
        r = np.percentile(e[int(b["src0"] * SR):int(b["src1"] * SR)], 90); w0 = max(0.0, b["src0"] - .60, baris[k - 1]["src0"] + baris[k - 1]["kw"][-1][0] + .06 if k else 0.0); i0, i1 = int(w0 * SR), int((b["src0"] + .04) * SR)
        diam = e[i0:i1] < r * 10 ** (-42 / 20); d = np.flatnonzero(np.diff(np.concatenate([[0], diam.astype(np.int8), [0]]))); L_ = [(x, y) for x, y in zip(d[::2], d[1::2]) if y - x >= .018 * SR]
        if L_: x, y = L_[-1]; h0, h1 = (i0 + x) / SR, (i0 + y) / SR                   # hening terakhir sebelum kata pertama
        else: m = i0 + int(np.argmin(e[i0:i1])); h0 = h1 = m / SR                        # tidak ada hening: titik paling pelan
        geser.append(b["src0"] - h1); b["cut0"] = max(h0, h1 - .012)
        kw = [list(q) for q in b["kw"]]; kw[0][0] = min(0.0, h1 - b["src0"]) if k else 0.0          # teks bawah dan efek ikut bunyi yang sebenarnya
        for i in range(len(kw) - 1):                                                   # kata sesudah jeda: awalnya juga dari hening terakhir sebelum kata itu
            p0, p1, q0 = (b["src0"] + z for z in (*kw[i], kw[i + 1][0])); j0, j1 = int((p0 + .6 * (p1 - p0)) * SR), int((q0 + .04) * SR)
            dd = np.flatnonzero(np.diff(np.concatenate([[0], (e[j0:j1] < r * 10 ** (-36 / 20)).astype(np.int8), [0]]))); H_ = [(x, y) for x, y in zip(dd[::2], dd[1::2]) if y - x >= .04 * SR]
            if H_: kw[i][1], kw[i + 1][0] = (j0 + H_[-1][0]) / SR - b["src0"], (j0 + H_[-1][1]) / SR - b["src0"]
        b["kw"] = [tuple(q) for q in kw]
        if k: q = baris[k - 1]; q["cut1"] = min(max(q["cut1"], h0 + .02) if h0 - q["cut1"] < .25 else q["cut1"], max(h0, h1 - .012))   # ekor kalimat sebelumnya utuh, tidak pernah melewati awal kalimat ini
    for b in baris:                                                                    # uji Dimas: bunyi sesudah hening >= 0,14 dtk di ekor = isak/gagap tokoh berikutnya atau kalimat yang dibuang
        r = np.percentile(e[int(b["src0"] * SR):int(b["src1"] * SR)], 90); j0, j1 = int((b["src1"] - .34) * SR), min(len(e), int(b["cut1"] * SR)); d = np.flatnonzero(np.diff(np.concatenate([[0], (e[j0:j1] < r * 10 ** (-36 / 20)).astype(np.int8), [0]])))
        H_ = [(x, y) for x, y in zip(d[::2], d[1::2]) if y - x >= .14 * SR and j0 + y < j1 - .012 * SR and e[j0 + y:j1].max() > r * 10 ** (-22 / 20)]
        if H_: b["diam"] = b["cut1"] - (j0 + H_[0][0]) / SR - .05
    print(f"awal kalimat dari bunyinya: {sum(g > .085 for g in geser)} dari {len(baris)} baris tadinya terpotong (terlambat sampai {1000 * max(geser):.0f} ms)")
if KERTAS and LIN.get("tepi_bunyi", 1): tepi_bunyi()

def regang(seg, f, nada=0.0):
    """Percepat tanpa mengubah nada (rubberband). f > 1 = lebih cepat. nada = geser setengah nada dengan warna suara (formant) dijaga (24 Des, gaya kertas: Ratih sedikit lebih rendah)."""
    if abs(f - 1) < .01 and abs(nada) < .05: return seg
    wf.write(tmp / "a.wav", SR, (seg * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "a.wav"), "-af", f"rubberband=tempo={f}:pitch={2 ** (nada / 12):.5f}:transients=crisp:formant=preserved:pitchq=quality", str(tmp / "b.wav")], check=True)
    _, y = wf.read(tmp / "b.wav"); return y.astype(np.float64) / 32768

def ayun(seg, k, lo=80, hi=560):
    """25 Des (riset suara 03.35): naik-turun nada di dalam frasa dilebarkan k kali di sekitar nada tengahnya; tempo, nada tengah, dan warna suara tetap (PSOLA Praat, tanpa biaya).
    Dasar: 5 Shorts yang ramai mengayun 2,5-3,5 setengah nada, rekaman kita 2,0-2,7. k 1,0 = tidak diubah; wajar 1,15-1,3."""
    if abs(k - 1) < .02 or len(seg) < SR // 4: return seg
    try: import parselmouth
    except ImportError: subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "praat-parselmouth"], check=True); import parselmouth
    from parselmouth.praat import call
    M = call(parselmouth.Sound(np.asarray(seg, np.float64), SR), "To Manipulation", .01, lo, hi); T = call(M, "Extract pitch tier"); n = call(T, "Get number of points")
    if n < 5: return seg
    t = np.array([call(T, "Get time from index", i + 1) for i in range(n)]); f = np.array([call(T, "Get value at index", i + 1) for i in range(n)]); g = f.copy(); a = 0
    for i in range(1, n + 1):
        if i == n or t[i] - t[i - 1] > .25:   # satu frasa; loncatan > 8 setengah nada = salah baca nada, dibiarkan
            m = np.median(f[a:i]); d = 12 * np.log2(f[a:i] / m); e = d * k; e = np.where(np.abs(e) > 9, np.sign(e) * (9 + (np.abs(e) - 9) * .35), e); g[a:i] = m * 2 ** (np.where(np.abs(d) > 8, d, e) / 12); a = i
    call(T, "Remove points between", 0, len(seg) / SR)
    for x, y in zip(t, g): call(T, "Add point", float(x), float(y))
    call([T, M], "Replace pitch tier"); o = call(M, "Get resynthesis (overlap-add)").values[0][:len(seg)]
    return np.pad(o, (0, len(seg) - len(o)))
def ayun_jadi(seg, i, k):
    """hasil ayun disimpan di audio/ayun dan ikut paket laptop: laptop tidak perlu Praat atau internet, dan suaranya sama persis"""
    if abs(k - 1) < .02: return seg
    f = FOLDER / f"audio/ayun/b{i:02d}_{k:.2f}.npz"; r = float(np.sqrt((seg ** 2).mean()) + 1e-9)
    if f.exists():
        q = np.load(f)
        if abs(int(q["n"]) - len(seg)) <= 200 and abs(r / float(q["r"]) - 1) < .03: o = q["y"].astype(np.float64) / 32768; return np.pad(o, (0, max(0, len(seg) - len(o))))[:len(seg)]
    o = np.clip(ayun(seg, k) * 32768, -32767, 32767).astype(np.int16); f.parent.mkdir(exist_ok=True); [z.unlink() for z in f.parent.glob(f"b{i:02d}_*.npz")]; np.savez_compressed(f, y=o, n=len(seg), r=r); return o.astype(np.float64) / 32768
def ratakan(x, target=-20.0, kuat=.8, naik=17.0):
    """24 Des (K06 v5): bisikan ElevenLabs bisa 20 dB di bawah kalimat biasa -> hilang di speaker HP. Ratakan keras-lembut per frasa (warna bisik tetap), jeda tidak ikut dinaikkan."""
    from scipy.ndimage import uniform_filter1d as uf, gaussian_filter1d as gf
    m = sg.lfilter(*sg.butter(2, 150 / (SR / 2), "high"), x); cepat = np.sqrt(uf(m ** 2, int(.05 * SR)) + 1e-12); lambat = np.sqrt(uf(m ** 2, int(.45 * SR)) / np.maximum(uf((cepat > 10 ** (-52 / 20)).astype(float), int(.45 * SR)), .15) + 1e-12)
    ada = 20 * np.log10(cepat) > -50; g = np.clip((target - 20 * np.log10(lambat)) * kuat, -6, naik); i = np.arange(len(x)); g = np.interp(i, i[ada], g[ada]) if ada.any() else g * 0
    return x * 10 ** (gf(g, .06 * SR) / 20)
CEPAT = LIN.get("cepat", 1.0); MAXG = LIN.get("jeda_napas_maks", .18)
def rapatkan(b):
    """Jeda napas di dalam kalimat > MAXG dipendekkan (potong di tengah jeda, sambung silang 15 ms). Waktu kata ikut digeser."""
    xf = int(.015 * SR); a0 = int(b["cut0"] * SR); out = suara[a0:int(b["cut1"] * SR)].copy(); geser = 0.0; kw = []
    abs_kw = [(b["src0"] + x, b["src0"] + y) for x, y in b["kw"]]
    hapus = []; tambah = []; minta = {int(k_): v_ for k_, v_ in (b.get("jeda_kata") or {}).items()}   # 24 Des: {"18": .8} = hening 0,8 dtk SEBELUM kata ke-18 (jeda yang ditahan sebelum kata puncak)
    for i_, ((m0, s0), (m1, s1)) in enumerate(zip(abs_kw, abs_kw[1:])):
        g = m1 - s0; mau = minta.get(i_ + 1)
        if mau is not None:
            c = (s0 + m1) / 2
            if g > mau: hapus.append((c - (g - mau) / 2, c + (g - mau) / 2))
            elif g < mau: tambah.append((c, mau - g))
            continue
        if g > MAXG: c = (s0 + m1) / 2; hapus.append((c - (g - MAXG) / 2, c + (g - MAXG) / 2))
    for x0, x1 in reversed(hapus):
        i0, i1 = int((x0 - b["cut0"]) * SR), int((x1 - b["cut0"]) * SR)
        if i1 - i0 <= 2 * xf: continue
        tail = out[i1:]; head = out[:i0]
        cross = head[-xf:] * np.linspace(1, 0, xf) + tail[:xf] * np.linspace(0, 1, xf)
        out = np.concatenate([head[:-xf], cross, tail[xf:]])
    for c, n_ in sorted(tambah, reverse=True):
        c2 = c - sum(min(max(0, c - h0), h1 - h0) for h0, h1 in hapus); i0 = int((c2 - b["cut0"]) * SR); kr, kn = out[:i0].copy(), out[i0:].copy(); x2 = min(int(.03 * SR), len(kr) // 2, len(kn) // 2)
        kr[-x2:] *= np.linspace(1, 0, x2); kn[:x2] *= np.linspace(0, 1, x2); out = np.concatenate([kr, np.zeros(int(n_ * SR)), kn])
    for x, y in abs_kw:
        d = sum(min(max(0, x - h0), h1 - h0) for h0, h1 in hapus) - sum(n_ for c, n_ in tambah if x > c)
        kw.append((x - d - b["src0"], y - d - b["src0"]))
    b["kw"] = kw
    return out
for b, L in zip(baris, LIN["baris"]):
    f = L.get("cepat", CEPAT); b["jeda_kata"] = L.get("jeda_kata")
    seg = rapatkan(b)
    if L.get("efek") == "rekaman":   # suara diputar ulang dari laptop: sempit, desis pita, sedikit goyang
        seg = sg.lfilter(*sg.butter(2, [350 / (SR / 2), 3200 / (SR / 2)], "band"), seg) * 1.6
        seg = seg + np.random.default_rng(3).standard_normal(len(seg)) * .012
    if L.get("efek") == "jauh":   # 24 Des (v4): suara dari balik pintu/ruang lain: tumpul, bergema pendek, tetap terbaca
        seg = sg.lfilter(*sg.butter(2, [220 / (SR / 2), 1900 / (SR / 2)], "band"), seg) * 1.5
        ek = seg.copy()
        for d_, g_ in ((.061, .42), (.097, .33), (.149, .24), (.211, .16)):
            n_ = int(d_ * SR); ek[n_:] += seg[:-n_] * g_
        seg = ek * .8
    b["ekor"] = 0.0
    if L.get("efek") == "sumur":   # 25 Des (Cerita 9): suara anak dari dalam sumur: tetap jelas, gemanya membentur dinding bulat lalu habis; ekornya boleh menindih kalimat berikutnya
        b["ekor"] = .7; seg = np.concatenate([seg, np.zeros(int(.7 * SR))]); bs = sg.lfilter(*sg.butter(2, [260 / (SR / 2), 2600 / (SR / 2)], "band"), seg); ek = seg.copy()
        for d_, g_ in ((.071, .34), (.118, .30), (.187, .24), (.262, .19), (.349, .14), (.468, .09), (.611, .05)): n_ = int(d_ * SR); ek[n_:] += bs[:-n_] * g_ * L.get("gema", 1.0)
        seg = ek * .9
    b["seg"] = regang(seg, f, LIN.get("nada", {}).get(b["siapa"], 0) if KERTAS else 0); b["f"] = f
    if KERTAS: b["seg"] = ayun_jadi(b["seg"], baris.index(b), L.get("ayun", (LIN.get("ayun") or {}).get(b["siapa"], 1.0)))
    if KERTAS: b["seg"] = ratakan(b["seg"], LIN.get("perata", -20.0) + L.get("keras", 0))
    if b.get("diam"): b["seg"][-int(b["diam"] / f * SR):] = 0          # panjangnya tetap, linimasa tidak bergeser
    b["lead"] = (b["src0"] - b["cut0"]) / f                     # dari awal potongan ke kata pertama
    if KERTAS and b is baris[0]:                                # 24 Des: tidak ada hening di awal; potong sampai bunyi pertama (akun viral: suara mulai 0,00 dtk)
        e_ = np.sqrt(np.convolve(b["seg"] ** 2, np.ones(int(.008 * SR)) / int(.008 * SR), "same") + 1e-12); i_ = int(max(0, np.argmax(e_ > 10 ** (-34 / 20)) - .012 * SR)); b["seg"] = b["seg"][i_:]; b["lead"] = max(0.0, b["lead"] - i_ / SR)
    b["kw"] = [(x / f, y / f) for x, y in b["kw"]]
    for r_, db_ in (L.get("keras_kata") or {}).items():         # 25 Des: {"6-8": 6} = kata 6-8 dinaikkan 6 dB (bisikan yang tenggelam di speaker HP)
        k0, k1 = (int(q) for q in r_.split("-")); t_ = np.arange(len(b["seg"])) / SR; m0, m1 = b["lead"] + b["kw"][k0][0] - .10, b["lead"] + b["kw"][k1][1] + .12
        b["seg"] = b["seg"] * 10 ** (db_ * np.clip((t_ - m0) / .09, 0, 1) * np.clip((m1 - t_) / .12, 0, 1) / 20)
    b["dur"] = len(b["seg"]) / SR - b["ekor"] / f

# ---------- 2. linimasa ----------
seg_adegan = []      # (t, adegan, eks, gerak, tr)
def ganti(t, A):
    seg_adegan.append({"a": t, "n": A["adegan"], "eks": A.get("eks", {}), "gerak": A.get("gerak", "dorong"), "tr": A.get("tr", .3), "hangat": bool(A.get("hangat")), "sub_y": A.get("sub_y", 0), **({"sobek": A["sobek"]} if A.get("sobek") else {}), **({"p": dict(A["p"])} if A.get("p") else {})})
def isi_p(b):
    """24 Des (naskah v3): "p" di baris/potong = parameter adegan. "k:5" = saat kata ke-5 baris ini diucapkan, "k:5:-.2" = 0,2 dtk sebelumnya (detik dihitung dari awal bidikan)."""
    s = seg_adegan[-1]
    def ubah(v):
        if isinstance(v, list): return [ubah(q) for q in v]
        if isinstance(v, str) and v.startswith("k:"):
            q = v.split(":"); w = b["kw"][-1][1] if q[1] == "akhir" else b["kw"][int(q[1])][0]; return round(b["mulai"] + w + (float(q[2]) if len(q) > 2 else 0) - s["a"], 3)   # "k:akhir" = selesai kata terakhir
        return v
    if "p" in s: s["p"] = {k: ubah(v) for k, v in s["p"].items()}
t = LIN.get("mulai", 0.0 if KERTAS else .05)
for k, (b, L) in enumerate(zip(baris, LIN["baris"])):
    for S in L.get("sisip", []):                                  # gambar benda tanpa suara sebelum baris
        ganti(t, S); S["_t"] = t; t += S["durasi"]
    t += L.get("jeda", LIN.get("jeda", .1))
    b["t0"] = t; b["mulai"] = t + b["lead"]; b["t1"] = t + b["dur"]
    A = dict(L); A.setdefault("eks", {}); A["eks"] = {**A["eks"]}
    if not L.get("lanjut"): ganti(b["t0"] - .05 if k else 0, A); isi_p(b)
    for P in L.get("potong", []):                                 # pindah ke benda tepat saat kata itu diucapkan
        # 14 Des: bawaan potong per video (DNA: potong keras tr 0 tepat di kata itu) — linimasa "potong_tr" / "potong_gerak"
        PD = {k: LIN[k2] for k, k2 in (("tr", "potong_tr"), ("gerak", "potong_gerak")) if k2 in LIN}
        ganti(b["mulai"] + b["kw"][P["kata"]][0] - .12 + P.get("geser", 0), {**PD, **P}); isi_p(b)
    t = b["t1"]
t_akhir_suara = t
for S in LIN.get("penutup", []):
    t += S.get("jeda", 0); S["_t"] = t; t += S["durasi"]
    if not S.get("lanjut"): ganti(S["_t"], S)
DUR = t
NF = int(round(DUR * FPS)); DUR = NF / FPS
for i_, s in enumerate(seg_adegan): s["b"] = seg_adegan[i_ + 1]["a"] if i_ + 1 < len(seg_adegan) else DUR + 1
print(f"durasi {DUR:.2f} dtk · {sum(len(b['kata']) for b in baris)} kata · tempo {sum(len(b['kata']) for b in baris) / DUR:.2f} kata/dtk")

if KERTAS:   # penanda lintas baris "b:<baris>:<kata>[:geser]" -> detik sejak adegan mulai
    for s in seg_adegan:
        for k_, v_ in list(s.get("p", {}).items()):
            if isinstance(v_, str) and v_.startswith("b:"):
                q = v_.split(":"); s["p"][k_] = round(baris[int(q[1])]["mulai"] + baris[int(q[1])]["kw"][int(q[2])][0] + (float(q[3]) if len(q) > 3 else 0) - s["a"], 3)
def jangkar(J):
    """{"baris":k, "kata":i | "awal" | "akhir", "geser":dt} atau {"penutup":i} atau {"sisip":[k,i]}"""
    if "penutup" in J: return LIN["penutup"][J["penutup"]]["_t"] + J.get("geser", 0)
    if "sisip" in J: return LIN["baris"][J["sisip"][0]]["sisip"][J["sisip"][1]]["_t"] + J.get("geser", 0)
    b = baris[J["baris"]]; w = J.get("kata", "awal")
    x = b["mulai"] if w == "awal" else b["mulai"] + b["kw"][-1][1] if w == "akhir" else b["mulai"] + b["kw"][w][0]
    return x + J.get("geser", 0)

# ketegangan per frame (0..1), dihaluskan
teg = np.zeros(NF)
for b, L in zip(baris, LIN["baris"]):
    teg[int(b["t0"] * FPS):int(b["t1"] * FPS) + 1] = L.get("tegang", 0)
for S in [*LIN.get("penutup", [])] + [S for L in LIN["baris"] for S in L.get("sisip", [])]:
    teg[int(S["_t"] * FPS):int((S["_t"] + S["durasi"]) * FPS) + 1] = S.get("tegang", 0)
teg = np.convolve(np.pad(teg, 15, mode="edge"), np.hanning(31) / np.hanning(31).sum(), "valid")[:NF]
# 24 Des (QC): kurva untuk GAMBAR dipisah. Dulu nilainya jatuh ke 0 di hening sebelum hantaman, jadi gambar mendadak terang lalu wajah puncak malah digelapkan.
teg_v = np.zeros(NF); _t = [(int(b["t0"] * FPS), min(.85, L.get("tegang", 0)) if L.get("tegang", 0) < .95 else .5) for b, L in zip(baris, LIN["baris"])]
for _k, (_a, _v) in enumerate(_t): teg_v[(0 if _k == 0 else _a):(_t[_k + 1][0] if _k + 1 < len(_t) else NF)] = _v
teg_v = np.convolve(np.pad(teg_v, 5, mode="edge"), np.hanning(11) / np.hanning(11).sum(), "valid")[:NF]
statis = np.zeros(NF); kilat = np.zeros(NF)
EV = {"onair": LIN.get("onair", 0), "dering": [], "jamjalan": None, "jamgetar": None}
for E in LIN.get("sfx", []):
    tt_ = jangkar(E); E["_t"] = tt_
    if "sampai" in E: E["dur"] = max(.5, jangkar(E["sampai"]) - tt_)   # 24 Des: lapisan panjang (kotakmusik) berakhir di kata tertentu
    if E["jenis"] in ("statis", "dentum"):
        n = int(E.get("dur", .35 if E["jenis"] == "statis" else .5) * FPS); f0 = int(tt_ * FPS)
        env = np.hanning(max(8, n * 2))[: max(8, n * 2)]  # naik-turun halus (≥ 8 frame) — tidak terbaca sebagai glitch
        for j, v in enumerate(env):
            if 0 <= f0 - len(env) // 4 + j < NF: statis[f0 - len(env) // 4 + j] = max(statis[f0 - len(env) // 4 + j], v * E.get("lihat", 1))
    if E["jenis"] == "kilat":
        for j in range(12):
            if 0 <= int(tt_ * FPS) + j < NF: kilat[int(tt_ * FPS) + j] = max(kilat[int(tt_ * FPS) + j], np.exp(-j / 3.5))
    if E["jenis"] == "dering": EV["dering"].append(tt_)
    if E["jenis"] == "rekjalan": EV["rekjalan"] = tt_
    if E["jenis"] == "sorot": EV["sorot1"] = tt_
    if E["jenis"] == "gores": EV["gores"] = tt_
    if E["jenis"] == "garis": EV["garis"] = tt_
    if E["jenis"] == "lampu": EV.setdefault("lampu", []).append([tt_, E.get("n", 1)])   # M2-08: lampu plafon padam bertahap
    if E["jenis"] == "ketukan": EV.setdefault("ketuk", tt_); EV.setdefault("ketuks", []).append(tt_)   # M2-09: ketuk = yang pertama (kentonganketuk), ketuks = semua (kentonganteras)
    if E["jenis"] == "menit": EV["menit"] = tt_            # M2-09: jarum menit jam14 lompat 13 -> 14
    if E["jenis"] == "radiopadam": EV["radiopadam"] = tt_  # M2-09: radio bapak tua padam
    if E["jenis"] == "lampuhidup": EV["lampuhidup"] = tt_  # M2-09: lampu studio menyala lagi (overlay padam hilang)
    if E["jenis"] == "derit": EV.setdefault("derit", []).append(tt_)
    if E["jenis"] == "jarum": EV["jamjalan"] = [tt_, tt_ + E.get("dur", 2.0)]; EV["jamgetar"] = tt_ + E.get("dur", 2.0)

if "reda" in LIN: EV["reda"] = [jangkar(LIN["reda"]), LIN["reda"].get("dur", 4.0), LIN["reda"].get("ke", .45)]   # M2-09: hujan mereda (gambar + suara)

# ---------- 3. gerak mulut ----------
mulut = [{"s": None, "v": 0} for _ in range(NF)]
win = SR // FPS
for b in baris:
    seg = b["seg"]
    rms = np.array([np.sqrt(np.mean(seg[j:j + win] ** 2) + 1e-12) for j in range(0, max(1, len(seg) - win), win)])
    ref = np.percentile(rms, 90) if len(rms) else 1
    for j, r in enumerate(rms):
        f = int(round(b["t0"] * FPS)) + j
        if 0 <= f < NF:
            x = r / ref; mulut[f] = {"s": b["siapa"], "v": 2 if x > .62 else 1 if x > .28 else 0, "a": round(float(min(1.2, x)), 3)}

# ---------- 4. subtitle per tokoh ----------
WARNA = {"ratih": "#E8913A", "dodi": "#8FC4E8", "nek": "#9FD27E", "upik": "#FF6B7A", "penelepon": "#D7263D", "narator": "#EDE6D6",
         "tamu_anak": "#F2C14E", "tamu_tua": "#C9B6E4", "tamu_pria": "#7FD1C7", "kakek": "#7FD1C7", "buyut": "#D9D9D9", "abang": "#D9D9D9", "bapak": "#D9D9D9", "becak": "#7FD1C7"}
NAMA = {"ratih": "KAK RATIH", "dodi": "DODI", "nek": "NEK IJAH", "upik": "UPIK", "penelepon": "PENELEPON", "narator": "",
        "tamu_anak": "TAMU", "tamu_tua": "TAMU", "tamu_pria": "TAMU", "kakek": "KAKEK", "buyut": "BUYUT", "abang": "ABANG", "bapak": "", "becak": ""}
# DNA 13 Des (format satu-kasus): tokoh tamu memakai nama dari linimasa "nama_tamu", mis. {"tamu_tua": "NENEK"};
# "gaya_sub": "dna" = teks bawah satu baris tanpa karaoke, label nama hanya saat suara selain Ratih bicara.
NAMA.update({k: v.upper() for k, v in LIN.get("nama_tamu", {}).items()})
DNA_SUB = LIN.get("gaya_sub") == "dna"
if DNA_SUB: NAMA["ratih"] = ""
def potong_kalimat(kata, maxh=27):
    """24 Des (audit visual Bos): satu kotak = satu kalimat/anak kalimat, tidak pernah menyambung dua kalimat ("Lina berkedip. Daster itu").
    Kalimat panjang dibelah seimbang; kata sambung/depan tidak ditinggal di ujung baris."""
    frasa, cur = [], []
    for i, w in enumerate(kata):
        cur.append(i)
        if re.search(r"[.?!…]$", w) or (re.search(r"[,:;]$", w) and len(cur) >= 3): frasa.append(cur); cur = []
    if cur: frasa.append(cur)
    lemah = {"di", "ke", "dari", "yang", "dan", "atau", "untuk", "dengan", "ada", "itu", "ini", "sedang", "sudah", "tidak", "bukan", "akan", "kalau", "supaya", "tepat", "sangat", "lebih", "cuma", "ia", "seperti", "jangan", "pernah", "nanti", "sampai", "lalu"}
    keluar = []
    for f in frasa:
        t = lambda ix: len(" ".join(kata[x] for x in ix))
        if t(f) <= maxh: keluar.append(f); continue
        n = 2
        while True:
            best = None
            def jalan(mulai, sisa, bagian):
                global_best = best
                if sisa == 1:
                    b = bagian + [f[mulai:]]
                    if not b[-1]: return
                    pj = [t(x) for x in b]; nilai = max(pj) * 1.0 + (max(pj) - min(pj)) * .5 + sum(14 for x in b[:-1] if re.sub(r"\W", "", kata[x[-1]].lower()) in lemah) + (999 if max(pj) > maxh else 0)
                    calon.append((nilai, b)); return
                for e in range(mulai + 1, len(f)): jalan(e, sisa - 1, bagian + [f[mulai:e]])
            calon = []; jalan(0, n, []); calon.sort(key=lambda q: q[0])
            if calon and (calon[0][0] < 999 or n >= 5): keluar += calon[0][1]; break
            n += 1
    return keluar
CAP = []
for k, (b, L) in enumerate(zip(baris, LIN["baris"])):
    gaya = L.get("gaya", "telp" if b["siapa"] == "penelepon" else "")
    # potong subtitle panjang jadi beberapa kotak per kalimat (maks ±9 kata) supaya terbaca jelas
    # 10 Des (QC Dimas PT-03 v2): juga batasi panjang huruf (maks 2 baris di kotak 972 px) — baris ke-3 masuk area UI Shorts
    # DNA: satu baris (±26 huruf, maks 6 kata) dipotong di koma/titik; kalimat hook (baris pertama) tetap utuh maks 2 baris
    satu_baris = DNA_SUB and k > 0
    MAXH = LIN.get("sub_maks_huruf", 26 if satu_baris else 46)
    MAXK = 6 if satu_baris else 9
    potong, cur = [], []
    for i_, w in enumerate(b["kata"]):
        if cur and len(" ".join(b["kata"][x] for x in cur + [i_])) > MAXH: potong.append(cur); cur = []
        cur.append(i_)
        if (re.search(r"[.?!…]$", w) and len(cur) >= 3) or len(cur) >= MAXK or (satu_baris and w.endswith(",") and len(cur) >= 3):
            potong.append(cur); cur = []
    if cur:
        if potong and len(cur) < 3 and len(" ".join(b["kata"][x] for x in potong[-1] + cur)) <= MAXH: potong[-1] += cur
        else: potong.append(cur)
    if DNA_SUB and LIN.get("sub_kalimat", True): potong = potong_kalimat(b["kata"], MAXH + 1) if k > 0 else potong_kalimat(b["kata"], 46)
    if L.get("sub_akhir"): _u = [-1, *L["sub_akhir"]]; potong = [list(range(x + 1, y + 1)) for x, y in zip(_u, _u[1:])]; assert _u[-1] == len(b["kata"]) - 1   # potongan teks ditulis tangan (nomor kata terakhir tiap kotak)
    if KERTAS and k == 0 and len(potong) > 1 and len(potong[0]) <= 2: potong[:2] = [potong[0] + potong[1]]   # hook utuh sejak bingkai 0 ("Nek... yang di kolong ...")
    kunci = set() if DNA_SUB else set(L.get("kunci", []))
    for j, idx in enumerate(potong):
        a = b["mulai"] + b["kw"][idx[0]][0] - .08
        akhir = b["mulai"] + b["kw"][idx[-1]][1] + .25
        if j + 1 < len(potong): akhir = min(akhir, b["mulai"] + b["kw"][potong[j + 1][0]][0] - .1)
        CAP.append({"a": round(a, 3), "b": round(akhir, 3), "siapa": b["siapa"], **({"y": L.get("sub_y_ptg", {}).get(str(j), L["sub_y"])} if KERTAS and L.get("sub_y") else {}), "nama": NAMA[b["siapa"]], "warna": WARNA[b["siapa"]], "gaya": gaya,
                    "kata": [b["kata"][x] for x in idx], "kunci": [n for n, x in enumerate(idx) if x in kunci],
                    "w": [round(a, 3)] * len(idx) if DNA_SUB else [round(b["mulai"] + b["kw"][x][0], 3) for x in idx]})
for c, d in zip(CAP, CAP[1:]): c["b"] = min(c["b"], d["a"] - .02)
if LIN.get("gaya_visual") == "rumah":   # 24 Des: warna teks membedakan siapa bicara, tanpa label nama
    _ws = {"tamu_anak": "#FFE27A", "tamu_tua": "#FFCDB8", "tamu_pria": "#BFE3FF"}
    for c in CAP:
        for q, w_ in WARNA.items():
            if c["warna"] == w_ and q in _ws: c["ws"] = _ws[q]

# ---------- 5. audio: suara + suasana + SFX mencekam ----------
sys.path.insert(0, str(R)); from scripts.suasana import Suasana
PLAYLIST = json.loads((FOLDER / "status.json").read_text()).get("playlist", "pendengar-terakhir")
sua = Suasana(DUR + .5, PLAYLIST, seed=LIN.get("seed", 21), ubah=LIN.get("latar"))   # 24 Des: "latar" di linimasa menimpa lapisan (mis. {"hujan": -25, "jangkrik": null})
N = sua.N; tt = np.arange(N) / SR; rng = np.random.default_rng(5)
def bp(x, lo, hi): b_, a_ = sg.butter(2, [lo / (SR / 2), hi / (SR / 2)], "band"); return sg.lfilter(b_, a_, x)
def lp(x, f): b_, a_ = sg.butter(2, f / (SR / 2)); return sg.lfilter(b_, a_, x)
def serang(x, ms=25):  # attack halus supaya cek_mulus tidak membaca "audio terpotong kasar"
    n = min(len(x), int(ms / 1000 * SR)); x = x.copy(); x[:n] *= np.linspace(0, 1, n) if x.ndim == 1 else np.linspace(0, 1, n)[:, None]; return x
fx = np.zeros((N, 2)); lapis_ = np.zeros((N, 2))   # lapis_ = bunyi panjang (kotak musik, dawai, napas): dikecilkan tetap, tidak dibuka-tutup per kata
def add(x, t0, g=1.0, pan=0.0):
    i0 = int(t0 * SR); n = min(len(x), N - i0)
    if n <= 0 or i0 < 0: return
    x = x[:n] * g
    if x.ndim == 1: x = np.stack([x * np.sqrt((1 - pan) / 2) * 1.414, x * np.sqrt((1 + pan) / 2) * 1.414], 1)
    fx[i0:i0 + n] += x
def add_lapis(x, t0, g=1.0, pan=0.0):
    global fx, lapis_
    if not KERTAS: return add(x, t0, g, pan)
    s_, fx = fx, lapis_; add(x, t0, g, pan); lapis_, fx = fx, s_
def klik(g=1.0, f=2500):
    n = int(.08 * SR); x = np.arange(n) / SR
    return serang((bp(rng.standard_normal(n), 300, f) * np.exp(-x / .012) + np.sin(2 * np.pi * 180 * x) * np.exp(-x / .02)) * g, 8)
def dering(dur=1.0):
    n = int(dur * SR); x = np.arange(n) / SR
    r = (np.sin(2 * np.pi * 900 * x) + .6 * np.sin(2 * np.pi * 1350 * x)) * (.55 + .45 * np.clip(np.sin(2 * np.pi * 22 * x) * 3, -1, 1))  # getar halus, tidak on/off tajam
    return serang(bp(r, 500, 4000) * np.minimum(1, (dur - x) / .03), 10)
def belpasien(dur=1.8, jarak=.9):
    """P2 (19 Des): bel panggilan pasien — dua nada 'ting-tong' (988 -> 784 Hz) berulang, speaker kecil, serangan halus"""
    n = int(dur * SR); out = np.zeros(n)
    k = 0.0
    while k < dur - .1:
        for d0, f in ((0, 988.0), (.28, 784.0)):
            m = int(.55 * SR); x = np.arange(m) / SR; i0 = int((k + d0) * SR); kk = min(m, n - i0)
            if kk > 0: out[i0:i0 + kk] += ((np.sin(2 * np.pi * f * x) + .3 * np.sin(2 * np.pi * 2 * f * x)) * np.exp(-x / .22))[:kk]
        k += jarak
    return serang(bp(out, 450, 4500) * np.minimum(1, (dur - np.arange(n) / SR) / .05).clip(0), 15)
def dentum(dur=2.2):
    """impact berat: sub turun 55->28 Hz + retak noise + ekor gema"""
    n = int(dur * SR); x = np.arange(n) / SR
    sub = np.sin(2 * np.pi * np.cumsum(55 - 27 * (1 - np.exp(-x / .4))) / SR) * np.exp(-x / .7)
    retak = bp(rng.standard_normal(n), 80, 3000) * np.exp(-x / .09)
    ekor = lp(rng.standard_normal(n), 400) * np.exp(-x / .8) * .5
    return serang(sub * 1.4 + retak * .9 + ekor, 20)
def statis_suara(dur=.35):
    n = int(dur * SR); x = np.arange(n) / SR
    s = bp(rng.standard_normal(n), 1200, 9000) * (0.6 + 0.4 * (np.sin(2 * np.pi * 37 * x) > 0)) * np.hanning(n) ** .3
    return serang(s, 15)
def riser(dur=2.5):
    """tarikan naik: cluster disonan + noise yang membesar, berhenti mendadak (mati ke 'hening tipis')"""
    n = int(dur * SR); x = np.arange(n) / SR; e = (x / dur) ** 2.2
    f = np.array([110, 116.5, 155.6, 220.0, 233.1])
    c = sum(np.sin(2 * np.pi * np.cumsum(fi * (1 + .35 * (x / dur) ** 2)) / SR + j) for j, fi in enumerate(f))
    c = c * (1 + .4 * np.sin(2 * np.pi * (4 + 10 * x / dur) * x))           # tremolo makin rapat
    s = c / 5 * e + bp(rng.standard_normal(n), 2000, 8000) * e * .35
    return s * np.minimum(1, (dur - x) / .04)
def detak(n_=4, jarak=.62, g=1.0, ser=.012):
    out = np.zeros(int((n_ * jarak + .5) * SR))
    for k in range(n_):
        for dt, gg in ((0, 1), (.2, .7)):
            m = int(.25 * SR); x = np.arange(m) / SR
            d = np.sin(2 * np.pi * 52 * x) * np.exp(-x / .07) * (1 - np.exp(-x / ser))  # serangan 12 ms (PT-07: 4 ms terbaca "audio terpotong kasar" di latar sepi)
            i0 = int((k * jarak * (1 - .05 * k) + dt) * SR); out[i0:i0 + m] += d * gg * g
    return out
def jarum_tik(n_=2):
    out = np.zeros(int((n_ + .3) * SR))
    for k in range(n_):
        m = int(.04 * SR); x = np.arange(m) / SR
        out[int(k * SR):int(k * SR) + m] += serang(bp(rng.standard_normal(m), 2000, 7000) * np.exp(-x / .005) + np.sin(2 * np.pi * 1900 * x) * np.exp(-x / .008) * .4, 2)
    return out
def ketukan(n_=3, ser=3):   # 19 Des: ser = serangan (ms); 12-15 di latar sepi supaya cek_mulus tidak membaca 'terpotong kasar'
    out = np.zeros(int((n_ * .42 + .7) * SR))
    for j in range(n_):
        m = int(.6 * SR); x = np.arange(m) / SR
        s = np.sin(2 * np.pi * 520 * x) * np.exp(-x / .1) + .5 * np.sin(2 * np.pi * 1180 * x) * np.exp(-x / .05) + .25 * np.sin(2 * np.pi * 1870 * x) * np.exp(-x / .03)
        s = s + bp(rng.standard_normal(m), 1500, 5000) * np.exp(-x / .006) * .6
        out[int(j * .42 * SR):int(j * .42 * SR) + m] += serang(s, ser)
    return out
def bisik_latar(dur=2.0):
    """bisikan tanpa kata di bawah suara: noise berformant, pelan, kiri-kanan bergantian"""
    n = int(dur * SR); x = np.arange(n) / SR
    s = sum(bp(rng.standard_normal(n), f0, f0 * 1.25) * (0.5 + 0.5 * np.sin(2 * np.pi * r * x + j)) for j, (f0, r) in enumerate(((700, 3.1), (1200, 4.3), (2400, 5.7))))
    return serang(s * np.hanning(n), 40)
def pintu_kabel():
    n = int(.5 * SR); x = np.arange(n) / SR
    return serang(lp(rng.standard_normal(n), 900) * np.exp(-x / .06) * 1.2 + np.sin(2 * np.pi * 90 * x) * np.exp(-x / .08), 5)

def lagu_radio(dur=4.0, nada=(0, 3, 5, 3, 0, -2, 0, 5, 7, 5, 3, 0)):
    """melodi kotak musik tipis lewat speaker radio saku (sempit 400-3000 Hz, bergoyang) - lagu fiktif, buatan sendiri"""
    n = int(dur * SR); out = np.zeros(n); lang = .42
    for j in range(int(dur / lang)):
        f = 523.25 * 2 ** (nada[j % len(nada)] / 12); m_ = int(.9 * SR); x = np.arange(m_) / SR
        s = (np.sin(2 * np.pi * f * x) + .35 * np.sin(2 * np.pi * 2 * f * x)) * np.exp(-x / .28)
        i0 = int(j * lang * SR); k = min(m_, n - i0)
        if k > 0: out[i0:i0 + k] += s[:k]
    out = bp(out, 400, 3000) * (1 + .25 * np.sin(2 * np.pi * .7 * np.arange(n) / SR)) + bp(rng.standard_normal(n), 1000, 4000) * .03
    f_ = int(.08 * SR); out[:f_] *= np.linspace(0, 1, f_); out[-f_:] *= np.linspace(1, 0, f_)
    return serang(out, 40)

def sobek(dur=.9):
    """kertas disobek pelan: rentetan serat (noise bandpass) yang makin rapat"""
    n = int(dur * SR); x = np.arange(n) / SR; out = np.zeros(n); k = 0.0
    while k < dur - .03:
        m = int(.012 * SR); i0 = int(k * SR); seg = bp(rng.standard_normal(m), 1800, 7000) * np.hanning(m)
        out[i0:i0 + m] += seg * rng.uniform(.4, 1.0); k += rng.uniform(.006, .03) * (1.4 - k / dur)
    dasar = bp(rng.standard_normal(n), 1500, 6000) * .35          # dasar serat bersambung: tidak ada lompatan volume tajam
    out = (out + dasar * np.std(out) / (np.std(dasar) + 1e-12)) * np.hanning(n) ** .6
    return serang(out, 60)
def rms1(x): return np.sqrt(np.mean(x ** 2)) + 1e-12
for E in LIN.get("sfx", []):
    j, t0, g = E["jenis"], E["_t"], E.get("g", 1.0)
    if j == "dering": add(dering(E.get("dur", 1.0)), t0, .09 * g, pan=-.2)
    elif j == "angkat": add(klik(1.0), t0, .9 * g)
    elif j == "bel": add(belpasien(E.get("dur", 1.8), E.get("jarak", .9)), t0, .1 * g, pan=E.get("pan", -.25))
    elif j == "dentum": add(dentum(E.get("ekor", 2.2)), t0, .55 * g)
    elif j == "statis": add(statis_suara(E.get("dur", .35)), t0, .16 * g, pan=rng.uniform(-.5, .5))
    elif j == "riser": d = E.get("dur", 2.5); add(riser(d), t0 - d, .22 * g)
    elif j == "detak": add(detak(E.get("n", 4), E.get("jarak", .62), ser=E.get("serang", .012)), t0, .7 * g)  # 10 Des: "serang" per SFX bila detak jatuh di jeda sepi
    elif j == "jarum": add(jarum_tik(int(E.get("dur", 2))), t0, .35 * g, pan=-.3)
    elif j == "gores":   # goresan logam di kayu (PT-08): 3 gesekan pendek, serangan halus
        out = np.zeros(int(2.8 * SR))
        for k_, (d0, dd) in enumerate(((.0, .7), (.95, .7), (1.95, .6))):
            n_ = int(dd * SR); x_ = np.arange(n_) / SR
            out[int(d0 * SR):int(d0 * SR) + n_] += serang(bp(rng.standard_normal(n_), 1800, 6500) * (.6 + .4 * np.sin(2 * np.pi * 23 * x_)) * np.hanning(n_), 30)
        add(out, t0, .25 * g, pan=.2)
    elif j == "garuk":   # 24 Des (K06 v5): kuku menggaruk kayu dari balik pintu: n sapuan, tiap sapuan beberapa kuku yang tersendat, tumpul
        for jj in range(E.get("n", 3)):
            n_ = int(E.get("pjg", .55) * SR); x_ = np.arange(n_) / SR; s_ = np.zeros(n_)
            for kk in range(4):
                d_ = int(kk * .028 * SR); m_ = n_ - d_; f_ = 380 + 170 * kk; lk = np.interp(np.arange(m_), np.arange(0, m_ + 520, 520), rng.uniform(.1, 1, m_ // 520 + 2)[:len(np.arange(0, m_ + 520, 520))]) ** 1.6
                s_[d_:] += (bp(rng.standard_normal(m_), f_, f_ * 4.2) * lk) * np.hanning(m_) ** .7
            add(serang(lp(s_, 2700), 35), t0 + jj * E.get("jarak", .72), .34 * g, pan=E.get("pan", .1))
    elif j == "garis":   # M2-04: pena menggaris bawah dua kali (gesekan pendek di kertas)
        for d0 in (0, .55):
            n_ = int(.38 * SR); add(serang(bp(rng.standard_normal(n_), 2500, 8000) * np.hanning(n_), 25), t0 + d0, .12 * g, pan=-.2)
    elif j == "klotok":  # M2-04: mesin perahu klotok lewat (dentum mesin satu silinder, pelan, kiri ke kanan)
        d = E.get("dur", 3.0); n_ = int(d * SR); x_ = np.arange(n_) / SR
        pulsa = np.maximum(0, np.sin(2 * np.pi * 7.2 * x_)) ** 6
        m_ = lp(rng.standard_normal(n_), 260) * pulsa * 3 + np.sin(2 * np.pi * 58 * x_) * pulsa
        m_ = serang(m_ * np.hanning(n_) ** .7, 80)
        add(np.stack([m_ * (1 - x_ / d) ** .5, m_ * (x_ / d) ** .5], 1) * 1.2, t0, .35 * g)
    elif j == "getar":   # M2-06: HP bergetar (dengung 170 Hz, 2 denyut, serangan halus)
        for d0 in (0, .5):
            n_ = int(.32 * SR); x_ = np.arange(n_) / SR
            add(serang(lp(np.sign(np.sin(2 * np.pi * 170 * x_)) * .6 + rng.standard_normal(n_) * .2, 900) * np.hanning(n_), 25), t0 + d0, .2 * g, pan=-.15)
    elif j == "lampu":   # M2-08: lampu studio padam (klik relai + dengung 100 Hz yang mati), serangan halus
        for jj in range(E.get("n", 1)):
            n_ = int(.6 * SR); x_ = np.arange(n_) / SR
            s_ = bp(rng.standard_normal(n_), 400, 3000) * np.exp(-x_ / .02) * .8 + (np.sin(2 * np.pi * 100 * x_) + .5 * np.sin(2 * np.pi * 200 * x_)) * np.exp(-x_ / .12) * .5
            add(serang(s_, 15), t0 + jj * .3, .35 * g, pan=.25 - .5 * (jj % 2))
    elif j == "ketukan": add(ketukan(E.get("n", 3), E.get("serang", 3)), t0, .55 * g)
    elif j == "menit":   # M2-09: jarum menit lompat (tik logam berat, serangan halus)
        n_ = int(.25 * SR); x_ = np.arange(n_) / SR
        add(serang(bp(rng.standard_normal(n_), 1500, 6000) * np.exp(-x_ / .012) + np.sin(2 * np.pi * 1300 * x_) * np.exp(-x_ / .03) * .5, 12), t0, .3 * g, pan=-.2)
    elif j == "radiopadam":   # M2-09: radio tua padam (desis yang menyusut + nada turun)
        n_ = int(.9 * SR); x_ = np.arange(n_) / SR
        s_ = bp(rng.standard_normal(n_), 900, 4500) * np.exp(-x_ / .22) * .6 + np.sin(2 * np.pi * np.cumsum(420 - 300 * x_) / SR) * np.exp(-x_ / .25) * .35
        add(serang(s_, 30), t0, .3 * g, pan=-.3)
    elif j == "lampuhidup":   # M2-09: dengung lampu kembali (naik pelan)
        n_ = int(1.2 * SR); x_ = np.arange(n_) / SR
        add((np.sin(2 * np.pi * 100 * x_) + .5 * np.sin(2 * np.pi * 200 * x_)) * np.minimum(1, x_ / .6) * np.exp(-np.maximum(0, x_ - .6) / .3) * .3, t0, .25 * g)
    elif j == "sapu":   # P3 (20 Des): sapuan sapu di lantai keramik — desis serat bandpass, n sapuan berirama, serangan halus, di bawah suara
        for jj in range(E.get("n", 3)):
            n_ = int(E.get("pjg", .42) * SR); x_ = np.arange(n_) / SR
            s_ = bp(rng.standard_normal(n_), 1200, 6500) * np.hanning(n_) ** .8 * (1 + .3 * np.sin(2 * np.pi * 31 * x_))
            add(serang(s_, 40), t0 + jj * E.get("jarak", .75), .09 * g, pan=E.get("pan", .15) * (1 if jj % 2 else -1))
    elif j == "bisik": add_lapis(bisik_latar(E.get("dur", 2.0)), t0, .05 * g, pan=E.get("pan", .6))
    elif j == "kabel": add(pintu_kabel(), t0, .5 * g, pan=.2)
    elif j == "derit": sua.derit(t0, .35 * g)
    elif j == "kunci": add(klik(1.0, 6000), t0, .6 * g); add(klik(.7, 5000), t0 + .09, .5 * g)
    elif j == "sobek": add(sobek(E.get("dur", .9)), t0, .45 * g, pan=E.get("pan", .3))
    elif j == "putar": add(klik(1.0, 4000), t0, .7 * g); add(klik(.6, 3000), t0 + .12, .5 * g)
    elif j == "guntur": sua.guntur(t0, .25 * g)
    elif j == "kilat": pass
    elif j == "sorot": pass
    elif j == "lagu": add(lagu_radio(E.get("dur", 4.0)), t0, .1 * g, pan=E.get("pan", -.3))
    elif j == "cetik":   # 24 Des: gunting kuku menjepit (dua klik logam kecil)
        for d0, f_, gg in ((0, 3200, 1.0), (.055, 2300, .6)):
            n_ = int(.09 * SR); x_ = np.arange(n_) / SR
            add(serang(bp(rng.standard_normal(n_), 1800, 8500) * np.exp(-x_ / .006) + np.sin(2 * np.pi * f_ * x_) * np.exp(-x_ / .011) * .5, 3), t0 + d0, .3 * g * gg, pan=E.get("pan", 0))
    elif j == "tik":     # 24 Des: benda sangat kecil jatuh & memantul di lantai kayu
        for d0, gg in ((0, 1.0), (.2, .5), (.31, .28)):
            n_ = int(.12 * SR); x_ = np.arange(n_) / SR
            add(serang(np.sin(2 * np.pi * 1150 * x_) * np.exp(-x_ / .012) + .6 * np.sin(2 * np.pi * 2480 * x_) * np.exp(-x_ / .007) + bp(rng.standard_normal(n_), 900, 5000) * np.exp(-x_ / .006) * .5, 3), t0 + d0, .3 * g * gg, pan=E.get("pan", -.1))
    elif j == "sisir":   # 24 Des: sisir menyusuri rambut (gigi sisir rapat, pelan), n tarikan
        for jj in range(E.get("n", 3)):
            n_ = int(E.get("pjg", .75) * SR); x_ = np.arange(n_) / SR
            s_ = bp(rng.standard_normal(n_), 1600, 7000) * (.45 + .55 * np.maximum(0, np.sin(2 * np.pi * (34 + 10 * x_) * x_))) * np.hanning(n_) ** .7
            add(serang(s_, 40), t0 + jj * E.get("jarak", 1.0), .16 * g, pan=E.get("pan", .35))
    elif j == "kotakmusik":   # 24 Des: kotak musik pelan & sumbang (melodi buatan sendiri, tangga nada minor), di bawah suara
        d = E.get("dur", 20.0); n_ = int(d * SR); out = np.zeros(n_ + 3 * SR); nada = E.get("nada") or [0, None, 7, 3, None, 5, 2, None, 3, None, 0, -2, None, None, -5, None, 0, None, 8, 7, None, 3, 2, None, None, 0, None, None, -1, None, None, None]; lg = E.get("langkah", .47); r_ = np.random.default_rng(E.get("benih", 4))
        for q in range(int(d / lg)):
            v = nada[q % len(nada)]
            if v is None: continue
            f_ = 587.33 * 2 ** ((v + r_.normal(0, .06)) / 12); mm = int(2.4 * SR); x_ = np.arange(mm) / SR
            s_ = (np.sin(2 * np.pi * f_ * x_) + .42 * np.sin(2 * np.pi * 2.01 * f_ * x_) * np.exp(-x_ / .3) + .2 * np.sin(2 * np.pi * 5.4 * f_ * x_) * np.exp(-x_ / .05)) * np.exp(-x_ / .75) * r_.uniform(.7, 1)
            i0 = int((q * lg + r_.normal(0, .012) + .02) * SR); k_ = min(mm, len(out) - i0)
            if i0 >= 0 and k_ > 0: out[i0:i0 + k_] += serang(s_, 4)[:k_]
        for d_, g_ in ((.083, .35), (.127, .28), (.191, .2), (.277, .14)): k_ = int(d_ * SR); out[k_:] += out[:-k_] * g_
        out = lp(out, 5200)[:n_]; fd = int(1.2 * SR); out[:fd] *= np.linspace(0, 1, fd); ff = int(E.get("pudar", .35) * SR); out[-ff:] *= np.linspace(1, 0, ff) ** 1.5
        add_lapis(out, t0, .034 * g, pan=E.get("pan", -.15))
    elif j == "orkes":        # 31 Des (Tujuh Termos): musik hajatan dari pengeras suara murah: kendang, bas, organ (melodi & ketukan buatan sendiri), pita sempit
        d = E.get("dur", 6.0); n_ = int(d * SR); out = np.zeros(n_ + SR); r_ = np.random.default_rng(E.get("benih", 5)); lg = .215; mel = [0, None, 3, 5, 7, None, 5, 3, 5, None, 3, 0, -2, None, 0, None, 7, None, 8, 7, 5, None, 3, 5, 3, None, 0, -2, 0, None, None, None]; bas = [0, 0, -5, 0, -4, -4, -2, -2]
        def _taruh(x_, i_): k_ = min(len(x_), len(out) - i_); k_ > 0 and out.__setitem__(slice(i_, i_ + k_), out[i_:i_ + k_] + x_[:k_])
        xk = np.arange(int(.3 * SR)) / SR; dug = np.sin(2 * np.pi * np.cumsum(150 - 70 * (1 - np.exp(-xk / .03))) / SR) * np.exp(-xk / .09); tak = bp(r_.standard_normal(len(xk)), 700, 2600) * np.exp(-xk / .022); xo = np.arange(int(.42 * SR)) / SR
        for q in range(int(d / lg)):
            i_ = int(q * lg * SR); q % 8 in (0, 3, 6) and _taruh(dug * 1.1, i_); q % 8 in (2, 4, 5, 7) and _taruh(tak * (.9 if q % 8 == 4 else .55), i_); v = mel[q % 32]
            if q % 4 == 0: f_ = 110 * 2 ** (bas[(q // 4) % 8] / 12); _taruh(np.sin(2 * np.pi * f_ * xo) * np.exp(-xo / .22) * .8, i_)
            if v is not None: f_ = 440 * 2 ** (v / 12); _taruh(serang(sum(np.sin(2 * np.pi * f_ * h_ * xo * (1 + .0012 * np.sin(2 * np.pi * 6 * xo))) / h_ for h_ in (1, 2, 3, 4)) * np.minimum(1, (xo[-1] - xo) / .08) * .42, 8), i_)
        lo_, hi_ = E.get("pita", (260, 3400)); out = bp(np.tanh(out * .9), lo_, hi_)[:n_]; fi, ff = int(E.get("masuk", .25) * SR), int(E.get("pudar", .5) * SR); out[:fi] *= np.linspace(0, 1, fi); out[-ff:] *= np.linspace(1, 0, ff) ** 1.4; add_lapis(serang(out, 30), t0, .075 * g, pan=E.get("pan", .2))
    elif j == "jeda": sua.jeda(t0, t0 + E.get("dur", 1.0), sisa=max(E.get("sisa", .3), 0 if E.get("penuh") else .62) if KERTAS else E.get("sisa", .3))   # gaya kertas: latar hanya mengecil, tidak pernah putus
    elif j == "dawai":      # 24 Des 16.25: gugus dawai sumbang (dibuat sendiri): naik pelan lalu lenyap pelan; dipakai saat wajah hantu terlihat
        d = E.get("dur", 3.0); n_ = int(d * SR); x_ = np.arange(n_) / SR; nk = E.get("naik", .7) * d; am = np.minimum(1, x_ / nk) ** 1.6 * np.minimum(1, (d - x_) / max(.05, d - nk)) ** .8; r_ = np.random.default_rng(E.get("benih", 7)); s_ = np.zeros(n_)
        for f_ in (E.get("nada") or (110.0, 116.5, 155.6, 164.8, 220.0, 233.1, 311.1, 329.6)):
            fs = f_ * (1 + E.get("geser_nada", .045) * (x_ / d) ** 2 + .0035 * np.sin(2 * np.pi * r_.uniform(4.2, 6.1) * x_ + r_.uniform(0, 6))); ph = 2 * np.pi * np.cumsum(fs) / SR + r_.uniform(0, 6); s_ += sum(np.sin(k_ * ph) / k_ ** 1.25 for k_ in range(1, 7)) * (1 + .22 * np.sin(2 * np.pi * r_.uniform(7, 11) * x_ + r_.uniform(0, 6)))
        s_ = lp(s_, E.get("terang", 2100)); s_ = s_ / rms1(s_) + bp(rng.standard_normal(n_), 900, 2600) * .10; L_ = np.concatenate([s_ * am, np.zeros(int(1.1 * SR))]); ir = [np.concatenate([[1.0], .055 * r_.standard_normal(int(1.1 * SR)) * np.exp(-np.arange(int(1.1 * SR)) / SR / .34)]) for _ in (0, 1)]; add_lapis(np.stack([lp(sg.fftconvolve(L_, q_)[:len(L_)], 3200) for q_ in ir], 1), t0, .044 * g)   # + gema ruang supaya tidak terdengar seperti dengung mesin
    elif j == "terkam":     # 24 Des: wajah hantu menerkam ke layar: gugus dawai digesek pendek + dentum rendah + desir (tanpa teriakan), dipakai di jeda tanpa ucapan
        n_ = int(E.get("dur", 1.5) * SR); x_ = np.arange(n_) / SR; r_ = np.random.default_rng(E.get("benih", 3)); s_ = sum(sum(np.sin(2 * np.pi * f_ * k_ * (x_ + .0009 * np.sin(2 * np.pi * r_.uniform(5, 8) * x_)) + r_.uniform(0, 6)) / k_ ** 1.1 for k_ in range(1, 7)) for f_ in (233.1, 246.9, 329.6, 349.2, 466.2, 493.9, 659.3, 698.5)); s_ = lp(s_, 3600); s_ = s_ / rms1(s_) * np.exp(-x_ / .26)
        s_ += np.sin(2 * np.pi * np.cumsum(92 - 46 * (1 - np.exp(-x_ / .08))) / SR) * np.exp(-x_ / .24) * 2.0 + bp(rng.standard_normal(n_), 260, 2400) * np.exp(-x_ / .07) * 1.6; ir_ = r_.standard_normal(int(.9 * SR)) * np.exp(-np.arange(int(.9 * SR)) / SR / .25) * .02; s_ = s_ + lp(sg.fftconvolve(s_, ir_)[:n_], 2600); s_[-int(.2 * SR):] *= np.linspace(1, 0, int(.2 * SR)); s_ = serang(s_, E["serang"]) if E.get("serang") else s_; add(serang(s_, 3), t0, .16 * g)
    elif j == "napas":      # napas berat dekat telinga: tarik lalu embus
        for q_, (d0, d_, f1, f2, gg) in enumerate(((0, .75, 700, 2600, .8), (.95, 1.15, 320, 1500, 1.0))): n_ = int(d_ * SR); add_lapis(serang(bp(rng.standard_normal(n_), f1, f2) * np.hanning(n_) ** 1.3, 40), t0 + d0, .10 * g * gg, pan=E.get("pan", .55))
    elif j == "cungkil":    # ujung kunci mencungkil foto: gesekan kertas pendek berulang + ketukan kecil di bingkai
        for d0 in np.arange(0, E.get("dur", .30), .062): n_ = int(.055 * SR); x_ = np.arange(n_) / SR; add(serang(bp(rng.standard_normal(n_), 900, 5200) * np.hanning(n_) + np.sin(2 * np.pi * 330 * x_) * np.exp(-x_ / .012) * .5, 3), t0 + d0 + rng.uniform(-.008, .008), .55 * g * rng.uniform(.7, 1), pan=.1)
    elif j == "teguk":      # 25 Des (Cerita 8): satu tegukan: tenggorokan menutup (nada turun) lalu gelembung naik; "n" tegukan
        for jj in range(E.get("n", 1)):
            n_ = int(.34 * SR); x_ = np.arange(n_) / SR; y_ = np.maximum(0, x_ - .085); s_ = np.sin(2 * np.pi * np.cumsum(270 + 620 * np.exp(-x_ / .026)) / SR) * np.exp(-x_ / .045) + (x_ > .085) * np.sin(2 * np.pi * np.cumsum((x_ > .085) * (360 + 7200 * y_)) / SR) * np.exp(-y_ / .036) * 1.25 + bp(rng.standard_normal(n_), 500, 2600) * np.exp(-((x_ - .02) / .02) ** 2) * .28
            add(serang(lp(s_, 2900), 5), t0 + jj * E.get("jarak", 1.0), .40 * g, pan=E.get("pan", 0))
    elif j == "tabur":      # garam ditabur ke air: butiran halus yang padat di tengah
        d_ = E.get("dur", .8); n_ = int((d_ + .1) * SR); s_ = np.zeros(n_)
        for tb in np.clip(rng.normal(d_ * .45, d_ * .22, int(150 * d_)), 0, d_): m_ = int(.02 * SR); i_ = int(tb * SR); x_ = np.arange(m_) / SR; s_[i_:i_ + m_] += np.sin(2 * np.pi * rng.uniform(2600, 6800) * x_ + rng.uniform(0, 6)) * np.exp(-x_ / rng.uniform(.0008, .0028)) * rng.uniform(.3, 1)
        add(serang(s_, 4), t0, .30 * g, pan=E.get("pan", .1))
    elif j == "tuang":      # air dituang ke gelas: gelembung yang nadanya naik selagi gelas penuh
        d_ = E.get("dur", 1.3); n_ = int((d_ + .2) * SR); s_ = np.zeros(n_)
        for tb in np.sort(rng.uniform(0, d_, int(95 * d_))): m_ = int(.07 * SR); i_ = int(tb * SR); x_ = np.arange(m_) / SR; f_ = (430 + 900 * tb / d_) * rng.uniform(.75, 1.5); k_ = min(m_, n_ - i_); s_[i_:i_ + k_] += (np.sin(2 * np.pi * f_ * (1 + 1.6 * x_) * x_) * np.exp(-x_ / .013) * rng.uniform(.3, 1))[:k_]
        s_ += bp(rng.standard_normal(n_), 900, 5200) * .07; add(serang(s_ * np.minimum(1, (d_ + .2 - np.arange(n_) / SR) / .2), 20), t0, .17 * g, pan=E.get("pan", 0))
    elif j == "gim":        # Cerita 8: bunyi gim lama dari TV tabung (nada persegi, melodi karangan sendiri), "lambat" > 1 = dimainkan hantunya
        lb = E.get("lambat", 1.0); n_ = int(E.get("dur", 2.0) * SR); s_ = np.zeros(n_ + SR); nd = E.get("nada") or (0, 4, 7, 4, 9, 7, 12, None)
        for q_ in range(int(E.get("dur", 2.0) / (.135 * lb))):
            v_ = nd[q_ % len(nd)]
            if v_ is None: continue
            m_ = int(.105 * lb * SR); x_ = np.arange(m_) / SR; i_ = int(q_ * .135 * lb * SR); s_[i_:i_ + m_] += np.sign(np.sin(2 * np.pi * 392 * 2 ** ((v_ - E.get("turun", 0)) / 12) * x_ * (1 + (lb > 1) * .012 * np.sin(2 * np.pi * 5.3 * x_)))) * np.exp(-x_ / (.09 * lb)) * .5
        s_ = sg.lfilter(*sg.butter(2, [320 / (SR / 2), 3000 / (SR / 2)], "band"), s_)[:n_]; s_[-int(.08 * SR):] *= np.linspace(1, 0, int(.08 * SR)); add_lapis(serang(s_, 6), t0, .060 * g, pan=E.get("pan", .3))
    elif j == "tetes":      # Cerita 9: tetes air jatuh jauh di dalam sumur, bergema
        for jj in range(E.get("n", 1)):
            n_ = int(1.3 * SR); x_ = np.arange(n_) / SR; s_ = np.sin(2 * np.pi * np.cumsum(760 + 900 * np.exp(-((x_ - .03) / .018) ** 2)) / SR) * np.exp(-x_ / .030); ek = s_.copy()
            for d_, g_ in ((.083, .5), (.139, .4), (.211, .32), (.307, .22), (.433, .15), (.601, .09)): k_ = int(d_ * SR); ek[k_:] += s_[:-k_] * g_
            add(serang(lp(ek, 3000), 4), t0 + jj * E.get("jarak", 1.4), .22 * g, pan=E.get("pan", -.2))
    elif j == "ember":      # 1 Jan (Cerita 21): ember seng ditaruh di lantai: badan seng berdengung pendek, gagang jatuh, air berkecipak; "jatuh": true = terguling
        for d0, gg in (((0, 1.0), (.22, .6), (.38, .35)) if E.get("jatuh") else ((0, 1.0),)):
            n_ = int(.7 * SR); x_ = np.arange(n_) / SR; s_ = sum(a_ * np.sin(2 * np.pi * f_ * x_ + f_) * np.exp(-x_ / d_) for f_, a_, d_ in ((203, .9, .05), (431, .8, .10), (768, .5, .075), (1187, .35, .05), (1822, .2, .035))) + bp(rng.standard_normal(n_), 180, 1700) * np.exp(-x_ / .016)
            for q_, b_ in ((.10, .5), (.155, .32), (.20, .18)): k_ = int(q_ * SR); s_[k_:] += ((np.sin(2 * np.pi * 2480 * x_) + .5 * np.sin(2 * np.pi * 3710 * x_)) * np.exp(-x_ / .014))[:n_ - k_] * b_ * .6
            s_ += bp(rng.standard_normal(n_), 420, 2300) * np.exp(-((x_ - .24) / .11) ** 2) * .16; add(serang(s_, 3), t0 + d0, .17 * g * gg, pan=E.get("pan", .2))
    elif j in ("kecapi", "suling"):   # 1 Jan: musik kilas balik, melodi karangan sendiri: kecapi = dawai dipetik (Makassar, Cerita 21); suling = bambu ditiup, napasnya terdengar (Bukittinggi, Cerita 22)
        d = E.get("dur", 12.0); n_ = int(d * SR); out = np.zeros(n_ + 3 * SR); r_ = np.random.default_rng(E.get("benih", 21))
        if j == "kecapi":
            lg = E.get("langkah", .30); nd = E.get("nada") or [0, None, 3, 5, None, 3, 7, None, 5, None, 3, 0, None, -2, 0, None, -5, None, 0, 3, None, 5, 3, None, 0, None, -2, None, -5, None, None, None]
            for q in range(int(d / lg)):
                for v, a_ in ((nd[q % len(nd)], 1.0), (-12 if q % 4 == 0 else None, .45)):
                    if v is None: continue
                    f_ = E.get("dasar", 293.66) * 2 ** ((v + r_.normal(0, .05)) / 12); p_ = int(round(SR / f_)); m_ = int(1.6 * SR); s_ = np.zeros(m_); s_[:p_] = lp(r_.uniform(-1, 1, p_ + 64), 3400)[-p_:]; y_ = sg.lfilter([1.0], np.concatenate([[1.0], np.zeros(p_ - 1), [-.498, -.498]]), s_)
                    i0 = int((q * lg + r_.normal(0, .010) + .03) * SR); k_ = min(m_, len(out) - i0); out[i0:i0 + k_] += (y_ / (np.abs(y_).max() + 1e-9) * a_ * r_.uniform(.75, 1))[:k_]
            out = bp(out, 180, 4600) * 1.5
        else:
            nd = E.get("nada") or [(0, 1.9), (3, .7), (2, .5), (0, 2.0), (-2, .8), (0, .5), (-4, 2.4), (None, .5), (3, 1.2), (5, .7), (3, .5), (2, .6), (0, 2.6), (None, .7)]; fp, am, q, t_ = [], [], 0, 0.0; da = E.get("dasar", 523.25)
            while t_ < d + 3: v, l_ = nd[q % len(nd)]; q += 1; m_ = int(l_ * SR); fp.append(np.full(m_, da * 2 ** ((v if v is not None else 0) / 12))); am.append((np.minimum(1, np.arange(m_) / (.10 * SR)) * np.minimum(1, (m_ - np.arange(m_)) / (.14 * SR)) * .55 + .45) if v is not None else np.zeros(m_)); t_ += l_
            hl = lambda x, w: np.convolve(np.pad(x, (w // 2, w - w // 2 - 1), mode="edge")[::16], np.ones(w // 16) / (w // 16), mode="valid"); L_ = n_ + 3 * SR; fp, am = np.concatenate(fp)[:L_], np.concatenate(am)[:L_]
            fp, am = (np.interp(np.arange(L_), np.linspace(0, L_ - 1, len(z_)), z_) for z_ in (hl(fp, int(.07 * SR)), hl(am, int(.09 * SR)))); x_ = np.arange(L_) / SR; ph = 2 * np.pi * np.cumsum(fp * (1 + .006 * np.sin(2 * np.pi * 5.1 * x_) * np.minimum(1, x_ / 1.0))) / SR
            out = (np.sin(ph) + .28 * np.sin(2 * ph) + .10 * np.sin(3 * ph) + bp(r_.standard_normal(L_), 700, 3600) * .30) * am * .55
        for d_, g_ in ((.071, .30), (.113, .24), (.167, .18), (.241, .12)): k_ = int(d_ * SR); out[k_:] += out[:-k_] * g_
        out = lp(out, 5000)[:n_]; fd = int(E.get("masuk", .5) * SR); out[:fd] *= np.linspace(0, 1, fd); ff = int(E.get("pudar", .6) * SR); out[-ff:] *= np.linspace(1, 0, ff) ** 1.5; add_lapis(out, t0, .042 * g, pan=E.get("pan", -.1))
    elif j == "hujanlama":  # 26 Des (Tujuh Piring): hujan di satu bagian cerita saja: desis rapat + tetes besar, naik dan turun pelan
        d_ = max(2.0, E.get("dur", 8.0)); n_ = int(d_ * SR); s_ = bp(rng.standard_normal(n_), 500, 5200) * .5 + lp(rng.standard_normal(n_), 380) * .9
        for tb in rng.uniform(0, d_ - .1, int(26 * d_)): m_ = int(.03 * SR); i_ = int(tb * SR); x_ = np.arange(m_) / SR; s_[i_:i_ + m_] += np.sin(2 * np.pi * rng.uniform(900, 2600) * x_) * np.exp(-x_ / .005) * rng.uniform(.5, 1.6)
        nk_ = min(d_ / 3, E.get("naik", 1.5)); x_ = np.arange(n_) / SR; s_ *= np.minimum(1, x_ / nk_) * np.minimum(1, (d_ - x_) / min(d_ / 3, E.get("pudar", 2.0))); add_lapis(np.stack([s_, np.roll(s_, 911)], 1), t0, .075 * g)
    elif j == "jamdentang": # jam dinding berdentang jauh: nada rendah berlapis, "n" kali
        for jj in range(E.get("n", 2)):
            n_ = int(2.6 * SR); x_ = np.arange(n_) / SR; s_ = sum(a_ * np.sin(2 * np.pi * f_ * x_ + f_) * np.exp(-x_ / d_) for f_, a_, d_ in ((196, .8, 1.1), (392.7, .6, .8), (589, .35, .5), (823, .3, .35), (1178, .15, .2))); add(serang(s_, 6), t0 + jj * E.get("jarak", 1.15), .10 * g, pan=E.get("pan", -.4))
    elif j == "belbecak":   # bel becak: kring dua kali
        for d0 in (0, .34):
            n_ = int(.30 * SR); x_ = np.arange(n_) / SR; s_ = (np.sin(2 * np.pi * 2093 * x_) + .6 * np.sin(2 * np.pi * 3140 * x_) + .4 * np.sin(2 * np.pi * 4710 * x_)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 24 * x_))) * np.exp(-x_ / .16); add(serang(lp(s_, 6000), 4), t0 + d0, .09 * g, pan=E.get("pan", .4))
    elif j == "saklar":     # sakelar rumah lama: cetek ganda berbadan
        for d0, gg in [(q_ * E.get("jarak", .3) + a_, b_) for q_ in range(E.get("n", 1)) for a_, b_ in ((0, 1.0), (.034, .7))]: n_ = int(.12 * SR); x_ = np.arange(n_) / SR; add(serang(bp(rng.standard_normal(n_), 1300, 6200) * np.exp(-x_ / .005) + np.sin(2 * np.pi * 340 * x_) * np.exp(-x_ / .016) * .8 + np.sin(2 * np.pi * 2150 * x_) * np.exp(-x_ / .008) * .4, 2), t0 + d0, .34 * g * gg, pan=E.get("pan", .15))
    elif j == "bohlam":     # bohlam menyala: denting kawat pijar + dengung 100 Hz yang berkedip
        d_ = E.get("dur", 1.2); n_ = int(d_ * SR); x_ = np.arange(n_) / SR; kd = (np.interp(x_, np.arange(0, d_ + .06, .06), rng.uniform(.25, 1, len(np.arange(0, d_ + .06, .06))))) * np.minimum(1, (d_ - x_) / .25); s_ = (bp(np.sign(np.sin(2 * np.pi * 100 * x_)), 280, 2400) * 1.5 + np.sin(2 * np.pi * 200 * x_) * .35) * kd + np.sin(2 * np.pi * 3450 * x_) * np.exp(-x_ / .05) * .5 + np.sin(2 * np.pi * 5230 * x_) * np.exp(-x_ / .03) * .3
        add_lapis(serang(lp(s_, 5200), 8), t0, .055 * g, pan=E.get("pan", 0))
    elif j == "langkah": sua.langkah(t0, n=E.get("n", 3), jarak=E.get("jarak", .55), g=.5 * g, pan=E.get("pan", -.3))
    elif j == "porselen":   # 24 Des: cangkir menyentuh tatakan/meja (dua denting kecil)
        for d0, f_, gg in ((0, 2350, 1.0), (.07, 3120, .55), (.19, 2350, .25)):
            n_ = int(.35 * SR); x_ = np.arange(n_) / SR; add(serang((np.sin(2 * np.pi * f_ * x_) + .5 * np.sin(2 * np.pi * f_ * 1.83 * x_) + .25 * np.sin(2 * np.pi * f_ * 2.7 * x_)) * np.exp(-x_ / .045) + bp(rng.standard_normal(n_), 700, 4000) * np.exp(-x_ / .006) * .5, 2), t0 + d0, .16 * g * gg, pan=E.get("pan", -.25))
    elif j == "bingkai":    # 24 Des: bingkai foto jatuh: kayu membentur lantai lalu bergoyang
        for d0, gg in ((0, 1.0), (.17, .5), (.27, .3), (.34, .18)):
            n_ = int(.3 * SR); x_ = np.arange(n_) / SR; add(serang(np.sin(2 * np.pi * 210 * x_) * np.exp(-x_ / .03) + .7 * np.sin(2 * np.pi * 415 * x_) * np.exp(-x_ / .02) + bp(rng.standard_normal(n_), 250, 3200) * np.exp(-x_ / .018) * .9, 3), t0 + d0, .42 * g * gg, pan=E.get("pan", .2))
    elif j == "dobrak":     # 24 Des: hantaman bahu ke pintu kayu (terdengar juga di speaker HP: isi 150-600 Hz)
        n_ = int(1.1 * SR); x_ = np.arange(n_) / SR; add(serang(np.sin(2 * np.pi * np.cumsum(95 - 45 * (1 - np.exp(-x_ / .06))) / SR) * np.exp(-x_ / .16) * 1.3 + bp(rng.standard_normal(n_), 140, 900) * np.exp(-x_ / .05) * 1.5 + bp(rng.standard_normal(n_), 900, 3800) * np.exp(-x_ / .012) * .7 + lp(rng.standard_normal(n_), 300) * np.exp(-x_ / .3) * .5, 9), t0, .62 * g)

# lapisan TEGANG (Bos 6 Des: mencekam sungguhan, bukan lembut) — drone rendah + cluster disonan + denyut, ikut kurva ketegangan
teg_a = np.interp(tt, np.arange(NF) / FPS, teg)
d1 = np.sin(2 * np.pi * 41.2 * tt) + .7 * np.sin(2 * np.pi * 43.7 * tt) + .5 * np.sin(2 * np.pi * 61.7 * tt + 1)     # gesekan rendah
d2 = sum(np.sin(2 * np.pi * f * tt + j) for j, f in enumerate((233.1, 246.9, 349.2))) * (.5 + .5 * np.sin(2 * np.pi * .23 * tt))  # disonan tinggi tipis
nz = bp(rng.standard_normal(N), 150, 700) * (.6 + .4 * np.sin(2 * np.pi * .4 * tt))
bed = (d1 / rms1(d1) * 1.0 + d2 / rms1(d2) * .35 + nz / rms1(nz) * .45) / 1.2 * teg_a ** 1.4; del d1, d2, nz   # 26 Des: video 9 menit; larik yang sudah dipakai langsung dilepas (laptop 8 GB)
bed = bed * sua.redam   # 14 Des: sfx "jeda" juga meredam dengung tegang -> hening sungguhan sebelum hantaman (dulu hanya latar yang diredam)
if N > 200 * SR:                                          # video panjang: larik besar disimpan 32 bit (separuh memori)
    fx, lapis_, bed = fx.astype(np.float32), lapis_.astype(np.float32), bed.astype(np.float32); sua.latar, sua.vo, sua.fx = sua.latar.astype(np.float32), sua.vo.astype(np.float32), sua.fx.astype(np.float32)
# suara tokoh di panggung stereo
for b in baris:
    seg = b["seg"].copy(); fade = min(len(seg) // 4, int(.03 * SR)); masuk = min(fade, int(.008 * SR)) if KERTAS and LIN.get("tepi_bunyi", 1) else fade   # 31 Des: masuk 8 ms; 30 ms melemahkan P, T, B di awal kata
    if fade: seg[:masuk] *= np.linspace(0, 1, masuk); seg[-fade:] *= np.linspace(1, 0, fade)
    sua.suara(seg, b["t0"], b["siapa"])
    if b["siapa"] == "penelepon": sua.penelepon(b["t0"] - .12, b["t1"] + .08)
ref = np.std(sua.vo[np.abs(sua.vo).max(1) > 1e-3])
if KERTAS: lapis_ += np.stack([bed, np.roll(bed, 300)], 1) * ref * 10 ** (-19 / 20)
else: fx += np.stack([bed, np.roll(bed, 300)], 1) * ref * 10 ** (-11 / 20)    # ≈ -11 dB di bawah suara saat tegang penuh
del bed
if KERTAS:   # 24 Des: efek & dengung selalu di bawah suara tokoh (pita 300-6000 Hz, selisih minimal 9 dB saat ada yang bicara); di sela kata efek utuh
    from scipy.ndimage import uniform_filter1d as uf, minimum_filter1d as mf, gaussian_filter1d as gf
    _e = lambda x: np.sqrt(uf(bp(x.mean(1), 300, 6000) ** 2, int(.05 * SR)) + 1e-12)[::64]
    ev, ef = _e(sua.vo), _e(fx); ada = ev > .10 * np.percentile(ev[ev > 1e-4], 90); gd = np.where(ada, np.minimum(1, ev * 10 ** (-LIN.get("jarak_efek", 9) / 20) / ef), 1.0); gd = gf(mf(gd, int(.09 * SR / 64)), .035 * SR / 64); fx *= np.interp(np.arange(N), np.arange(len(gd)) * 64, gd)[:, None]
    _b = lambda x: np.sqrt(uf(x.mean(1) ** 2, int(.03 * SR)) + 1e-12)[::64]; lv = _b(fx); bt = np.full(len(lv), ref * 10 ** (LIN.get("batas_efek", -6) / 20))   # efek di sela kata juga tidak boleh mengalahkan suara tokoh; hanya hantaman pintu yang boleh lebih keras
    for E in LIN.get("sfx", []):
        if E["jenis"] in ("dobrak", "ketukan") or E.get("puncak"): bt[int(max(0, E["_t"] - .03) * SR / 64):int((E["_t"] + .5) * SR / 64)] = ref * 10 ** (E.get("puncak", 2) / 20)
    gc = gf(mf(np.minimum(1, bt / lv), max(1, int(.03 * SR / 64))), .008 * SR / 64); fx *= np.interp(np.arange(N), np.arange(len(gc)) * 64, gc)[:, None]
if KERTAS:   # lapisan panjang: batas tetap di bawah suara + mengalah sangat pelan (0,35 dtk turun, 1,2 dtk naik), jadi tidak terdengar buka-tutup
    _v = np.sqrt(uf(sua.vo.mean(1) ** 2, int(.08 * SR)) + 1e-12)[::256] / ref; _g = np.ones(len(_v)); k1, k2 = 1 - np.exp(-256 / SR / .35), 1 - np.exp(-256 / SR / 1.2)
    for i_ in range(1, len(_v)): m_ = .62 if _v[i_] > .22 else 1.0; _g[i_] = _g[i_ - 1] + (m_ - _g[i_ - 1]) * (k1 if m_ < _g[i_ - 1] else k2)
    lp_ = np.sqrt(uf(lapis_.mean(1) ** 2, int(.25 * SR)) + 1e-12)[::256]; _g *= np.minimum(1, ref * 10 ** (LIN.get("batas_lapis", -9) / 20) / np.maximum(lp_, 1e-9)); lapis_ *= np.interp(np.arange(N), np.arange(len(_g)) * 256, gf(_g, .12 * SR / 256))[:, None]
    fx += lapis_
del lapis_
if KERTAS and (FOLDER / "_kerja").exists(): np.savez_compressed(FOLDER / "_kerja/_lapis.npz", vo=np.stack([bp(sua.vo.mean(1), 300, 2600), sua.vo.mean(1)], 1)[::8].astype(np.float32), fx=np.stack([bp(fx.mean(1), 300, 2600), fx.mean(1)], 1)[::8].astype(np.float32))   # untuk mengukur jarak suara tokoh dan efek
_vo = sua.vo.copy() if "--suara-ke" in sys.argv else None                  # suara tokoh saja, untuk scripts/ukur_suara.py
sua.vo += fx; del fx                                                      # efek kejadian (level mutlak, seperti cetakan pembuka)
# latar suasana naik saat tegang (Bos 6 Des: 8–12 dB di bawah suara, bukan 16–25)
if KERTAS and LIN.get("dengung", -13) is not None:   # 24 Des (hasil ukur suara akun viral): ganti desis jangkrik dengan dengung rendah yang tidak putus
    def _dg(sd):
        r_ = np.random.default_rng(sd); q = sum(w_ * np.sin(2 * np.pi * f_ * tt + r_.uniform(0, 6.28)) * (.72 + .28 * np.sin(2 * np.pi * r_.uniform(.05, .13) * tt + r_.uniform(0, 6.28))) for f_, w_ in ((34.3, .85), (36.1, .35), (68.9, 1.0), (71.2, .4), (103.1, .42), (138.0, .15), (172.4, .10), (207.1, .06))); nz_ = bp(r_.standard_normal(N), 45, 170); return q / rms1(q) + nz_ / rms1(nz_) * .32
    dg = np.stack([_dg(3), _dg(4)], 1).astype(sua.latar.dtype); dg /= rms1(dg); dg *= (1 + .35 * teg_a)[:, None]
    sua.latar *= (1 + .5 * teg_a)[:, None]; dg *= 10 ** (LIN.get("dengung", -13) / 20); sua.latar += dg; del dg; DUCK = LIN.get("mengalah", .29)
else: sua.latar *= (1 + 1.6 * teg_a)[:, None]; DUCK = .5
if "reda" in EV:   # M2-09: hujan & latar mereda sesudah puncak
    r0, rd, rk = EV["reda"]; sua.latar *= (1 - (1 - rk) * np.clip((tt - r0) / rd, 0, 1))[:, None]
if KERTAS and LIN.get("hentak", 1):   # hentakan tepat di detik 0 bersama kata pertama (tidak ikut diredam): dentum pendek + ketukan kayu 150-500 Hz supaya terdengar di speaker HP
    n_ = int(1.6 * SR); x_ = np.arange(n_) / SR; h_ = np.sin(2 * np.pi * np.cumsum(88 - 44 * (1 - np.exp(-x_ / .09))) / SR) * np.exp(-x_ / .30) * 1.25 + bp(rng.standard_normal(n_), 150, 520) * np.exp(-x_ / .045) * 1.5 + bp(rng.standard_normal(n_), 900, 4200) * np.exp(-x_ / .010) * .55 + lp(rng.standard_normal(n_), 260) * np.exp(-x_ / .45) * .35
    h_ = serang(h_, 1.5); sua.vo[:n_] += np.stack([h_, h_], 1) * ref / rms1(h_[:int(.1 * SR)]) * 10 ** (LIN.get("hentak_db", 5) / 20)
tt = teg_a = None; mix = sua.campur(DUCK)
wf.write(tmp / "mix.wav", SR, (mix[:int(DUR * SR)] * 32767).astype(np.int16))
KOMP = LIN.get("kompres", "acompressor=threshold=-20dB:ratio=3:attack=10:release=200")   # 31 Des: video panjang memakai kompresi lebih ringan supaya bagian berbisik dan bagian pecah terdengar beda
def _lufs(af):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(tmp / "mix.wav"), "-af", af + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
# M2-09: tepat -14 LUFS (loudnorm satu putaran sempat -14,7): ukur, atur gain, batasi puncak -1,5 dBTP, ulang sampai ±0,15
_g = 0.0
for _ in range(5):
    AF = f"{KOMP},volume={_g:.2f}dB,alimiter=limit=0.84:level=0:attack=5:release=60"
    _I = _lufs(AF)
    if abs(_I + 14) < .15: break
    _g += -14 - _I
print(f"loudness campuran {_I:.2f} LUFS (gain {_g:+.2f} dB)")
if "--suara-ke" in sys.argv:   # 24 Des: tulis campuran suara jadi (sudah diatur kerasnya) ke berkas wav untuk diukur/didengar tanpa merender gambar
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "mix.wav"), "-af", AF, "-ar", "44100", sys.argv[sys.argv.index("--suara-ke") + 1]], check=True); np.savez_compressed(sys.argv[sys.argv.index("--suara-ke") + 1] + ".lapis.npz", suara=(_vo[:int(DUR * SR)].mean(1) * sua.skala).astype(np.float32), semua=mix[:int(DUR * SR)].mean(1).astype(np.float32)); json.dump([[round(b["mulai"] + x, 3), round(b["mulai"] + y, 3), b["siapa"]] for b in baris for x, y in b["kw"]], open(sys.argv[sys.argv.index("--suara-ke") + 1] + ".json", "w")); sys.exit()
if "--audio-saja" in sys.argv:
    lama = FOLDER / "final.mp4"; baru = tmp / "final.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(lama), "-i", str(tmp / "mix.wav"), "-map", "0:v", "-map", "1:a", "-af", AF,
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(baru)], check=True)
    shutil.move(str(baru), str(lama)); print("suara diganti:", lama); sys.exit()

# ---------- 6. halaman animasi ----------
JS = (R / "studio-aset/tokoh-kentongan.js").read_text() + (R / "studio-aset/tokoh-kentongan-alt.js").read_text() + (R / "studio-aset/cetakan-horor/noir.js").read_text() + "\n" + (R / "studio-aset/cetakan-horor/rumah.js").read_text()  # 19 Des: adegan siluet noir upgrade
F = lambda n: "data:font/ttf;base64," + base64.b64encode(Path(n).read_bytes()).decode()
def _font(*nama):
    """cari font di repo dulu (aset/font), lalu di sistem"""
    for n in nama:
        for d in (R / "aset/font", Path("/usr/share/fonts/truetype/google-fonts"), Path("/usr/share/fonts/truetype/dejavu")):
            if (d / n).exists(): return d / n
    raise FileNotFoundError(nama)
_pi = _font("Poppins-BoldItalic.ttf", "Poppins-Bold.ttf")
FONTS = (f"@font-face{{font-family:P;src:url({F(_font('Poppins-Bold.ttf'))})}}"
         f"@font-face{{font-family:PI;src:url({F(_pi)});font-style:normal}}"
         f"@font-face{{font-family:L;src:url({F(_font('Lora-Bold.ttf', 'Lora-Variable.ttf'))})}}"
         f"@font-face{{font-family:M;src:url({F(_font('DejaVuSansMono-Bold.ttf'))})}}")
# frame 0 tidak boleh kotak subtitle kosong (catatan QC Dimas B3–B8): kalimat pertama sudah tampil sejak frame 0
if CAP and CAP[0]["a"] < .4:
    CAP[0]["a"] = -.15; CAP[0]["w"][0] = min(CAP[0]["w"][0], -.06)   # a < 0: kotak sudah penuh terlihat di frame 0
    if LIN.get("hook_penuh") or DNA_SUB: CAP[0]["w"] = [min(x, -.06) for x in CAP[0]["w"]]   # M2-09: seluruh potongan kalimat pertama terbaca sejak frame 0
DATA = json.dumps({"seg": seg_adegan, "cap": CAP, "mulut": mulut, "ev": EV, "dur": DUR, "teg": [round(float(x), 3) for x in teg], "tegv": [round(float(x), 3) for x in teg_v],
                   "statis": [round(float(x), 3) for x in statis], "kilat": [round(float(x), 3) for x in kilat],
                   "label": LIN.get("label", ""), "tglcap": LIN.get("tanggal_cap", ""), "teks": LIN.get("teks", {}), "sampul": LIN.get("sampul", {"adegan": "jam", "teks": ""}),
                   "label_mulai": LIN.get("label_mulai", 0), "judul_awal": LIN.get("judul_awal", {}), "gaya_sub": LIN.get("gaya_sub", ""),
                   "gaya_visual": LIN.get("gaya_visual", "")})
HTML = (SINI / "cetakan.html").read_text().replace("/*FONTS*/", FONTS).replace("/*JS*/", JS).replace("/*DATA*/", "const D=" + DATA + ";")
(tmp / "p.html").write_text(HTML)
(FOLDER / "_kerja").mkdir(exist_ok=True)
json.dump({"durasi": DUR, "baris": [{"siapa": b["siapa"], "t0": round(b["t0"], 2), "mulai": round(b["mulai"], 2), "t1": round(b["t1"], 2),
                                      "kw": [round(x[0], 2) for x in b["kw"]]} for b in baris],
           "adegan": [{"n": s["n"], "a": round(s["a"], 2), "gerak": s["gerak"]} for s in seg_adegan], "sfx": [{"jenis": E["jenis"], "t": round(E["_t"], 2)} for E in LIN.get("sfx", [])]},
          open(FOLDER / "_kerja/linimasa_hasil.json", "w"), ensure_ascii=False, indent=1)
if "--hitung-saja" in sys.argv:   # 14 Des: hanya hitung waktu bidikan (_kerja/linimasa_hasil.json) untuk scripts/pecah_bidikan.py
    print("hitung-saja: _kerja/linimasa_hasil.json ditulis"); sys.exit(0)
if KERTAS:
    if os.environ.get("KERTAS_UJI"): NF = min(NF, int(os.environ["KERTAS_UJI"]))   # hanya untuk menguji alur antrean dengan cepat
    ren = {"nf": NF, "fps": FPS, "dur": DUR, "seg": [{**s, "b": min(s["b"], DUR)} for s in seg_adegan], "cap": CAP, "mulut": mulut, "label": LIN.get("label", ""), "label_mulai": LIN.get("label_mulai", 12), "label_akhir": LIN.get("label_akhir", DUR - 4.2)}
    if "ukuran" in LIN: ren["ukuran"] = LIN["ukuran"]; ren["labels"] = [[q["teks"], round(jangkar(q), 3), round(jangkar(q) + q.get("dur", 4), 3)] for q in LIN.get("labels", [])]   # video panjang 16:9
    (tmp / "rencana.json").write_text(json.dumps(ren)); shutil.copy(tmp / "rencana.json", FOLDER / "_kerja/rencana.json")
    fr = tmp / "f"; g_ = [sys.executable, str(R / "studio-aset/kertas/gambar.py"), str(FOLDER), str(tmp / "rencana.json")]
    if CEK: subprocess.run([*g_, str(FOLDER / "_kerja"), "--cek", *map(str, CEK)], check=True); sys.exit()
    fr = Path(os.environ.get("KERTAS_BINGKAI", "/tmp/bingkai_kertas")) / f"{FOLDER.parent.name}_{FOLDER.name}"   # 24 Des: bingkai disimpan supaya perbaikan kecil cukup menggambar ulang detik yang berubah: --tambal 30.3-34.6,43.4-45.3 (panjang video harus sama)
    if "--tambal" in sys.argv: subprocess.run([*g_, str(fr), "--rentang", sys.argv[sys.argv.index("--tambal") + 1]], check=True)
    elif "--suara-baru" in sys.argv: pass                                   # hanya suara yang diganti
    else:
        if os.environ.get("KERTAS_LANJUT") != "1": shutil.rmtree(fr, ignore_errors=True)   # laptop: render yang terputus dilanjutkan (alat/laptop)
        subprocess.run([*g_, str(fr)], check=True)
    assert len(list(fr.glob("f*.jpg"))) == NF, "ada bingkai yang gagal dirender / panjang video berubah"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fr / "f%05d.jpg"), "-i", str(tmp / "mix.wav"), "-af", AF,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", LIN.get("maxrate", "3200k"), "-bufsize", str(2 * int(LIN.get("maxrate", "3200k").rstrip("k"))) + "k", "-r", str(FPS), "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(FOLDER / "final.mp4")], check=True)
    shutil.rmtree(tmp, ignore_errors=True); print("selesai:", FOLDER / "final.mp4"); sys.exit()
from playwright.sync_api import sync_playwright
def _exe():
    """Chromium terpasang di lingkungan cloud (/opt/pw-browsers); di PC Bos pakai bawaan Playwright."""
    import glob
    c = sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux64/chrome"))
    return {"executable_path": c[-1]} if c else {}
fr = tmp / "f"; fr.mkdir()
with sync_playwright() as p:
    br = p.chromium.launch(**_exe()); pg = br.new_page(viewport={"width": 1080, "height": 1920})
    err = []; pg.on("pageerror", lambda e: err.append(str(e)))
    pg.goto("file://" + str(tmp / "p.html")); pg.wait_for_timeout(500)
    if "--sampul-saja" in sys.argv:   # 14 Des: render sampul saja (cepat, untuk mencoba sampul tanpa merender video)
        pg.evaluate("render(1,'sampul')"); pg.screenshot(path=str(FOLDER / "thumbnail.png"))
        print("sampul:", FOLDER / "thumbnail.png", "· error halaman:", err); br.close(); sys.exit()
    if CEK:
        out = FOLDER / "_kerja"; out.mkdir(exist_ok=True)
        for c in CEK:
            pg.evaluate(f"render({c})"); pg.screenshot(path=str(out / f"cek_{c:05.2f}.jpg"), type="jpeg", quality=85)
        if "--sampul" in sys.argv: pg.evaluate("render(1,'sampul')"); pg.screenshot(path=str(out / "cek_sampul.jpg"), type="jpeg", quality=85)
        print("error halaman:", err); br.close(); sys.exit()
    pg.evaluate("render(1,'sampul')"); pg.screenshot(path=str(FOLDER / "thumbnail.png"))
    print("error halaman:", err); br.close()
# 22 Des: bingkai dirender beberapa browser sekaligus (--bagi N, bawaan 2). render(t) tidak bergantung urutan, jadi hasil sama.
def _render_bagian(k, n):
    with sync_playwright() as p:
        br = p.chromium.launch(**_exe()); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        err = []; pg.on("pageerror", lambda e: err.append(str(e)))
        pg.goto("file://" + str(tmp / "p.html")); pg.wait_for_timeout(500)
        for f in range(k, NF, n):
            pg.evaluate(f"render({f / FPS})"); pg.screenshot(path=str(fr / f"f{f:05d}.jpg"), type="jpeg", quality=92)
            if (f - k) // n % 300 == 0: print(f"frame {f}/{NF}", flush=True)
        br.close()
        if err: print("error halaman:", err); sys.exit(1)
import multiprocessing as mp
BAGI = int(sys.argv[sys.argv.index("--bagi") + 1]) if "--bagi" in sys.argv else 2
pros = [mp.get_context("fork").Process(target=_render_bagian, args=(k, BAGI)) for k in range(BAGI)]
[q.start() for q in pros]; [q.join() for q in pros]
assert all(q.exitcode == 0 for q in pros) and len(list(fr.glob("f*.jpg"))) == NF, "ada bingkai yang gagal dirender"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fr / "f%05d.jpg"), "-i", str(tmp / "mix.wav"), "-af", AF,
                "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", LIN.get("maxrate", "1900k"), "-bufsize", "3800k", "-r", str(FPS), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(FOLDER / "final.mp4")], check=True)
shutil.rmtree(tmp, ignore_errors=True)
print("selesai:", FOLDER / "final.mp4")
