"""PROTOTIPE VIDEO PANJANG 30 detik (Bos 14 Des 23.57): semua aspek lengkap kecuali suara narasi (tanpa kredit ElevenLabs).
Contoh format, BUKAN cerita final (cerita video panjang menunggu pilihan Bos).
Isi: hook dingin + judul pembuka = sampul · close-up benda + kilat · logo 101,3 · studio (Ratih berakting, kartu bab) ·
tamu (Pak Imansyah, label nama) · hening lalu hantaman · end screen. Suasana malam + efek suara tetap ada.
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
_, SP_IMAN = daftar_sprite("tamu_tua", ["tenang", "takut", "kaget"])

# ---------- 2. naskah contoh (subtitle tampil, bibir bergerak sesuai rencana ucapan; suara narasi menyusul di produksi)
SUB = [  # (mulai, selesai, teks, kode) — maks 34 huruf, maks ±17 huruf/dtk, ganti tepat di potongan atau bersambung
    (0.00, 1.95, "Malam itu, kentongan pos ronda", "ratih"), (1.95, 3.40, "berbunyi sendiri.", "ratih"),
    (3.40, 6.00, "Tiga kali. Padahal posnya kosong.", "ratih"),
    (9.20, 10.10, "Selamat malam,", "ratih"), (10.10, 11.60, "Warga Yang Belum Tidur.", "ratih"),
    (11.60, 13.90, "Malam ini Pak Imansyah menelepon.", "ratih"), (13.90, 16.20, "Katanya, posnya tak pernah kosong.", "ratih"),
    (16.50, 18.90, "Tiap malam saya yang jaga, Nak.", "tamu_tua"), (18.90, 21.00, "Tapi malam itu saya demam.", "tamu_tua"),
    (21.00, 22.40, "Saya tidur di rumah.", "tamu_tua"),
    (23.60, 26.60, "Terus... siapa yang memukulnya?", "tamu_tua")]
assert all(len(t) <= 34 and len(t) / (z - a) <= 17.5 for a, z, t, _ in SUB), "subtitle terlalu panjang/cepat"
NAMA = {"tamu_tua": "Pak Imansyah"}
overlay = []
for k, (a, z, t, kode) in enumerate(SUB):
    f = f"gambar/sub_{k:03d}.png"; subtitle_png(t, F / f, NAMA.get(kode), kode)
    overlay.append({"file": "../" + f, "mulai": a, "selesai": z, "y": -.385})
tulis(["KENTONGAN", "BERBUNYI", "*SENDIRI*"], G / "judul.png", (1920, 1080), 132, y=120, x=96, rata="kiri", garis=13, jarak_baris=1.0)
overlay.insert(0, {"file": "../gambar/judul.png", "mulai": 0, "selesai": 2.7, "pudar": .3, "masuk": False})
tulis(["BAB 1"], G / "bab_a.png", (900, 90), 40, x=30, rata="kiri", aksen=(215, 38, 61), warna=(255, 181, 71), garis=6, kotak=(4, 9, 12, 150))
tulis(["TITIR PERTAMA"], G / "bab_b.png", (900, 120), 76, x=30, rata="kiri", garis=9, kotak=(4, 9, 12, 150))
overlay += [{"file": "../gambar/bab_a.png", "mulai": 8.9, "selesai": 11.6, "pudar": .35, "x": -.215, "y": .33},
            {"file": "../gambar/bab_b.png", "mulai": 8.9, "selesai": 11.6, "pudar": .35, "x": -.215, "y": .265}]
tulis(["RADIO KENTONGAN · 101,3"], G / "merek.png", (520, 60), 24, garis=5, warna=(237, 230, 214))
im = Image.open(G / "merek.png"); im.putalpha(im.split()[3].point(lambda v: v * 140 // 255)); im.save(G / "merek.png")
overlay.append({"file": "../gambar/merek.png", "mulai": 3.4, "selesai": 26.6, "x": .385, "y": .445})
overlay.append({"file": "../gambar/endscreen.png", "mulai": 26.8, "selesai": DUR, "pudar": .4, "keluar": False})

bicara = lambda kode: [(a + .1, z - .35) for a, z, _, k in SUB if k == kode]
J_RATIH = jadwal_tokoh([(8.6, "senyum"), (11.6, "tenang"), (14.6, "takut")], bicara("ratih"), 8.6, 16.2)
J_IMAN1 = jadwal_tokoh([(16.2, "tenang"), (20.3, "takut")], bicara("tamu_tua"), 16.2, 22.4, seed=5)       # jadwal per bidikan:
J_IMAN2 = jadwal_tokoh([(22.4, "takut")], bicara("tamu_tua"), 22.4, 23.6, seed=6)                       # kedip tidak pernah
J_IMAN3 = jadwal_tokoh([(23.6, "kaget"), (25.0, "takut")], bicara("tamu_tua"), 23.6, 26.6, seed=7)       # terbelah potongan
rel = lambda peta: {k: "../" + v for k, v in peta.items()}
L = lambda f, d, **kw: {"file": f"../gambar/{f}", "jarak": d, **kw}

# ---------- 3. bidikan (16:9, 30 dtk)
bidikan = [
    {"mulai": 0.0, "kamera": "dorong", "kuat": .9, "hujan": .8, "ancaman": "sosok tinggi tanpa wajah di tengah gang, di bawah lampu",
     "lapisan": [L("gang_langit.png", 16, isi="penuh"), L("gang_rumah.png", 11, isi="penuh"),
                 L("sosok.png", 9, isi="asli", tinggi=.24, x=0, y=-.07), L("gang_depan.png", 4.2, isi="penuh")]},
    {"mulai": 3.4, "kamera": "guncang", "kuat": .7, "kilat": [4.1], "transisi": "potong",
     "lapisan": [L("ken_latar.png", 12, isi="penuh"), L("ken_benda.png", 6, isi="penuh", ayun={"mulai": 3.45, "derajat": 4, "poros": [.49, 0]})]},
    {"mulai": 6.0, "kamera": "napas", "transisi": "pudar", "hangat": True, "lapisan": [L("logo_kartu.png", 10, isi="penuh")]},
    {"mulai": 8.6, "kamera": "geser_kanan", "kuat": .55, "transisi": "pudar", "hangat": True,
     "lapisan": [L("studio_latar.png", 13, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_RATIH), "jadwal": J_RATIH}, "jarak": 7, "tinggi": 1.55, "x": .02, "y": -.33},
                 L("studio_meja.png", 4.5, isi="penuh")]},
    {"mulai": 16.2, "kamera": "dorong", "kuat": .7, "hujan": .55, "lampu": "kedip",
     "lapisan": [L("teras_latar.png", 12, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_IMAN), "jadwal": J_IMAN1}, "jarak": 7, "tinggi": 1.05, "x": -.14, "y": -.07},
                 L("teras_depan.png", 4, isi="penuh")]},
    {"mulai": 22.4, "kamera": "tarik", "kuat": .35, "terang": .8, "hujan": .4,          # setengah badan, sedikit ke kiri
     "lapisan": [L("teras_gelap.png", 12, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_IMAN), "jadwal": J_IMAN2}, "jarak": 6, "tinggi": 1.6, "x": -.12, "y": -.38}]},
    {"mulai": 23.6, "kamera": "guncang", "kuat": 1.0, "kilat": [23.62], "padam": 25.6, "hujan": .4, "terang": .85,   # wajah sangat dekat, tengah
     "lapisan": [L("teras_gelap.png", 12, isi="penuh"),
                 {"sprite": {"keadaan": rel(SP_IMAN), "jadwal": J_IMAN3}, "jarak": 6, "tinggi": 3.6, "x": .06, "y": -1.33, "napas": False}]},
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
s.guntur(4.1, .18)
s.ketuk(6.35, n=3, g=.4, jauh=True)     # logo suara kentongan
s.langkah(16.3, n=3, jarak=.55, g=.3)   # langkah di papan teras (derit konyol dibuang, Bos 15 Des)
s.jeda(22.3, 23.6, sisa=.2)             # hening 1,3 dtk (latar tinggal 20%)...
s.puncak(23.6, detak=0)                 # ...lalu satu hantaman (tanpa detak di dalam hening)
s.jeda(26.4, 30.0, sisa=.35)
ref = .1
mix = (s.latar * s.redam[:, None] + s.fx) * ref
n = int(1.2 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]
mix = (mix / (np.abs(mix).max() + 1e-9) * .89).astype(np.float32)
tmp = Path(tempfile.mkdtemp()); wf.write(tmp / "c.wav", SR, mix)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp / "c.wav"), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-b:a", "192k",
                str(OUT / "campuran.mp3")], check=True)

# ---------- 5. sampul 16:9 = bingkai 0 video (tanpa teks) + teks yang sama dengan judul pembuka (janji sampul ditepati)
subprocess.run([sys.executable, str(R / "scripts/pratinjau_paket.py"), str(OUT), "--cek", "0", "--bersih"], check=True, capture_output=True)
c = Image.open(OUT / "bersih_000.0.png").convert("RGB")
c = ImageEnhance.Brightness(c).enhance(1.3); c = ImageEnhance.Contrast(c).enhance(1.12)
gel = Image.linear_gradient("L").rotate(90).resize((1280, 720)).point(lambda v: int(v * .7))
c = Image.composite(Image.new("RGB", (1280, 720)), c, gel).convert("RGBA")
c.alpha_composite(tulis(["KENTONGAN", "BERBUNYI", "*SENDIRI*"], tmp / "t.png", (1280, 720), 88, y=80, x=64, rata="kiri", garis=10, jarak_baris=1.0))
tulis(["RADIO KENTONGAN · 101,3 FM"], tmp / "m.png", (700, 50), 24, x=0, rata="kiri", garis=5, warna=(230, 230, 230))
c.alpha_composite(Image.open(tmp / "m.png"), (64, 630)); c.convert("RGB").save(OUT / "sampul.jpg", quality=93)
(OUT / "bersih_000.0.png").unlink()
print(f"[ok] prototipe: {OUT}")
