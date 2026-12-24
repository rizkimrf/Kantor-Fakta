"""KAKEK YANG LAGI DANDAN (K07, 24 Des 2026 malam): hantu kita (hitam-putih seperti foto lama) dengan riasan berwarna. Matanya terpejam seperti waktu dimakamkan, jadi ia menggambar mata di kelopaknya
dan senyum dengan lipstik — satu-satunya warna di wajahnya. Saat puncak kelopaknya terangkat. Poros dagu (540,1015), koordinat sama dengan kakek_hantu()."""
from panggung import *
from benda_duka import *
from panggung import _garis_mulut
from pemeran import _puter
FOTO = (.96, .92, .86)
MERAH = '#8a1a20'
def _pita_bibir(sisi, d0=164):
    """pita lipstik di atas/bawah garis mulut; ujungnya melewati pipi"""
    r = np.random.default_rng(17 + sisi); x = np.linspace(540 - d0, 540 + d0, 30); y = _garis_mulut(x); h = (15 * (1 - (np.abs(x - 540) / (d0 + 6)) ** 2.2) + 5) * r.uniform(.82, 1.2, 30); a = [(x[i], y[i] + 1.5 * sisi) for i in range(30)]; b = [(x[i] + r.uniform(-2, 2), y[i] + sisi * h[i]) for i in range(29, -1, -1)]; return poli(*a, *b)
@sprite('lip_atas', 'lip_bawah', 'rouge', 'lid_ki', 'lid_ka', 'hitam_ki', 'hitam_ka', 'bedak')
def _riasan():
    o = {}
    for nm, s in (('lip_atas', -1), ('lip_bawah', 1)): K = Sprite(); K.datar(_pita_bibir(s), kertas(MERAH, .16, .06), kasar=2.6, alpha=.95); o[nm] = K.jadi((540, 1015))
    K = Sprite(); g = lambda x, y, a, b: np.exp(-(((XX - x) / a) ** 2 + ((YY - y) / b) ** 2) * 1.5).astype(np.float32); m = np.clip(g(424, 872, 40, 36) + g(656, 872, 40, 36), 0, 1); K._atas(np.float32([.24, .22, .74]), m * .50); o['rouge'] = K.jadi((540, 1015))
    K = Sprite(); m = np.clip(g(540, 640, 120, 62) * .8 + g(430, 840, 60, 60) * .6 + g(650, 840, 60, 60) * .6 + g(540, 990, 80, 26) * .5, 0, 1) * (.75 + .25 * np.sin(XX / 9.0) * np.sin(YY / 11.0)); K._atas(np.float32([1.05, 1.12, 1.16]), m.astype(np.float32) * .34); o['bedak'] = K.jadi((540, 1015))
    for nm, cx, sd, (px, py) in (('ki', 462, 5, (-9, -7)), ('ka', 618, 8, (11, 9))):
        r = np.random.default_rng(sd); K = Sprite(); K.lapis(E(cx, 776, 60, 47), kertas('#b4ab98', .07, .03), by=4, bl=6, ba=.6, tepi=.12, dalam=.75); K.datar(G(5, (cx - 56, 790), (cx - 30, 822, cx + 30, 822, cx + 56, 790)), kertas('#3a3028'), alpha=.85)
        n = 16; q = [(cx + (43 + r.uniform(-4, 4)) * math.cos(math.tau * i / n), 772 + (31 + r.uniform(-3.4, 3.4)) * math.sin(math.tau * i / n)) for i in range(n)]
        K.datar(poli(*q), kertas('#cbc3b1', .07, .03), kasar=1.6, alpha=.9); K.datar(lambda c, q=q: (c.set_line_width(5.2), c.move_to(*q[0]), [c.line_to(*v) for v in q[1:] + [q[0], q[1]]], c.stroke()), kertas('#1b1411', .1), kasar=1.8); K.datar(E(cx + px, 772 + py, 15.5, 14.5), kertas('#1b1411', .1), kasar=2.0)
        K.datar(banyak(*[G(4.2, (cx + 36 * a, 772 - 31 * math.sqrt(max(.05, 1 - a * a)) - 1), (cx + 49 * a + r.uniform(-3, 3), 772 - 31 * math.sqrt(max(.05, 1 - a * a)) - 17 - 5 * (1 - abs(a)))) for a in ((-.74, -.2, .3) if nm == 'ki' else (-.5, .1, .46, .8))]), kertas('#1b1411'), kasar=1.2); o[f'lid_{nm}'] = K.jadi((cx, 731))
        K = Sprite(); K.lapis(E(cx, 776, 52, 41), kertas('#050404', .02), by=0, ba=0, tepi=0, dalam=0); o[f'hitam_{nm}'] = K.jadi((cx, 776))
    return o
@sprite('lipstik', 'noda_senyum', 'sisir_kayu')
def _alat():
    o = {}; K = Sprite(); K.lapis(poli((520, 900), (560, 900), (562, 1010), (518, 1010)), kertas('#2a2320', .06, .05), by=6, bl=7); K.lapis(poli((522, 872), (558, 872), (558, 904), (522, 904)), kertas('#b08a48', .07, .08), by=3, bl=4, tepi=.5); K.lapis(P(('M', 526, 874), ('L', 526, 822), ('C', 532, 806, 548, 798, 554, 804), ('L', 554, 874), ('Z',)), kertas(MERAH, .10), by=3, bl=4, tepi=.35); o['lipstik'] = K.jadi((542, 804))
    r = np.random.default_rng(3); K = Sprite(); xs = np.linspace(-150, 150, 26); g = lambda x: -.0042 * x * x + r.uniform(-2.5, 2.5); a = [(540 + x, 1000 + g(x)) for x in xs]; b = [(540 + x, 1000 + g(x) + 15 * (1 - (abs(x) / 165) ** 2) + 7) for x in xs[::-1]]; K.datar(poli(*a, *b), kertas(MERAH, .2, .08), kasar=3.2, alpha=.92)
    for x in (-62, 62): K.datar(poli((540 + x - 9, 858), (540 + x + 7, 854), (540 + x + 10, 914), (540 + x - 6, 918)), kertas(MERAH, .2, .08), kasar=3.2, alpha=.92)
    o['noda_senyum'] = K.jadi((540, 940)); K = Sprite(); K.lapis(kotak(440, 900, 200, 26, 8), kertas('#6b4630', .08, .14), by=5, bl=6); K.lapis(banyak(*[kotak(446 + i * 11, 922, 5, 46) for i in range(18)]), kertas('#6b4630', .08, .14), by=3, bl=4, ba=.5); o['sisir_kayu'] = K.jadi((540, 912)); return o
@sprite('oh_kepala', 'ot_badan')
def _toni_foto():
    c0 = (1, 540, 960, 540, 960); return dict(oh_kepala=gabung([(S['om_kepala'], dict(cam=c0)), (S['om_alis'], dict(cam=c0)), (S['om_m0'], dict(cam=c0))], (540, 1015), rona('#cfc7b6', .0, 1.22)), ot_badan=gabung([(S['tb_om'], dict(cam=c0))], S['tb_om']['p'], rona('#cfc7b6', .0, 1.25)))
def _potong(sp, x0=None, x1=None):
    """sebagian sprite saja (kolom x0..x1, koordinat kanvas) — untuk lipstik yang sedang digambar"""
    a = 0 if x0 is None else max(0, int(x0 - sp['x'])); b = sp['im'].shape[1] if x1 is None else max(a + 1, min(sp['im'].shape[1], int(x1 - sp['x']))); return dict(im=sp['im'][:, a:b], x=sp['x'] + a, y=sp['y'], p=sp['p'])
def riasan(im, cam, xy, s, t, r, buka=0.0, melek=0.0, pin=(0, 0), alpha=1.0, lukis=(1.0, 1.0), rouge=1.0, atas=True, bawah=True):
    """semua riasan di atas wajah hitam-putih; lukis = (sisi kiri, sisi kanan) 0..1 seberapa jauh lipstiknya sudah digambar"""
    c = di(cam, (540, 1015), xy, s); k = dict(rot=r, p=(540, 1015), cam=c, alpha=alpha); a, b = math.cos(r), math.sin(r); d = 1.5 * halus(t, 1.3) + 74 * buka; L = lambda n: _potong(S[n], 540 - 6 - 170 * lukis[0], 540 + 6 + 170 * lukis[1])
    if bawah: tempel(im, L('lip_bawah'), dx=-b * d, dy=a * d, **k)
    if not atas: return
    tempel(im, S['bedak'], **k); tempel(im, S['rouge'], **{**k, 'alpha': alpha * rouge}); tempel(im, L('lip_atas'), **k)
    for q, cx in (('ki', 462), ('ka', 618)):
        ox, oy = _puter((540, 1015), (cx, 776), r)
        if melek > .01:
            tempel(im, S[f'hitam_{q}'], dx=ox, dy=oy, rot=r, sy=min(1, .25 + melek), cam=c, alpha=alpha * min(1, 3 * melek)); tempel(im, S['titik'], dx=ox + cx - 540 + pin[0] + 1.4 * halus(t, 2.3, cx), dy=oy + 6 + pin[1], cam=c, alpha=alpha * eio((melek - .35) / .4))
        ox, oy = _puter((540, 1015), (cx, 731), r); tempel(im, S[f'lid_{q}'], dx=ox, dy=oy, rot=r, sy=max(.10, 1 - .90 * melek), cam=c, alpha=alpha * (1 - eio((melek - .55) / .4)))
def kakek_rias(im, cam, xy, s=1.0, t=0, rot=0.0, buka=0.0, melek=0.0, pin=(0, 0), alpha=1.0, lukis=(1.0, 1.0), rouge=1.0):
    """wajah Kakek hitam-putih, terpejam, dengan mata & senyum yang digambar"""
    c = di(cam, (540, 1015), xy, s); r = rot + .014 * halus(t, .9); d = 74 * buka + 1.5 * halus(t, 1.3); k = dict(rot=r, p=(540, 1015), cam=c, alpha=alpha); a, b = math.cos(r), math.sin(r)
    if buka > .02: tempel(im, S['gh_rongga'], **{**k, 'sx': 1.0, 'sy': .50 + .50 * buka, 'dx': -b * (912 - 1015) * (1 - (.50 + .50 * buka)), 'dy': a * (912 - 1015) * (1 - (.50 + .50 * buka))})
    tempel(im, S['gh_rahang'], dx=-b * d, dy=a * d, **k); riasan(im, cam, xy, s, t, r, buka, alpha=alpha, lukis=lukis, atas=False); tempel(im, S['gh_atas'], **k); riasan(im, cam, xy, s, t, r, buka, melek, pin, alpha, lukis, rouge, bawah=False)
def toni_rias(im, cam, xy, s=1.0, t=0, rot=0.0, melek=0.0, pin=(0, 0), alpha=1.0, lukis=(1.0, 1.0), rouge=1.0, badan=False):
    """Om Toni yang sudah ikut jadi hitam-putih dan didandani"""
    r = rot + .012 * halus(t, 1.0, 5); c = di(cam, (540, 1015), xy, s)
    if badan: tempel(im, S['ot_badan'], cam=di(cam, (540, S['tb_om']['p'][1] - UK['om']['hip']), (xy[0], xy[1] + 8 * s), s), alpha=alpha)
    tempel(im, S['oh_kepala'], rot=r, p=(540, 1015), cam=c, alpha=alpha); riasan(im, cam, xy, s, t, r, 0, melek, pin, alpha, lukis, rouge)
def titik_bibir(cam, xy, s, r, sisi, p):
    """letak ujung lipstik (koordinat dunia) saat sisi (-1 kiri, 1 kanan) sudah digambar sejauh p"""
    x = 540 + sisi * 164 * p; y = float(_garis_mulut(np.float64(x))); a, b = math.cos(r), math.sin(r); u, v = x - 540, y - 1015; return xy[0] + s * (a * u - b * v), xy[1] + s * (b * u + a * v)
def tangan_lipstik(im, cam, uj, s, t, n='tw', rot=-.55, alpha=1.0, potong=None):
    """tangan memegang lipstik; uj = letak ujung lipstik"""
    k = .62 * s; q = rot + .25; ux, uy = uj[0] - 150 * k * math.sin(q), uj[1] + 150 * k * math.cos(q); w = (ux + 26 * k * math.cos(rot) - 292 * k * math.sin(rot), uy + 26 * k * math.sin(rot) + 292 * k * math.cos(rot))
    tempel(im, S['lipstik'], dx=uj[0] - 542, dy=uj[1] - 804, sx=k, rot=rot + .25, cam=cam, alpha=alpha); tangan(im, cam, n, w, k, rot, .55, [.62, .74, .82, .88, .30], t, gerak=.5, alpha=alpha, potong=potong)
