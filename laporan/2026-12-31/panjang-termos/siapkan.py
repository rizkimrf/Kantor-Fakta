"""Berkas pendamping Tujuh Termos Hajatan dari naskah, linimasa, dan kemasan. Jalankan sesudah mesin.py --cek 0."""
import json, re
from pathlib import Path
I = Path(__file__).parent; F = I / 'jadi'; R = json.loads((F / '_kerja/rencana.json').read_text()); H = json.loads((F / '_kerja/linimasa_hasil.json').read_text()); L = json.loads((F / 'linimasa.json').read_text()); B = [b for b in (F / 'naskah_suara.txt').read_text().splitlines() if b.strip()]
BAB = [(0, 'Satu jadi dua'), (12, 'Cuma sekali'), (20, 'Yang ditanya Rara'), (25, 'Sebesar uang logam'), (36, 'Halo, Nur'), (47, 'Obat'), (52, 'Malam pertama'), (60, 'Pagar kecil'), (71, 'Malam ketujuh'), (86, 'Rumah belakang')]
teks = [re.sub(r'\[[^\]]*\]\s*', '', b.split(':', 1)[1]).strip() for b in B]; assert len(H['baris']) == len(B) == 92
w = lambda t: f'{int(t) // 60}:{int(t) % 60:02d}'; seg = [(0 if i == 0 else H['baris'][i]['t0'], n) for i, n in BAB]; bab = '\n'.join(f'{w(a)} {n}' for a, n in seg); assert all(b[0] - a[0] >= 10 for a, b in zip(seg, seg[1:]))
N = json.loads((I / 'naskah.json').read_text()); N['adegan'] = [dict(dtk=[round(h['t0'], 1), round(h['t1'], 1)], narasi=t, visual=', '.join([L['baris'][i]['adegan'], *[p['adegan'] for p in L['baris'][i].get('potong', [])]]), pembicara=h['siapa'], **(dict(twist=True) if i in (29, 44, 64, 67, 81, 89) else {})) for i, (h, t) in enumerate(zip(H['baris'], teks))]
N['kasus']['kejadian_pertama'] = dict(detik=0.0, apa='termos yang cuma ada satu di kampung, detik 7 sudah ada dua'); N['kasus']['orisinal'] = 'Cerita karangan tim; cek_orisinal 31 Des: tidak ada kalimat yang sama dengan 4.290 teks lain.'; (F / 'naskah.json').write_text(json.dumps(N, ensure_ascii=False, indent=1))
U = json.loads((I / 'unggah.json').read_text()); y = U['youtube']; d = y['deskripsi'].split('\n\n'); y['deskripsi'] = '\n\n'.join([d[0], d[1], bab, d[-1]]); y['iklan_tengah'] = [w(H['baris'][i]['t0']) for i in (36, 52, 71)]; y['tag'] = [*dict.fromkeys(y['tag'] + ['hantu tetangga', 'misteri tetangga'])]; (F / 'unggah.json').write_text(json.dumps(U, ensure_ascii=False, indent=1))
s = lambda t: f'{int(t) // 3600:02d}:{int(t) % 3600 // 60:02d}:{int(t) % 60:02d},{int(t * 1000) % 1000:03d}'
(F / 'subtitle.srt').write_text('\n'.join(f"{i}\n{s(max(0, c['a']))} --> {s(c['b'])}\n{' '.join(c['kata'])}\n" for i, c in enumerate(R['cap'], 1)), encoding='utf-8')
(F / 'aset_manifest.md').write_text('# Manifes aset — Tujuh Termos Hajatan (video panjang 3, gaya kertas sobek & batik)\nSemua gambar: kode sendiri (`studio-aset/kertas/tenda.py`, `adegan.py`); semua tokoh rancangan sendiri (Rara, Nenek, Om, Mbah Karsih memakai kepala Buyut milik kita, Pak Darmo). Motif kawung dan parang digambar dari bentuk dasar. Tulisan tangan (Karsih, Tumirah, Obat, Bayu) digambar goresan demi goresan. Semua efek bunyi dan musik, termasuk musik hajatan ("orkes": melodi dan ketukan buatan sendiri), disintesis `mesin.py`. Suara: ElevenLabs eleven_v4 (akun Bos), direkam 31 Des 2026. Huruf: Poppins (lisensi terbuka OFL). Tanpa rekaman, foto, musik, atau gambar pihak lain.\n')
(F / 'cek_fakta.md').write_text('''# Cek naskah — Tujuh Termos Hajatan (Ken, 31 Des 2026)
- Fiksi penuh; "Cerita fiksi. Semua tokoh dan kejadian rekaan." di semua platform. Kampung dan orangnya karangan.
- Umur: Rara 8 tahun di 2003, 31 tahun di 2026. Cocok dengan Tujuh Piring.
- Hari: malam ketujuh = malam Jumat (Kamis malam), jadi malam pertama = Jumat malam. Kalender sobek di rumah Mbah berhenti di "Jumat 1" (1 Agustus 2003 memang hari Jumat). Ditemukan sore hari kelima: "sudah lima hari".
- Hitungan termos: pagi sesudah malam kedua 2, ketiga 3, keempat 4, sore hari kelima 5 di meja, keenam di pangkuan Mbah, ketujuh di pangkuan Om Bayu. Cocok dengan gambar dan kalender.
- Wartel masih umum di 2003.
- Pita Rara: diberikan malam keempat; sesudah itu Rara tidak memakai pita; pitanya di gagang termos keenam.
- Aman untuk iklan: tanpa darah, luka, atau kekerasan; Mbah digambarkan seperti tertidur; Om Bayu selamat. Obat hanya disebut "obat sesak", tanpa nama atau dosis.
- Tidak menuduh orang atau adat: yang salah satu keputusan menutup jalan keluar tetangga.
- Orisinal: cek_orisinal bersih.
''')
print(bab, y['iklan_tengah'], len(R['cap']), 'teks')
