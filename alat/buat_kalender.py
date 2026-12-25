"""Susun isi tab Kalender Kantor Visual (kantor/kalender) dari unggah.json tiap cerita -> _kv/kalender.json. Tulis dengan db_write_files (set, ifVersion terbaru).
JADWAL di bawah = satu-satunya tempat mengubah tanggal, jam, tahap, dan catatan. `tahap` baru dianggap lebih baru daripada tanda Bos hanya bila `tahap_waktu` diperbarui."""
import json, datetime
from pathlib import Path
R = Path(__file__).resolve().parents[1]; V5 = R / 'laporan/2026-12-24/kerja/v5'; N = R / 'laporan/2026-12-25/naskah'
JADWAL = [  # id, folder antrean, tanggal, jam, judul, tahap, tahap_waktu, sumber teks, catatan
 ('cerita-6', '2026-12-23_k06-potong-kuku-malam', '2026-12-24', '20.30', 'Cerita 6 · Potong Kuku Malam', 'Tayang', '2026-12-24T19:45:09Z', V5 / 'k06', 'Sudah tayang. Komentar tersemat belum terpasang di YouTube (0 komentar): salin dari kartu ini, lalu sematkan. Sampul baru juga ada di sini.'),
 ('cerita-7', '2026-12-23_k07-cermin-ditutup-kain', '2026-12-25', '19.30', 'Cerita 7 · Cermin Ditutup Kain', 'Siap upload', '2026-12-24T12:00:00Z', V5 / 'k07', 'Judul dan komentar tersemat BARU (25 Des, hasil riset). Pakai sampul baru di kartu ini.'),
 ('cerita-5', '2026-12-22_k05-dipanggil-sekali', '2026-12-25', '21.00', 'Cerita 5 · Dipanggil Sekali', 'Siap upload', '2026-12-24T16:51:57Z', V5 / 'k05', 'Judul dan komentar tersemat BARU (25 Des, hasil riset). Videonya di laptop, folder HASIL. Pakai sampul baru di kartu ini.'),
 ('cerita-8', 'cerita-8-sebentar', '2026-12-26', '19.30', 'Cerita 8 · Sebentar', 'Render', '2026-12-25T02:55:00Z', N / 'c08', 'Suara direkam 25 Des 09.54. Paket laptop: Cerita 8 - Sebentar.zip di chat. Ekstrak ke D:\\Radio Kentongan, lalu klik ANTREAN.bat.'),
 ('cerita-9', 'cerita-9-boros', '2026-12-27', '19.30', 'Cerita 9 · Boros', 'Render', '2026-12-25T02:55:00Z', N / 'c09', 'Suara direkam 25 Des 09.54. Paket laptop: Cerita 9 - Boros.zip di chat. Ekstrak ke D:\\Radio Kentongan, lalu klik ANTREAN.bat.'),
 ('cerita-10', 'cerita-10-nanti-dijemput', '2026-12-31', '21.00', 'Cerita 10 · Nanti Dijemput', 'Naskah', '2026-12-24T16:40:00Z', N / 'c10', 'Khusus malam tahun baru. Naskah final. Suara direkam 29-30 Desember.'),
]
D = []
SAMPUL = {'cerita-5': '/_blob/c8f6ea5073c0f068a4326bec7e8b1126', 'cerita-6': '/_blob/42ab80531d3625c3a355046a9cdf946b', 'cerita-7': '/_blob/07109e68cb33636d86ef040a20926509', 'cerita-8': '/_blob/cb939cd7b9c131fc4c4fd53df2b09fd8', 'cerita-9': '/_blob/cfcfce98eb283d037616cbb9df37e8dc'}   # aset Kantor Visual; sampul 25 Des yang utuh di petak 3:4
for id_, folder, tgl, jam, judul, tahap, waktu, src, cat in JADWAL:
    u = json.loads((src / 'unggah.json').read_text()); y = u['youtube']; p = u.get('pendukung', {}); tt, ig = u['tiktok']['caption'], u['instagram']['caption']; assert ig == u['facebook']['caption'], f'{id_}: caption IG dan FB berbeda'
    teks = [['Judul YouTube', y['judul']], ['Deskripsi YouTube', y['deskripsi']], ['Komentar tersemat', y['komentar_tersemat']]] + ([['Caption TikTok, Instagram & Facebook', tt]] if tt == ig else [['Caption TikTok', tt], ['Caption Instagram & Facebook', ig]])
    dk = ([['Threads', p['threads']]] if p.get('threads') else []) + ([[f"Story (stiker: {p.get('stiker_pilihan', '-')})", p['story']]] if p.get('story') else []) + [[f"Balasan bila {q['bila']}", q['balas']] for q in p.get('balasan_siap', [])]
    D.append(dict(id=id_, folder=folder, tanggal=tgl, jam=jam, judul=judul, tahap=tahap, tahap_waktu=waktu, catatan=cat, teks=teks, pendukung=dk, **({'thumb_url': SAMPUL[id_]} if id_ in SAMPUL else {})))
o = dict(diperbarui=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), catatan='Jam kantor: 09.47 produksi · 18.17 evaluasi · 19.30 waktunya unggah (WITA).', daftar=D); (R / '_kv/kalender.json').write_text(json.dumps(o, ensure_ascii=False)); print(len(D), 'cerita', len(json.dumps(o)), 'bita')
