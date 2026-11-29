"""Kiki - suara narasi SATU KALI BACA via ElevenLabs (suara resmi: Dakocan, model Eleven v4).
Pemakaian: python scripts/suara.py antrean/<folder>
Masukan : antrean/<folder>/naskah_suara.txt (teks + tag emosi v4, angka ditulis seperti diucapkan; lihat panduan/gaya-suara.md)
Keluaran: audio/narasi.mp3 + audio/waktu_kata.json (detik mulai/selesai tiap kata -> teks layar & mulut Tebe pas dengan suara)
Narasi yang sudah ada tidak dibuat ulang (hemat kredit). Hapus audio/narasi.mp3 untuk membuat versi baru.
DUA SUARA (Bos 29 Nov): baris di naskah_suara.txt yang diawali "NADIA:" dibacakan suara Nadia (Cahaya, ELEVENLABS_VOICE_ID_NADIA,
bawaan iWydkXKoiVtvdn4vLKp9); baris lain suara Tebe. Tiap kata di waktu_kata.json diberi "pembicara" (tebe/nadia)."""
import base64, json, os, re, sys, urllib.request, urllib.error
from pathlib import Path
from _umum import muat_env, wajib, set_status

muat_env()
# Kunci boleh berupa "network secret" di environment cloud (dipasang otomatis oleh proxy, tidak terlihat di sesi).
kunci, suara_id = os.environ.get("ELEVENLABS_API_KEY", ""), wajib("ELEVENLABS_VOICE_ID")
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
SUARA_NADIA = os.environ.get("ELEVENLABS_VOICE_ID_NADIA", "").strip() or "iWydkXKoiVtvdn4vLKp9"  # Cahaya (dipilih Bos 29 Nov)

# Pecah per pembicara: blok baris berurutan dengan pembicara sama digabung (lebih sedikit panggilan = suara lebih alami)
bagian = []
for baris in teks.splitlines():
    if not baris.strip(): continue
    siapa, isi = ("nadia", baris.split(":", 1)[1].strip()) if re.match(r"\s*NADIA\s*:", baris, re.I) else ("tebe", baris.strip())
    if bagian and bagian[-1][0] == siapa: bagian[-1][1] += "\n" + isi
    else: bagian.append([siapa, isi])


def tts(siapa, isi):
    try:
        return api(f"/v1/text-to-speech/{SUARA_NADIA if siapa == 'nadia' else suara_id}/with-timestamps",
                   {"text": isi, "model_id": model, "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}})
    except urllib.error.URLError as e:
        set_status(folder, masalah=f"suara ElevenLabs: {e}")
        raise SystemExit(f"Gagal membuat suara: {e}")


def ke_kata(al, geser, siapa):
    kata = []
    if not al: return kata
    buf, mulai, dalam_tag = "", None, False
    for c, a, b in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if c == "[": dalam_tag = True
        if dalam_tag:
            if c == "]": dalam_tag = False
            continue
        if c.isspace():
            if buf: kata.append({"kata": buf, "mulai": round(mulai + geser, 3), "selesai": round(akhir + geser, 3), "pembicara": siapa})
            buf, mulai = "", None
        else:
            buf += c; mulai = a if mulai is None else mulai; akhir = b
    if buf: kata.append({"kata": buf, "mulai": round(mulai + geser, 3), "selesai": round(akhir + geser, 3), "pembicara": siapa})
    return kata


if len(bagian) <= 1:  # satu pembicara: satu panggilan seperti sebelumnya
    siapa = bagian[0][0] if bagian else "tebe"
    hasil = tts(siapa, "\n".join(b[1] for b in bagian) or teks)
    keluar.write_bytes(base64.b64decode(hasil["audio_base64"]))
    kata = ke_kata(hasil.get("alignment") or hasil.get("normalized_alignment"), 0.0, siapa)
else:  # dua suara: buat per bagian, sambung dengan jeda 0,15 dtk, geser waktu kata
    import subprocess, tempfile
    tmp = Path(tempfile.mkdtemp()); daftar, kata, geser = [], [], 0.0
    for i, (siapa, isi) in enumerate(bagian):
        h = tts(siapa, isi)
        f = tmp / f"b{i:02d}.mp3"; f.write_bytes(base64.b64decode(h["audio_base64"]))
        kata += ke_kata(h.get("alignment") or h.get("normalized_alignment"), geser, siapa)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                                   capture_output=True, text=True).stdout.strip() or 0)
        daftar.append(f); geser += dur + 0.15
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
