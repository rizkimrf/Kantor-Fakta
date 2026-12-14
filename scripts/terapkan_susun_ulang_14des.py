"""Ken — terapkan hasil susun ulang DNA 14 Des ke status.json, unggah.json, paket_unggah.md (judul baru yang melengkapi sampul).
Persetujuan lama TIDAK berlaku untuk versi baru (CLAUDE.md, keputusan Bos 10 Des) → tahap kembali ke menunggu_persetujuan.
Pemakaian: python scripts/terapkan_susun_ulang_14des.py
"""
import json, re
from pathlib import Path

R = Path(__file__).resolve().parents[1]
A = R / "antrean"
WAKTU = "2026-12-14T02:40+08:00"
# judul baru hanya bila judul lama mengulang teks sampul atau berupa label seri (aturan sampul no. 7)
JUDUL = {   # hanya yang mengulang kata sampul; M2-06/07/08 sudah berjudul kait di unggah.json (dipertahankan)
    "2026-12-12_pt-09-laila-di-telepon": "Bisikan di telepon memanggil nama penyiar, terakhir namaku",
    "2026-12-14_m2-02-tamu-jam-satu": "Jam satu malam, seorang kakek datang membawa radio Upik",
    "2026-12-14_m2-03-nomor-seri-sama": "Iklan radio itu diunggah 7 tahun lalu, akunnya masih ada",
    "2026-12-16_m2-07-yang-menggantikan": "Adikku hilang 7 tahun lalu supaya aku selamat",   # sampul baru "YANG HILANG MENELEPON"
    "2026-12-17_m2-09-pendengar-terakhir": "Nama terakhir yang dibacakan radio kami ternyata bukan nama",
}
# usulan jadwal: Musim 1 tamat + Musim 2 bagian 1 malam ini, lalu 1 bagian Musim 2 per malam (slot kedua untuk kasus DNA baru)
JADWAL = {
    "2026-12-12_pt-09-laila-di-telepon": "2026-12-14 19:30 WITA", "2026-12-13_m2-01-siaran-belum-disiarkan": "2026-12-14 21:00 WITA",
    "2026-12-14_m2-02-tamu-jam-satu": "2026-12-15 19:30 WITA", "2026-12-14_m2-03-nomor-seri-sama": "2026-12-16 19:30 WITA",
    "2026-12-14_m2-04-siaran-besok": "2026-12-17 19:30 WITA", "2026-12-15_m2-05-gantungan-kentongan": "2026-12-18 19:30 WITA",
    "2026-12-15_m2-06-penyiar-cilik": "2026-12-19 19:30 WITA", "2026-12-16_m2-07-yang-menggantikan": "2026-12-20 19:30 WITA",
    "2026-12-17_m2-08-siaran-tanpa-jeda": "2026-12-21 19:30 WITA", "2026-12-17_m2-09-pendengar-terakhir": "2026-12-22 19:30 WITA",
}


def main():
    for folder, jadwal in JADWAL.items():
        f = A / folder
        st = json.loads((f / "status.json").read_text())
        L = json.loads((f / "linimasa.json").read_text())
        assert L.get("susun_ulang"), f"{folder}: belum disusun ulang"
        if "versi_lama" not in st:
            st["versi_lama"] = {"commit": "e712ed1", "judul": st.get("judul"), "video_asset_id": st.get("video_asset_id"),
                                "thumb_asset_id": st.get("thumb_asset_id"), "rencana_tayang": st.get("rencana_tayang"),
                                "catatan": "versi sebelum susun ulang DNA 14 Des (disetujui Bos 11-13 Des); pulihkan: git checkout e712ed1 -- antrean/" + folder}
        u = json.loads((f / "unggah.json").read_text())
        lama = u["youtube"]["judul"]          # judul YouTube yang sebenarnya (status.json M2-06..09 masih label lama)
        baru = JUDUL.get(folder, lama)
        st["judul"] = baru
        st["tahap"] = "menunggu_persetujuan"
        st["rencana_tayang"] = jadwal
        st.pop("video_asset_id", None); st.pop("thumb_asset_id", None)
        S = L["sampul"]
        st.setdefault("riwayat", []).extend([
            {"waktu": WAKTU, "siapa": "Ken", "teks": (
                f"Susun ulang DNA tanpa kredit ElevenLabs (perintah Bos chat 14 Des 01.06). Urutan baris {L['susun_ulang']['dari_baris']}; "
                f"cepat {L['cepat']}, jeda 0,3, hening + hantaman sebelum puncak, noir, potong keras, judul pembuka & sampul "
                f"'{S['teks'].replace('|', ' ').replace('*', '')}' (adegan {S['adegan']}). Judul: '{lama}' -> '{baru}'.")},
            {"dari": "disetujui", "ke": "menunggu_persetujuan", "oleh": "Ken", "waktu": WAKTU,
             "catatan": "Versi baru berbeda isi; persetujuan lama tidak berlaku (aturan Bos 10 Des). Versi lama di git e712ed1."}])
        (f / "status.json").write_text(json.dumps(st, ensure_ascii=False, indent=2))
        u["jadwal"] = jadwal
        u["youtube"]["judul"] = baru
        d = u["youtube"].get("deskripsi", "")
        m = None   # label seri sudah ada di baris pertama deskripsi semua video
        if m and m.group(0) not in d:   # label seri pindah dari judul ke deskripsi
            u["youtube"]["deskripsi"] = m.group(0).replace(" | ", "") + "\n" + d
        u["sampul"] = "thumbnail.png (1080x1920, sampul DNA 14 Des) — pasang di YouTube/TikTok/Instagram/Facebook"
        (f / "unggah.json").write_text(json.dumps(u, ensure_ascii=False, indent=1))
        pk = f / "paket_unggah.md"
        if pk.exists():
            t = pk.read_text()
            t = re.sub(r"^# Paket unggah MANUAL Bos — .*$", f"# Paket unggah MANUAL Bos — {baru}", t, count=1, flags=re.M)
            t = re.sub(r"^Judul: .*$", f"Judul: {baru}", t, count=1, flags=re.M)
            t = re.sub(r"\*\*Jadwal:\*\* [^·]*·", f"**Jadwal:** {jadwal} ·", t, count=1)
            if m and m.group(0) not in t.split("Deskripsi:", 1)[-1][:200]:
                t = t.replace("Deskripsi:\n```\n", "Deskripsi:\n```\n" + m.group(0).replace(" | ", "") + "\n", 1)
            t = t.replace("Sampul: thumbnail.png.", "Sampul: thumbnail.png (sampul DNA 14 Des — pasang manual di tiap platform, lihat dokumen sampul).")
            pk.write_text(t)
        print(folder, "->", st["tahap"], "|", baru, "|", jadwal)


if __name__ == "__main__":
    main()
