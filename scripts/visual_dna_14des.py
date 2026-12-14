"""Ken 14 Des 14.05 — keputusan Bos: "pakai versi ini saja, hanya rubah gaya visual nya saja dengan dna baru".
Cerita & suara ASLI (versi yang Bos setujui, git e712ed1) dipertahankan utuh: urutan, kalimat, cepat, jeda tidak diubah.
Yang diganti hanya visual DNA: sampul DNA + judul pembuka detik 0-3 (C5), bidikan pembuka = benda sampul, noir, subtitle DNA,
label tanpa "Bagian" muncul detik 3, potong keras. Lalu `pecah_bidikan.py` + `setel_sampul.py` + render (scripts/lanjut_render_14des.sh).
Pakai: python3 scripts/visual_dna_14des.py   (mengambil sampul yang sudah disetel dari linimasa sekarang sebelum dipulihkan)"""
import json, subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]; A = R / "antrean"
FOLDER = ["2026-12-12_pt-09-laila-di-telepon", "2026-12-13_m2-01-siaran-belum-disiarkan", "2026-12-14_m2-02-tamu-jam-satu",
          "2026-12-14_m2-03-nomor-seri-sama", "2026-12-14_m2-04-siaran-besok", "2026-12-15_m2-05-gantungan-kentongan",
          "2026-12-15_m2-06-penyiar-cilik", "2026-12-16_m2-07-yang-menggantikan", "2026-12-17_m2-08-siaran-tanpa-jeda",
          "2026-12-17_m2-09-pendengar-terakhir"]
for n in FOLDER:
    f = A / n
    kini = json.loads((f / "linimasa.json").read_text())
    rencana = json.loads((f / "susun_ulang.json").read_text())["linimasa"]
    sampul, judul_awal = kini["sampul"], kini.get("judul_awal") or rencana["judul_awal"]
    ancaman = kini["baris"][0].get("ancaman", "")
    subprocess.run(["git", "checkout", "e712ed1", "--", f"antrean/{n}/naskah_suara.txt", f"antrean/{n}/audio/narasi.mp3",
                    f"antrean/{n}/audio/waktu_kata.json", f"antrean/{n}/linimasa.json"], cwd=R, check=True)
    L = json.loads((f / "linimasa.json").read_text())
    L.update({"gaya_visual": "noir", "gaya_sub": "dna", "label": rencana["label"], "label_mulai": 3, "judul_awal": judul_awal,
              "sampul": sampul, "potong_tr": 0, "potong_gerak": "geser", "hook_penuh": True})
    b0 = L["baris"][0]
    b0.update({"adegan": sampul["adegan"], "gerak": "tajam", "tr": 0, "ancaman": ancaman})
    b0["potong"] = [p for p in b0.get("potong", []) if p.get("adegan") != sampul["adegan"]]
    L["susun_ulang"] = {"mode": "visual_saja", "dari_baris": list(range(len(L["baris"]))),
                        "catatan": "Bos 14 Des 14.01: cerita & suara asli e712ed1, hanya gaya visual DNA"}
    (f / "linimasa.json").write_text(json.dumps(L, ensure_ascii=False, indent=1))
    (f / "_kerja/pecah_ok").unlink(missing_ok=True)
    log = f / "_kerja/susun_log.txt"
    if log.exists(): log.write_text(log.read_text().replace("\nselesai v2 ", "\nselesai v2a "))
    print(n[11:], "| sampul", sampul["adegan"], "|", judul_awal["teks"] if isinstance(judul_awal, dict) else judul_awal)
