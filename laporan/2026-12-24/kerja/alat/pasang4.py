#!/usr/bin/env python3
"""pasang4.py <kode> <folder kerja> [--uji]: pindahkan versi 4 (gaya RUMAH NENEK, dialog) ke antrean, tulis review.md & status.json (menunggu_persetujuan)."""
import sys, json, shutil, pathlib, subprocess, re, hashlib, datetime
REPO = pathlib.Path("/home/claude/repo-kantor"); sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import paket4
kode, w = sys.argv[1], pathlib.Path(sys.argv[2]); d = paket4.D[kode]; a = REPO/"antrean"/d["folder"]
CATATAN = {
"K06": ["Gambar baru: Rara & Nenek berwajah jelas, kamar terang (dulu siluet gelap).", "Cerita baru dari benda yang sama: jari di kolong kasur bertambah satu tiap Rara potong kuku malam. Kemarin baru sembilan.", "Dialog cucu dan nenek menggantikan narator tunggal; kalimat terakhir membalik arti tangan yang digenggam Nenek."],
"K05": ["Gambar baru: Rara & Nenek berwajah jelas, kamar terang.", "Cerita baru: pesan \"jangan dijawab\" yang dituruti Nenek justru jebakan; Rara yang asli ada di dapur.", "Petunjuk jujur sejak detik pertama: bayangan di dinding bukan bayangan Rara."],
"K07": ["Gambar baru: siluet Kakek menyisir di balik kain cermin, wajah Nenek dan Rara jelas.", "Cerita baru: Kakek yang baru dimakamkan \"lagi dandan\", mau jemput orang.", "Sedih sekaligus seram; tanpa kekerasan."]}
paket4.main(kode, str(w))
def jalan(*c): return subprocess.run(c, capture_output=True, text=True, cwd=REPO).stdout
std, mul, mon = (jalan("python3", f"scripts/{s}.py", str(w)) for s in ("cek_standar", "cek_mulus", "cek_monetisasi"))
aud = pathlib.Path(str(w)+".aud.txt").read_text()
bk = [(int(m.group(3)), float(m.group(2))) for m in re.finditer(r"^\s*(\d+)\s+[\d.]+-\s*[\d.]+\s+([\d.]+)\s.*?(\d+)%", aud, re.M)]; mb = max([b for b, l in bk if l > 1.0] or [0])
sha = hashlib.sha256((w/"final.mp4").read_bytes()).hexdigest(); H = json.loads((w/"_kerja/linimasa_hasil.json").read_text()); ok = lambda t, k: "LULUS" if re.search(k, t) else "TIDAK LULUS"
hs = {"cek_standar": "LULUS" if re.search(r"^CEK RUMAH NENEK.*: LULUS \(", std, re.M) else "TIDAK LULUS", "cek_mulus": "TIDAK LULUS" if "TIDAK LULUS" in mul or not mul else "LULUS", "cek_monetisasi": ok(mon, r"HASIL MONETISASI: LULUS")}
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
(a/"review.md").write_text(f"""# Review Ken — {kode} "{d['judul']}" · versi 4, 24 Des 2026
Perintah Bos 24 Des 02.09–02.14 & 12.30: riset menyeluruh dulu, baru perbaiki konten. Bukti: `laporan/2026-12-24/riset-lengkap.md`.
**Cerita:** "{N['adegan'][0]['narasi']}" · dialog Rara–Nenek + Ratih · {H['durasi']:.1f} dtk · ucapan terakhir membalik arti.
**Yang berubah dari versi yang dulu disetujui:**
""" + "\n".join("- "+c for c in CATATAN[kode]) + f"""
**Gerbang:** cek_standar {hs['cek_standar']} · cek_mulus {hs['cek_mulus']} · cek_monetisasi {hs['cek_monetisasi']} · bidikan > 1 dtk paling beku {mb}% (batas 25%).
**Peringatan monetisasi:** {'; '.join(per) if per else 'tidak ada'}
**Bingkai dilihat Ken:** 5 bingkai per bidikan, semua bidikan. Audio diukur, tidak didengar manusia: Bos mendengarkan saat menyetujui.
**Ukuran 72 jam:** rata-rata ditonton ≥ 70% · detik 5→10 ≥ 80% · tetap menonton ≥ 57%.
""")
S = json.loads((a/"status.json").read_text()); now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="minutes")
S["versi_lama"] = S.get("versi_lama") or {"video_asset_id": S.get("video_asset_id"), "thumb_asset_id": S.get("thumb_asset_id"), "judul": S.get("judul"), "catatan": "versi 22-23 Des (disetujui Bos), diganti versi 4"}
S["versi_lama"]["catatan"] = "versi 22-23 Des (disetujui Bos), diganti versi 4"
S.update(tahap="menunggu_persetujuan", judul=d["judul"], versi=4, rencana_tayang=d["tayang"], playlist="rara-nenek", sha256=sha, masalah=None); S.pop("video_asset_id", None); S.pop("thumb_asset_id", None)
S["riwayat"] = [r for r in S["riwayat"] if "Versi 2 (0 kredit" not in r["teks"]] + [{"waktu": now, "siapa": "Ken & Kiki", "teks": f"Versi 4 (gaya RUMAH NENEK: gambar, naskah & suara baru); {H['durasi']:.1f} dtk; gerbang {hs}; SHA {sha[:12]}… → menunggu_persetujuan (persetujuan lama tidak berlaku)."}]
(a/"status.json").write_text(json.dumps(S, ensure_ascii=False, indent=2)); print("terpasang:", a.name)
