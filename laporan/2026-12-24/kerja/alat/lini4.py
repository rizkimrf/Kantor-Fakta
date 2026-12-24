#!/usr/bin/env python3
"""lini4.py: tulis naskah_suara.txt + linimasa.json K05-K07 versi 4 (RUMAH NENEK: Rara, Nenek, narator Ratih). 'kata' = urutan kata di baris (tanpa tag, mulai 0)."""
import json, pathlib, sys
A = pathlib.Path(__file__).resolve().parent.parent / "v4"
def P(kata, adegan, gerak="diam", **k): return {"kata": kata, "adegan": adegan, "gerak": gerak, "tr": 0, **k}
def B(adegan, gerak="diam", teg=.3, potong=(), **k): return {"adegan": adegan, "gerak": gerak, "tegang": teg, "tr": 0, "sub_y": 265, **({"potong": [{"sub_y": 265, **p} for p in potong]} if potong else {}), **k}
def umum(no, kota, teks, seed, sampul, akhir, jeda=.55, **k):
    return {"label": f"101,3 • KASUS {no:02d} • {kota}", "label_mulai": 12, "gaya_sub": "dna", "gaya_visual": "rumah", "hook_penuh": True, "nama_tamu": {"tamu_anak": "", "tamu_tua": ""},
            "cepat": 1.0, "jeda": .3, "jeda_napas_maks": .6, "maxrate": "2300k", "potong_tr": 0, "potong_gerak": "diam", "seed": seed,
            "sampul": {"gaya": "dna", "teks": teks, **sampul}, "penutup": [{"adegan": akhir, "durasi": 0, "jeda": jeda, "gerak": "diam", "tr": 0, "tegang": .5, "sub_y": 265}], **k}
def musik(b0, b1, k1, g=1.0, geser=.05, **k): return {"jenis": "kotakmusik", "baris": b0, "kata": "awal", "geser": -.05, "sampai": {"baris": b1, "kata": k1, "geser": geser}, "g": g, **k}
def sunyi(b, geser=-1.0, dur=.95, sisa=.1): return {"jenis": "jeda", "baris": b, "kata": "awal", "geser": geser, "dur": dur, "sisa": sisa}
N, L = {}, {}
N["k06"] = """TAMU ANAK: [worried] Nek, jangan potong kuku Rara malam-malam. [whispers] Nanti jarinya lengkap.
TAMU TUA: [curious] Jari siapa?
TAMU ANAK: [whispers] Yang di kolong kasur. Kemarin baru sembilan.
RATIH: [low voice] Nenek cuma tertawa. [slowly] Satu potong kuku... jatuh ke kolong.
RATIH: [low voice] Tengah malam, listrik mati. Nenek meraba kasur, mencari tangan Rara.
RATIH: [whispers] Ketemu. Kecil... dan dingin.
TAMU TUA: [gently] Sini, Nenek hitung jarinya, biar nggak takut. [slowly] Satu... dua... tiga...
TAMU TUA: [slowly] [softly] delapan... sembilan... sepuluh. [gently] Lengkap.
TAMU ANAK: [calling out] Nek? [innocently] Rara di sini. Lagi ambil lilin."""
L["k06"] = {**umum(6, "BANDUNG", "JARINYA|*BARU SEMBILAN*", 61, {"adegan": "r6_potong", "kamera": {"z": 1.0, "x": 0, "y": 0}, "terang": 1.0, "saturasi": 1.05, "kontras": 1.02, "dingin": 0, "vinyet": .1, "bayang": 1300, "y": 1240, "ukuran": 120}, "r6_akhir"),
 "baris": [
  B("r6_potong", "diam", .15, [P(6, "r6_bisik", p={"lirik": "k:8:-.1"})], jeda=.05, ancaman="empat jari pucat berkuku merah muda memegang tepi ranjang dari bawah, tepat di samping Nenek"),
  B("r6_tanya", "diam", .1),
  B("r6_bisik", "diam", .35, [P(2, "r6_kolong")], p={"lirik": 99}),
  B("r6_tawa", "diam", .25, [P(3, "r6_jatuh", p={"jatuh": "k:6:.3", "ambil": "k:8:.3"})]),
  B("r6_raba", "diam", .4, [P(7, "r6_raba", p={"padam": -1, "raba": -.6, "muncul": "k:8:.1", "z": 1.7, "cx": 760, "cy": 960})], p={"padam": "k:3:.1", "raba": "k:5:-.1", "muncul": 99}, jeda=.55),
  B("r6_temu", "diam", .5, jeda=.4),
  B("r6_wajah", "diam", .45, [P(7, "r6_jari", p={"mulai": 0, "j1": "k:7", "j2": "k:8", "j3": "k:9"})]),
  B("r6_jari", "diam", .6, [P(3, "r6_wajah")], p={"mulai": 7, "j1": "k:0", "j2": "k:1", "j3": "k:2"}, jeda=.12),
  B("r6_genggam", "diam", .7, [P(1, "r6_pintu"), P(4, "r6_akhir")], sisip=[{"adegan": "r6_genggam", "durasi": .95, "gerak": "diam", "tr": 0, "tegang": .6, "sub_y": 265}], lanjut=True, jeda=.12)],
 "sfx": [musik(0, 4, 3, 1.0, .12), {"jenis": "cetik", "baris": 0, "kata": "awal", "geser": .0}, {"jenis": "cetik", "baris": 0, "kata": "awal", "geser": 1.72, "g": .8}, {"jenis": "tik", "baris": 3, "kata": 6, "geser": .3},
         {"jenis": "lampu", "baris": 4, "kata": 3, "geser": .1, "g": .8}, {"jenis": "bisik", "baris": 4, "kata": 7, "dur": 1.6, "pan": .6}, {"jenis": "detak", "baris": 5, "kata": 0, "n": 4, "jarak": .8, "serang": .03, "g": .5},
         {"jenis": "detak", "baris": 7, "kata": 0, "n": 4, "jarak": .85, "serang": .03, "g": .6}, sunyi(8, -1.1, 1.05), {"jenis": "dentum", "baris": 8, "kata": 4, "geser": -.1, "lihat": 0, "g": .7}]}
N["k05"] = """TAMU ANAK: [serious] Nek, nanti malam kalau Rara manggil dari dapur, [whispers] jangan dijawab, ya.
TAMU TUA: [surprised] Lho, kenapa?
TAMU ANAK: [whispers] Soalnya itu bukan Rara.
RATIH: [low voice] Malamnya, Rara tidur di pelukan Nenek. [slowly] Lalu... ada yang memanggil dari dapur.
TAMU ANAK: [scared] [calling out] Nek... bukain pintunya. Gelap.
RATIH: [whispers] Suaranya persis Rara. Tapi Nenek diam... seperti pesannya.
TAMU ANAK: [crying] Nek... ini Rara...
RATIH: [low voice] Menjelang subuh, suara itu hilang. Nenek membuka pintu dapur.
RATIH: [slowly] Kosong. Di lantai ada tulisan, dari tepung. [whispers] Yang di kamar... bukan Rara.
TAMU ANAK: [sweetly] [softly] Nenek pintar. Nggak dijawab."""
L["k05"] = {**umum(5, "YOGYAKARTA", "SUARA RARA|*DARI DAPUR*", 53, {"adegan": "r5_akhir", "kamera": {"z": 1.0, "x": 0, "y": 0}, "terang": 1.0, "saturasi": 1.05, "kontras": 1.02, "dingin": 0, "vinyet": .1, "bayang": 1300, "y": 1240, "ukuran": 120}, "r5_akhir", .7),
 "baris": [
  B("r5_pesan", "diam", .15, [P(8, "r5_bukan", p={"senyum6": 99})], jeda=.05, p={"lirik": "k:7"}, ancaman="bayangan Rara di dinding tidak seperti Rara: rambut panjang terurai dan jari terlalu panjang di atas kepala Nenek"),
  B("r6_tanya", "diam", .1),
  B("r5_bukan", "diam", .35, p={"senyum6": "k:3:.2"}),
  B("r5_peluk", "diam", .3, [P(7, "r5_lorong")], p={"bangun": "k:6:.1"}, jeda=.45),
  B("r5_celah", "diam", .55, efek="jauh", jeda=.95),
  B("r5_diam", "diam", .6, p={"melek": "k:7:.2"}, jeda=.45),
  B("r5_celah", "diam", .65, p={"sudah": 1, "lepas": "k:2:.1"}, efek="jauh", jeda=.55),
  B("r5_celah", "diam", .3, [P(5, "r5_subuh", p={"buka5": "k:6:-.1"})], p={"sudah": 1, "lepas": -5, "basah": 1, "fajar": .15}, jeda=.7),
  B("r5_subuh", "diam", .45, [P(1, "r5_tepung", p={"baris2": "k:10:-.1"})], lanjut=True, jeda=.2),
  B("r5_tepung", "diam", .7, [P(1, "r5_akhir")], lanjut=True, jeda=1.0)],
 "sfx": [musik(0, 3, 6, 1.0, .1), {"jenis": "ketukan", "baris": 4, "kata": "awal", "geser": -.85, "n": 2, "serang": 14, "g": .45}, {"jenis": "bisik", "baris": 5, "kata": 5, "dur": 1.8, "pan": .5}, {"jenis": "detak", "baris": 5, "kata": 3, "n": 4, "jarak": .8, "serang": .03, "g": .55},
         {"jenis": "derit", "baris": 7, "kata": 6, "g": .6}, sunyi(9), {"jenis": "dentum", "baris": 9, "kata": 1, "geser": -.1, "lihat": 0, "g": .6}]}
N["k07"] = """TAMU ANAK: [whispers] Nek, kain cerminnya jangan dibuka. Kakek lagi dandan.
RATIH: [low voice] Nenek terdiam. [slowly] Kakek... baru dimakamkan tadi pagi.
TAMU TUA: [trembling] Kakek... mau ke mana, Nak?
TAMU ANAK: [innocently] Nggak tahu. Katanya mau jemput orang.
RATIH: [low voice] Malamnya, dari balik kain, ada suara sisir. [slowly] Pelan... rapi. Persis kebiasaan Kakek.
RATIH: [whispers] Nenek membuka kainnya sedikit. Kakek tidak ada.
RATIH: [slowly] Di cermin cuma ada Nenek. Tapi... memakai kebaya pengantinnya.
TAMU ANAK: [happy] [softly] Tuh, kan. Nenek juga sudah rapi."""
L["k07"] = {**umum(7, "MEDAN", "KAKEK LAGI|*DANDAN*", 67, {"adegan": "r7_kain", "kamera": {"z": 1.0, "x": 0, "y": 0}, "terang": 1.0, "saturasi": 1.05, "kontras": 1.02, "dingin": 0, "vinyet": .1, "bayang": 1300, "y": 1240, "ukuran": 130}, "r7_akhir", 1.1),
 "baris": [
  B("r7_kain", "diam", .15, [P(5, "r7_sisir", p={"lampu": 1})], jeda=.05, ancaman="di balik kain cermin ada bayangan orang berpeci sedang menyisir"),
  B("r7_diam", "diam", .3, [P(2, "r7_foto")]),
  B("r7_diam", "diam", .35, p={"gemetar": 1}, jeda=.45),
  B("r7_bahu", "diam", .2),
  B("r7_malam", "diam", .45, [P(7, "r7_sisir")], jeda=.5),
  B("r7_buka", "diam", .55, p={"sibak": "k:1:-.1"}),
  B("r7_pantul", "diam", .6, [P(5, "r7_pantul", p={"dekat": 1})]),
  B("r7_rapi", "diam", .35, [P(2, "r7_akhir")], jeda=.95)],
 "sfx": [musik(0, 1, 2, 1.0, -.1), {"jenis": "sisir", "baris": 0, "kata": 5, "n": 2, "jarak": .9, "g": .9}, {"jenis": "sisir", "baris": 4, "kata": 4, "n": 5, "jarak": 1.0, "g": 1.1}, {"jenis": "detak", "baris": 5, "kata": 0, "n": 4, "jarak": .85, "serang": .03, "g": .5},
         {"jenis": "derit", "baris": 5, "kata": 1, "g": .4}, sunyi(7, -.95, .9), {"jenis": "kotakmusik", "baris": 7, "kata": 2, "geser": -.1, "dur": 3.4, "g": .9, "pudar": .2}]}
if __name__ == "__main__":
    for k in L:
        (A / k).mkdir(parents=True, exist_ok=True); (A / k / "naskah_suara.txt").write_text(N[k] + "\n", encoding="utf-8")
        (A / k / "linimasa.json").write_text(json.dumps(L[k], ensure_ascii=False, indent=1), encoding="utf-8")
        s = A / k / "status.json"; 
        if not s.exists(): s.write_text(json.dumps({"tahap": "naskah", "playlist": "satu-kasus"}, ensure_ascii=False))
        import re; print(k, len(N[k]), "huruf,", len(re.sub(r"\[[^\]]*\]|^[A-Z ]+:", "", N[k], flags=re.M).split()), "kata")
