"""Cek naskah tidak sama dengan naskah channel lain (5 kata berurutan) dan tidak mengulang kalimat video kita sendiri (6 kata berurutan).
python scripts/cek_orisinal.py <naskah_suara.txt> ..."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; kata = lambda t: re.findall(r"[a-z0-9]+", re.sub(r"\[[^\]]*\]", " ", t.lower()))
def isi(d):
    if isinstance(d, str): yield d
    elif isinstance(d, (dict, list)):
        for v in (d.values() if isinstance(d, dict) else d): yield from isi(v)
def gram(w, n): return {tuple(w[i:i + n]): i for i in range(len(w) - n + 1)}
lain, teks = {}, 0
for p in [*(R / 'laporan/2026-12-24/data').rglob('*.json')]:
    try: d = json.loads(p.read_text())
    except ValueError: continue
    for t in isi(d):
        w = kata(t)
        if len(w) >= 5: teks += 1; [lain.setdefault(g, p.name) for g in gram(w, 5)]
ucap = lambda p: kata(' '.join(b.split(':', 1)[-1] for b in Path(p).read_text().splitlines())); buruk = 0
for a in sys.argv[1:]:
    a = Path(a).resolve(); w = ucap(a); sama = [(' '.join(g), lain[g]) for g in gram(w, 5) if g in lain]; sendiri = []
    for p in [*(R / 'antrean').glob('*/naskah_suara.txt'), *(R / 'laporan').rglob('naskah_suara.txt')]:
        if p.resolve() != a and p.resolve().parent.name != a.parent.name: q = gram(ucap(p), 6); sendiri += [(' '.join(g), p.parent.name) for g in gram(w, 6) if g in q]
    buruk += bool(sama); print(f'{a.parent.name}: {len(w)} kata; sama dengan channel lain: {sama[:5] or "tidak ada"}; sama dengan video kita: {sorted(set(sendiri))[:4] or "tidak ada"}')
print(f'dibandingkan dengan {teks} teks'); sys.exit(1 if buruk else 0)
