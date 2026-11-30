"""Laras & Rudi — RADAR POLA (skill dna-channel §2, Bos 1 Des 2026).

Mencari video yang SEDANG meledak dari channel KECIL di niche kita (YouTube Data API, hanya MEMBACA data publik),
supaya usulan konten berdasar pola yang terbukti, bukan perasaan. Yang dipelajari adalah POLANYA
(struktur judul, emosi & komposisi sampul, durasi, pembuka) — BUKAN isinya. Dilarang menyalin judul persis,
naskah, gambar, atau footage (lihat GARIS MERAH di skill dna-channel).

Pemakaian:
  python scripts/radar_pola.py                      (7 hari terakhir, semua durasi)
  python scripts/radar_pola.py --hari 30 --maks-sub 50000 --min-views 20000
  python scripts/radar_pola.py --uji-lokal           (data palsu, tanpa internet, hasil ke /tmp)
Kata kunci: data/radar_kata.json  {"kata": ["cara kerja", ...], "wilayah": "ID", "bahasa": "id"}
Hasil: data/radar/<tanggal>.json · laporan/radar/<tanggal>.md (tabel + channel meledak) · laporan/radar/<tanggal>.html (grid sampul)
Kuota API: ±100 unit per kata kunci (search.list) → 8 kata ≈ 800 dari 10.000 unit/hari. Tidak mengunggah/mengubah apa pun.
"""
import argparse, datetime, html, json, os, re, sys, urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _umum import ROOT, muat_env

muat_env()
API = "https://www.googleapis.com/youtube/v3/"
SEKARANG = datetime.datetime.now(datetime.timezone.utc)
KATA_BAWAAN = ["cara kerja", "kok bisa", "ternyata begini cara kerjanya", "kenapa bisa begitu",
               "fakta unik sehari hari", "rahasia di balik", "bagaimana cara kerja", "gimana kalau kamu bikin"]


def durasi_dtk(iso):
    m = re.fullmatch(r"P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", iso or "")
    if not m:
        return 0
    d, h, mi, s = (int(x or 0) for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + s


def mmss(dtk):
    return f"{dtk // 3600}:{dtk % 3600 // 60:02d}:{dtk % 60:02d}" if dtk >= 3600 else f"{dtk // 60}:{dtk % 60:02d}"


def ribu(n):
    if n is None:
        return "tersembunyi"
    return f"{n / 1e6:.1f} jt" if n >= 1e6 else f"{n / 1e3:.0f} rb" if n >= 1e3 else str(n)


def pemanggil(uji):
    """Kembalikan fungsi panggil(path, params) → dict. Mode uji memakai data palsu."""
    if uji:
        return panggil_palsu
    from statistik_youtube import http, token  # token OAuth yang sama (izin youtube.readonly)
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        if not os.environ.get(k):
            raise SystemExit(f"Kunci {k} kosong di sesi ini → radar dilewati (minta Bos cek pengaturan environment).")
    auth = token()
    return lambda path, params: http(API + path + "?" + urllib.parse.urlencode(params), auth)


def panggil_palsu(path, params):
    if path == "search":
        q = params["q"]
        return {"items": [{"id": {"videoId": f"V{abs(hash(q)) % 999:03d}{i}"}} for i in range(4)]}
    if path == "videos":
        out = []
        for n, vid in enumerate(params["id"].split(",")):
            hari = 1 + n % 6
            out.append({"id": vid, "snippet": {"title": f"Contoh judul {vid}, kok bisa?", "channelId": f"C{n % 3}",
                                               "channelTitle": f"Channel {n % 3}",
                                               "publishedAt": (SEKARANG - datetime.timedelta(days=hari)).isoformat(),
                                               "thumbnails": {"medium": {"url": "https://i.ytimg.com/vi/x/mqdefault.jpg"}}},
                        "statistics": {"viewCount": str(20000 * (n + 1)), "likeCount": "100", "commentCount": "9"},
                        "contentDetails": {"duration": "PT58S" if n % 2 else "PT8M12S"}})
        return {"items": out}
    if path == "channels":
        return {"items": [{"id": c, "statistics": {"subscriberCount": str(3000 * (i + 1)), "hiddenSubscriberCount": False}}
                          for i, c in enumerate(params["id"].split(","))]}
    return {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hari", type=int, default=7)
    ap.add_argument("--maks-sub", type=int, default=100000)
    ap.add_argument("--min-views", type=int, default=10000)
    ap.add_argument("--durasi", default="any", choices=["any", "short", "medium", "long"])
    ap.add_argument("--uji-lokal", action="store_true")
    a = ap.parse_args()

    cfg_f = ROOT / "data" / "radar_kata.json"
    cfg = json.loads(cfg_f.read_text(encoding="utf-8")) if cfg_f.exists() else {}
    kata = cfg.get("kata") or KATA_BAWAAN
    panggil = pemanggil(a.uji_lokal)
    sejak = (SEKARANG - datetime.timedelta(days=a.hari)).strftime("%Y-%m-%dT%H:%M:%SZ")

    asal = {}
    for k in kata:
        p = {"part": "snippet", "type": "video", "order": "viewCount", "publishedAfter": sejak, "maxResults": 25, "q": k,
             "regionCode": cfg.get("wilayah", "ID"), "relevanceLanguage": cfg.get("bahasa", "id")}
        if a.durasi != "any":
            p["videoDuration"] = a.durasi
        for it in panggil("search", p).get("items", []):
            vid = (it.get("id") or {}).get("videoId")
            if vid:
                asal.setdefault(vid, set()).add(k)
    ids = list(asal)
    video = []
    for i in range(0, len(ids), 50):
        r = panggil("videos", {"part": "snippet,statistics,contentDetails", "id": ",".join(ids[i:i + 50])})
        video += r.get("items", [])
    ch_ids = sorted({v["snippet"]["channelId"] for v in video})
    subs = {}
    for i in range(0, len(ch_ids), 50):
        for c in panggil("channels", {"part": "statistics", "id": ",".join(ch_ids[i:i + 50])}).get("items", []):
            st = c.get("statistics", {})
            subs[c["id"]] = None if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0))

    hasil = []
    for v in video:
        sn, st = v["snippet"], v.get("statistics", {})
        views = int(st.get("viewCount", 0))
        terbit = datetime.datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00"))
        umur = max((SEKARANG - terbit).total_seconds() / 86400, 0.5)
        s = subs.get(sn["channelId"])
        if views < a.min_views or (s is not None and s > a.maks_sub):
            continue
        dtk = durasi_dtk(v.get("contentDetails", {}).get("duration"))
        th = sn.get("thumbnails", {})
        hasil.append({"id": v["id"], "judul": sn["title"], "channel": sn["channelTitle"], "channel_id": sn["channelId"],
                      "subscriber": s, "views": views, "umur_hari": round(umur, 1), "views_per_hari": round(views / umur),
                      "rasio_views_subs": round(views / max(s or 1, 1), 1), "durasi_dtk": dtk,
                      "tipe": "shorts" if dtk <= 180 else "panjang", "suka": int(st.get("likeCount", 0)),
                      "komentar": int(st.get("commentCount", 0)), "kata_kunci": sorted(asal.get(v["id"], [])),
                      "sampul": (th.get("high") or th.get("medium") or th.get("default") or {}).get("url", ""),
                      "url": f"https://www.youtube.com/watch?v={v['id']}"})
    hasil.sort(key=lambda x: -x["views_per_hari"])
    per_ch = {}
    for h in hasil:
        per_ch.setdefault(h["channel_id"], []).append(h)
    meledak = sorted((c for c in per_ch.values() if len(c) >= 2), key=lambda c: -sum(x["views"] for x in c))

    tgl = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d")
    dasar = Path("/tmp/radar_uji") if a.uji_lokal else ROOT
    fj, fm, fh = dasar / "data/radar" / f"{tgl}.json", dasar / "laporan/radar" / f"{tgl}.md", dasar / "laporan/radar" / f"{tgl}.html"
    for f in (fj, fm):
        f.parent.mkdir(parents=True, exist_ok=True)
    fj.write_text(json.dumps({"dibuat_utc": SEKARANG.isoformat(timespec="minutes"), "hari": a.hari, "maks_sub": a.maks_sub,
                              "min_views": a.min_views, "kata": kata, "video": hasil}, ensure_ascii=False, indent=1), encoding="utf-8")

    md = [f"# Radar pola {tgl} — {a.hari} hari terakhir · channel ≤ {ribu(a.maks_sub)} subscriber · ≥ {ribu(a.min_views)} views",
          f"Kata kunci: {', '.join(kata)}. Diurutkan dari views per hari. Grid sampul: `{fh.name}`.",
          "Tugas Laras & Rudi: tulis SLOT judul, emosi/komposisi sampul, durasi, dan pembuka (tonton 5 dtk pertama) dari channel "
          "yang muncul ≥ 2 kali → pakai sebagai **bukti pola** di kartu usulan. Pola, bukan isi.\n",
          "## Channel kecil yang meledak (≥ 2 video di radar)"]
    if meledak:
        for c in meledak[:8]:
            md.append(f"- **{c[0]['channel']}** ({ribu(c[0]['subscriber'])} subscriber): " +
                      "; ".join(f"\"{x['judul'][:60]}\" {ribu(x['views'])} ({x['umur_hari']} hr, {mmss(x['durasi_dtk'])})" for x in c[:4]))
    else:
        md.append("- (belum ada channel kecil dengan ≥ 2 video meledak minggu ini — perluas kata kunci atau --hari 30)")
    md += ["", "## 30 video teratas", "| # | Judul | Channel (subs) | Views | Umur | Views/hari | Durasi | Kata kunci |",
           "|---|---|---|---|---|---|---|---|"]
    for i, h in enumerate(hasil[:30], 1):
        md.append(f"| {i} | [{h['judul'][:70].replace('|', '/')}]({h['url']}) | {h['channel'][:25]} ({ribu(h['subscriber'])}) | "
                  f"{ribu(h['views'])} | {h['umur_hari']} hr | {ribu(h['views_per_hari'])} | {mmss(h['durasi_dtk'])} {h['tipe']} | "
                  f"{', '.join(h['kata_kunci'])[:40]} |")
    fm.write_text("\n".join(md) + "\n", encoding="utf-8")

    kartu = "".join(
        f"<a class=k href='{html.escape(h['url'])}'><img src='{html.escape(h['sampul'])}' loading=lazy>"
        f"<b>{html.escape(h['judul'][:90])}</b><span>{html.escape(h['channel'][:30])} · {ribu(h['subscriber'])} subs · "
        f"{ribu(h['views'])} views · {h['umur_hari']} hr · {mmss(h['durasi_dtk'])}</span></a>" for h in hasil[:40])
    fh.write_text(f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Radar pola {tgl}</title><style>body{{font:14px system-ui;margin:16px;background:#0f0f0f;color:#f1f1f1}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}}.k{{color:inherit;text-decoration:none}}
img{{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;background:#333}}b{{display:block;margin:6px 0 2px}}span{{color:#aaa;font-size:12px}}</style>
<h2>Radar pola {tgl} ({a.hari} hari)</h2><div class=g>{kartu}</div>""", encoding="utf-8")
    print(f"Radar: {len(kata)} kata kunci · {len(ids)} video dicek · {len(hasil)} lolos saring · {len(meledak)} channel kecil meledak")
    print(f"Hasil: {fj}\n       {fm}\n       {fh}")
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
        print("GAGAL radar:", pesan[:500]); sys.exit(1)
