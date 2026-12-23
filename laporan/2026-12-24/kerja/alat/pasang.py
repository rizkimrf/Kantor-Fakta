#!/usr/bin/env python3
"""pasang.py <kode> <folder kerja> <folder antrean>: pindahkan versi 24 Des ke antrean, tulis review.md & status.json (menunggu_persetujuan)."""
import sys, json, shutil, pathlib, subprocess, re, hashlib, datetime
sys.path.insert(0,'/tmp/ev'); import paket
kode, w, a = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
CATATAN = {
"K04": ["Daster yang \"pindah\" dulu tidak terlihat pindah, lalu mundur lagi: sekarang satu jendela yang sama, jauh → dekat pintu → hilang.", "Lampu tetap menyala setelah \"mematikan lampu\": sekarang gelap, dan kepala terlihat sekejap (±0,6 dtk) di luar jendela.", "Mengunci pintu tidak terlihat (tangan seperti duri): sekarang ibu jari & telunjuk memutar kunci seperempat putaran.", "Daster menembus kusen, kepala bayi seperti irisan oranye, \"berlari\" tidak bergerak, wajah hantu seperti topeng: digambar ulang.", "Gambar mendadak terang di hening sebelum puncak: sekarang tetap gelap sampai wajahnya muncul."],
"K05": ["Sosok berjalan patah-patah dan empat bidikan membeku 33–63%: jalan mulus, semua tokoh bernapas & berkedip.", "Kaki di celah pintu terbaca roda dan meluncur: sekarang dua telapak kurus, satu langkah lalu satu langkah.", "Tangan hantu terbaca tangan robot: satu bentuk menyatu, kulit pucat, kuku panjang.", "Mulut Ibu terbuka sebelum kata \"menjawab\", kursi bergeser sebelum disebut: disamakan dengan kata-katanya.", "Urutan: reaksi Bayu dulu, baru pesan Nenek; pintu yang sudah terbuka tetap terbuka."],
"K06": ["Pembuka dulu cuma kuku jatuh: sekarang tangan pucat menaruhnya di bantal, pergi ke samping, baru mata Sari terbuka (rahasia \"di atasnya\" tidak bocor).", "Tangan hantu terbaca tangan robot, sosok di langit-langit tidak punya kuku: digambar ulang, dua tangan berkuku panjang di kiri-kanan kepala Sari.", "Wajah terbalik seperti topeng: wajah manusia berleher yang jatuh, melirik, lalu tersenyum.", "Jumlah kuku meloncat 6 → 5 → 10: sekarang satu susunan yang hanya bertambah (1, 2, 3, 5, 10, lalu yang hitam).", "Sari \"menghitung\" dengan mata terpejam: sekarang ia melipat jarinya satu-satu."],
"K07": ["Tangan Tia belum terangkat di bingkai pertama dan pantulannya wajah boneka berponi gergaji: tangan melambai jelas, pantulan berwajah manusia.", "Kain menutup cermin sendiri: sekarang Tia yang melemparnya dengan dua tangan.", "Kain \"putih\" tampil cokelat dan cerminnya melayang: putih, berdiri di lantai, dan satu di antaranya bergerak sendiri.", "Hantu puncak dulu topeng putih, lalu kepala tanpa badan: sekarang Tia yang lain, utuh, dengan senyum terlalu lebar dan jari di bahu.", "Mulut Tia lubang hitam dan telapaknya terbalik: digambar ulang. \"Tia dilarang mendekat\" dibuang supaya ceritanya tidak berhenti."],
}
paket.main(kode, str(w))
def jalan(*c): return subprocess.run(c, capture_output=True, text=True, cwd="/home/claude/repo-kantor").stdout
std, mul, mon = jalan("python3","scripts/cek_standar.py",str(w)), jalan("python3","scripts/cek_mulus.py",str(w)), jalan("python3","scripts/cek_monetisasi.py",str(w))
aud = pathlib.Path(str(w)+".aud.txt").read_text()
bk = [(int(m.group(3)), float(m.group(2))) for m in re.finditer(r"^\s*(\d+)\s+[\d.]+-\s*[\d.]+\s+([\d.]+)\s.*?(\d+)%", aud, re.M)]
mb = max(b for b, l in bk if l > 1.0); sha = hashlib.sha256((w/"final.mp4").read_bytes()).hexdigest()
H = json.loads((w/"_kerja/linimasa_hasil.json").read_text()); d = paket.D[kode]
ok = lambda t, k: "LULUS" if re.search(k, t) else "TIDAK LULUS"
hs = {"cek_standar": ok(std, r"HASIL: LULUS"), "cek_mulus": ok(mul, r"LULUS kemulusan\. ") if "TIDAK LULUS" not in mul else "TIDAK LULUS", "cek_monetisasi": ok(mon, r"HASIL MONETISASI: LULUS")}
print(kode, hs, "beku maks", mb, "sha", sha[:12]); 
if "--uji" in sys.argv: print(std if hs["cek_standar"]!="LULUS" else "", mul if hs["cek_mulus"]!="LULUS" else "", mon if hs["cek_monetisasi"]!="LULUS" else "", [l for l in mon.splitlines() if l.startswith("PERINGATAN")]); sys.exit()
for n in ("linimasa.json","naskah.json","naskah_suara.txt","susun_ulang.json","seo.md","unggah.json","paket_unggah.md","thumbnail.png","final.mp4"): shutil.copy2(w/n, a/n)
for n in ("narasi.mp3","waktu_kata.json"): shutil.copy2(w/"audio"/n, a/"audio"/n)
(a/"_kerja").mkdir(exist_ok=True); shutil.copy2(w/"_kerja/linimasa_hasil.json", a/"_kerja/linimasa_hasil.json")
for n in ("pratinjau_3dtk.mp3","pratinjau_bingkai0.jpg"): (a/n).unlink(missing_ok=True)
per = [l.split(None,1)[1] for l in mon.splitlines() if l.startswith("PERINGATAN")]
(a/"review.md").write_text(f"""# Review Ken — {kode} "{json.loads((a/'naskah.json').read_text())['kasus']['judul']}" · versi 2, 24 Des 2026
Perintah Bos 00.08–00.10: perbaiki tanpa kredit ElevenLabs, periksa gambar patah/salah gerak/tidak cocok. **0 kredit**: suara asli dipotong & disusun ulang.
**Cerita:** kalimat 1 = "{json.loads((a/'naskah.json').read_text())['adegan'][0]['narasi']}" (kejadian, detik 0) · perkenalan {'paling cepat detik ' + str(json.loads((a/'naskah.json').read_text())['kasus'].get('latar_detik')) if json.loads((a/'naskah.json').read_text())['kasus'].get('latar_detik') else 'tidak ada'} · tanpa pertanyaan penutup · gambar akhir menyambung ke gambar pertama · {H['durasi']:.1f} dtk.
**Yang salah di versi lama → sekarang:**
""" + "\n".join("- "+c for c in CATATAN[kode]) + f"""
**Gerbang:** cek_standar {hs['cek_standar']} · cek_mulus {hs['cek_mulus']} · cek_monetisasi {hs['cek_monetisasi']} · bidikan > 1 dtk paling beku {mb}% (batas 25%).
**Peringatan monetisasi:** {'; '.join(per) if per else 'tidak ada'}
**Bingkai dilihat Ken:** 5 bingkai per bidikan, semua bidikan (`scripts/audit_gerak.py`). Audio diukur, tidak didengar manusia: Bos mendengarkan saat menyetujui.
**Ukuran 48–72 jam:** tetap menonton ≥ 65% · detik 5→10 bertahan ≥ 80% · rata-rata ditonton ≥ 70% · dibagikan ≥ 5/1.000 views.
""")
S = json.loads((a/"status.json").read_text()); now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="minutes")
S["versi_lama"] = S.get("versi_lama") or {"video_asset_id": S.get("video_asset_id"), "thumb_asset_id": S.get("thumb_asset_id"), "judul": S.get("judul"), "catatan": "versi 22-23 Des (disetujui Bos), diganti versi 2"}
S.update(tahap="menunggu_persetujuan", judul=d["judul"], versi=2, sha256=sha, masalah=None); S.pop("video_asset_id",None); S.pop("thumb_asset_id",None)
if kode == "K04":   # Bos menandai versi lama terunggah (Kantor Visual, 23 Des 18.41 WITA)
    for pl, wk in (("facebook","2026-12-23T18:41:00+08:00"),("instagram","2026-12-23T18:41:02+08:00")): S["terbit"][pl] = {"id": "manual", "waktu": wk, "versi_lama": True, "catatan": "versi lama; ditandai Bos di Kantor Visual. Jangan unggah cerita yang sama dua kali: ganti bila masih terjadwal, biarkan bila sudah tayang"}
    if not any("versi lama ditandai terunggah" in r["teks"] for r in S["riwayat"]): S["riwayat"].append({"waktu": "2026-12-23T18:41+08:00", "siapa": "Bos", "teks": "versi lama ditandai terunggah di Facebook & Instagram (Kantor Visual)."})
S["riwayat"].append({"waktu": now, "siapa": "Ken & Kiki", "teks": f"Versi 2 (0 kredit ElevenLabs): susun ulang + gambar diperbaiki; {H['durasi']:.1f} dtk; gerbang {hs}; SHA {sha[:12]}… → menunggu_persetujuan (persetujuan lama tidak berlaku)."})
(a/"status.json").write_text(json.dumps(S, ensure_ascii=False, indent=2))
