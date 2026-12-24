#!/usr/bin/env python3
"""lini3.py: tulis linimasa.json K04-K07 versi 3 (sudut "aku"). Angka 'kata' = urutan kata di baris naskah_suara.txt (tanpa tag)."""
import json, pathlib
A = pathlib.Path(__file__).resolve().parent.parent / "v3"
def P(kata, adegan, gerak="diam", **k): return {"kata": kata, "adegan": adegan, "gerak": gerak, "tr": 0, **k}
def B(adegan, gerak="diam", teg=.4, potong=(), **k): return {"adegan": adegan, "gerak": gerak, "tegang": teg, "tr": 0, **({"potong": list(potong)} if potong else {}), **k}
def umum(no, kota, teks, seed, sampul, akhir, **k):
    return {"label": f"101,3 • KASUS {no:02d} • {kota}", "judul_awal": {"teks": teks, "sampai": 3, "y": 205}, "label_mulai": 12, "gaya_sub": "dna", "gaya_visual": "noir", "hook_penuh": True,
            "cepat": 1.05, "jeda": .3, "jeda_napas_maks": .5, "maxrate": "1900k", "potong_tr": 0, "potong_gerak": "diam", "seed": seed,
            "sampul": {"gaya": "dna", "teks": teks, **sampul}, "penutup": [{"adegan": akhir, "durasi": 0, "jeda": .45, "gerak": "diam", "tr": 0, "tegang": .35}], **k}
def puncak(b, g=1.0, kedua=None):
    s = [{"jenis": "dentum", "baris": b, "kata": "awal", "geser": -.05, "lihat": 0, "g": g}, {"jenis": "jeda", "baris": b, "kata": "awal", "geser": -1.1, "dur": 1.0, "sisa": .12}]
    if kedua: s.append({"jenis": "dentum", "baris": b, "kata": kedua[0], "geser": kedua[1], "lihat": 0, "g": .85})
    return s
L = {}
L["k05"] = {**umum(5, "YOGYAKARTA", "IBU TIDUR|*DI SEBELAHMU*", 53, {"adegan": "k05b_tekuk", "kamera": {"z": 1.1, "x": 0, "y": 0}, "sorot": [600, 760, 300, .2], "terang": 1.6, "y": 1050, "kontras": 1.1, "vinyet": 0}, "k05c_jawab"),
 "baris": [
  B("k05b_panggil", "dorong", .35, [P(4, "k05_ibu", "tajam", sub_y=200), P(6, "k05b_tidur", sub_y=200)], jeda=.05, p={"tekuk": .45}, ancaman="di ambang dapur berdiri sosok seperti Ibu; lehernya menekuk terlalu jauh dan matanya terbuka"),
  B("k05_bayu", "dorong", .4, [P(6, "k05b_dinding", sub_y=260)], sub_y=200),
  B("k05_tutup", "dorong", .5, [P(3, "k05b_mata", sub_y=260)], sub_y=200),
  B("k05_kursi", "diam", .6, p={"mulai": .02}, potong=[P(1, "k05b_langkah", p={"lompat": .9}), P(3, "k05b_kaki", sub_y=265)]),
  B("k05b_kaki", "diam", .7, [P(1, "k05d_lega", "dorong", sub_y=200), P(4, "k05b_kaki", p={"tiba": 3, "cengkeram": .45}, sub_y=265)], lanjut=True, sub_y=265, jeda=.6),
  B("k05_pintu", "dorong", .7, [P(3, "k05_sendiri", "tajam", sub_y=200), P(7, "k05b_dengar", sub_y=265)]),
  B("k05b_menjawab", "diam", .8, p={"bicara": "k:5", "lama": .9}, sub_y=265),
  B("k05b_sepi", "dorong", .85, sub_y=200),
  B("k05b_buka", "diam", 1.0, [P(1, "k05b_tunduk", sub_y=265)], jeda=.9),
  B("k05c_kosong", "dorong", .3, sub_y=265, jeda=1.1),
  B("k05_bayu", "diam", .35, [P(3, "k05b_panggil", p={"tekuk": 1.6})], sub_y=200),
  B("k05c_jawab", "diam", .4, p={"jawab": "k:4:.05"}, sub_y=200, jeda=.5)],
 "sfx": [{"jenis": "detak", "baris": 2, "kata": 5, "n": 3, "jarak": .62, "serang": .03, "g": .8}, {"jenis": "derit", "baris": 3, "kata": 0, "g": .6}, {"jenis": "detak", "baris": 3, "kata": 1, "n": 4, "jarak": .5, "serang": .03},
         {"jenis": "bisik", "baris": 5, "kata": "awal", "dur": 1.6, "pan": .6}, {"jenis": "bisik", "baris": 5, "kata": 7, "dur": 1.0, "pan": .5}, *puncak(8, 1.0, (1, .5)), {"jenis": "bisik", "baris": 10, "kata": 3, "dur": 1.8, "pan": .6}]}
L["k04"] = {**umum(4, "BANJARMASIN", "DASTER IBU|*MASIH HANGAT*", 41, {"adegan": "k04c_hujan", "kamera": {"z": 1.12, "x": 0, "y": 0}, "sorot": [540, 800, 330, .2], "terang": 1.5, "y": 1240, "kontras": 1.12, "vinyet": 0}, "k04c_hujan", latar={"hujan": -25, "jangkrik": None, "kodok": None, "ronda": None}),
 "baris": [
  B("k04c_hujan", "dorong", .3, jeda=.05, sub_y=120, p={"tangan": "k:8:-.15"}, ancaman="daster di jemuran mengembang seperti ada isinya, uap hangat keluar dari kerahnya di tengah hujan malam"),
  B("k04c_hangat", "diam", .4, sub_y=200),
  B("k04c_rambut", "diam", .5, sub_y=200),
  B("k04c_bedak", "dorong", .55, sub_y=150),
  B("k04b_bayi", "diam", .6, sub_y=265),
  B("k04b_lari", "tajam", .7, [P(2, "k04_lorong", "dorong")]),
  B("k04c_buka", "dorong", .7, [P(3, "k04c_tidur", sub_y=265)]),
  B("k04c_jepit", "geser", .8),
  B("k04b_wajah", "diam", 1.0, [P(1, "k04c_gendong", "dorong", sub_y=265)], jeda=.95, p={"padam": 99}, sub_y=265),
  B("k04_naik", "diam", .7, [P(4, "k04_kaki"), P(7, "k04c_kepala", "dorong")], jeda=.7, sub_y=265),
  B("k04c_angkat", "geser", .2, p={"tarik": "k:4"}, potong=[P(8, "k04c_hujan", "dorong", p={"tangan": 99}, sub_y=120)], jeda=.6)],
 "sfx": [{"jenis": "lagu", "baris": 5, "kata": 4, "dur": 3.2, "g": .8, "pan": .4}, {"jenis": "derit", "baris": 6, "kata": 0, "g": .6}, {"jenis": "bisik", "baris": 7, "kata": 3, "dur": 1.2, "pan": -.6}, *puncak(8, .9), {"jenis": "bisik", "baris": 9, "kata": 4, "dur": 2.0, "pan": .5}]}
L["k06"] = {**umum(6, "BANDUNG", "KUKUNYA|*BALIK LAGI*", 61, {"adegan": "k06b_sampul", "kamera": {"z": 1.0, "x": 0, "y": 0}, "sorot": [380, 760, 330, .25], "terang": 1.6, "y": 1240, "kontras": 1.2, "vinyet": 0, "ukuran": 126}, "k06_gantian"),
 "baris": [
  B("k06c_jatuh", "dorong", .3, jeda=.05, p={"jatuh": "k:5:.2"}, sub_y=265, ancaman="potongan kuku jatuh pelan dari atas ke bantal di samping wajah yang tidur; di tepi atas ada ujung rambut panjang"),
  B("k06_buanglagi", "diam", .35, [P(3, "k06c_dua", p={"jatuh": "k:6:.05"})]),
  B("k06c_jendela", "tajam", .4, [P(4, "k06_jajar", "diam"), P(10, "k06b_susun", "diam")], sub_y=265),
  B("k06_lampu", "dorong", .5, [P(3, "k06c_tik", geser=-.3, p={"tik": ["k:3", "k:4", "k:5"]}, sub_y=265)]),
  B("k06_sepuluh", "diam", .55, [P(3, "k06b_hitung", sub_y=265)], sub_y=200),
  B("k06_hitam", "diam", .65, [P(4, "k06_hitamdekat", "dorong")], sub_y=265),
  B("k06_bukan", "dorong", .7, [P(3, "k06_intip"), P(9, "k06_kosong")]),
  B("k06c_sadar", "dorong", .7, [P(3, "k06c_jatuh", p={"jatuh": "k:6:.1"}, sub_y=265), P(7, "k06c_sadar", "tajam", p={"atas": .3}, sub_y=200)], p={"atas": 99}, sub_y=200),
  B("k06b_wajah", "diam", 1.0, jeda=.95, sub_y=265),
  B("k06b_langit", "dorong", .9, [P(1, "k06_gantian", "tajam", sub_y=265)], jeda=.5, sub_y=265)],
 "sfx": [{"jenis": "jarum", "baris": 0, "kata": 5, "geser": .2, "dur": 1, "g": .9}, {"jenis": "jarum", "baris": 1, "kata": 6, "geser": .05, "dur": 1, "g": .8}, {"jenis": "jarum", "baris": 2, "kata": 7, "dur": 1, "g": .8},
         *[{"jenis": "jarum", "baris": 3, "kata": q, "dur": 1, "g": 1.1} for q in (3, 4, 5)], {"jenis": "menit", "baris": 5, "kata": 0, "geser": .25, "g": .8}, {"jenis": "derit", "baris": 6, "kata": 3, "g": .5}, {"jenis": "bisik", "baris": 7, "kata": 3, "dur": 1.6, "pan": -.6}, *puncak(8, .85), {"jenis": "bisik", "baris": 9, "kata": 0, "dur": 1.6, "pan": .5}]}
L["k07"] = {**umum(7, "MEDAN", "PANTULANMU|*DIAM SAJA*", 67, {"adegan": "k07b_sampul", "kamera": {"z": 1.0, "x": 0, "y": -60}, "sorot": [560, 820, 420, .25], "terang": 2.05, "y": 1262, "kontras": 1.24, "vinyet": 0, "ukuran": 130}, "k07b_tukar"),
 "baris": [
  B("k07b_lambai", "geser", .3, [P(5, "k07b_pantul", "dorong")], jeda=.05, sub_y=265, ancaman="tangan melambai ke cermin tua; pantulannya diam dan menatap keluar"),
  B("k07b_mundur", "tajam", .45, [P(2, "k07b_maju")]),
  B("k07_kamar", "geser", .5, [P(3, "k07_nangis", "dorong"), P(6, "k07b_senyum", sub_y=265)]),
  B("k07_tutupan", "geser", .4, [P(5, "k07b_kaca", "tajam", sub_y=200)]),
  B("k07_tutup", "diam", .6, [P(3, "k07_kain", "dorong", p={"henti": "k:10:-.1"}, sub_y=200)], sub_y=200, jeda=.7),
  B("k07_sibak", "diam", .75, [P(3, "k07_kosong"), P(5, "k07_kosong2")]),
  B("k07b_wajah", "diam", 1.0, [P(2, "k07b_belakang", sub_y=265)], jeda=.95, sub_y=265),
  B("k07b_jari", "dorong", .8, [P(3, "k07_lantai")], jeda=.5, sub_y=265),
  B("k07b_tukar", "dorong", .5, jeda=.5, sub_y=200)],
 "sfx": [{"jenis": "detak", "baris": 1, "kata": 2, "n": 3, "jarak": .5, "serang": .03}, {"jenis": "sapu", "baris": 4, "kata": 1, "n": 1, "pjg": .7, "g": 1.2}, {"jenis": "bisik", "baris": 4, "kata": 5, "dur": 1.8, "pan": -.5}, {"jenis": "sapu", "baris": 5, "kata": 0, "n": 1, "pjg": .8, "g": .9},
         *puncak(6, .85), {"jenis": "bisik", "baris": 7, "kata": 0, "dur": 1.6, "pan": .6}, {"jenis": "sapu", "baris": 7, "kata": 3, "n": 1, "pjg": .6, "g": .7}]}
if __name__ == "__main__":
    import re
    for k, d in L.items():
        n = [re.sub(r"\[[^\]]*\]\s*", "", b).split() for b in (A / k / "naskah_suara.txt").read_text().splitlines() if b.strip()]
        assert len(n) == len(d["baris"]), (k, len(n), len(d["baris"]))
        for i, (w, b) in enumerate(zip(n, d["baris"])):
            for p in b.get("potong", []): assert p["kata"] < len(w), (k, i, p, w)
        for E in d["sfx"]: assert E["kata"] == "awal" or E["kata"] < len(n[E["baris"]]), (k, E)
        (A / k / "linimasa.json").write_text(json.dumps(d, ensure_ascii=False, indent=1)); print(k, "ok", len(n), "baris;", " / ".join(" ".join(w[:3]) for w in n)[:150])
