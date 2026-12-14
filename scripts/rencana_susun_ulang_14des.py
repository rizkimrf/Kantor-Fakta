"""Ken & Kiki — rencana SUSUN ULANG DNA untuk 10 video stok (Bos 14 Des 2026 01.06: "kalo tidak [memakan token] saya ingin
kamu atur ulang dengan DNA baru saja"). Menulis antrean/<folder>/susun_ulang.json; eksekusi: scripts/susun_ulang.py.

Tanpa suara baru: hanya urutan baris, potongan kata, jeda hening, gambar, gerak, potong keras, sampul, judul pembuka.
Pola tetap per video (DNA 13 Des + bedah visual & sampul 14 Des):
  - baris 0 = kejanggalan terkuat (pembuka dingin), adegan ancaman bergerak, judul 2-4 kata = teks sampul (janji ditepati)
  - "Aku Ratih, penyiar ..." + rekap "semalam/tadi" dibuang; baris lore yang memanjangkan dipotong (durasi <= 90 dtk)
  - cepat 1,0 (suara asli, tidak dipercepat), jeda antarbaris 0,3, napas 0,5, hening 0,7 dtk + hantaman di puncak
  - noir, potong keras, gerak bervariasi, wajah ramah diganti benda/siluet bila baris itu narasi, studio penutup hangat
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
A = R / "antrean"
POLA = ["dorong", "geser", "tarik", "dorong", "geser", "tarik"]   # dorong <= 1/3


def jeda_puncak(o, geser_dentum=-.05, g=1.0):
    """S12: hening ~0,7 dtk (latar + dengung diredam ke 10%) lalu hantaman tepat di awal baris o."""
    return [{"jenis": "jeda", "baris": o, "kata": "awal", "geser": -.78, "dur": .72, "sisa": .1},
            {"jenis": "dentum", "baris": o, "kata": "awal", "geser": geser_dentum, "g": g, "lihat": .35}]


def rencana(urutan, sampul, judul_awal, label, baris, puncak, cepat=1.0, penutup=None, hapus_sfx=(), sfx_tambah=()):
    B = {str(k): dict(v) for k, v in baris.items()}
    n = len(urutan)
    for o in range(n):
        b = B.setdefault(str(o), {})
        b.setdefault("gerak", POLA[o % len(POLA)])
        b.setdefault("tr", 0)
        b.setdefault("jeda", .05 if o == 0 else .3)
    for o in puncak:
        B[str(o)].update({"jeda": .7, "tr": 0})
        B[str(o)].setdefault("gerak", "guncang")
    sfx = [x for o in puncak for x in jeda_puncak(o)] + list(sfx_tambah)
    lin = {"cepat": cepat, "jeda": .3, "jeda_napas_maks": .5, "gaya_visual": "noir", "gaya_sub": "dna",
           "label": label, "label_mulai": 3, "judul_awal": {"teks": judul_awal, "sampai": 3, "ukuran": 150},
           "sampul": {"gaya": "dna", **sampul}, "potong_tr": 0, "potong_gerak": "geser", "hook_penuh": True}
    P = {"urutan": urutan, "linimasa": lin, "baris": B, "hapus_sfx": [list(x) for x in hapus_sfx], "sfx_tambah": sfx}
    if penutup: P["penutup"] = penutup
    return P


def tutup(adegan, d=1.2, gerak="tajam"):
    return [{"adegan": adegan, "durasi": d, "tr": 0, "gerak": gerak, "tegang": .9, "jeda": .15},
            {"adegan": "akhir", "durasi": 1.4, "tr": .3, "gerak": "tarik", "tegang": .3, "hangat": True}]


U = lambda *xs: [x if isinstance(x, dict) else {"dari": x} for x in xs]
RENCANA = {}

# ---------- PT-09 · Pendengar Terakhir 9/9 ----------
RENCANA["2026-12-12_pt-09-laila-di-telepon"] = rencana(
    U(0, 4, 5, 6, 2, 7, 8, 10, {"dari": 1, "kata": [5, None]}, 11, 12, 13, 15, {"dari": 17, "kata": [1, None], "geser0": .1}, 18, 19, 20, 21, 22),
    sampul={"adegan": "kabel", "teks": "KABEL DICABUT,|MASIH *BERDERING*", "kamera": {"y": -120}, "terang": 1.55, "sorot": [560, 430, 460, .45]},
    judul_awal="KABEL DICABUT,|MASIH *BERDERING*", label="101,3 • PENDENGAR TERAKHIR • 9/9", cepat=1.04,
    baris={0: {"adegan": "telepon", "gerak": "tajam", "potong": [{"kata": 7, "adegan": "kabel"}],
               "ancaman": "telepon merah berdering padahal kabelnya tergeletak tercabut"},
           1: {"adegan": "lebar", "gerak": "tarik"}, 3: {"adegan": "ratih", "eks": {"ratih": "takut"}},
           4: {"adegan": "kursigores", "gerak": "diam"},
           7: {"adegan": "telepon", "gerak": "tajam"},                       # Laila tidak pernah terlihat: benda, bukan siluet
           8: {"adegan": "sobekanbuka", "gerak": "geser", "potong": []},
           9: {"adegan": "jam", "gerak": "diam"}, 11: {"adegan": "lebar", "gerak": "tarik"},
           13: {"adegan": "kursigores", "gerak": "dorong", "potong": []}, 15: {"adegan": "telepon", "potong": [{"kata": 5, "adegan": "radio"}]},
           18: {"adegan": "radio", "gerak": "guncang"}},
    puncak=[3, 7, 18], penutup=tutup("radio"), hapus_sfx=[("dentum", 3), ("dentum", 7), ("dentum", 18), ("riser", 18)])
_T = {"ratih": "takut", "dodi": "takut", "nek": "takut", "upik": "takut"}   # QC Dimas 14 Des: bidikan lebar tanpa eks = wajah tersenyum
for _o in ("1", "11"): RENCANA["2026-12-12_pt-09-laila-di-telepon"]["baris"].setdefault(_o, {})["eks"] = _T
RENCANA["2026-12-12_pt-09-laila-di-telepon"]["baris"].setdefault("12", {})["eks"] = {"nek": "takut"}

# ---------- M2-01 · Pendengar Terakhir II 1/9 ----------
RENCANA["2026-12-13_m2-01-siaran-belum-disiarkan"] = rencana(
    U(0, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15),
    sampul={"adegan": "radioupik", "teks": "3 DETIK|LEBIH *DULU*", "kamera": {"y": -300, "z": .95}, "terang": 1.45},
    judul_awal="3 DETIK|LEBIH *DULU*", label="101,3 • PENDENGAR TERAKHIR II • 1/9",
    baris={0: {"adegan": "radioupik", "gerak": "tajam", "potong": [], "ancaman": "radio saku kuning menyala, memutar suara Ratih sebelum dia bicara"},
           1: {"adegan": "upikstudio", "gerak": "guncang"}, 3: {"adegan": "radio", "gerak": "geser"},
           5: {"adegan": "rekamandua"}, 8: {"adegan": "radio", "gerak": "diam"}, 10: {"adegan": "radioupik"},
           11: {"adegan": "pintu", "gerak": "diam"}, 12: {"adegan": "pintu", "gerak": "tajam"}},
    puncak=[12], penutup=tutup("pintu"), hapus_sfx=[("dentum", 10), ("riser", 12), ("ketukan", 11)],
    sfx_tambah=[{"jenis": "ketukan", "baris": 11, "kata": "awal", "geser": -.9, "n": 3, "g": .9}])

# ---------- M2-02 · 2/9 ----------
RENCANA["2026-12-14_m2-02-tamu-jam-satu"] = rencana(
    U(10, 0, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15),
    sampul={"adegan": "noseri", "teks": "NOMOR SERINYA|*SAMA*", "kamera": {"y": -200, "z": .95}},
    judul_awal="NOMOR SERINYA|*SAMA*", label="101,3 • PENDENGAR TERAKHIR II • 2/9", cepat=1.04,
    baris={0: {"adegan": "noseri", "gerak": "tajam", "potong": [], "ancaman": "dua pelat nomor seri kembar 790113, angkanya memerah"},
           1: {"adegan": "tamubelakang", "gerak": "dorong"},
           2: {"adegan": "pintu", "potong": [{"kata": 5, "adegan": "tamubelakang"}]},
           5: {"adegan": "tamubelakang", "gerak": "geser"}, 9: {"adegan": "noseri"},
           13: {"adegan": "ratih", "eks": {"ratih": "takut"}, "gerak": "diam"}, 14: {"adegan": "tamu", "gerak": "tajam"}},
    puncak=[9, 14], penutup=tutup("tamubelakang"), hapus_sfx=[("dentum", 9), ("dentum", 14)])

# ---------- M2-03 · 3/9 ----------
RENCANA["2026-12-14_m2-03-nomor-seri-sama"] = rencana(   # QC Dimas 14 Des: kalimat 2 "Tadi seorang kakek ... nomor serinya sama" dikembalikan (acuan "kakek itu")
    U(0, {"dari": 1, "kata": [6, None]}, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15),
    sampul={"adegan": "lapak", "teks": "PENJUALNYA|*ADIKKU*", "kamera": {"y": -220, "z": .95}},
    judul_awal="PENJUALNYA|*ADIKKU*", label="101,3 • PENDENGAR TERAKHIR II • 3/9",
    baris={0: {"adegan": "lapak", "gerak": "tajam", "potong": [], "ancaman": "iklan radio kembar di Lapak Loak, penjualnya laila, 7 tahun lalu"},
           4: {"adegan": "lapakfoto", "gerak": "geser"}, 6: {"adegan": "sobekanbuka"}, 8: {"adegan": "bangkuteh", "gerak": "tajam", "potong": []},
           10: {"adegan": "jamtangan", "gerak": "diam"}, 11: {"adegan": "tamukaki2"}, 12: {"adegan": "duaradionyala", "gerak": "guncang"},
           14: {"adegan": "duaradionyala", "gerak": "tajam"}},
    puncak=[12, 14], penutup=tutup("duaradionyala"), hapus_sfx=[("dentum", 12), ("dentum", 14)])

# ---------- M2-04 · 4/9 ----------
RENCANA["2026-12-14_m2-04-siaran-besok"] = rencana(   # QC Dimas 14 Des: acuan "siaran itu" + "Malam berikutnya hujan" dikembalikan
    U(0, {"dari": 1, "kata": [7, None]}, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14),
    sampul={"adegan": "logbaru", "teks": "DICATAT SEBELUM|*MENELEPON*", "kamera": {"y": -220, "z": .95}},
    judul_awal="DICATAT SEBELUM|*MENELEPON*", label="101,3 • PENDENGAR TERAKHIR II • 4/9",
    baris={0: {"adegan": "logbaru", "gerak": "tajam", "potong": [], "ancaman": "buku log: '01.13 Bu Ina' sudah tertulis sebelum teleponnya masuk"},
           1: {"adegan": "radiokembar"}, 6: {"adegan": "jam12", "gerak": "diam"}, 7: {"adegan": "jam", "gerak": "tajam"},
           10: {"adegan": "radiokembar", "gerak": "diam"}, 12: {"adegan": "filerek", "gerak": "tajam", "potong": []}},
    puncak=[12], penutup=[{"adegan": "radiomati", "durasi": 1.0, "tr": 0, "gerak": "diam", "tegang": .9, "jeda": .0},
                          {"adegan": "akhir", "durasi": 1.4, "tr": .3, "gerak": "tarik", "tegang": .3, "hangat": True}],
    hapus_sfx=[("dentum", 12)])

# ---------- M2-05 · 5/9 ----------
RENCANA["2026-12-15_m2-05-gantungan-kentongan"] = rencana(   # QC Dimas 14 Des: "siaranku putus" dikembalikan; sampul = dua gantungan (bukan kaca foto, telur II-E05)
    U(0, {"dari": 1, "kata": [7, None]}, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15),
    sampul={"adegan": "duagantungan", "teks": "SUDAH ADA|SEJAK *1979*", "kamera": {"y": -200, "z": .95}},
    judul_awal="SUDAH ADA|SEJAK *1979*", label="101,3 • PENDENGAR TERAKHIR II • 5/9",
    baris={0: {"adegan": "duagantungan", "gerak": "tajam", "potong": [{"kata": 6, "adegan": "foto79"}], "ancaman": "gantungan radio Upik sudah ada di foto peresmian 1979"},
           1: {"adegan": "radiomati"}, 2: {"adegan": "gantunganku", "potong": []}, 4: {"adegan": "duagantungan", "gerak": "geser", "potong": []},
           6: {"adegan": "tamubelakang", "gerak": "tajam"}, 10: {"adegan": "nekstudio", "gerak": "guncang"},
           12: {"adegan": "radioupik", "gerak": "diam"}, 14: {"adegan": "upikdekat", "gerak": "tajam", "potong": []}},
    puncak=[12, 14], penutup=tutup("radioupik"), hapus_sfx=[("dentum", 14), ("riser", 14)])

# ---------- M2-06 · 6/9 ----------
RENCANA["2026-12-15_m2-06-penyiar-cilik"] = rencana(
    U(6, 0, 1, 2, {"dari": 4, "kata": [2, None]}, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15),
    sampul={"adegan": "jarum", "teks": "SAKLAR MATI,|MASIH *SIARAN*", "kamera": {"y": -220, "z": .95}, "terang": 1.5, "sorot": [540, 360, 460, .4]},
    judul_awal="SAKLAR MATI,|MASIH *SIARAN*", label="101,3 • PENDENGAR TERAKHIR II • 6/9",
    baris={0: {"adegan": "saklar", "gerak": "tajam", "potong": [{"kata": 3, "adegan": "jarum"}], "ancaman": "saklar pemancar di MATI, jarum tetap di 101,3"},
           1: {"adegan": "hpjadwal"}, 3: {"adegan": "hpgrup", "gerak": "diam"}, 4: {"adegan": "kursigores", "potong": []},
           7: {"adegan": "upikdekat", "gerak": "tajam"}, 10: {"adegan": "foto79", "potong": []},
           13: {"adegan": "nekdekat", "gerak": "diam"}, 14: {"adegan": "nekdekat", "gerak": "guncang", "eks": {"nek": "takut"}}},
    puncak=[14], penutup=tutup("duaradionyala"), hapus_sfx=[("dentum", 14), ("riser", 14)])

# ---------- M2-07 · 7/9 ----------
RENCANA["2026-12-16_m2-07-yang-menggantikan"] = rencana(   # QC Dimas 14 Des: puncak "bangku kosong" kembali ke akhir; sampul telepon merah
    U(0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14),
    sampul={"adegan": "telepon", "teks": "YANG HILANG|*MENELEPON*", "kamera": {"y": -220, "z": .95}},
    judul_awal="YANG HILANG|*MENELEPON*", label="101,3 • PENDENGAR TERAKHIR II • 7/9",
    baris={0: {"adegan": "telepon", "gerak": "tajam", "potong": [], "ancaman": "telepon merah studio berdering sendiri, suaranya adik Ratih yang hilang 7 tahun"},
           1: {"adegan": "telepon", "gerak": "diam", "potong": [{"kata": 6, "adegan": "lebar"}]},
           4: {"adegan": "telepon", "potong": [{"kata": 3, "adegan": "sobekanbuka"}]}, 7: {"adegan": "onairlampu", "potong": []},
           9: {"adegan": "nek", "gerak": "tarik"}, 11: {"adegan": "jam12", "gerak": "diam"}, 12: {"adegan": "lebar", "gerak": "guncang"},
           13: {"adegan": "bangkuradio", "gerak": "tajam", "potong": []}},
    puncak=[12, 13], penutup=tutup("bangkuradio", d=1.6, gerak="diam"), hapus_sfx=[("dentum", 12), ("riser", 12), ("dentum", 13), ("riser", 13)])

# ---------- M2-08 · 8/9 ---------- (Ratih tetap membuka: DNA "Ratih masuk <= 0,3 dtk")
RENCANA["2026-12-17_m2-08-siaran-tanpa-jeda"] = rencana(   # QC Dimas 14 Des: dua jawaban kanon (baris 11 & 13) dikembalikan
    U(0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17),
    sampul={"adegan": "radiodial", "teks": "TINGGAL|SATU *NAMA*", "kamera": {"y": -220, "z": .95}, "eks": {"merah": 1}},
    judul_awal="TINGGAL|SATU *NAMA*", label="101,3 • PENDENGAR TERAKHIR II • 8/9",
    baris={0: {"adegan": "radiodial", "gerak": "tajam", "eks": {"merah": 1}, "potong": [], "ancaman": "skala radio memerah, suara membacakan nama orang hilang"},
           1: {"adegan": "kentonganketuk", "gerak": "geser"}, 3: {"adegan": "bangkukosong", "gerak": "diam", "potong": []},
           6: {"adegan": "radiodial", "gerak": "tajam"}, 8: {"adegan": "radiodial", "gerak": "diam"},
           12: {"adegan": "radiodial", "gerak": "guncang", "eks": {"merah": 1}}, 14: {"adegan": "radiodial", "gerak": "guncang", "eks": {"merah": 1}},
           15: {"adegan": "radiogetar", "gerak": "tajam"}, 16: {"adegan": "jam", "gerak": "diam"}, 17: {"adegan": "telepon", "gerak": "tajam"}},
    puncak=[12, 14, 17], penutup=tutup("onairlampu"), hapus_sfx=[("dentum", 12), ("dentum", 14), ("riser", 14), ("dentum", 17)])

# ---------- M2-09 · 9/9 (tamat) ----------
RENCANA["2026-12-17_m2-09-pendengar-terakhir"] = rencana(
    U(0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19),
    sampul={"adegan": "jam14", "teks": "AKHIRNYA|*01.14*", "kamera": {"y": -260, "z": .95}},
    judul_awal="AKHIRNYA|*01.14*", label="101,3 • PENDENGAR TERAKHIR II • 9/9", cepat=1.05,
    baris={0: {"adegan": "jam14", "gerak": "tajam", "potong": [], "ancaman": "jarum jam studio yang macet di 01.13 mulai bergetar"},
           2: {"adegan": "radiodial", "potong": []}, 3: {"adegan": "onairlampu", "gerak": "diam", "potong": []}, 5: {"adegan": "lampustudio", "gerak": "tajam"},
           6: {"adegan": "radiodial", "gerak": "guncang", "eks": {"merah": 1}}, 8: {"adegan": "telepon"},
           11: {"adegan": "telapakkaca", "gerak": "diam"}, 12: {"adegan": "jam14", "gerak": "tajam"},
           15: {"adegan": "foto", "gerak": "geser"}, 17: {"adegan": "upikpulang", "hangat": True}, 18: {"adegan": "ratih", "hangat": True, "gerak": "tarik"}},
    puncak=[6], penutup=[{"adegan": "akhir", "durasi": 1.9, "tr": .3, "gerak": "tarik", "tegang": 0, "hangat": True}],
    hapus_sfx=[("dentum", 6), ("riser", 6)])

if __name__ == "__main__":
    for folder, P in RENCANA.items():
        (A / folder / "susun_ulang.json").write_text(json.dumps(P, ensure_ascii=False, indent=1))
        print("rencana:", folder, len(P["urutan"]), "baris")
