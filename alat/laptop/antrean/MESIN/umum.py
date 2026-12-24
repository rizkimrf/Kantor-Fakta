"""Bagian bersama antrean.py dan arsip.py."""
import fcntl, hashlib, json, os, shutil, sys
from datetime import datetime
from pathlib import Path
AKAR = Path(sys.argv[1]); RUMAH = Path(os.environ.get('RUMAH', '/opt/radio-kentongan')); KERJA = RUMAH / 'kerja'
CERITA, HASIL, ARSIP, MESIN = (AKAR / n for n in ('CERITA', 'HASIL', 'ARSIP', 'MESIN')); CATATAN, BAHAN = MESIN / 'catatan.json', MESIN / 'bahan'
for d in (CERITA, HASIL, ARSIP, BAHAN, KERJA): d.mkdir(parents=True, exist_ok=True)
def sidik(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for q in iter(lambda: f.read(1 << 20), b''): h.update(q)
    return h.hexdigest()
def baca(p, kalau=None):
    try: return json.loads(Path(p).read_text(encoding='utf-8'))
    except (OSError, ValueError): return kalau
def tulis(p, d): t = Path(str(p) + '.baru'); t.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding='utf-8'); os.replace(t, p)
def catat(kunci, **k): c = baca(CATATAN, {}); c.setdefault(kunci, {}).update(k); tulis(CATATAN, c)
def salin(a, b):                                                # salin utuh dulu, baru diberi nama akhir; lalu dicocokkan
    t = Path(b).with_name(Path(b).name + '.sebagian'); shutil.copyfile(a, t); cocok = sidik(a) == sidik(t)
    if not cocok: t.unlink(); raise OSError(f'salinan {Path(b).name} tidak sama dengan aslinya')
    os.replace(t, b)
def kini(): return datetime.now().strftime('%d-%m-%Y %H.%M')
def terarsip():                                                 # {sidik bahan: nama folder arsip}
    return {k['sidik']: p.parent.name for p in ARSIP.glob('*/keterangan.json') if not p.parent.name.endswith('.sebagian') and (k := baca(p)) and k.get('sidik')}
def kunci_tunggal():
    f = open(RUMAH / '.kunci', 'w')
    try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: print('ANTREAN atau ARSIP masih berjalan di jendela lain. Tunggu sampai selesai dulu.'); sys.exit(3)
    return f
