"""TUJUH PIRING (video panjang 1): warung Nenek di seberang Stasiun Tegal, tamu-tamu 1998, piring, bangku."""
from lebar import *
from pemeran import _pria
from pagar import IB, _ibu_badan, _tangan_ib, _ibu_kepala, _pj, orang_ibu
from tokoh import _leher, _sandal, _redup, _jalur
import inspect, tangan as _TG
FOTO = (.96, .92, .86)
# ---------------------------------------------------------------- pemeran video ini. Hantu 1998 = hitam-putih seperti foto lama; Bapak basah kebiruan
BR_ = ('badan', 'kepala', 'pki', 'pka', 'kki', 'kka', 'alis', 'm0', 'm1')
PR = dict(ku=dict(kulit='#8d877b', gelap='#645e54', baju=('lurik', '#6f6a60', '#57524a'), kerah='#7a7468', rambut='jabrik', kumis='', celana='#4e4a43'),
          sb=dict(kulit='#a19b8f', gelap='#736d62', baju=('lurik', '#7d776b', '#5b564c'), kerah='#8c8679', rambut='putih', kumis='putih', tua=True, celana='#5d584f'),
          tx=dict(kulit='#8a8478', gelap='#625c52', baju=('kawung', '#5b564e', '#726c61'), kerah='#4f4b44', rambut='klimis', kumis='tipis', celana='#44413b'),
          tc=dict(kulit='#979185', gelap='#6b655a', baju=('parang', '#67625a', '#7f796e'), kerah='#5a554d', rambut='belah', kumis='tipis', celana='#4a463f'),
          bw=dict(kulit='#a9a8a0', gelap='#75746c', baju=('kawung', '#4a5054', '#5f676b'), kerah='#42484b', rambut='belah', kumis='', celana='#393e41'),
          ba=dict(kulit='#b0805f', gelap='#855c44', baju=('kawung', '#3c5560', '#5e7a82'), kerah='#33474f', rambut='belah', kumis='', celana='#3a3f40'),
          bc=dict(kulit='#8f6347', gelap='#684530', baju=('lurik', '#8a6a3c', '#5f4727'), kerah='#a08455', rambut='klimis', kumis='tipis', celana='#4a4a42'),
          dn=dict(kulit='#b98b69', gelap='#8d654b', baju=('kawung', '#2d5650', '#4e8276'), kerah='#1f3d39', rambut='jabrik', kumis='', celana='#3b3a44'))
for _n, _q in PR.items(): UK[_n] = dict(hip=446, bahu=(112, 68), L=(204, 196), kulit=_q['kulit'])
def _kain(q, s=1.0): m, a, b = q['baju']; return pola({'lurik': lurik(int(34 * s), .32), 'kawung': kawung(int(54 * s)), 'parang': parang(int(58 * s))}[m], a, b)
def _pr_muka(n): q = PR[n]; return _pria(n, q['kulit'], q['gelap'], _kain(q, 1.2), kertas(q['kerah']), q['rambut'], q['kumis'], q.get('tua', False))
def _pr_tubuh(n):
    q = PR[n]; b = 138; K = Sprite(); K.lapis(P(('M', X(-b), Y(78)), ('C', X(-b + 6), Y(30), X(-90), Y(16), X(-52), Y(12)), ('L', X(52), Y(12)), ('C', X(90), Y(16), X(b - 6), Y(30), X(b), Y(78)), ('C', X(b - 6), Y(220), X(b - 6), Y(340), X(b), Y(480)), ('C', X(70), Y(492), X(-70), Y(492), X(-b), Y(480)), ('C', X(-b + 6), Y(340), X(-b + 6), Y(220), X(-b), Y(78)), ('Z',)), _kain(q), by=14, bl=16); _leher(K, _redup(q['kulit'], .82), 78)
    K.datar(G(4, (X(0), Y(90)), (X(0), Y(486))), kertas('#1d1713'), alpha=.55); K.lapis(banyak(*[E(X(0), Y(y), 6.5, 6.5) for y in (150, 230, 310, 390)]), kertas(q['kulit']), by=3, bl=3)
    for s in (-1, 1): K.lapis(P(('M', X(s * 50), Y(2)), ('L', X(0), Y(82)), ('L', X(s * 34), Y(122)), ('L', X(s * 92), Y(30)), ('Z',)), kertas(q['kerah'], .06), by=5, bl=6)
    o = {f'tb_{n}': K.jadi((NX, NY + 446))}; K = Sprite(); h = 446; _sandal(K, (-62, 62), h + 498, q['kulit'])
    for s in (-1, 1): K.lapis(P(('M', X(s * 60 - 60), Y(h - 20)), ('L', X(s * 60 + 60), Y(h - 20)), ('L', X(s * 62 + 45), Y(h + 480)), ('L', X(s * 62 - 45), Y(h + 480)), ('Z',)), kertas(q['celana'], .08, .05), by=9, bl=10)
    o[f'tk_{n}'] = K.jadi((NX, NY + h)); K = Sprite()
    for s in (-1, 1): K.lapis(P(('M', X(s * 74 - 46), Y(h + 60)), ('L', X(s * 74 + 46), Y(h + 60)), ('L', X(s * 78 + 38), Y(h + 372)), ('L', X(s * 78 - 38), Y(h + 372)), ('Z',)), kertas(q['celana'], .08, .05), by=9, bl=10)
    _sandal(K, (-78, 78), h + 388, q['kulit'])
    for s in (-1, 1): K.lapis(P(('M', X(s * 62 - 66), Y(h - 34)), ('L', X(s * 62 + 66), Y(h - 34)), ('C', X(s * 72 + 74), Y(h + 40), X(s * 78 + 66), Y(h + 96), X(s * 78 + 52), Y(h + 118)), ('L', X(s * 78 - 52), Y(h + 118)), ('C', X(s * 78 - 66), Y(h + 96), X(s * 72 - 66), Y(h + 40), X(s * 62 - 66), Y(h - 34)), ('Z',)), kertas(_redup(q['celana'], 1.12), .08, .05), by=14, bl=15, ba=.7)
    o[f'tk_{n}_duduk'] = K.jadi((NX, NY + h)); K = Sprite(); L = 400; a, b, lg = 38, 25, .62 * 400
    K.lapis(P(('M', X(-b - 5), Y(lg - 40)), ('L', X(b + 5), Y(lg - 40)), ('C', X(b + 3), Y(L * .8), X(b), Y(L * .9), X(b - 2), Y(L + 16)), ('L', X(-b + 2), Y(L + 16)), ('C', X(-b), Y(L * .9), X(-b - 3), Y(L * .8), X(-b - 5), Y(lg - 40)), ('Z',)), kertas(q['kulit'], .06, .03), by=9, bl=10, dalam=.28)
    e = a - (a - b - 5) * min(1, lg / L); K.lapis(P(('M', X(-a), Y(6)), ('C', X(-a), Y(-26), X(a), Y(-26), X(a), Y(6)), ('L', X(e + 3), Y(lg)), ('C', X(e * .4), Y(lg + 7), X(-e * .4), Y(lg + 7), X(-e - 3), Y(lg)), ('Z',)), _kain(q), by=9, bl=10, dalam=.28); K.lapis(P(('M', X(-e - 5), Y(lg - 13)), ('L', X(e + 5), Y(lg - 13)), ('L', X(e + 4), Y(lg + 5)), ('L', X(-e - 4), Y(lg + 5)), ('Z',)), kertas(q['kerah']), by=3, bl=4, ba=.5); o[f'tl_{n}'] = K.jadi((NX, NY)); return o
def _daf(nm, f, isi, dasar):
    f.kunci, f.sumber = nm, dasar; sprite(*isi)(f)
for _n in PR:
    _s = str(PR[_n]); _daf(f'prm_{_n}', (lambda n=_n: _pr_muka(n)), [f'{_n}_{q}' for q in BR_], _s + 'muka'); _daf(f'prt_{_n}', (lambda n=_n: _pr_tubuh(n)), [f'tb_{_n}', f'tk_{_n}', f'tk_{_n}_duduk', f'tl_{_n}'], _s + 'tubuh'); _daf(f'prg_{_n}', (lambda n=_n: __import__('tokoh')._tgn(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 'tangan')
# perempuan: pb = buruh pabrik (1998), pd = pedagang pasar (1998), rd = Rara umur 31, nm = Nenek muda tidak dipakai
IB.update(pb=dict(kulit='#a59f93', gelap='#77716a', rambut='#35322f', baju=('#75716a', '#7d7972'), bawah=('#55514a', '#5b574f'), kerah='#b3ae a2'.replace(' ', ''), mata='#e6e2d8', bibir='#6b625b'), pd=dict(kulit='#8f897d', gelap='#655f55', rambut='#6a665f', baju=('#5f5a52', '#8a8478'), bawah=('#4c4841', '#6a655b'), kerah='#969084', mata='#e6e2d8', bibir='#59514b'), rd=dict(kulit='#c08c66', gelap='#94664a', rambut='#2b2024', baju=('#9c6d2c', '#c79a4c'), bawah=('#5b3a26', '#8d6844'), kerah='#e0d0aa', mata='#efe8d6', bibir='#94483f'))
for _n in ('pb', 'pd', 'rd'):
    UK[_n] = dict(hip=430, bahu=(100, 66), L=(192, 186), kulit=IB[_n]['kulit']); _s = str(IB[_n])
    _daf(f'ibb_{_n}', (lambda n=_n: _ibu_badan(n)), [f'tb_{_n}', f'tk_{_n}', f'tl_{_n}'], _s + 'b'); _daf(f'ibt_{_n}', (lambda n=_n: _tangan_ib(n)), [f'tt_{_n}_bulat', f'tt_{_n}_buka'], _s + 't'); _daf(f'ibk_{_n}', (lambda n=_n: _ibu_kepala(n)), [f'{_n}_{q}' for q in _pj(_n)], _s + 'k')
_TG.daftar('tbw', '#a9a8a0', '#5b5a54', '#d3d0c6', 1.04, 1.04, lengan=.95); _TG.daftar('tku', '#8d877b', '#4c473f', '#b9b3a6', 1.0, 1.08); _TG.daftar('tdn', '#b98b69', '#76523c', '#dcb494', 1.0, 1.02); _TG.daftar('trd', '#c08c66', '#875d43', '#dfa694', .98, .94)
def tokohL(im, cam, n, xy, s, t, kepala=None, **k):
    """satu pintu untuk semua tokoh: perempuan memakai kepala Ibu, yang lain kepala pria/Nenek/Rara"""
    if n in IB: return orang_ibu(im, cam, n, xy, s, t, kepala=kepala, **k)
    if n in PR and k.get('kaki') == 'duduk': h = UK[n]['hip'] * s; tempel(im, S[f'tk_{n}_duduk'], dx=xy[0] - NX, dy=xy[1] + h - (NY + UK[n]['hip']), sx=s, cam=cam, p=(NX, NY + UK[n]['hip'])); k = {**k, 'kaki': None}
    return orang(im, cam, n, xy, s, t, kepala=kepala, **k)
# ---------------------------------------------------------------- set
@sprite('wr_latar')
def _latar():
    """dalam warung: dinding papan, rak botol, jendela ke jalan, pintu bertirai kain ke kamar belakang (kanan)"""
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#2b3a36', .07, .06), ba=0, tepi=0, dalam=0); W_ = ['#3a4d47', '#354741', '#3f534c', '#32433e']
    for i in range(17): x = -170 + i * 136; K.lapis(poli((x, -110), (x + 132, -110), (x + 130, 860), (x + 2, 860)), kL(W_[i % 4], .07, .09), by=6, bl=8, ba=.5, tepi=.15, dalam=.16)
    K.lapis(poli((-180, 800), (2100, 792), (2100, 850), (-180, 858)), kL('#4b3526', .07, .13), by=8, bl=9)
    K.lapis(kotak(-200, 846, 2400, 330), kL('#4f3a2a', .08, .1), ba=0, tepi=.1, dalam=0)
    for i in range(-9, 11): K.datar(G(5, (960 + i * 118, 850), (960 + i * 236, 1180)), kL('#33241a'), alpha=.75)
    # jendela dengan bilah kayu, jalan malam di luar
    K.lapis(kotak(120, 150, 430, 380), kL('#5b3f2b', .07, .13), by=14, bl=16); K.datar(kotak(148, 178, 374, 324), kL('#131c24', .05)); K.datar(E(420, 262, 34, 34), kL('#cfc7ab', .05)); K.lapis(banyak(kotak(326, 178, 18, 324), kotak(148, 330, 374, 18)), kL('#5b3f2b', .07, .13), by=6, bl=7)
    # rak botol dan stoples
    K.lapis(poli((660, 392), (1250, 386), (1250, 418), (660, 424)), kL('#5d412c', .07, .14), by=12, bl=14)
    for x, h, w, c in ((700, 118, 34, '#6d8a70'), (752, 104, 36, '#8b5a34'), (812, 86, 66, '#a9b7ae'), (902, 122, 32, '#6d8a70'), (952, 76, 74, '#b8a98a'), (1046, 110, 34, '#8b5a34'), (1100, 88, 70, '#a9b7ae'), (1190, 116, 32, '#58745d')):
        K.lapis(P(('M', x, 392), ('L', x, 392 - h * .68), ('C', x, 392 - h * .86, x + w * .3, 392 - h * .84, x + w * .3, 392 - h), ('L', x + w * .7, 392 - h), ('C', x + w * .7, 392 - h * .84, x + w, 392 - h * .86, x + w, 392 - h * .68), ('L', x + w, 392), ('Z',)), kL(c, .06, .04), by=6, bl=7)
    # papan tulis hitungan
    K.lapis(kotak(790, 480, 330, 210, 4), kL('#6a4a30', .07, .12), by=12, bl=14); K.datar(kotak(808, 498, 294, 174), kL('#1f2826', .07))
    # pintu ke kamar belakang
    K.lapis(kotak(1452, 120, 372, 732), kL('#5b3f2b', .07, .13), by=12, bl=16); K.datar(kotak(1484, 152, 308, 700), kL('#0f0f12', .05)); return dict(wr_latar=K.jadi((960, 540)))
@sprite('wr_tirai_a', 'wr_tirai_b')
def _tirai():
    o = {}; mt = pL(kawung(70), '#6e3230', '#a7715a')
    for k, a, b in (('wr_tirai_a', 1470, 1648), ('wr_tirai_b', 1636, 1806)):
        K = Lebar(); g = (b - a) / 4; K.lapis(P(('M', a, 160), ('L', b, 160), ('C', b + 6, 400, b - 10, 640, b + 4, 822), *[('L', b - g * (i + .5), 838 - 12 * (i % 2)) for i in range(4)], ('L', a, 826), ('C', a + 8, 640, a - 8, 400, a, 160), ('Z',)), mt, by=10, bl=13)
        for i in range(1, 4): K.datar(G(5, (a + g * i, 164), (a + g * i + 6, 460, a + g * i - 8, 640, a + g * i + 2, 824)), kL('#43201f'), alpha=.6)
        o[k] = K.jadi(((a + b) / 2, 160))
    K = Lebar(); K.lapis(kotak(1444, 146, 388, 20, 9), kL('#8a6236', .08, .14), by=7, bl=8); o['wr_tirai_b_'] = K.jadi((1636, 156)); return {k: v for k, v in o.items() if k != 'wr_tirai_b_'}
@sprite('wr_meja', 'wr_bangku')
def _meja():
    K = Lebar(); K.lapis(poli((-180, 742), (1440, 736), (1480, 836), (-180, 846)), kL('#80593a', .08, .15), by=14, bl=18, tepi=.3); K.lapis(poli((-180, 842), (1480, 832), (1480, 884), (-180, 896)), kL('#5a3d28', .08, .15), by=12, bl=14)
    for x in (60, 700, 1370): K.lapis(poli((x, 890), (x + 62, 890), (x + 54, 1190), (x + 8, 1190)), kL('#4a3121', .08, .14), by=12, bl=14)
    o = dict(wr_meja=K.jadi((960, 790))); K = Lebar(); K.lapis(poli((-180, 968), (1420, 962), (1440, 1020), (-180, 1030)), kL('#6d4b32', .08, .15), by=12, bl=16); o['wr_bangku'] = K.jadi((960, 990)); return o
@sprite('wr_lampu')
def _lampu():
    K = Lebar(); K.lapis(G(5, (960, -160), (960, 60)), kL('#161211'), by=4, bl=4); K.lapis(poli((916, 56), (1004, 56), (1052, 118), (868, 118)), kL('#4b6a60', .07, .05), by=9, bl=10); K.lapis(E(960, 126, 30, 32), kL('#f6e6b8', .04), by=4, bl=5, tepi=.6, dalam=0); return dict(wr_lampu=K.jadi((960, -90)))
