"""Kiki - suara narasi via ElevenLabs. RADIO KENTONGAN (Bos 5 Des 2026): BANYAK TOKOH.
Pemakaian: python scripts/suara.py antrean/<folder>
Masukan : antrean/<folder>/naskah_suara.txt. Tiap baris boleh diawali nama tokoh: "RATIH:", "DODI:", "NEK IJAH:", "UPIK:", "PENELEPON:".
          Baris tanpa awalan = tokoh bawaan (Kak Ratih). Daftar suara di data/suara_tokoh.json (voice ID bukan rahasia).
          Baris PENELEPON otomatis diberi efek telepon (diperlambat, suara sempit, desis statis).
Keluaran: audio/narasi.mp3 + audio/waktu_kata.json (tiap kata punya "pembicara").
Narasi yang sudah ada tidak dibuat ulang (hemat kredit). Hapus audio/narasi.mp3 untuk membuat versi baru."""
import base64, json, os, re, sys, urllib.request, urllib.error, subprocess, tempfile
from pathlib import Path
from _umum import muat_env, set_status

muat_env()
# Kunci boleh berupa "network secret" di environment cloud (dipasang otomatis oleh proxy, tidak terlihat di sesi).
kunci = os.environ.get("ELEVENLABS_API_KEY", "")
KONF = json.loads((Path(__file__).resolve().parent.parent / "data/suara_tokoh.json").read_text(encoding="utf-8"))
folder = Path(sys.argv[1])
(folder / "audio").mkdir(exist_ok=True)
keluar, waktu = folder / "audio" / "narasi.mp3", folder / "audio" / "waktu_kata.json"
if keluar.exists():
    raise SystemExit("Narasi sudah ada - dilewati.")


def api(path, data=None):
    req = urllib.request.Request(f"https://api.elevenlabs.io{path}", data=json.dumps(data).encode() if data else None,
                                 method="POST" if data else "GET",
                                 headers={"Content-Type": "application/json", **({"xi-api-key": kunci} if kunci else {})})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())


# Model: pakai ELEVENLABS_MODEL bila diisi; kalau kosong pilih model "eleven_v4..." terbaru yang tersedia di akun.
model = os.environ.get("ELEVENLABS_MODEL", "").strip()
if not model:
    ids = [m["model_id"] for m in api("/v1/models") if m.get("can_do_text_to_speech")]
    model = next((i for i in ids if i.startswith("eleven_v4")), next((i for i in ids if i.startswith("eleven_v3")), ids[0]))

teks = (folder / "naskah_suara.txt").read_text(encoding="utf-8").strip()
ALIAS = sorted(KONF["alias"].items(), key=lambda x: -len(x[0]))


def voice_id(t):
    v = t["voice_id"]
    if v.startswith("ENV:"):
        v = os.environ.get(v[4:], "").strip()
        if not v: raise SystemExit(f"Variabel {t['voice_id'][4:]} kosong untuk suara {t['nama']}")
    return v


# Pecah per pembicara: baris berurutan dengan pembicara sama digabung (lebih sedikit panggilan = suara lebih alami)
bagian = []
for baris in teks.splitlines():
    if not baris.strip(): continue
    siapa, isi = KONF["bawaan"], baris.strip()
    for a, kode in ALIAS:
        m = re.match(rf"\s*{re.escape(a)}\s*:\s*(.*)", baris, re.I)
        if m: siapa, isi = kode, m.group(1).strip(); break
    if bagian and bagian[-1][0] == siapa: bagian[-1][1] += "\n" + isi
    else: bagian.append([siapa, isi])


def tts(siapa, isi):
    t = KONF["tokoh"][siapa]
    try:
        return api(f"/v1/text-to-speech/{voice_id(t)}/with-timestamps",
                   {"text": isi, "model_id": model,
                    "voice_settings": {"stability": t.get("stability", 0.5), "similarity_boost": t.get("similarity_boost", 0.75)}})
    except urllib.error.URLError as e:
        set_status(folder, masalah=f"suara ElevenLabs ({t['nama']}): {e}")
        raise SystemExit(f"Gagal membuat suara: {e}")


def durasi(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                capture_output=True, text=True).stdout.strip() or 0)


def efek_telepon(f):
    """Perlambat + turunkan nada, sempitkan frekuensi seperti telepon, tambah desis statis. Kembalikan faktor waktu."""
    e = KONF["efek_telepon"]; r = e["perlambat"]; g = f.with_name(f.stem + "_tel.mp3")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-f", "lavfi", "-i", "anoisesrc=color=pink:amplitude=1",
                    "-filter_complex", f"[0:a]asetrate=44100*{r},aresample=44100,{e['filter']}[v];"
                    f"[1:a]volume={10 ** (e['desis_db'] / 20):.5f},highpass=f=500,lowpass=f=3500[n];[v][n]amix=inputs=2:duration=first:normalize=0",
                    "-ar", "44100", "-ac", "1", "-b:a", "128k", str(g)], check=True)
    g.replace(f)
    return 1 / r


def ke_kata(al, geser, siapa, skala=1.0):
    kata = []
    if not al: return kata
    buf, mulai, dalam_tag = "", None, False
    for c, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c == "[": dalam_tag = True
        if dalam_tag:
            if c == "]": dalam_tag = False
            continue
        if c.isspace():
            if buf: kata.append({"kata": buf, "mulai": round(mulai * skala + geser, 3), "selesai": round(akhir * skala + geser, 3), "pembicara": siapa})
            buf, mulai = "", None
        else:
            buf += c; mulai = a if mulai is None else mulai; akhir = b
    if buf: kata.append({"kata": buf, "mulai": round(mulai * skala + geser, 3), "selesai": round(akhir * skala + geser, 3), "pembicara": siapa})
    return kata


# 24 Des (gaya RUMAH NENEK): percakapan direkam sekali jalan lewat Text to Dialogue, supaya tokoh saling menanggapi (nada, jeda) dan tidak terdengar ditempel.
# Hanya dicoba dengan model yang sama (biaya per huruf sama). Bila layanan menolak (0 kredit), kembali ke cara lama: satu panggilan per tokoh. Matikan: SUARA_DIALOG=0.
# Begitu audio diterima TIDAK pernah direkam ulang: kata yang tak cocok dengan cap waktu diisi dari tetangganya, jadi kredit tidak terpakai dua kali.
def dialog_sekali_jalan():
    if os.environ.get("SUARA_DIALOG", "1") == "0" or len({s for s, _ in bagian}) < 2: return None
    if any(KONF["tokoh"][s].get("efek") for s, _ in bagian) or sum(len(x) for _, x in bagian) > 1950: return None
    baris_ = [(s, y.strip()) for s, x in bagian for y in x.split("\n") if y.strip()]
    data = {"inputs": [{"text": y, "voice_id": voice_id(KONF["tokoh"][s])} for s, y in baris_], "model_id": model, "language_code": "id"}
    h = None
    for coba in (data, {k: v for k, v in data.items() if k != "language_code"}):
        try: h = api("/v1/text-to-dialogue/with-timestamps", coba); break
        except urllib.error.HTTPError as e:
            print("dialog ditolak:", e.code, e.read()[:300])
            if e.code not in (400, 422): return None
        except urllib.error.URLError as e: print("dialog gagal:", e); return None
    if not h or not h.get("audio_base64"): return None
    (folder / "audio" / "dialog_mentah.json").write_text(json.dumps({k: v for k, v in h.items() if k != "audio_base64"}, ensure_ascii=False), encoding="utf-8")
    f = Path(tempfile.mkdtemp()) / "dialog.mp3"; f.write_bytes(base64.b64decode(h["audio_base64"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(f), "-ar", "44100", "-ac", "1", "-b:a", "128k", str(keluar)], check=True)
    dengar = ke_kata(h.get("alignment") or h.get("normalized_alignment"), 0.0, "?")
    harap = [(k, s) for s, y in baris_ for k in re.sub(r"\[[^\]]*\]", " ", y).split()]
    pol = lambda k: re.sub(r"\W", "", k).lower()
    import difflib
    hasil = [None] * len(harap)
    for a, b, n in difflib.SequenceMatcher(None, [pol(k) for k, _ in harap], [pol(d["kata"]) for d in dengar], autojunk=False).get_matching_blocks():
        for q in range(n): hasil[a + q] = {**dengar[b + q], "kata": harap[a + q][0], "pembicara": harap[a + q][1]}
    kosong = [q for q, d in enumerate(hasil) if d is None]
    for q in kosong:   # isi dari tetangga
        ki = next((hasil[r]["selesai"] for r in range(q - 1, -1, -1) if hasil[r]), 0.0)
        ka_i = next((r for r in range(q + 1, len(hasil)) if hasil[r]), None); ka = hasil[ka_i]["mulai"] if ka_i is not None else ki + .35 * (len(hasil) - q)
        lebar = max(.05, (ka - ki) / ((ka_i if ka_i is not None else len(hasil)) - q)); hasil[q] = {"kata": harap[q][0], "mulai": round(ki, 3), "selesai": round(ki + lebar, 3), "pembicara": harap[q][1]}
    print(f"suara: dialog sekali jalan ({coba['model_id']}), {len(hasil)} kata, {len(kosong)} diisi dari tetangga")
    return hasil


tmp = Path(tempfile.mkdtemp()); daftar, kata, geser = [], [], 0.0
_dlg = dialog_sekali_jalan()
if _dlg: kata, bagian = _dlg, []
for i, (siapa, isi) in enumerate(bagian):
    h = tts(siapa, isi)
    f = tmp / f"b{i:02d}.mp3"; f.write_bytes(base64.b64decode(h["audio_base64"]))
    skala = efek_telepon(f) if KONF["tokoh"][siapa].get("efek") == "telepon" else 1.0
    kata += ke_kata(h.get("alignment") or h.get("normalized_alignment"), geser, siapa, skala)
    daftar.append(f); geser += durasi(f) + 0.15
if _dlg: pass
elif len(daftar) == 1:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(daftar[0]), "-ar", "44100", "-ac", "1", "-b:a", "128k", str(keluar)], check=True)
else:
    jeda = tmp / "jeda.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "0.15", "-q:a", "9", str(jeda)], check=True)
    urut = tmp / "urut.txt"
    urut.write_text("".join(f"file '{f}'\nfile '{jeda}'\n" for f in daftar[:-1]) + f"file '{daftar[-1]}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(urut), "-ar", "44100", "-ac", "1",
                    "-b:a", "128k", str(keluar)], check=True)
waktu.write_text(json.dumps({"model": model, "kata": kata}, ensure_ascii=False, indent=1), encoding="utf-8")
# catat pemakaian huruf untuk perkiraan kredit (eleven_v4 ±0,5 kredit/huruf)
log = Path(__file__).resolve().parent.parent / "aset/log_kredit.csv"
baru = not log.exists()
with open(log, "a", encoding="utf-8") as f:
    if baru: f.write("tanggal,folder,model,huruf,perkiraan_kredit\n")
    import datetime
    f.write(f"{datetime.date.today()},{folder.name},{model},{len(teks)},{round(len(teks) * 0.52)}\n")
set_status(folder, masalah=None)
print(f"Suara selesai ({model}), {len(kata)} kata bertanda waktu.")
