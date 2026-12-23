"""tarik_akar.py — data YouTube Analytics untuk riset akar masalah (Ken, 24 Des 2026). HANYA MEMBACA.
Pemakaian: python scripts/tarik_akar.py            (butuh YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN di environment)
Keluaran: data/akar_youtube.json + ringkasan singkat di layar. Token tidak pernah dicetak.
Isi: per video views (= kali ditampilkan/mulai diputar) & engagedViews (= yang bertahan lewat detik awal) -> tetap_menonton = engagedViews/views;
     per hari, per sumber trafik, pelanggan vs bukan; tingkat channel: negara, umur & gender; kurva retensi 6 video terbaru."""
import csv, datetime, json, os, sys, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _umum import muat_env
from statistik_youtube import http, token, bersih
ROOT = Path(__file__).resolve().parent.parent
muat_env()
for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
    if not os.environ.get(k): raise SystemExit(f"Kunci {k} kosong di sesi ini -> dilewati (jalankan dari sesi terjadwal 09.47/18.17).")
auth = token(); HARI = datetime.datetime.now(datetime.timezone.utc).date().isoformat(); galat = []
def q(metrik, dim=None, filt=None, mulai="2026-11-01", **k):
    p = {"ids": "channel==MINE", "startDate": mulai, "endDate": HARI, "metrics": metrik, **({"dimensions": dim} if dim else {}), **({"filters": filt} if filt else {}), **k}
    try:
        r = http("https://youtubeanalytics.googleapis.com/v2/reports?" + urllib.parse.urlencode(p), auth); kol = [h["name"] for h in r.get("columnHeaders", [])]
        return [dict(zip(kol, b)) for b in r.get("rows", [])]
    except RuntimeError as e:
        galat.append(f"{metrik} | {dim} | {(filt or '')[:40]}: {bersih(str(e))[:160]}"); return []
vid = {}
for b in csv.DictReader((ROOT/"data/snapshot_youtube.csv").open(encoding="utf-8")): vid[b["video_id"]] = b["content_id"]
ids = list(vid); O = {"diambil_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="minutes"), "video": {}, "channel": {}}
dasar = q("views,engagedViews,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained", "video", "video==" + ",".join(ids), maxResults=200, sort="-views") \
    or q("views,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained", "video", "video==" + ",".join(ids), maxResults=200, sort="-views")
for b in dasar: O["video"][b["video"]] = {"folder": vid.get(b["video"]), **{k: v for k, v in b.items() if k != "video"}, "tetap_menonton": round(100 * b["engagedViews"] / b["views"], 1) if b.get("engagedViews") and b.get("views") else None}
for v in ids:
    if v not in O["video"]: continue
    x = O["video"][v]
    x["per_hari"] = q("views,engagedViews", "day", f"video=={v}", sort="day"); x["sumber"] = q("views,engagedViews,estimatedMinutesWatched", "insightTrafficSourceType", f"video=={v}", sort="-views")
    x["pelanggan"] = q("views,engagedViews,averageViewPercentage", "subscribedStatus", f"video=={v}")
for nm, m0 in (("semua", "2026-11-01"), ("horor", "2026-12-08")):
    O["channel"][nm] = {"negara": q("views,engagedViews,averageViewPercentage", "country", None, m0, sort="-views", maxResults=8), "umur_gender": q("viewerPercentage", "ageGroup,gender", None, m0),
                        "sumber": q("views,engagedViews", "insightTrafficSourceType", None, m0, sort="-views"), "pelanggan": q("views,engagedViews,averageViewPercentage", "subscribedStatus", None, m0), "alat": q("views,engagedViews", "deviceType", None, m0, sort="-views")}
baru = sorted((v for v in O["video"]), key=lambda v: str(O["video"][v]["folder"]), reverse=True)[:6]
for v in baru: O["video"][v]["kurva"] = q("audienceWatchRatio,relativeRetentionPerformance", "elapsedVideoTimeRatio", f"video=={v}", sort="elapsedVideoTimeRatio"); O["video"][v]["kurva_mulai_berhenti"] = q("startedWatching,stoppedWatching,totalSegmentImpressions", "elapsedVideoTimeRatio", f"video=={v}", sort="elapsedVideoTimeRatio")
O["galat"] = galat; (ROOT/"data/akar_youtube.json").write_text(json.dumps(O, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(O["video"]), "video | galat", len(galat), galat[:3])
for v, x in sorted(O["video"].items(), key=lambda z: -(z[1]["tetap_menonton"] or 0)): print(x["tetap_menonton"], x["views"], round(x["averageViewPercentage"] or 0), x["folder"])
