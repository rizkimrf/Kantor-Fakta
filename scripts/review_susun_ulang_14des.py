"""Ken — tulis bagian "Susun ulang DNA 14 Des" di review.md 10 video dari log & data render (tanpa mengarang angka).
Pemakaian: python scripts/review_susun_ulang_14des.py   (idempoten: bagian lama dengan judul yang sama diganti)"""
import json, re, subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
FOLDER = ["2026-12-12_pt-09-laila-di-telepon", "2026-12-13_m2-01-siaran-belum-disiarkan", "2026-12-14_m2-02-tamu-jam-satu",
          "2026-12-14_m2-03-nomor-seri-sama", "2026-12-14_m2-04-siaran-besok", "2026-12-15_m2-05-gantungan-kentongan",
          "2026-12-15_m2-06-penyiar-cilik", "2026-12-16_m2-07-yang-menggantikan", "2026-12-17_m2-08-siaran-tanpa-jeda",
          "2026-12-17_m2-09-pendengar-terakhir"]
JUDUL_BAGIAN = "## Gaya visual DNA (14 Des 2026)"


def akhir_log(f):
    t = (f / "_kerja/susun_log.txt").read_text(errors="ignore")
    i = t.rfind("lanjut\n")
    return t[t.rfind("== ", 0, i):] if i > 0 else t


def cari(pola, t, bawaan="?"):
    m = re.findall(pola, t)
    return m[-1] if m else bawaan


for nama in FOLDER:
    f = R / "antrean" / nama
    L = json.loads((f / "linimasa.json").read_text()); H = json.loads((f / "_kerja/linimasa_hasil.json").read_text())
    log = akhir_log(f); semua = (f / "_kerja/susun_log.txt").read_text(errors="ignore")
    suara = [ln.split(":")[0] for ln in (f / "naskah_suara.txt").read_text().splitlines() if ":" in ln]
    pembicara = sorted(set(suara), key=suara.index)
    S = L["sampul"]; teks = S["teks"].replace("|", " ").replace("*", "")
    sampul = cari(r": (LULUS|GAGAL) · ok C1[^\n]*", log)
    sampul_baris = cari(r"(C1 [^\n]*)", log)
    mulus = "LULUS" if "TIDAK LULUS kemulusan" not in log else "TIDAK LULUS: " + "; ".join(re.findall(r"^ - (.*)$", log, re.M))
    shorts = cari(r"Shorts \| ([^\n]*)", log)
    lufs = cari(r"loudness campuran (-?[\d.]+) LUFS", semua)
    tempo = cari(r"tempo ([\d.]+) kata/dtk", log)
    s13 = cari(r"S13 [^\n]*— ([^\n]*)", log)
    saran = cari(r"SARAN  (S1[^\n]*)", log, "")
    hasil = cari(r"HASIL SUSUN ULANG: (\w+)", log)
    bidikan = len(H["adegan"]); dur = H["durasi"]
    baris1 = (f / "naskah_suara.txt").read_text().splitlines()[0]
    teks1 = re.sub(r"\[[^\]]*\]\s*", "", baris1.split(":", 1)[1]).strip()
    blok = f"""{JUDUL_BAGIAN}
Keputusan Bos (chat 14 Des 14.01): cerita & suara ASLI versi yang Bos setujui (git e712ed1) — naskah, urutan, cepat, jeda tidak diubah, 0 kredit ElevenLabs.
Yang diganti hanya visual DNA: sampul "{teks}" (adegan `{S['adegan']}`) = judul pembuka detik 0–3 + bidikan pembuka, noir, subtitle DNA, potong keras,
{L['susun_ulang'].get('pecah_bidikan', {}).get('tambah', 0)} potong tambahan supaya bidikan ≤ 2,5 dtk, ekspresi takut di potongan wajah.
- `cek_mulus` {mulus} · `cek_video` {shorts} · sampul: {sampul_baris}.
- {bidikan} bidikan / {dur:.0f} dtk ≈ {bidikan * 60 / dur:.0f} per menit.
- Gerbang suara/naskah DNA (S1, S2, S5, S12 di `cek_standar --suntingan`) tidak berlaku: suara & naskah sengaja tidak diubah (keputusan Bos). Rubrik isi cerita tetap nilai versi yang sudah lulus QC Dimas dan disetujui Bos.
"""
    p = f / "review.md"; lama = p.read_text() if p.exists() else ""
    if JUDUL_BAGIAN in lama:
        lama = lama[:lama.index(JUDUL_BAGIAN)].rstrip() + "\n"
    p.write_text(lama.rstrip() + "\n\n" + blok)
    print(nama[11:], "|", hasil, "| mulus", mulus[:40], "|", shorts, "|", sampul[:5])
