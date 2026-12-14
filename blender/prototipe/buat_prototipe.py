"""PROTOTIPE VIDEO PANJANG 30 detik (Bos 14 Des 23.57): semua aspek lengkap kecuali suara narasi (tanpa kredit ElevenLabs).
Contoh format, BUKAN cerita final (cerita video panjang menunggu pilihan Bos).
Isi: hook dingin + judul pembuka = sampul · close-up benda + kilat · logo 101,3 · studio (Ratih berakting, kartu bab) ·
tamu (Pak Darto, label nama) · hening lalu hantaman · end screen. Suasana malam + efek suara tetap ada.
Pemakaian (cloud): python blender/prototipe/buat_prototipe.py   -> antrean/2026-12-15_prototipe-panjang/paket/
"""
import base64, io, json, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, scipy.io.wavfile as wf
from PIL import Image, ImageEnhance

R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / "scripts"))
from panjang_umum import ekspor, daftar_sprite, tulis, subtitle_png, jadwal_tokoh  # noqa: E402
from suasana import Suasana, SR  # noqa: E402

F = R / "antrean/2026-12-15_prototipe-panjang"; G = F / "gambar"; OUT = F / "paket"
OUT.mkdir(parents=True, exist_ok=True); G.mkdir(exist_ok=True)
DUR = 30.0

# ---------- 1. gambar set + tokoh
if "--tanpa-gambar" not in sys.argv:
    lg = Image.open(R / "aset/brand-rk/logo-ikon-1000.png").convert("RGBA").resize((300, 300)); b = io.BytesIO(); lg.save(b, "PNG")
    logo = "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()
    S = "SET_PANJANG."
    daftar = [("gang_langit.png", S + "gang_langit()", 1920, 1080, ""), ("gang_rumah.png", S + "gang_rumah()", 1920, 1080, ""),
              ("sosok.png", S + "sosok()", 300, 1000, ""), ("gang_depan.png", S + "gang_depan()", 1920, 1080, ""),
              ("ken_latar.png", S + "ken_latar()", 1920, 1080, ""), ("ken_benda.png", S + "ken_benda()", 1920, 1080, ""),
              ("logo_kartu.png", S + f"logo_kartu('{logo}')", 1920, 1080, ""),
              ("studio_latar.png", S + "studio_latar(1)", 1920, 1080, ""), ("studio_redup.png", S + "studio_latar(1)", 1920, 1080, "brightness(.55)"),
              ("studio_meja.png", S + "studio_meja()", 1920, 1080, ""),
              ("teras_latar.png", S + "teras_latar()", 1920, 1080, ""), ("teras_gelap.png", S + "teras_latar()", 1920, 1080, "blur(9px) brightness(.5)"),
              ("teras_depan.png", S + "teras_depan()", 1920, 1080, ""), ("endscreen.png", S + "endscreen()", 1920, 1080, "")]
    d1, _ = daftar_sprite("ratih", ["tenang", "senyum", "takut"]); d2, _ = daftar_sprite("tamu_tua", ["tenang", "takut", "kaget"])
    ekspor(daftar + d1 + d2, G)
_, SP_RATIH = daftar_sprite("ratih", ["tenang", "senyum", "takut"])
_, SP_DARTO = daftar_sprite("tamu_tua", ["tenang", "takut", "kaget"])

# ---------- 2. naskah contoh (subtitle tampil, bibir bergerak sesuai rencana ucapan; suara narasi menyusul di produksi)
SUB = [  # (mulai, selesai, teks, kode tokoh) — pergantian subtitle bersambung atau tepat di potongan gambar
    (0.00, 1.95, "Malam itu, kentongan pos ronda", "ratih"), (1.95, 3.40, "berbunyi sendiri.", "ratih"),
    (3.40, 6.00, "Tiga kali. Padahal posnya kosong.", "ratih"),
    (9.20, 11.20, "Selamat malam, Warga Yang Belum Tidur.", "ratih"), (11.20, 13.70, "Malam ini Pak Darto menelepon kita.", "ratih"),
    (13.70, 16.20, "Katanya, pos rondanya tidak pernah kosong.", "ratih"),
    (16.50, 18.90, "Tiap malam saya yang jaga, Nak.", "tamu_tua"), (18.90, 21.00, "Tapi malam itu saya demam.", "tamu_tua"),
    (21.00, 22.40, "Saya tidur di rumah.", "tamu_tua"),
    (23.60, 26.60, "Terus... siapa yang memukulnya?", "tamu_tua")]
NAMA = {"tamu_tua": "Pak Darto"}
overlay = []
for k, (a, z, t, kode) in enumerate(SUB):
    f = f"gambar/sub_{k:03d}.png"; subtitle_png(t, F / f, NAMA.get(kode), kode)
    overlay.append({"file": "../" + f, "mulai": a, "selesai": z, "y": -.385})
tulis(["KENTONGAN", "BERBUNYI", "*SENDIRI*"], G / "judul.png", (1920, 1080), 132, y=120, x=96, rata="kiri", garis=13, jarak_baris=1.0)
overlay.insert(0, {"file": "../gambar/judul.png", "mulai": 0, "selesai": 2.7, "pudar": .3, "masuk": False})
tulis(["BAB 1"], G / "bab_a.png", (900, 90), 40, x=0, rata="kiri", aksen=(215, 38, 61), warna=(255, 181, 71), garis=6)
tulis(["POS RONDA RT 03"], G / "bab_b.png", (900, 120), 76, x=0, rata="kiri", garis=9)
overlay += [{"file": "../gambar/bab_a.png", "mulai": 8.9, "selesai": 11.6, "pudar": .35, "x": -.26, "y": .33},
            {"file": "../gambar/bab_b.png", "mulai": 8.9, "selesai": 11.6, "pudar": .35, "x": -.26, "y": .265}]
tulis(["RADIO KENTONGAN · 101,3"], G / "merek.png", (520, 60), 24, garis=5, warna=(237, 230, 214))
im = Image.open(G / "merek.png"); im.putalpha(im.split()[3].point(lambda v: v * 140 // 255)); im.save(G / "merek.png")
overlay.append({"file": "../gambar/merek.png", "mulai": 3.4, "selesai": 26.6, "x": .385, "y": .445})
overlay.append({"file": "../gambar/endscreen.png", "mulai": 26.8, "selesai": DUR, "pudar": .4})

bicara = lambda kode: [(a + .1, z - .35) for a, z, _, k in SUB if k == kode]
J_RATIH = jadwal_tokoh([(8.6, "senyum"), (11.2, "tenang"), (14.6, "takut")], bicara("ratih"), 8.6, 16.2)
J_DARTO = jadwal_tokoh([(16.2, "tenang"), (20.3, "takut"), (23.6, "kaget")], bicara("tamu_tua"), 16.2, 26.6, seed=5)
rel = lambda peta: {k: "../" + v for k, v in peta.items()}
L = lambda f, d, **kw: {"file": f"../gambar/{f}", "jarak": d, **kw}

# ---------- 3. bidikan (16:9, 30 dtk)
bidikan = [
    {"mulai": 0.0, "kamera": "dorong", "kuat": .9, "hujan": .8, "ancaman": "sosok tanpa wajah di ujung gang, di bawah lampu",
     "lapisan": [L("gang_langit.png", 16, isi="penuh"), L("gang_rumah.png", 11, isi="penuh"),
                 L("sosok.png", 10.5, isi="asli", tinggi=.15, x=.002, y=.007), L("gang_depan.png", 4.2, isi="penuh")]},
    {"mulai": 3.4, "kamera": "guncang", "kuat": .8, "kilat": [4.1], "transisi": "potong",
     "lapisan": [L("ken_latar.png", 12, isi="penuh"), L("ken_benda.png", 6, isi="penuh")]},
    {"mulai": 6.0, "kamera": "napas", "transisi": "pudar", "hangat": True, "lapisan": [L("logo_kartu.png", 10, isi="penuh")]},
    {"mulai": 8.6, "kamera": "geser_kanan", "kuat": .55, "transisi": "pudar", "hangat": True,
     "lapisan": [L("studio_latar.png", 13, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_RATIH), "jadwal": J_RATIH}, "jarak": 7, "tinggi": 1.55, "x": .02, "y": -.33},
                 L("studio_meja.png", 4.5, isi="penuh")]},
    {"mulai": 16.2, "kamera": "dorong", "kuat": .7, "hujan": .55, "lampu": "kedip",
     "lapisan": [L("teras_latar.png", 12, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_DARTO), "jadwal": J_DARTO}, "jarak": 7, "tinggi": 1.05, "x": -.14, "y": -.07},
                 L("teras_depan.png", 4, isi="penuh")]},
    {"mulai": 22.4, "kamera": "diam", "terang": .8, "hujan": .4,
     "lapisan": [L("teras_gelap.png", 12, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_DARTO), "jadwal": J_DARTO}, "jarak": 6, "tinggi": 2.1, "x": .02, "y": -.62}]},
    {"mulai": 23.6, "kamera": "guncang", "kuat": 1.0, "kilat": [23.62], "padam": 25.6, "hujan": .4,
     "lapisan": [L("teras_gelap.png", 12, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_DARTO), "jadwal": J_DARTO}, "jarak": 6, "tinggi": 2.8, "x": .02, "y": -.98}]},
    {"mulai": 26.6, "kamera": "napas", "hangat": True, "lapisan": [L("studio_redup.png", 10, isi="penuh")]},
]
for k, b in enumerate(bidikan): b["selesai"] = bidikan[k + 1]["mulai"] if k + 1 < len(bidikan) else DUR

paket = {"judul": "Prototipe video panjang 30 dtk (tanpa narasi)", "fps": 30, "ukuran": [1920, 1080], "durasi": DUR,
         "audio": [{"file": "campuran.mp3"}], "warna": {"noir": True, "vinyet": .45}, "subtitle_bakar": False,
         "overlay": overlay, "bidikan": bidikan}
(OUT / "paket.json").write_text(json.dumps(paket, ensure_ascii=False, indent=1), encoding="utf-8")
srt = lambda t: f"00:00:{int(t):02d},{int(round((t % 1) * 1000)):03d}"
(OUT / "subtitle.srt").write_text("\n".join(f"{k + 1}\n{srt(a)} --> {srt(z)}\n{(NAMA.get(kode) + ': ') if kode in NAMA else ''}{t}\n"
                                            for k, (a, z, t, kode) in enumerate(SUB)), encoding="utf-8")

# ---------- 4. audio: suasana malam + efek (tanpa suara narasi)
s = Suasana(DUR, playlist="satu-kasus", seed=11)
s.ketuk(3.45, n=3, g=.55)               # kentongan berbunyi sendiri
s.guntur(4.1, .3)
s.ketuk(6.35, n=3, g=.4, jauh=True)     # logo suara kentongan
s.derit(17.2, .3)
s.jeda(22.4, 23.6, sisa=.2)             # hening (latar tinggal 20%)...
s.puncak(23.6, detak=3)                 # ...lalu hantaman
s.jeda(26.4, 30.0, sisa=.35)
ref = .1
mix = (s.latar * s.redam[:, None] + s.fx) * ref
n = int(1.2 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]
mix = (mix / (np.abs(mix).max() + 1e-9) * .89).astype(np.float32)
tmp = Path(tempfile.mkdtemp()); wf.write(tmp / "c.wav", SR, mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "c.wav"), "-af", "loudnorm=I=-20:TP=-1.5", "-ar", "48000", "-b:a", "192k",
                str(OUT / "campuran.mp3")], check=True)

# ---------- 5. sampul 16:9 (1280x720): satu kejanggalan (sosok di ujung gang + pos ronda), 3 kata, satu amber
W, H = 1920, 1080
c = Image.open(G / "gang_langit.png").convert("RGBA")
for f in ("gang_rumah.png",): c = Image.alpha_composite(c, Image.open(G / f).convert("RGBA"))
so = Image.open(G / "sosok.png").convert("RGBA").resize((96, 320)); c.alpha_composite(so, (918, 280))
c = Image.alpha_composite(c, Image.open(G / "gang_depan.png").convert("RGBA"))
c = c.crop((40, 150, 40 + 1280 * 1.15, 150 + 720 * 1.15)).resize((1280, 720)).convert("RGB")
c = ImageEnhance.Brightness(c).enhance(1.35); c = ImageEnhance.Contrast(c).enhance(1.15)
teks = tulis(["KENTONGAN", "BERBUNYI", "*SENDIRI*"], tmp / "t.png", (1280, 720), 92, y=150, x=48, rata="kiri", garis=10, jarak_baris=1.02)
gel = Image.linear_gradient("L").rotate(90).resize((1280, 720)).point(lambda v: int(v * .75))
c = Image.composite(Image.new("RGB", (1280, 720)), c, gel).convert("RGBA"); c.alpha_composite(teks)
tulis(["RADIO KENTONGAN · 101,3 FM"], tmp / "m.png", (700, 50), 24, x=0, rata="kiri", garis=5, warna=(230, 230, 230))
c.alpha_composite(Image.open(tmp / "m.png"), (50, 640)); c.convert("RGB").save(OUT / "sampul.jpg", quality=93)
print(f"[ok] prototipe: {OUT}")
