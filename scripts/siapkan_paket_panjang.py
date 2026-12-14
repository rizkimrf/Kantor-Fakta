"""Siapkan PAKET BLENDER untuk video panjang 16:9 (Ken & Kiki, 14 Des 2026; keputusan Bos 14 Des 23.48).
Cloud mengerjakan bagian yang butuh otak & kunci API (cerita, suara, campuran audio, subtitle, daftar bidikan);
laptop Bos merakit & merender gambar dengan Blender (blender/bangun_video.py) tanpa token Claude.

Masukan di antrean/<folder>:
  naskah_suara.txt              baris "NAMA: teks" (scripts/suara.py)
  audio/narasi.mp3 + audio/waktu_kata.json
  panjang.json                  rencana gambar per baris (format di blender/README.md)
  gambar/*.png                  lapisan gambar (latar penuh, tokoh/benda transparan)
Keluaran di antrean/<folder>/paket/:
  paket.json · campuran.mp3 (suara + suasana + efek, -14 LUFS) · subtitle.srt (unggah juga ke YouTube) · sampul.jpg (bila diminta)
Pemakaian:
  python scripts/siapkan_paket_panjang.py antrean/<folder>
  python scripts/siapkan_paket_panjang.py antrean/<folder> --tanpa-audio     (hanya paket.json + srt, cepat)
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, scipy.io.wavfile as wf

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / "scripts"))
from suasana import Suasana, SR  # noqa: E402

F = Path(sys.argv[1]).resolve(); OUT = F / "paket"; OUT.mkdir(exist_ok=True)
PJ = json.loads((F / "panjang.json").read_text())
KONF = json.loads((R / "data/suara_tokoh.json").read_text())
ALIAS = sorted(KONF["alias"].items(), key=lambda x: -len(x[0]))
NAMA = {"ratih": None, "narator": None, "dodi": "Dodi", "nek": "Nek Ijah", "upik": "Upik", "penelepon": "Penelepon",
        **PJ.get("nama_tamu", {})}

# ---------- baris naskah -> stempel waktu
baris = []
for b in (F / "naskah_suara.txt").read_text().splitlines():
    if not b.strip(): continue
    siapa, isi = KONF["bawaan"], b.strip()
    for a, kode in ALIAS:
        m = re.match(rf"\s*{re.escape(a)}\s*:\s*(.*)", b, re.I)
        if m: siapa, isi = kode, m.group(1).strip(); break
    baris.append({"siapa": siapa, "n": len(re.sub(r"\[[^\]]*\]", "", isi).split())})
kata = json.loads((F / "audio/waktu_kata.json").read_text())["kata"]
assert len(kata) == sum(b["n"] for b in baris), f"jumlah kata audio {len(kata)} != naskah {sum(b['n'] for b in baris)}"
i = 0
for b in baris: b["w"] = kata[i:i + b["n"]]; i += b["n"]; b["t0"], b["t1"] = b["w"][0]["mulai"], b["w"][-1]["selesai"]
DUR = round(baris[-1]["t1"] + float(PJ.get("penutup", 4.0)), 2)


def waktu(x):
    """{baris, kata} -> detik ucapan kata itu; {detik} langsung."""
    if "detik" in x: return float(x["detik"])
    b = baris[x["baris"]]; k = x.get("kata", 0)
    return b["t1"] if k == "akhir" else b["w"][k]["mulai"]


# ---------- subtitle: potongan ≤ 6 kata / ≤ 34 huruf, putus di tanda baca
subs = []
for b in baris:
    buf = []
    for k, w in enumerate(b["w"]):
        buf.append(w)
        teks = " ".join(x["kata"] for x in buf)
        akhir = k == len(b["w"]) - 1
        if akhir or len(buf) >= 6 or len(teks) >= 34 or re.search(r"[.,!?;:…]$", w["kata"]):
            subs.append({"mulai": round(buf[0]["mulai"], 2), "selesai": round(buf[-1]["selesai"] + .25, 2), "teks": teks,
                         **({"nama": NAMA.get(b["siapa"], b["siapa"].title())} if NAMA.get(b["siapa"], 1) else {})})
            buf = []
for a, z in zip(subs, subs[1:]): a["selesai"] = min(a["selesai"], z["mulai"] - .02)


def srt_waktu(t): h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")
(OUT / "subtitle.srt").write_text("\n".join(f"{k + 1}\n{srt_waktu(s['mulai'])} --> {srt_waktu(s['selesai'])}\n{s['teks']}\n"
                                            for k, s in enumerate(subs)), encoding="utf-8")

# ---------- bidikan: mulai tepat di kata (potong keras DNA), selesai di bidikan berikutnya
bid = []
for x in PJ["bidikan"]:
    b = {k: v for k, v in x.items() if k not in ("baris", "kata", "detik")}
    b["mulai"] = 0.0 if not bid else round(waktu(x), 3)
    for L in b.get("lapisan", []): L["file"] = "../" + L["file"]
    if "gambar" in b: b["gambar"] = "../" + b["gambar"]
    if "kilat" in b: b["kilat"] = [round(waktu(k) if isinstance(k, dict) else float(k), 3) for k in b["kilat"]]
    if isinstance(b.get("padam"), dict): b["padam"] = round(waktu(b["padam"]), 3)
    bid.append(b)
for k, b in enumerate(bid):
    b["selesai"] = bid[k + 1]["mulai"] if k + 1 < len(bid) else DUR
    assert b["selesai"] > b["mulai"], f"bidikan {k} berdurasi nol (urutan baris/kata?)"
for b in bid:
    for L in b.get("lapisan", []) + ([{"file": b["gambar"]}] if "gambar" in b else []):
        assert (OUT / L["file"]).resolve().exists(), f"gambar tidak ada: {L['file']}"

# efek suara & kilat dari panjang.json
efek = [{**e, "_t": waktu(e)} for e in PJ.get("efek", [])]
for e in efek:
    if e["jenis"] in ("kilat", "guntur") and e.get("kilat", True):
        for b in bid:
            if b["mulai"] <= e["_t"] < b["selesai"]: b.setdefault("kilat", []).append(round(e["_t"], 3))

paket = {"judul": PJ.get("judul", F.name), "fps": int(PJ.get("fps", 30)), "ukuran": [1920, 1080], "durasi": DUR,
         "audio": [{"file": "campuran.mp3"}], "warna": PJ.get("warna", {"noir": True, "vinyet": .45}),
         "subtitle": subs, "subtitle_bakar": PJ.get("subtitle_bakar", True),
         "bab": [{"detik": round(waktu(c), 2), "teks": c["teks"], "durasi": c.get("durasi", 2.5)} for c in PJ.get("bab", [])],
         "bidikan": bid}
(OUT / "paket.json").write_text(json.dumps(paket, ensure_ascii=False, indent=1), encoding="utf-8")

# ---------- audio: suara tokoh + suasana + efek, per potongan 60 dtk (hemat memori), lalu -14 LUFS
if "--tanpa-audio" not in sys.argv:
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(F / "audio/narasi.mp3"), "-ac", "1", "-ar", str(SR), str(tmp / "n.wav")], check=True)
    _, nar = wf.read(tmp / "n.wav"); nar = nar.astype(np.float64) / 32768
    ref = float(np.std(nar[np.abs(nar) > 1e-3])) or .1
    BLOK, TUMPANG = 60.0, 1.0; potongan = []; t = 0.0; seed = 7
    while t < DUR:
        a0, a1 = max(0.0, t - TUMPANG), min(DUR, t + BLOK)
        s = Suasana(a1 - a0, playlist=PJ.get("playlist", "satu-kasus"), seed=seed); seed += 1
        for b in baris:
            c0, c1 = max(0, b["t0"] - .08), b["t1"] + .14
            if c1 < a0 or c0 > a1: continue
            s.suara(nar[int(c0 * SR):int(c1 * SR)], c0 - a0, b["siapa"])
            if b["siapa"] == "penelepon": s.penelepon(c0 - a0, c1 - a0)
        for e in efek:
            te = e["_t"] + float(e.get("geser", 0)) - a0
            if not (-4 < te < a1 - a0): continue
            j = e["jenis"]
            if j == "puncak": s.puncak(te, e.get("detak", 4))
            elif j == "jeda": s.jeda(te, te + e.get("dur", 1.0), e.get("sisa", .15))
            elif j == "guntur": s.guntur(te, e.get("g", .25))
            elif j == "ketuk": s.ketuk(te, e.get("n", 3), e.get("g", .5), e.get("jauh", False))
            elif j == "derit": s.derit(te, e.get("g", .35))
        rms_vo = np.sqrt(np.convolve((s.vo ** 2).mean(1), np.ones(4410) / 4410, "same"))
        duck = 1 - .5 * np.clip(rms_vo / ref, 0, 1)
        mix = s.vo + (s.latar * (s.redam * duck)[:, None] + s.fx) * ref
        if potongan:                                     # sambung silang 1 dtk di tepi potongan
            n = int(TUMPANG * SR); w = np.linspace(0, 1, n)[:, None]
            potongan[-1][-n:] = potongan[-1][-n:] * (1 - w) + mix[:n] * w; mix = mix[n:]
        potongan.append(mix); t += BLOK
        print(f"  audio {min(t, DUR):6.0f}/{DUR:.0f} dtk", flush=True)
    akhir = np.concatenate(potongan)[:int(DUR * SR)]
    n = int(2.5 * SR); akhir[-n:] *= np.linspace(1, 0, n)[:, None]
    akhir = (akhir / (np.max(np.abs(akhir)) + 1e-9) * .89).astype(np.float32)
    wf.write(tmp / "c.wav", SR, akhir)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "c.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-b:a", "192k", str(OUT / "campuran.mp3")], check=True)

# ---------- sampul 16:9 (opsional): {"sampul": {"gambar": "gambar/x.png", "teks": "BARIS|*KATA*"}}
if PJ.get("sampul"):
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance
    S = PJ["sampul"]; im = Image.open(F / S["gambar"]).convert("RGB")
    W, H = 1280, 720; k = max(W / im.width, H / im.height); im = im.resize((int(im.width * k) + 1, int(im.height * k) + 1))
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    im = ImageEnhance.Brightness(im).enhance(S.get("terang", 1.15))
    gel = Image.new("L", (W, H)); gd = ImageDraw.Draw(gel)
    for x in range(W): gd.line([(x, 0), (x, H)], fill=int(170 * max(0, .62 - x / W) / .62))
    im = Image.composite(Image.new("RGB", (W, H)), im, gel)
    d = ImageDraw.Draw(im); f = ImageFont.truetype(str(R / "aset/font/Poppins-Bold.ttf"), S.get("ukuran", 96)); y = S.get("y", 200)
    for brs in S["teks"].split("|"):
        x = 60
        for pot in re.split(r"(\*[^*]+\*)", brs):
            if not pot: continue
            amber = pot.startswith("*"); pot = pot.strip("*")
            d.text((x, y), pot, font=f, fill=(255, 184, 51) if amber else (255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0))
            x += d.textlength(pot, font=f)
        y += int(S.get("ukuran", 96) * 1.12)
    d.text((62, H - 70), "RADIO KENTONGAN · 101,3 FM", font=ImageFont.truetype(str(R / "aset/font/Poppins-Bold.ttf"), 26), fill=(230, 230, 230))
    im.save(OUT / "sampul.jpg", quality=92)

print(f"[ok] paket: {OUT}  ({len(bid)} bidikan, {len(subs)} subtitle, {DUR / 60:.1f} menit)")
