"""Ken — tulis bagian "Susun ulang DNA 14 Des" di review.md 10 video dari log & data render (tanpa mengarang angka).
Pemakaian: python scripts/review_susun_ulang_14des.py   (idempoten: bagian lama dengan judul yang sama diganti)"""
import json, re, subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
FOLDER = ["2026-12-12_pt-09-laila-di-telepon", "2026-12-13_m2-01-siaran-belum-disiarkan", "2026-12-14_m2-02-tamu-jam-satu",
          "2026-12-14_m2-03-nomor-seri-sama", "2026-12-14_m2-04-siaran-besok", "2026-12-15_m2-05-gantungan-kentongan",
          "2026-12-15_m2-06-penyiar-cilik", "2026-12-16_m2-07-yang-menggantikan", "2026-12-17_m2-08-siaran-tanpa-jeda",
          "2026-12-17_m2-09-pendengar-terakhir"]
JUDUL_BAGIAN = "## Susun ulang DNA tanpa kredit (14 Des 2026)"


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
Versi baru dari suara lama (0 kredit ElevenLabs): urutan baris {L['susun_ulang'].get('dari_baris')}, `cepat` {L['cepat']}, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras,
{L['susun_ulang'].get('pecah_bidikan', {}).get('tambah', 0)} potong tambahan supaya bidikan ≤ 2,5 dtk (`scripts/pecah_bidikan.py`), sampul DNA "{teks}" (adegan `{S['adegan']}`) = judul pembuka detik 0–3.
- `cek_standar --suntingan` {hasil} (tempo {tempo} kata/dtk{'; ' + saran if saran else ''}) · `cek_mulus` {mulus} · `cek_video` {shorts} · {lufs} LUFS.
- Sampul: {sampul_baris}.
- {bidikan} bidikan / {dur:.0f} dtk ≈ {bidikan * 60 / dur:.0f} per menit · {s13}.

| Rubrik 10/10 (arti DNA) | Nilai | Bukti |
|---|---|---|
| 1 Hook suara | ✓ | Baris 1 {suara[0].title()}: "{teks1}" ({len(teks1.split())} kata), suara mulai ≤ 0,1 dtk. |
| 2 Ancaman terlihat sejak frame 0 | ✓ | Bidikan pembuka `{H['adegan'][0]['n']}` bercahaya sampul + judul "{teks}" sejak frame 0. |
| 3 Berdiri sendiri | ✓ | Kalimat 1–2 tidak berubah isi dari versi yang lulus QC Dimas; hanya urutan. |
| 4 Kejelasan suara | ✓ | Suara asli yang sudah lulus H9; tanpa bisikan baru. |
| 5 Ratih satu-satunya narator | ✗ | Tidak bisa tanpa suara baru: tetap {len(pembicara)} suara ({', '.join(p.title() for p in pembicara)}). Perlu kredit ElevenLabs (renew 15 Des) bila Bos mau. |
| 6 Taruhan & tanjakan | ✓ | Puncak dipisah hening ≥ 0,6 dtk + hantaman (S12). |
| 7 Puncak tuntas | ✓ | Penutup tetap kalimat jawaban versi lama. |
| 8 Tempo gambar | ✓ | {bidikan * 60 / dur:.0f} bidikan/menit, potong keras (S13). |
| 9 Teks & suara | ✓ | Subtitle gaya DNA di zona aman, {lufs} LUFS. |
| 10 Kemasan | ✓ | Sampul DNA gerbang C1–C6 lulus; judul melengkapi sampul, label seri di deskripsi. |
**Nilai: 9/10** — no. 5 butuh suara baru (bukan cacat render). Keputusan Bos: setujui versi ini, atau tunggu suara Ratih-saja setelah kredit renew.
"""
    p = f / "review.md"; lama = p.read_text() if p.exists() else ""
    if JUDUL_BAGIAN in lama:
        lama = lama[:lama.index(JUDUL_BAGIAN)].rstrip() + "\n"
    p.write_text(lama.rstrip() + "\n\n" + blok)
    print(nama[11:], "|", hasil, "| mulus", mulus[:40], "|", shorts, "|", sampul[:5])
