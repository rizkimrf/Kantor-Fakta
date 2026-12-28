"""Rudi & Ken — PETA RETENSI (skill dna-channel §1 & §4, Bos 1 Des 2026).

Untuk tiap video YouTube kita yang sudah tayang ≥ 2 hari: ambil kurva retensi penonton (YouTube Analytics API,
laporan audience retention: elapsedVideoTimeRatio × audienceWatchRatio), cari 3 titik "bocor" terbesar, lalu cocokkan
detik itu dengan KALIMAT yang sedang diucapkan (audio/waktu_kata.json). Jawabannya: kalimat mana yang membuat orang pergi.
Sekalian mencoba impresi & CTR sampul (bila API mengizinkan; bila tidak, baca dari YouTube Studio).

Pemakaian: python scripts/peta_retensi.py                    (video tayang 2–60 hari yang petanya > 3 hari)
           python scripts/peta_retensi.py --semua            (paksa semua video yang sudah tayang)
           python scripts/peta_retensi.py --folder antrean/<folder>
           python scripts/peta_retensi.py --uji-lokal        (kurva palsu, tanpa internet, hasil ke /tmp/peta_uji)
Hasil: antrean/<folder>/peta_retensi.md · data/retensi/<video_id>.json (kurva mentah) · laporan/peta-retensi.md (ringkasan semua video)
Hanya MEMBACA. Butuh izin yt-analytics.readonly (sudah ada di YT_REFRESH_TOKEN sejak 29 Nov). Data Analytics biasanya
baru lengkap 2–3 hari setelah tayang; detik di naskah adalah perkiraan ±1 dtk.
"""
import argparse, datetime, hashlib, json, os, re, statistics, sys, urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _umum import ROOT, berkas_status, id_konten, muat_env

muat_env()
SEKARANG = datetime.datetime.now(datetime.timezone.utc)
HARI_INI = SEKARANG.date().isoformat()  # untuk API (UTC)
TGL_WITA = SEKARANG.astimezone(datetime.timezone(datetime.timedelta(hours=8))).date().isoformat()
ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
AKHIR_KALIMAT = re.compile(r"[.?!…]\W*$")


def durasi_dtk(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    d, h, mi, s = (int(x or 0) for x in m.groups()) if m else (0, 0, 0, 0)
    return d * 86400 + h * 3600 + mi * 60 + s


def mmss(t):
    t = int(round(t))
    return f"{t // 60}:{t % 60:02d}"


def persen(x):
    return "–" if x is None else f"{x * 100:.0f}%"


def video_kita(folder_arg, uji):
    daftar = [Path(folder_arg)] if folder_arg else [p.parent for p in berkas_status()]
    for f in daftar:
        s = json.loads((f / "status.json").read_text(encoding="utf-8"))
        yid = (((s.get("terbit") or {}).get("youtube")) or {})
        yid = yid.get("id") if isinstance(yid, dict) else None
        if uji and not (isinstance(yid, str) and ID_RE.match(yid)) and (f / "audio" / "waktu_kata.json").exists():
            yid = "UJI" + hashlib.md5(id_konten(f).encode()).hexdigest()[:8]
        if isinstance(yid, str) and ID_RE.match(yid):
            yield f, s, yid


def kalimat_di(folder, t):
    """Kalimat yang sedang diucapkan di detik t (perkiraan dari waktu kata narasi)."""
    f = folder / "audio" / "waktu_kata.json"
    st = folder / "status.json"  # versi yang tayang bisa berbeda dari audio di folder ini (Cerita 5): status.json -> "waktu_kata_tayang"
    if st.exists() and (alih := json.loads(st.read_text(encoding="utf-8")).get("waktu_kata_tayang")):
        f = ROOT / alih
    if not f.exists():
        return "(peta waktu kata tidak ada)"
    kata = json.loads(f.read_text(encoding="utf-8")).get("kata") or []
    if not kata:
        return "(peta waktu kata kosong)"
    if t > kata[-1]["selesai"] + 0.6:
        return "(narasi sudah selesai — bagian outro/penutup)"
    i = max((j for j, k in enumerate(kata) if k["mulai"] <= t), default=0)
    a = i
    while a > 0 and not AKHIR_KALIMAT.search(kata[a - 1]["kata"]):
        a -= 1
    b = i
    while b < len(kata) - 1 and not AKHIR_KALIMAT.search(kata[b]["kata"]):
        b += 1
    siapa = (kata[i].get("pembicara") or "").capitalize()
    teks = " ".join(k["kata"] for k in kata[a:b + 1])
    return f"{siapa + ': ' if siapa else ''}\"{teks[:160]}\""


def pemanggil(uji):
    if uji:
        return None
    from statistik_youtube import http, token
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(k):
            raise SystemExit(f"Kunci {k} kosong di sesi ini → peta retensi dilewati (minta Bos cek pengaturan environment).")
    auth = token()
    return {"data": lambda path, p: http("https://www.googleapis.com/youtube/v3/" + path + "?" + urllib.parse.urlencode(p), auth),
            "analytics": lambda p: http("https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode(p), auth)}


def detail_video(api, ids, uji, folders):
    if uji:
        out = {}
        for f, s, yid in folders:
            kata = json.loads((f / "audio" / "waktu_kata.json").read_text(encoding="utf-8"))["kata"]
            out[yid] = {"judul": s.get("judul") or id_konten(f), "durasi": int(kata[-1]["selesai"] + 2),
                        "terbit": (SEKARANG - datetime.timedelta(days=5)).isoformat()}
        return out
    out = {}
    for i in range(0, len(ids), 50):
        r = api["data"]("videos", {"part": "snippet,contentDetails", "id": ",".join(ids[i:i + 50])})
        for it in r.get("items", []):
            out[it["id"]] = {"judul": it["snippet"]["title"], "durasi": durasi_dtk(it["contentDetails"]["duration"]),
                             "terbit": it["snippet"]["publishedAt"]}
    return out


def kurva(api, yid, mulai, uji):
    if uji:  # kurva palsu: turun pelan + satu jurang di 30% durasi
        baris, w = [], 0.92
        for i in range(1, 101):
            w -= 0.004 + (0.09 if i == 30 else 0) + (0.05 if i == 62 else 0)
            baris.append([i / 100, round(max(w, 0.05), 4), 0.42])
        return baris, "uji"
    dasar = {"ids": "channel==MINE", "startDate": mulai, "endDate": HARI_INI, "dimensions": "elapsedVideoTimeRatio",
             "metrics": "audienceWatchRatio,relativeRetentionPerformance", "sort": "elapsedVideoTimeRatio"}
    for filt, jenis in ((f"video=={yid};audienceType==ORGANIC", "organik"), (f"video=={yid}", "semua penonton")):
        try:
            r = api["analytics"]({**dasar, "filters": filt})
            if r.get("rows"):
                return r["rows"], jenis
        except RuntimeError:
            continue
    return [], None


def ctr_sampul(api, ids, uji):
    if uji or not ids:
        return {}, "mode uji"
    try:
        r = api["analytics"]({"ids": "channel==MINE", "startDate": "2026-11-01", "endDate": HARI_INI, "dimensions": "video",
                              "metrics": "videoThumbnailImpressions,videoThumbnailImpressionsClickRate",
                              "filters": "video==" + ",".join(ids[:200])})
        return {b[0]: {"impresi": b[1], "ctr": b[2]} for b in r.get("rows", [])}, None
    except RuntimeError as e:
        return {}, f"impresi/CTR sampul belum bisa lewat API ({str(e)[:60]}) → baca dari YouTube Studio"


def analisa(folder, baris, dur):
    titik = [(float(b[0]), float(b[1]), (float(b[2]) if len(b) > 2 and b[2] is not None else None)) for b in baris]

    def di(t):
        r = t / dur if dur else 0
        return min(titik, key=lambda p: abs(p[0] - r))[1] if titik and 0 < r <= 1 else None

    ringkas = {"detik_3": di(3), "detik_10": di(10), "detik_30": di(30) if dur >= 45 else None,
               "menit_2": di(120) if dur >= 240 else None, "tengah": di(dur / 2), "akhir": titik[-1][1] if titik else None}
    rel = [p[2] for p in titik if p[2] is not None]
    ringkas["relatif"] = round(statistics.median(rel), 2) if rel else None
    turun = sorted(((titik[i - 1][1] - titik[i][1], i) for i in range(1, len(titik))), reverse=True)
    bocor = []
    for d, i in turun:
        if d <= 0 or titik[i][0] >= 0.97 or any(abs(i - j) <= 2 for j in (x["i"] for x in bocor)):
            continue
        t = titik[i][0] * dur
        bocor.append({"i": i, "detik": round(t, 1), "turun_poin": round(d * 100, 1), "kalimat": kalimat_di(folder, t)})
        if len(bocor) == 3:
            break
    return titik, ringkas, sorted(bocor, key=lambda x: x["detik"])


def label_relatif(x):
    if x is None:
        return "belum ada pembanding"
    return ("**di atas rata-rata**" if x >= 0.6 else "sekitar rata-rata" if x >= 0.4 else "**di bawah rata-rata**") + f" (skor {x:.2f}; 0,50 = rata-rata)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--folder")
    ap.add_argument("--semua", action="store_true")
    ap.add_argument("--uji-lokal", action="store_true")
    a = ap.parse_args()
    uji = a.uji_lokal
    dasar = Path("/tmp/peta_uji") if uji else ROOT
    api = pemanggil(uji)
    folders = list(video_kita(a.folder, uji))
    if not folders:
        print("Belum ada video dengan ID YouTube tercatat (jalankan scripts/statistik_youtube.py dulu)."); return 0
    info = detail_video(api, [y for _, _, y in folders], uji, folders)
    ctr, catatan_ctr = ctr_sampul(api, [y for _, _, y in folders], uji)
    (dasar / "data" / "retensi").mkdir(parents=True, exist_ok=True)
    dibuat = 0
    for f, s, yid in folders:
        v = info.get(yid)
        if not v or not v["durasi"]:
            continue
        terbit = datetime.datetime.fromisoformat(v["terbit"].replace("Z", "+00:00"))
        umur = (SEKARANG - terbit).total_seconds() / 86400
        fj = dasar / "data" / "retensi" / f"{yid}.json"
        if not (a.semua or a.folder or uji):
            if umur < 2 or umur > 60:
                continue
            if fj.exists():
                lama = json.loads(fj.read_text(encoding="utf-8")).get("diambil_utc", "2000-01-01T00:00+00:00")
                if (SEKARANG - datetime.datetime.fromisoformat(lama)).days < 3:
                    continue
        baris, jenis = kurva(api, yid, terbit.date().isoformat(), uji)
        if not baris:
            print(f"  {id_konten(f)}: kurva retensi belum tersedia (data YouTube biasanya lengkap 2–3 hari setelah tayang)")
            continue
        titik, ringkas, bocor = analisa(f, baris, v["durasi"])
        c = ctr.get(yid)
        fj.write_text(json.dumps({"diambil_utc": SEKARANG.isoformat(timespec="minutes"), "folder": id_konten(f), "judul": v["judul"],
                                  "durasi": v["durasi"], "terbit": v["terbit"], "jenis": jenis, "ringkas": ringkas,
                                  "bocor": bocor, "ctr": c, "titik": titik}, ensure_ascii=False), encoding="utf-8")
        md = [f"# Peta retensi — {v['judul']}",
              f"YouTube `{yid}` · durasi {mmss(v['durasi'])} · penonton {jenis} · data s.d. {TGL_WITA} (dibuat `scripts/peta_retensi.py`)",
              "100% = semua yang mulai menonton. Shorts bisa > 100% karena ditonton ulang. Detik ±1.", "",
              "| Titik | Masih menonton |", "|---|---|"]
        for k, lab in (("detik_3", "detik 3"), ("detik_10", "detik 10"), ("detik_30", "detik 30"), ("menit_2", "menit 2"),
                       ("tengah", "tengah video"), ("akhir", "akhir")):
            if ringkas.get(k) is not None:
                md.append(f"| {lab} | {persen(ringkas[k])} |")
        md += ["", f"Dibanding video YouTube lain sepanjang ini: {label_relatif(ringkas['relatif'])}."]
        if c:
            md.append(f"Sampul: {int(c['impresi']):,} impresi · CTR {float(c['ctr']):.1f}%".replace(",", "."))
        md += ["", "## 3 titik bocor terbesar (tempat penonton pergi)", "| Detik | Turun | Yang sedang terjadi |", "|---|---|---|"]
        md += [f"| {mmss(b['detik'])} | −{b['turun_poin']} poin | {b['kalimat']} |" for b in bocor] or ["| – | – | tidak ada penurunan tajam |"]
        md += ["", "## Untuk naskah berikutnya (Rudi/Ken isi, lalu salin aturannya ke laporan/harian.md)",
               "- Kenapa orang pergi di titik itu (janji terlambat? jeda? istilah? gambar diam?): …",
               "- Aturan baru untuk naskah berikutnya: …"]
        out = (dasar / "antrean" / id_konten(f) / "peta_retensi.md") if uji else (f / "peta_retensi.md")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text("\n".join(md) + "\n", encoding="utf-8")
        dibuat += 1
        print(f"  {id_konten(f)}: detik 3 {persen(ringkas['detik_3'])} · akhir {persen(ringkas['akhir'])} · bocor terbesar "
              + (f"{mmss(max(bocor, key=lambda b: b['turun_poin'])['detik'])}" if bocor else "–"))

    semua = []
    for fj in sorted((dasar / "data" / "retensi").glob("*.json")):
        d = json.loads(fj.read_text(encoding="utf-8"))
        semua.append((d.get("terbit", ""), fj.stem, d))
    baris = ["# Peta retensi semua video (terbaru di atas)",
             f"Diperbarui {TGL_WITA} oleh `scripts/peta_retensi.py`. Rincian per video: `antrean/<folder>/peta_retensi.md`.",
             (f"Catatan: {catatan_ctr}." if catatan_ctr and not uji else ""), "",
             "| Tayang | Video | Durasi | Detik 3 | Tengah | Akhir | vs YouTube | CTR | Bocor terbesar |", "|---|---|---|---|---|---|---|---|---|"]
    for terbit, yid, d in sorted(semua, reverse=True):
        r = d["ringkas"]
        b = max(d["bocor"], key=lambda x: x["turun_poin"]) if d["bocor"] else None
        baris.append(f"| {terbit[:10]} | {d['judul'][:45]} | {mmss(d['durasi'])} | {persen(r.get('detik_3'))} | {persen(r.get('tengah'))} | "
                     f"{persen(r.get('akhir'))} | {r.get('relatif') if r.get('relatif') is not None else '–'} | "
                     f"{(str(round(float(d['ctr']['ctr']), 1)) + '%') if d.get('ctr') else '–'} | "
                     f"{(mmss(b['detik']) + ' ' + b['kalimat'][:70]) if b else '–'} |")
    lap = dasar / "laporan" / "peta-retensi.md"
    lap.parent.mkdir(parents=True, exist_ok=True)
    lap.write_text("\n".join(x for x in baris if x is not None) + "\n", encoding="utf-8")
    print(f"Peta retensi: {dibuat} video diperbarui · ringkasan {lap}")
    if catatan_ctr and not uji:
        print("Catatan:", catatan_ctr)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as e:  # jangan pernah mencetak token
        pesan = str(e)
        for k in ("YT_REFRESH_TOKEN", "YT_CLIENT_SECRET"):
            if os.environ.get(k):
                pesan = pesan.replace(os.environ[k], "[token]")
        print("GAGAL peta retensi:", pesan[:500]); sys.exit(1)
