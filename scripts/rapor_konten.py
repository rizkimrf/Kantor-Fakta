"""Rapor Konten (Bos 29 Nov 2026): rangkum metrik semua video jadi satu tabel + nilai dibanding median channel.
Pemakaian: python scripts/rapor_konten.py      -> data/rapor.json (dibaca sesi 18.17 lalu ditulis ke Kantor Visual `kantor/rapor`)
Sumber: data/snapshot_youtube.csv (utama), data/snapshot_tiktok.csv, data/snapshot_instagram.csv, data/snapshot_facebook.csv (baris terbaru per video).
Hanya angka asli; yang belum ada = None. Video diiklankan dikeluarkan dari median & diberi tanda."""
import csv, datetime, json, statistics
from pathlib import Path
from _umum import berkas_status, id_konten

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def angka(x):
    try:
        return float(x) if x not in ("", None) else None
    except ValueError:
        return None


def terbaru(nama):
    f = DATA / nama
    if not f.exists():
        return {}
    hasil = {}
    for r in csv.DictReader(open(f, encoding="utf-8")):
        cid = r.get("content_id")
        if cid and (cid not in hasil or r["diambil_utc"] >= hasil[cid]["diambil_utc"]):
            hasil[cid] = r
    return hasil


def per_seribu(a, views):
    return round(a / views * 1000, 1) if a is not None and views else None


yt, tt, ig, fb = terbaru("snapshot_youtube.csv"), terbaru("snapshot_tiktok.csv"), terbaru("snapshot_instagram.csv"), terbaru("snapshot_facebook.csv")
FOLDER = {id_konten(s.parent): s.parent for s in berkas_status()}
video = []
for cid in sorted(set(yt) | set(tt) | set(ig) | set(fb)):
    folder = FOLDER.get(cid, ROOT / "antrean" / cid)
    s = json.loads((folder / "status.json").read_text(encoding="utf-8")) if (folder / "status.json").exists() else {}
    judul = s.get("judul") or ""
    if not judul and (folder / "unggah.json").exists():
        judul = json.loads((folder / "unggah.json").read_text(encoding="utf-8")).get("youtube", {}).get("judul", "")
    y, t, i, f = yt.get(cid, {}), tt.get(cid, {}), ig.get(cid, {}), fb.get(cid, {})
    yv = angka(y.get("views"))
    tv = angka(t.get("views"))
    video.append({
        "content_id": cid, "judul": judul or cid, "format": y.get("format") or t.get("format") or "",
        "umur_jam": angka(y.get("umur_jam") or t.get("umur_jam")), "diiklankan": bool(s.get("diiklankan")), "diiklankan_tiktok": bool(s.get("diiklankan_tiktok")),
        "yt": {"views": yv, "persen_ditonton": angka(y.get("persen_ditonton")), "rata_dtk": angka(y.get("rata_durasi_dtk")),
               "subs_per_1000": per_seribu(angka(y.get("subscriber_didapat")), yv), "share_per_1000": per_seribu(angka(y.get("share")), yv),
               "komentar": angka(y.get("komentar"))},
        "tiktok": {"views": tv, "share_per_1000": per_seribu(angka(t.get("share")), tv), "simpan_per_1000": per_seribu(angka(t.get("simpan")), tv)},
        "instagram": {"views": angka(i.get("views")), "simpan": angka(i.get("simpan")), "share": angka(i.get("share")), "rata_dtk": angka(i.get("rata_tonton_dtk"))},
        "facebook": {"views": angka(f.get("views")), "share": angka(f.get("share")), "rata_dtk": angka(f.get("rata_tonton_dtk"))},
    })


def median(kunci, sub="yt"):
    xs = [v[sub][kunci] for v in video if v[sub][kunci] is not None and not v["diiklankan"] and not (sub == "tiktok" and v["diiklankan_tiktok"]) and (v["umur_jam"] or 0) >= 24]
    return round(statistics.median(xs), 1) if xs else None


med = {"persen_ditonton": median("persen_ditonton"), "subs_per_1000": median("subs_per_1000"), "views": median("views"),
       "tiktok_views": median("views", "tiktok"), "instagram_views": median("views", "instagram"), "facebook_views": median("views", "facebook"), "tiktok_share_per_1000": median("share_per_1000", "tiktok")}

for v in video:
    if (v["umur_jam"] or 0) < 24:
        v["nilai"], v["alasan"] = "baru", "belum 24 jam - belum dinilai"
        continue
    bagian, alasan = [], []
    for kunci, bobot, label in [("persen_ditonton", 0.6, "% ditonton"), ("subs_per_1000", 0.4, "subscriber/1.000")]:
        x, m = v["yt"][kunci], med[kunci]
        if x is not None and m:
            bagian.append((x / m, bobot)); alasan.append(f"{label} {x} vs median {m}")
    if not bagian:
        v["nilai"], v["alasan"] = "belum ada data", "angka retensi YouTube belum masuk"
        continue
    skor = sum(r * b for r, b in bagian) / sum(b for _, b in bagian)
    v["skor"] = round(skor, 2)
    v["nilai"] = "juara" if skor >= 1.2 else "rata-rata" if skor >= 0.9 else "lemah"
    v["alasan"] = "; ".join(alasan) + (" · DIIKLANKAN (tidak dibandingkan)" if v["diiklankan"] else "")

urut = sorted(video, key=lambda v: (v.get("skor") is None, -(v.get("skor") or 0)))
keluar = {"diperbarui": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"), "median": med, "video": urut}
(DATA / "rapor.json").write_text(json.dumps(keluar, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Rapor: {len(urut)} video · median % ditonton {med['persen_ditonton']} · subs/1.000 {med['subs_per_1000']}")
for v in urut[:5]:
    print(f"  {v['nilai']:>10} | {v['judul'][:50]} | {v['alasan']}")
