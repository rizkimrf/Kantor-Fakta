#!/usr/bin/env python3
"""pasang3.py <kode> <folder kerja> [--uji]: pindahkan versi 3 (suara baru, sudut "kamu") ke antrean, tulis review.md & status.json (menunggu_persetujuan)."""
import sys, json, shutil, pathlib, subprocess, re, hashlib, datetime
REPO = pathlib.Path("/home/claude/repo-kantor"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import paket3
kode, w = sys.argv[1], pathlib.Path(sys.argv[2]); d = paket3.D[kode]; a = REPO/"antrean"/d["folder"]
CATATAN = {
"K05": ["Pembuka lama \"Jangan jawab kalau Ibu memanggilmu…\" → \"Ibu memanggilmu dari dapur. Padahal Ibu… tidur di sebelahmu.\"", "Tanpa nama tokoh dan tanpa kalimat perkenalan; aturan Nenek jadi kunci puncak: yang menjawab bukan kamu, tapi Ibu.", "Rasa aman palsu: \"Kamu kira… dia sudah pergi\", kakinya masih di celah pintu."],
"K04": ["Pembuka lama \"Jangan jemur baju sampai malam…\" → \"Kamu lupa angkat jemuran. Hujan dari sore, tapi daster Ibu… hangat.\"", "Tokoh ibu muda diganti kakak yang lupa tugas rumah (46% penonton horor kita 13–17 tahun).", "Makhluknya diperlihatkan, tidak dijelaskan dan tidak disebut namanya; adik hanya tidur dan digendong."],
"K06": ["Pembuka lama \"Jangan potong kuku malam hari…\" → \"Kuku yang tadi kamu buang… jatuh di bantalmu.\"", "Hitungan 1, 2, 5, 10, lalu satu yang bukan milikmu; arah jatuhnya baru disadari di akhir."],
"K07": ["Pembuka lama \"Jangan buka kain cermin…\" → \"Kamu melambaikan tangan ke cermin. Pantulanmu… diam saja.\"", "Waktu berurutan; meninggalnya Nenek jadi alasan menangis, bukan perkenalan. Kain dibuka lagi karena berhenti bergerak.", "Gambar akhir menyambung ke awal dengan arti terbalik."]}
paket3.main(kode, str(w))
def jalan(*c): return subprocess.run(c, capture_output=True, text=True, cwd=REPO).stdout
std, mul, mon = (jalan("python3", f"scripts/{s}.py", str(w)) for s in ("cek_standar", "cek_mulus", "cek_monetisasi"))
aud = pathlib.Path(str(w)+".aud.txt").read_text()
bk = [(int(m.group(3)), float(m.group(2))) for m in re.finditer(r"^\s*(\d+)\s+[\d.]+-\s*[\d.]+\s+([\d.]+)\s.*?(\d+)%", aud, re.M)]; mb = max([b for b, l in bk if l > 1.0] or [0])
sha = hashlib.sha256((w/"final.mp4").read_bytes()).hexdigest(); H = json.loads((w/"_kerja/linimasa_hasil.json").read_text()); ok = lambda t, k: "LULUS" if re.search(k, t) else "TIDAK LULUS"
hs = {"cek_standar": ok(std, r"HASIL: LULUS"), "cek_mulus": "TIDAK LULUS" if "TIDAK LULUS" in mul or not mul else "LULUS", "cek_monetisasi": ok(mon, r"HASIL MONETISASI: LULUS")}
print(kode, hs, f"{H['durasi']:.1f} dtk", "beku maks", mb, "sha", sha[:12])
for t, k in ((std, "cek_standar"), (mul, "cek_mulus"), (mon, "cek_monetisasi")):
    if hs[k] != "LULUS": print("\n".join(l for l in t.splitlines() if "LULUS " not in l[:7]))
if "--uji" in sys.argv: sys.exit()
assert all(v == "LULUS" for v in hs.values()), "gerbang belum lulus"
for n in ("linimasa.json", "naskah.json", "naskah_suara.txt", "seo.md", "unggah.json", "paket_unggah.md", "aset_manifest.md", "thumbnail.png", "final.mp4"): shutil.copy2(w/n, a/n)
for n in ("narasi.mp3", "waktu_kata.json"): shutil.copy2(w/"audio"/n, a/"audio"/n)
(a/"_kerja").mkdir(exist_ok=True); shutil.copy2(w/"_kerja/linimasa_hasil.json", a/"_kerja/linimasa_hasil.json")
for n in ("susun_ulang.json", "qc.md", "pratinjau_3dtk.mp3", "pratinjau_bingkai0.jpg"): (a/n).unlink(missing_ok=True)
per = [l.split(None, 1)[1] for l in mon.splitlines() if l.startswith("PERINGATAN")]; N = json.loads((a/"naskah.json").read_text())
(a/"review.md").write_text(f"""# Review Ken — {kode} "{d['judul']}" · versi 3, 24 Des 2026
Perintah Bos 02.09–02.14: akar masalah dulu, naskah diperkuat, suara baru diizinkan. Bukti: `laporan/2026-12-24/akar-masalah-youtube.md`.
**Cerita:** "{N['adegan'][0]['narasi']}" · sudut "kamu" · tanpa perkenalan · {H['durasi']:.1f} dtk · kalimat akhir menyambung ke awal.
**Yang berubah dari versi yang dulu disetujui:**
""" + "\n".join("- "+c for c in CATATAN[kode]) + f"""
**Gerbang:** cek_standar {hs['cek_standar']} · cek_mulus {hs['cek_mulus']} · cek_monetisasi {hs['cek_monetisasi']} · bidikan > 1 dtk paling beku {mb}% (batas 25%).
**Peringatan monetisasi:** {'; '.join(per) if per else 'tidak ada'}
**Bingkai dilihat Ken:** 5 bingkai per bidikan, semua bidikan. Audio diukur, tidak didengar manusia: Bos mendengarkan saat menyetujui.
**Ukuran 72 jam:** rata-rata ditonton ≥ 70% · detik 5→10 ≥ 80% · tetap menonton ≥ 57%.
""")
S = json.loads((a/"status.json").read_text()); now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="minutes")
S["versi_lama"] = S.get("versi_lama") or {"video_asset_id": S.get("video_asset_id"), "thumb_asset_id": S.get("thumb_asset_id"), "judul": S.get("judul"), "catatan": "versi 22-23 Des (disetujui Bos), diganti versi 3"}
S["versi_lama"]["catatan"] = "versi 22-23 Des (disetujui Bos), diganti versi 3"
S.update(tahap="menunggu_persetujuan", judul=d["judul"], versi=3, sha256=sha, masalah=None); S.pop("video_asset_id", None); S.pop("thumb_asset_id", None)
if kode == "K04":   # Bos menandai versi lama terunggah (Kantor Visual, 23 Des 18.41 WITA)
    for pl, wk in (("facebook", "2026-12-23T18:41:00+08:00"), ("instagram", "2026-12-23T18:41:02+08:00")): S.setdefault("terbit", {})[pl] = {"id": "manual", "waktu": wk, "versi_lama": True, "catatan": "versi lama; ditandai Bos di Kantor Visual. Ganti bila masih terjadwal, biarkan bila sudah tayang"}
    if not any("versi lama ditandai terunggah" in r["teks"] for r in S["riwayat"]): S["riwayat"].append({"waktu": "2026-12-23T18:41+08:00", "siapa": "Bos", "teks": "versi lama ditandai terunggah di Facebook & Instagram (Kantor Visual)."})
S["riwayat"] = [r for r in S["riwayat"] if "Versi 2 (0 kredit" not in r["teks"]] + [{"waktu": now, "siapa": "Ken & Kiki", "teks": f"Versi 3 (naskah & suara baru, sudut \"kamu\"); {H['durasi']:.1f} dtk; gerbang {hs}; SHA {sha[:12]}… → menunggu_persetujuan (persetujuan lama tidak berlaku)."}]
(a/"status.json").write_text(json.dumps(S, ensure_ascii=False, indent=2)); print("terpasang:", a.name)
