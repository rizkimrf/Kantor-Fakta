"""Bungkus cerita untuk laptop Bos.
python alat/laptop/bungkus_cerita.py <keluaran.zip> [--lengkap] "Cerita 5 - Dipanggil Sekali=laporan/.../k05" ...
Sebelum dibungkus: render final di sini dengan KERTAS_CACHE kosong, lalu scripts/periksa_akhir.py --buat-acuan (contoh gambar, suara, sampul untuk dicocokkan di laptop).
Tiap cerita membawa salinan mesinnya sendiri (bahan.tgz), jadi arsip lama tetap bisa dirender ulang. --lengkap = sertakan ANTREAN.bat, ARSIP.bat, MESIN (pemasangan pertama). --perbaiki = ceritanya dikerjakan PERBAIKI.bat, bukan ANTREAN.bat. --mesin = sertakan pembaruan program MESIN saja (diekstrak menimpa D:\\Radio Kentongan).
PERBAIKAN (Bos 25 Des 12.17): kalau versi lamanya dirender Bos dengan program yang menyimpan histori (paket sesudah 25 Des siang), jalankan alat/laptop/cari_perbaikan.py dulu; laptop hanya menggambar ulang detik yang berubah. Tanpa histori, kirim sebagai cerita utuh.
GERBANG QC (Bos 25 Des 12.03 "kok bisa lolos QC sih"): tidak bisa dibungkus tanpa qc.md dari Dimas yang memuat "PUTUSAN: PASS" dan sidik video yang sama (python bungkus_cerita.py --sidik <folder>)."""
import time, sys, gzip, json, hashlib, re, shutil, tarfile, tempfile, zipfile
from pathlib import Path
R = Path(__file__).resolve().parents[2]; S = Path(__file__).resolve().parent / 'antrean'; luar = Path(sys.argv[1]).resolve(); LENGKAP, PROGRAM = '--lengkap' in sys.argv, '--mesin' in sys.argv; daftar = [q.split('=', 1) for q in sys.argv[2:] if '=' in q]
MESIN = [R / 'data/suara_tokoh.json', R / 'scripts/suasana.py', R / 'studio-aset/tokoh-kentongan.js', R / 'studio-aset/tokoh-kentongan-alt.js', *sorted((R / 'aset/font').glob('*')), *sorted((R / 'studio-aset/kertas').glob('*.py')), *[R / 'studio-aset/cetakan-horor' / n for n in ('mesin.py', 'cetakan.html', 'noir.js', 'rumah.js')],
         *[R / 'scripts' / n for n in ('periksa_akhir.py', 'cek_kertas.py', 'cek_mulus.py', 'cek_monetisasi.py', 'cek_bingkai.py')], R / 'data/variasi_kasus.json']
PEMERIKSA, VERSI = ('periksa_akhir.py', 'cek_kertas.py', 'cek_mulus.py', 'cek_monetisasi.py', 'cek_bingkai.py'), int(time.time())
RIW = Path(__file__).resolve().parent / 'riwayat_bungkus.json'; riw = json.loads(RIW.read_text()) if RIW.exists() else {}   # judul -> [{sidik bahan, sidik video}] yang pernah dikirim ke laptop
def sidik_video(F): return hashlib.sha256(b''.join(p.read_bytes() for p in (*sorted((F / 'acuan').glob('f*.jpg')), F / 'acuan/suara.json', F / 'linimasa.json')) + (F / 'adegan.py').read_text().split('def sampul')[0].encode()).hexdigest()   # 26 Des (temuan Dimas): kode adegan ikut dihitung; dulu perbaikan di antara dua contoh gambar tidak mengubah sidik.   # contoh gambar dan suara sama = videonya sama, cukup sampulnya yang dibuat ulang di laptop
if '--sidik' in sys.argv: print(sidik_video((R / sys.argv[sys.argv.index('--sidik') + 1]).resolve())[:12]); sys.exit()
def polos(t): t.uid = t.gid = 0; t.uname = t.gname = ''; t.mtime = 0; return t
with tempfile.TemporaryDirectory() as t:
    A = Path(t) / 'Radio Kentongan' if LENGKAP else Path(t); C = A / 'CERITA'; C.mkdir(parents=True)
    if LENGKAP: shutil.copytree(S, A, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__', 'catatan.json', 'log.txt', 'bahan')); [(A / n).mkdir(exist_ok=True) for n in ('HASIL', 'ARSIP')]
    if PROGRAM and not LENGKAP: shutil.copytree(S / 'MESIN', A / 'MESIN', ignore=shutil.ignore_patterns('__pycache__', 'catatan.json', 'log.txt', 'bahan', 'histori')); [shutil.copy(S / n, A / n) for n in ('BACA DULU.txt', 'ANTREAN.bat', 'ARSIP.bat', 'CEK.bat', 'PERBAIKI.bat', 'BERSIHKAN.bat')]
    if PROGRAM or LENGKAP: shutil.copy(R / 'scripts/cek_bingkai.py', A / 'MESIN/cek_bingkai.py'); (A / 'MESIN/periksa').mkdir(exist_ok=True); [shutil.copy(R / 'scripts' / n, A / 'MESIN/periksa' / n) for n in PEMERIKSA]; (A / 'MESIN/periksa/versi').write_text(str(VERSI))
    for judul, f in daftar:
        assert re.fullmatch(r'[A-Za-z0-9 ._-]+', judul), 'judul folder hanya huruf, angka, spasi, titik, garis'; F = (R / f).resolve(); D = C / judul; D.mkdir()
        ren = json.loads((F / '_kerja/rencana.json').read_text()); berkas = [F / n for n in ('adegan.py', 'linimasa.json', 'naskah.json', 'naskah_suara.txt', 'status.json', 'unggah.json', 'aset_manifest.md', 'audio/narasi.mp3', 'audio/waktu_kata.json') if (F / n).exists()] + sorted((F / 'audio/ayun').glob('*.npz')) + sorted((F / 'acuan').glob('*'))
        assert (F / 'audio/narasi.mp3').exists(), f'{judul}: suara belum ada'; k_ = json.loads((F / 'linimasa.json').read_text()); assert not (any(abs(v - 1) >= .02 for v in (k_.get('ayun') or {}).values()) and not list((F / 'audio/ayun').glob('*.npz'))), f'{judul}: audio/ayun kosong, jalankan mesin.py --suara-ke dulu'; assert json.loads((F / '_kerja/periksa.json').read_text())['lulus'] and (F / 'acuan/suara.json').exists(), f'{judul}: belum lulus scripts/periksa_akhir.py --buat-acuan'
        qc = (F / 'qc.md').read_text() if (F / 'qc.md').exists() else ''; assert 'PUTUSAN: PASS' in qc and sidik_video(F)[:12] in qc, f'{judul}: belum lulus pemeriksaan Dimas untuk versi ini (qc.md harus memuat "PUTUSAN: PASS" dan sidik {sidik_video(F)[:12]})'
        with open(D / 'bahan.tgz', 'wb') as _f, gzip.GzipFile('', 'wb', 9, _f, mtime=0) as _g, tarfile.open(fileobj=_g, mode='w') as z: [z.add(p, 'kantor/' + str(p.relative_to(R)), filter=polos) for p in MESIN]; [z.add(p, 'cerita/' + str(p.relative_to(F)), filter=polos) for p in berkas]
        sd, sv = hashlib.sha256((D / 'bahan.tgz').read_bytes()).hexdigest(), sidik_video(F); L = riw.setdefault(judul, []); sama = [q['sidik'] for q in L if q['video'] == sv and q['sidik'] != sd]; sd in [q['sidik'] for q in L] or L.append(dict(sidik=sd, video=sv))
        json.dump(dict(judul=judul, sidik=sd, video_sama=sama, durasi=ren['dur'], fps=ren['fps'], bingkai=ren['nf'], ukuran=ren.get('ukuran', [1080, 1920]), periksa=True, pemeriksa=VERSI, **(dict(perbaiki=True) if '--perbaiki' in sys.argv else {}), **(dict(perbaikan=json.loads((F / '_kerja/perbaikan.json').read_text())) if (F / '_kerja/perbaikan.json').exists() else {})), open(D / 'keterangan.json', 'w'), indent=1)
        u = json.loads((F / 'unggah.json').read_text()) if (F / 'unggah.json').exists() else {}; cap = ''
        for nm in ('youtube', 'tiktok', 'instagram', 'facebook'):
            q = u.get(nm)
            if isinstance(q, dict): cap += f'== {nm.upper()} ==\r\n' + '\r\n'.join(l + str(q[k]).replace('\n', '\r\n') for k, l in (('judul', 'JUDUL\r\n'), ('deskripsi', '\r\nDESKRIPSI\r\n'), ('caption', ''), ('teks', ''), ('komentar_tersemat', '\r\nKOMENTAR TERSEMAT\r\n')) if q.get(k)) + '\r\n\r\n'
            elif q: cap += f'== {nm.upper()} ==\r\n' + str(q).replace('\n', '\r\n') + '\r\n\r\n'
        (D / 'caption.txt').write_text(cap, encoding='utf-8', newline=''); (F / 'subtitle.srt').exists() and shutil.copy(F / 'subtitle.srt', D / 'subtitle.srt')
    luar.unlink(missing_ok=True)
    with zipfile.ZipFile(luar, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in sorted(Path(t).rglob('*')): z.write(p, p.relative_to(t))
RIW.write_text(json.dumps(riw, ensure_ascii=False, indent=1)); print(luar, luar.stat().st_size)
