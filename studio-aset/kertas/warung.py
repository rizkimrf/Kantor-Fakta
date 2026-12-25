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
          dn=dict(kulit='#b98b69', gelap='#8d654b', baju=('kawung', '#2d5650', '#4e8276'), kerah='#1f3d39', rambut='jabrik', kumis='', celana='#3b3a44'),
          ps1=dict(kulit='#a87955', gelap='#7d5840', baju=('parang', '#5f5a3c', '#8a8256'), kerah='#4a4630', rambut='klimis', kumis='tipis', celana='#3d3a32'),
          ps2=dict(kulit='#9c7152', gelap='#74523b', baju=('kawung', '#5a3a4a', '#84606e'), kerah='#472d3a', rambut='putih', kumis='putih', tua=True, celana='#403840'))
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
IB.update(pb=dict(kulit='#a59f93', gelap='#77716a', rambut='#35322f', baju=('#75716a', '#7d7972'), bawah=('#55514a', '#5b574f'), kerah='#b3ae a2'.replace(' ', ''), mata='#e6e2d8', bibir='#6b625b'), pd=dict(kulit='#8f897d', gelap='#655f55', rambut='#6a665f', baju=('#5f5a52', '#8a8478'), bawah=('#4c4841', '#6a655b'), kerah='#969084', mata='#e6e2d8', bibir='#59514b'), rd=dict(kulit='#c08c66', gelap='#94664a', rambut='#2b2024', baju=('#9c6d2c', '#c79a4c'), bawah=('#5b3a26', '#8d6844'), kerah='#e0d0aa', mata='#efe8d6', bibir='#94483f'), rd2=dict(kulit='#b5835f', gelap='#8a6147', rambut='#5a4c48', baju=('#6a3f2c', '#9a6a4c'), bawah=('#4a3a2c', '#7a6248'), kerah='#cdb98e', mata='#efe8d6', bibir='#8d4a45'))
for _n in ('pb', 'pd', 'rd', 'rd2'):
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
# ---------------------------------------------------------------- tulisan tangan (buatan sendiri): goresan tiap huruf dalam kotak 0..1 (x) dan 0 (atas) .. 1 (garis) .. 1.4 (ekor)
_HR = {'a': [((.75, .5), (.3, .42), (.08, .72), (.3, 1), (.7, .85), (.75, .5)), ((.75, .5), (.78, .85), (.95, 1))], 'b': [((.15, 0), (.15, 1)), ((.15, .65), (.5, .42), (.8, .7), (.5, 1), (.15, .92))], 'c': [((.8, .55), (.4, .42), (.1, .72), (.4, 1), (.8, .92))], 'd': [((.75, .55), (.35, .42), (.08, .72), (.35, 1), (.75, .85)), ((.78, 0), (.78, 1))], 'e': [((.12, .72), (.75, .66), (.5, .42), (.12, .66), (.25, .98), (.8, .92))], 'g': [((.75, .5), (.3, .42), (.08, .7), (.35, .95), (.75, .8)), ((.77, .45), (.77, 1.2), (.4, 1.38), (.12, 1.25))], 'h': [((.15, 0), (.15, 1)), ((.15, .65), (.5, .43), (.75, .62), (.75, 1))], 'i': [((.3, .48), (.3, 1)), ((.3, .24), (.32, .27))], 'j': [((.45, .48), (.45, 1.25), (.1, 1.3)), ((.45, .24), (.47, .27))], 'k': [((.15, 0), (.15, 1)), ((.7, .45), (.18, .75)), ((.32, .68), (.78, 1))], 'l': [((.25, 0), (.25, .9), (.45, 1))], 'm': [((.08, .48), (.08, 1)), ((.08, .62), (.3, .42), (.48, .6), (.48, 1)), ((.48, .62), (.72, .42), (.9, .6), (.9, 1))], 'n': [((.15, .48), (.15, 1)), ((.15, .64), (.5, .42), (.75, .62), (.75, 1))], 'o': [((.45, .43), (.1, .7), (.45, 1), (.82, .7), (.45, .43))], 'p': [((.15, .48), (.15, 1.38)), ((.15, .62), (.5, .42), (.8, .7), (.5, .99), (.15, .9))], 'r': [((.18, .48), (.18, 1)), ((.18, .68), (.42, .44), (.72, .5))], 's': [((.72, .5), (.35, .42), (.2, .6), (.62, .78), (.6, .97), (.12, .94))], 't': [((.35, .12), (.35, .9), (.62, 1)), ((.1, .42), (.66, .40))], 'u': [((.13, .48), (.15, .88), (.45, 1), (.72, .8)), ((.75, .48), (.75, 1))], 'w': [((.05, .48), (.25, 1), (.48, .58), (.7, 1), (.92, .48))], 'y': [((.13, .48), (.2, .82), (.5, .9), (.74, .75)), ((.77, .48), (.74, 1.2), (.4, 1.38), (.14, 1.28))],
       'H': [((.12, .02), (.12, 1)), ((.8, 0), (.8, 1)), ((.12, .52), (.8, .5))], 'M': [((.08, 1), (.12, .02), (.48, .7), (.84, 0), (.9, 1))], 'B': [((.15, 0), (.15, 1)), ((.15, .02), (.7, .1), (.6, .45), (.15, .48), (.8, .6), (.7, .95), (.15, 1))], 'K': [((.15, 0), (.15, 1)), ((.8, .02), (.18, .55)), ((.35, .45), (.85, 1))], 'S': [((.8, .12), (.4, .0), (.15, .24), (.75, .66), (.6, .98), (.1, .9))], 'P': [((.15, 0), (.15, 1)), ((.15, .04), (.75, .1), (.7, .5), (.15, .55))], 'G': [((.82, .15), (.4, .0), (.08, .5), (.4, 1), (.82, .88), (.82, .56), (.5, .56))], ',': [((.2, .95), (.22, 1.08), (.1, 1.2))], '.': [((.2, .97), (.23, 1.0))], '-': [((.1, .68), (.6, .66))],
       '1': [((.2, .2), (.5, .0), (.5, 1))], '2': [((.1, .2), (.45, .0), (.75, .25), (.1, 1), (.85, .98))], '3': [((.12, .1), (.6, .02), (.62, .4), (.3, .48), (.78, .62), (.6, .98), (.1, .92))], '4': [((.6, 1), (.62, .0), (.08, .68), (.9, .66))], '5': [((.8, .02), (.22, .02), (.18, .42), (.7, .45), (.72, .9), (.12, .95))], '6': [((.7, .04), (.25, .4), (.15, .8), (.5, 1), (.78, .75), (.5, .52), (.18, .7))], '7': [((.1, .03), (.85, .02), (.38, 1))], '0': [((.45, .0), (.1, .5), (.45, 1), (.82, .5), (.45, .0))], 'N': [((.12, 1), (.12, .02), (.78, .98), (.78, 0))], 'T': [((.05, .03), (.85, .02)), ((.45, .03), (.45, 1))], 'D': [((.15, 0), (.15, 1)), ((.15, .02), (.75, .2), (.75, .8), (.15, 1))], 'Y': [((.08, 0), (.45, .48)), ((.82, 0), (.45, .48), (.45, 1))], '8': [((.5, .48), (.15, .22), (.5, 0), (.8, .22), (.5, .48), (.12, .76), (.5, 1), (.86, .76), (.5, .48))], '9': [((.75, .3), (.4, .5), (.12, .25), (.45, 0), (.75, .3), (.7, .7), (.45, 1))]}
_LB = dict(i=.48, j=.58, l=.56, m=1.05, t=.74, w=1.05, M=1.05, r=.80); _LB.update({',': .42, '.': .42, '-': .8})
def gores(teks, x, y, h, w=None, lb=5.0, miring=.06, goyang=1.0, seed=1, naik=0.0):
    """tulisan tangan sebagai jalur cairo; y = garis dasar; h = tinggi huruf besar"""
    r = np.random.default_rng(seed); w = w or .56 * h; jl = []; cx = x
    for i, k in enumerate(teks):
        if k == ' ': cx += .55 * w; continue
        dy = goyang * r.uniform(-.045, .045) * h - naik * (cx - x); sk = 1 + goyang * r.uniform(-.07, .07); rt = goyang * r.uniform(-.05, .05)
        for q in _HR[k]: jl.append([(cx + w * a * .82 + (1 - b) * h * (miring + rt), y + dy + (b - 1) * h * sk) for a, b in q])
        cx += w * _LB.get(k, .9)
    def f(c):
        c.set_line_width(lb); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for q in jl:
            c.move_to(*q[0]); n = len(q)
            if n == 2: c.line_to(*q[1])
            else:
                for a in range(n - 1): p0, p1, p2, p3 = q[max(0, a - 1)], q[a], q[a + 1], q[min(n - 1, a + 2)]; c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
            c.stroke()
    f.lebar = cx - x; return f
# ---------------------------------------------------------------- benda
def _k(f, s, o=(540, 960)):                                    # gambar yang sama, lebih besar
    def g(c): c.save(); c.translate(*o); c.scale(s, s); c.translate(-o[0], -o[1]); f(c); c.restore()
    return g
def _isi_piring(K, k, s=1.0, telur=True):
    q = lambda f: _k(f, s); K.lapis(q(E(540, 960, 150, 44)), kertas('#dcd9cb', .05), by=10 * s, bl=12 * s); K.datar(q(E(540, 957, 118, 31)), kertas('#c6c3b4', .05)); K.datar(q(banyak(G(4, (400, 966), (440, 992, 640, 992, 680, 966)))), kertas('#6c8b94'), alpha=.75)
    if k == 'kosong': r = np.random.default_rng(8); K.datar(q(banyak(*[E(540 + r.uniform(-80, 80), 957 + r.uniform(-16, 16), 5, 2.6, r.uniform(-1, 1)) for _ in range(7)])), kertas('#efe9d8')); return
    if k == 'bersih': K.datar(q(G(4, (470, 950), (500, 940, 560, 938, 600, 946))), kertas('#e9e6da'), alpha=.8); return
    ks = [('C', 566, 870, 574, 888, 588, 890), ('C', 612, 892, 630, 926, 636, 956)] if k == 'suap' else [('C', 596, 868, 632, 908, 638, 956)]
    K.lapis(q(P(('M', 444, 956), ('C', 450, 896, 500, 866, 544, 868), *ks, ('C', 590, 974, 490, 974, 444, 956), ('Z',))), kertas('#f0ebdc', .08), by=6 * s, bl=8 * s, dalam=.12); r = np.random.default_rng(3); K.datar(q(banyak(*[E(540 + r.uniform(-78, 78), 930 + r.uniform(-34, 24), 7, 3.4, r.uniform(-1, 1)) for _ in range(26)])), kertas('#cfc8b4'), alpha=.7)
    if telur: K.lapis(q(P(('M', 470, 950), ('C', 486, 912, 540, 916, 556, 948), ('C', 536, 966, 492, 966, 470, 950), ('Z',))), kertas('#dba646', .07), by=4 * s, bl=5 * s); K.datar(q(banyak(E(500, 936, 5, 3), E(524, 942, 6, 3), E(512, 950, 4, 2.4))), kertas('#8d6a2a'), alpha=.7)
@sprite('pr_kosong', 'pr_nasi', 'pr_suap', 'pr_bersih', 'sd_', 'koin')
def _piring():
    o = {}
    for k in ('kosong', 'nasi', 'suap', 'bersih'): K = Sprite(); _isi_piring(K, k); o['pr_' + k] = K.jadi((540, 980))
    K = Sprite(); K.lapis(banyak(E(540, 900, 21, 32), G(10, (540, 925), (540, 1040))), kertas('#b9bdb8', .06, .05), by=5, bl=6, tepi=.5); o['sd_'] = K.jadi((540, 1030)); K = Sprite(); K.lapis(E(540, 960, 34, 14), kertas('#b7a468', .07), by=5, bl=5, tepi=.6); K.datar(E(540, 958, 24, 8), kertas('#8f7f4c')); o['koin'] = K.jadi((540, 960)); return o
@sprite('pb_kosong', 'pb_nasi', 'pb_suap', 'pb_bersih', 'pb_sendok', 'pb_koin', 'pb_kertas')
def _piring_besar():
    """versi dekat (2,6 kali), digambar ulang supaya tidak buram"""
    o = {}
    for k in ('kosong', 'nasi', 'suap', 'bersih'): K = Sprite(); _isi_piring(K, k, 2.6); o['pb_' + k] = K.jadi((540, 1010))
    K = Sprite(); K.lapis(banyak(E(540, 820, 52, 80), G(24, (540, 885), (540, 1240))), kertas('#b9bdb8', .06, .06), by=9, bl=11, tepi=.5); K.datar(E(540, 824, 36, 60), kertas('#979c98', .05), alpha=.6); o['pb_sendok'] = K.jadi((540, 1220))
    K = Sprite(); K.lapis(E(540, 966, 74, 34), kertas('#8c7b4a', .07), by=8, bl=9, tepi=.3); K.lapis(E(540, 958, 74, 32), kertas('#c2ae6f', .07), by=0, ba=0, tepi=.6); K.datar(lambda c: (c.save(), c.translate(540, 958), c.scale(1, .43), c.arc(0, 0, 58, 0, 6.2832), c.restore(), c.set_line_width(4), c.stroke()), kertas('#8f7f4c')); K.datar(_k(gores('1', 528, 972, 30, lb=6, goyang=0), 1), kertas('#8f7f4c')); o['pb_koin'] = K.jadi((540, 966))
    K = Sprite(); K.lapis(poli((316, 868), (764, 846), (776, 1050), (326, 1072)), kertas('#ece1c4', .06, .04), by=10, bl=12, tepi=.6); K.datar(gores('Masih ada.', 356, 1000, 92, w=50, lb=8, seed=5, naik=.03), kertas('#2f3a55', .1), kasar=.4); o['pb_kertas'] = K.jadi((540, 960)); return o
@sprite('daun_tutup', 'daun_buka', 'daun_nasi')
def _daun():
    """nasi bungkus daun pisang: tertutup (lidi di atas), terbuka"""
    o = {}; h1, h2, h3 = '#55733c', '#466231', '#6c8a4a'; K = Sprite(); K.lapis(P(('M', 330, 1040), ('L', 392, 900), ('C', 470, 866, 610, 866, 688, 900), ('L', 752, 1040), ('C', 640, 1072, 440, 1072, 330, 1040), ('Z',)), kertas(h1, .06, .16), by=14, bl=16); K.lapis(poli((392, 902), (540, 872), (560, 1056), (450, 1066), (330, 1040)), kertas(h2, .06, .16), by=8, bl=9)
    for a in range(9): x = 350 + a * 46; K.datar(G(3, (x + 30, 905 + abs(a - 4) * 5), (x, 1044)), kertas(h3), alpha=.6)
    K.lapis(G(7, (500, 930), (590, 918)), kertas('#b59a63', .06), by=4, bl=4); o['daun_tutup'] = K.jadi((540, 1050)); K = Sprite(); K.lapis(P(('M', 180, 980), ('C', 260, 850, 420, 830, 540, 836), ('C', 700, 828, 850, 868, 912, 990), ('C', 830, 1110, 660, 1128, 540, 1120), ('C', 400, 1130, 240, 1096, 180, 980), ('Z',)), kertas(h1, .06, .16), by=14, bl=16)
    for a in range(-7, 8): K.datar(G(3, (546 + a * 14, 980), (546 + a * 48, 980 + (118 if a % 2 else -118) * (1 - abs(a) / 13))), kertas(h3), alpha=.6)
    K.datar(G(6, (190, 984), (540, 976), (904, 988)), kertas(h3), alpha=.8); o['daun_buka'] = K.jadi((540, 1000)); K = Sprite(); K.lapis(P(('M', 420, 994), ('C', 424, 900, 480, 872, 540, 872), ('C', 604, 872, 656, 906, 660, 994), ('C', 610, 1024, 470, 1024, 420, 994), ('Z',)), kertas('#f0ebdc', .08), by=9, bl=11, dalam=.14); r = np.random.default_rng(4); K.datar(banyak(*[E(540 + r.uniform(-104, 104), 950 + r.uniform(-52, 44), 11, 5, r.uniform(-1, 1)) for _ in range(34)]), kertas('#cfc8b4'), alpha=.7); o['daun_nasi'] = K.jadi((540, 1000)); return o
KOTAK = lambda s=60: banyak(lurik(s, .34, 0), lambda c: [(c.set_line_width(s * .34), c.move_to(-9, y), c.line_to(2600, y), c.stroke()) for y in range(0, H, s)])
@sprite('sr_bahu', 'sr_gunduk', 'sr_atas', 'sr_bungkus')
def _sarung():
    """sarung kotak-kotak Bapak: disampirkan di bahu Rara; menutupi badan di kasur; dilihat dari atas; membungkus anak kecil"""
    o = {}; kn = lambda s=58: pola(KOTAK(s), '#7a3330', '#33424f'); K = Sprite(); K.lapis(P(('M', X(-150), Y(96)), ('C', X(-140), Y(20), X(-86), Y(-4), X(-40), Y(18)), ('C', X(-20), Y(70), X(20), Y(70), X(40), Y(18)), ('C', X(86), Y(-4), X(140), Y(20), X(150), Y(96)), ('C', X(186), Y(260), X(212), Y(420), X(236), Y(640)), ('C', X(120), Y(672), X(-120), Y(672), X(-236), Y(640)), ('C', X(-212), Y(420), X(-186), Y(260), X(-150), Y(96)), ('Z',)), kn(), by=14, bl=16)
    for a, b in ((-96, -150), (-40, -56), (30, 48), (92, 150)): K.datar(G(5, (X(a * .6), Y(80)), (X(a), Y(280), X(b), Y(460), X(b), Y(640))), kertas('#1d1416'), alpha=.45)
    o['sr_bahu'] = K.jadi((NX, NY)); K = Sprite(); K.lapis(P(('M', 120, 1120), ('C', 150, 960, 300, 880, 470, 900), ('C', 640, 850, 830, 900, 940, 1010), ('C', 990, 1060, 1000, 1100, 1010, 1130), ('C', 760, 1160, 360, 1164, 120, 1120), ('Z',)), kn(64), by=16, bl=18)
    for a in ((300, 930, 330, 1040, 280, 1130), (520, 905, 560, 1020, 520, 1140), (740, 890, 760, 1010, 800, 1130)): K.datar(G(5, a[:2], (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#1d1416'), alpha=.45)
    o['sr_gunduk'] = K.jadi((540, 1130)); K = Sprite(); K.lapis(P(('M', 250, 700), ('C', 330, 660, 440, 690, 540, 676), ('C', 640, 690, 760, 662, 832, 702), ('C', 876, 980, 890, 1400, 900, 1910), ('L', 180, 1910), ('C', 200, 1400, 210, 980, 250, 700), ('Z',)), kn(72), by=16, bl=18)
    for a in ((380, 690, 420, 1000, 350, 1500), (560, 684, 540, 1100, 600, 1700), (720, 690, 690, 1000, 760, 1600)): K.datar(G(6, a[:2], (a[2], a[3], a[2], a[3], a[4], a[5])), kertas('#1d1416'), alpha=.45)
    o['sr_atas'] = K.jadi((540, 690)); K = Sprite(); K.lapis(P(('M', 380, 900), ('C', 400, 800, 480, 760, 560, 770), ('C', 690, 780, 740, 880, 730, 1000), ('C', 724, 1130, 640, 1210, 540, 1210), ('C', 430, 1200, 366, 1060, 380, 900), ('Z',)), kn(52), by=14, bl=16); K.datar(banyak(G(5, (430, 880), (500, 960, 500, 1080, 460, 1160)), G(5, (680, 860), (640, 980, 660, 1080, 620, 1180))), kertas('#1d1416'), alpha=.45); o['sr_bungkus'] = K.jadi((540, 980)); return o
@sprite('panci', 'panci_isi', 'kain_tutup', 'kaleng', 'cangkir_teh')
def _dapur7():
    """panci nasi dilihat agak dari atas (bibir di 540,860); isinya separuh"""
    o = {}; K = Sprite(); K.lapis(P(('M', 250, 860), ('C', 256, 1040, 290, 1150, 340, 1180), ('C', 460, 1204, 620, 1204, 740, 1180), ('C', 790, 1150, 824, 1040, 830, 860), ('Z',)), kertas('#8f9491', .06, .08), by=16, bl=18); K.lapis(E(540, 860, 292, 84), kertas('#a9aeaa', .06, .06), by=5, bl=6, tepi=.6); K.datar(E(540, 864, 266, 70), kertas('#3a3d3c', .06))
    for s in (-1, 1): K.lapis(G(20, (540 + s * 282, 930), (540 + s * 350, 926, 540 + s * 350, 1000, 540 + s * 284, 1000)), kertas('#6e7370', .06), by=6, bl=7)
    o['panci'] = K.jadi((540, 1190)); K = Sprite(); K.lapis(P(('M', 296, 890), ('C', 340, 846, 440, 858, 540, 846), ('C', 640, 838, 740, 860, 784, 888), ('C', 740, 940, 340, 942, 296, 890), ('Z',)), kertas('#efe9da', .08), ba=0, dalam=.1); r = np.random.default_rng(6); K.datar(banyak(*[E(540 + r.uniform(-210, 210), 892 + r.uniform(-28, 26), 9, 4, r.uniform(-1, 1)) for _ in range(60)]), kertas('#cbc4b0'), alpha=.7)
    K.lapis(banyak(G(16, (650, 870), (760, 742)), E(640, 884, 40, 22, -.5)), kertas('#7d5a37', .07, .1), by=5, bl=6); o['panci_isi'] = K.jadi((540, 860)); K = Sprite(); K.lapis(P(('M', 214, 900), ('C', 260, 800, 420, 770, 540, 776), ('C', 680, 766, 820, 800, 868, 896), ('L', 850, 968), ('L', 800, 930), ('L', 744, 996), ('L', 676, 944), ('L', 600, 1010), ('L', 520, 950), ('L', 440, 1008), ('L', 370, 944), ('L', 300, 990), ('L', 262, 934), ('Z',)), pola(kawung(58), '#d9d0b8', '#a98f6b'), by=12, bl=14); o['kain_tutup'] = K.jadi((540, 880))
    K = Sprite(); K.lapis(kotak(400, 860, 280, 240, 18), kertas('#9c4a3a', .07, .05), by=14, bl=16); K.lapis(kotak(400, 930, 280, 96), kertas('#d9c79c', .06), by=2, bl=3, ba=.4); K.datar(tulis('BISKUIT', 540, 978, 54), kertas('#6b2f28'), kasar=.5); K.lapis(E(540, 862, 142, 38), kertas('#b9bdb8', .06), by=4, bl=5, tepi=.5); K.datar(E(540, 864, 122, 28), kertas('#2c2422')); o['kaleng'] = K.jadi((540, 1096))
    K = Sprite(); K.lapis(P(('M', 480, 880), ('L', 600, 880), ('L', 588, 1010), ('L', 492, 1010), ('Z',)), kertas('#b7c6bd', .05), by=8, bl=9, alpha=.75); K.datar(P(('M', 484, 914), ('L', 596, 914), ('L', 587, 1002), ('L', 493, 1002), ('Z',)), kertas('#7a4a22', .06), alpha=.85); o['cangkir_teh'] = K.jadi((540, 1010)); return o
@sprite('lt_kayu', 'pp_dekat', 'mj_dekat')
def _dekat7():
    """meja dilihat dekat; papan tulis dekat"""
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#34231a', .07, .06), ba=0, tepi=0, dalam=0)
    for i in range(7): y = -110 + i * 178; K.lapis(poli((-180, y), (2100, y - 8), (2100, y + 170), (-180, y + 176)), kL(('#7a5537', '#6f4c31', '#825c3d')[i % 3], .08, .17), by=7, bl=8, ba=.55, tepi=.2, dalam=.12)
    for x, y, r in ((420, 250, 30), (1500, 620, 24), (900, 900, 20)): K.datar(banyak(E(x, y, r * 2, r), E(x, y, r, r * .5)), kL('#4d3220'), alpha=.5)
    o = dict(mj_dekat=K.jadi((960, 540))); K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#35463f', .07, .08), ba=0, tepi=0, dalam=0); K.lapis(kotak(330, 130, 1260, 800, 12), kL('#6a4a30', .07, .13), by=18, bl=20); K.datar(kotak(384, 184, 1152, 692), kL('#1f2826', .07, .05)); K.datar(gores('piring', 450, 360, 120, w=74, lb=9, seed=4), kL('#cfd3c8', .2), alpha=.75); K.lapis(kotak(700, 904, 520, 30), kL('#5b3f29', .07, .12), by=8, bl=9); K.lapis(kotak(760, 886, 96, 20, 6), kL('#e6e2d4', .06), by=4, bl=4); o['pp_dekat'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#241812', .07), ba=0, tepi=0, dalam=0)
    for i in range(9): x = -170 + i * 262; K.lapis(poli((x, -110), (x + 254, -110), (x + 256, 1200), (x + 2, 1200)), kL(('#5a402d', '#513827', '#614632')[i % 3], .08, .06), by=6, bl=7, ba=.55, tepi=.15, dalam=.12)
    o['lt_kayu'] = K.jadi((960, 540)); return o
def angka(n, k='a'):
    nm = f'ak_{n}{k}'
    if nm not in dict.keys(S): K = Lebar(); K.datar(gores(str(n), 850, 780, 330, w=290, lb=26, seed=n + 2, goyang=.4), kL('#e6e8dd', .2), kasar=1.2, alpha=.92); S[nm] = K.jadi((960, 640))
    return S[nm]
# ---------------------------------------------------------------- latar lebar lain
def _papanL(K, x0, x1, y0, y1, ws, lb=130, by=6):
    n = int((x1 - x0) / lb) + 1
    for i in range(n): x = x0 + i * lb; K.lapis(poli((x, y0), (min(x1, x + lb - 4), y0), (min(x1, x + lb - 5), y1), (x + 2, y1)), kL(ws[i % len(ws)], .07, .09), by=by, bl=8, ba=.5, tepi=.15, dalam=.14)
PT = (690, 100, 540, 1100)                                      # lubang pintu dari dalam: x, y, lebar, tinggi
@sprite('lr_langit', 'lr_warung', 'lr_nyala', 'bk_panjang', 'bk_basah', 'pn_nenek', 'pn_ada', 'lr_retak')
def _luar7():
    """depan warung dilihat dari jalan: rumah papan, pintu (1210-1450), jendela, papan nama, bangku panjang di depan jendela"""
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#8fa3a6', .05, .04), ba=0, tepi=0, dalam=0)
    for x, w, h, c in ((-150, 300, 260, '#5d6b69'), (1690, 330, 300, '#566462'), (1560, 160, 210, '#64726f')): K.lapis(poli((x, 780), (x, 780 - h), (x + w / 2, 700 - h), (x + w, 780 - h), (x + w, 780)), kL(c, .06, .06), by=6, bl=9)
    for x in (120, 1880): K.lapis(banyak(G(16, (x, 800), (x + 6, 300)), G(8, (x - 60, 340), (x + 70, 332))), kL('#4c4640', .07, .06), by=5, bl=7)
    K.datar(banyak(G(3, (-160, 380), (120, 340), (400, 420, 1500, 420, 1880, 334), (2090, 370)), G(3, (-160, 400), (120, 352), (400, 450, 1500, 450, 1880, 346), (2090, 390))), kL('#2f2c2a')); K.lapis(poli((-180, 776), (2100, 770), (2100, 1190), (-180, 1190)), kL('#8a7358', .10, .05), by=-5, bl=10, tepi=.15, dalam=0); K.lapis(P(('M', -180, 930), ('C', 400, 910, 1400, 916, 2100, 926), ('L', 2100, 1190), ('L', -180, 1190), ('Z',)), kL('#75624c', .10, .05), by=-3, bl=8, tepi=.2, dalam=0); o['lr_langit'] = K.jadi((960, 540))
    r = np.random.default_rng(12); K = Lebar(); f = []
    for i in range(34):
        x, y = r.uniform(-100, 2000), r.uniform(960, 1140); q = [(x, y)]
        for _ in range(4): x += r.uniform(-80, 80); y += r.uniform(-20, 26); q.append((x, y))
        f.append(G(r.uniform(2.5, 5), *q))
    K.datar(banyak(*f), kL('#4a3b2c'), alpha=.75); o['lr_retak'] = K.jadi((960, 1050)); K = Lebar(); lub = 1 - np.maximum(tL(kotak(1210, 330, 240, 470), .6), tL(kotak(560, 372, 420, 230), .6)); _k0 = K.lapis
    def lp(f, tex, **k): _k0(f, tex, potong=lub, **k)
    K.lapis = lp; _papanL(K, 320, 1620, 210, 804, ['#6d7f74', '#64766b', '#74867b', '#5d6f65'], 100); K.lapis(poli((306, 788), (1634, 784), (1634, 822), (306, 826)), kL('#4d3b2c', .07, .12), by=6, bl=8); K.lapis = _k0
    K.lapis(poli((236, 246), (330, 60), (1606, 54), (1704, 240), (1690, 268), (250, 274)), kL('#8a4a36', .08, .1), by=22, bl=22, ba=.75)
    for j in range(5): y = 92 + j * 36; K.datar(banyak(*[P(('M', 330 - j * 19 + i * 62, y), ('C', 330 - j * 19 + i * 62 + 6, y + 26, 330 - j * 19 + i * 62 + 56, y + 26, 330 - j * 19 + i * 62 + 62, y), ('L', 330 - j * 19 + i * 62 + 62, y + 5), ('C', 330 - j * 19 + i * 62 + 54, y + 33, 330 - j * 19 + i * 62 + 8, y + 33, 330 - j * 19 + i * 62, y + 5), ('Z',)) for i in range(int((1270 + j * 40) / 62))]), kL('#5c2e22'), alpha=.7)
    gb = lambda x, y, w, h, d: (lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - d, y - d, w + 2 * d, h + 2 * d), c.rectangle(x, y, w, h), c.fill())); K.lapis(gb(1210, 330, 240, 474, 24), kL('#5b3f2b', .07, .13), by=8, bl=10); K.lapis(gb(560, 372, 420, 230, 22), kL('#5b3f2b', .07, .13), by=8, bl=10); K.lapis(banyak(kotak(762, 372, 16, 230), kotak(560, 480, 420, 14)), kL('#5b3f2b', .07, .13), by=4, bl=5); o['lr_warung'] = K.jadi((960, 800))
    K = Lebar(); K.datar(banyak(kotak(1200, 320, 260, 484), kotak(550, 362, 440, 250)), kL('#3b2a1c', .05)); K.datar(banyak(kotak(1230, 350, 200, 300), kotak(580, 380, 380, 130)), kL('#a07a42', .06), alpha=.8); K.datar(banyak(kotak(620, 520, 60, 80), kotak(700, 500, 40, 100), kotak(800, 530, 90, 70), kotak(1250, 640, 170, 160)), kL('#2b1e15'), alpha=.85); o['lr_nyala'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(poli((500, 822), (1060, 816), (1074, 862), (488, 868)), kL('#8c6846', .08, .16), by=16, bl=16, tepi=.4); K.lapis(poli((490, 866), (1072, 860), (1072, 886), (490, 892)), kL('#644527', .08, .15), by=8, bl=9)
    for x in (524, 1006): K.lapis(poli((x, 888), (x + 36, 888), (x + 40, 976), (x - 2, 976)), kL('#563a24', .08, .14), by=10, bl=11)
    o['bk_panjang'] = K.jadi((780, 976)); K = Lebar(); kr = 1 - tL(P(('M', 712, 812), ('C', 730, 806, 830, 806, 846, 812), ('C', 860, 840, 866, 862, 846, 872), ('L', 712, 872), ('C', 694, 860, 700, 836, 712, 812), ('Z',)), 1.4); K.lapis(poli((502, 824), (1058, 818), (1070, 884), (492, 890)), kL('#2c2119', .05), ba=0, tepi=0, dalam=0, alpha=.72, potong=kr); K.datar(banyak(*[E(x, 838 + (i * 17) % 22, 12 + (i * 7) % 12, 4) for i, x in enumerate((540, 590, 650, 900, 950, 1010, 1040))]), kL('#c9d6da'), alpha=.7); o['bk_basah'] = K.jadi((780, 976))
    for k, tx, y in (('pn_nenek', 'WARUNG NENEK', 0), ('pn_ada', 'MASIH ADA', 0)):
        K = Lebar(); K.lapis(poli((586, 278), (1100, 272), (1104, 346), (590, 352)), kL('#e3d3a6', .06, .06), by=14, bl=14, tepi=.5); K.lapis(poli((600, 290), (1088, 284), (1091, 334), (603, 340)), kL('#7a332c' if k == 'pn_nenek' else '#2f5a50', .06, .05), by=0, ba=0, tepi=.2); K.datar(tulisL(tx, 845, 311, 44, putar=-.6), kL('#f0e3bd'), kasar=.4); o[k] = K.jadi((845, 272))
    return o
@sprite('pt_luar', 'pt_dinding', 'pt_daun')
def _pintu7():
    """dari dalam warung menghadap pintu: orang di ambang pintu, jalan di belakangnya. Dipakai sama persis untuk tukang becak (2003) dan Bapak (1998)"""
    o = {}; x, y, w, h = PT; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#9aa9a6', .05, .04), ba=0, tepi=0, dalam=0); K.lapis(poli((600, 700), (600, 420), (760, 330), (920, 430), (920, 700)), kL('#6a7673', .06, .06), by=6, bl=9); K.lapis(poli((980, 700), (980, 470), (1130, 390), (1300, 480), (1300, 700)), kL('#5f6b68', .06, .06), by=6, bl=9); K.lapis(poli((560, 690), (1400, 684), (1400, 1190), (560, 1190)), kL('#7d6950', .10, .05), by=-4, bl=9, dalam=0); K.datar(G(3, (560, 300), (900, 340, 1100, 340, 1400, 290)), kL('#2f2c2a')); o['pt_luar'] = K.jadi((960, 540))
    K = Lebar(); lub = 1 - tL(kotak(x, y, w, h), .6); _k0 = K.lapis
    def lp(f, tex, **k): _k0(f, tex, potong=lub, **k)
    K.lapis = lp; _papanL(K, -170, 2100, -110, 1190, ['#3a4d47', '#354741', '#3f534c', '#32433e'], 136); K.lapis = _k0; K.lapis(lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - 44, y - 44, w + 88, h + 100), c.rectangle(x, y, w, h), c.fill()), kL('#5b3f2b', .07, .13), by=14, bl=16, ba=.7)
    K.lapis(kotak(1420, 330, 250, 330), kL('#d8cba6', .06), by=8, bl=9); K.lapis(kotak(1420, 330, 250, 84), kL('#8a3a33', .06), by=2, bl=3, ba=.4); K.datar(tulisL('TEGAL', 1545, 374, 46), kL('#f0e3c4'), kasar=.4)
    for j in range(4):
        for i in range(6): K.datar(kotak(1444 + i * 35, 440 + j * 50, 20, 22), kL('#a89874'), alpha=.7)
    K.lapis(poli((240, 470), (600, 464), (600, 494), (240, 500)), kL('#5d412c', .07, .14), by=10, bl=12)
    for a, hh, ww, c in ((270, 96, 40, '#6d8a70'), (340, 80, 62, '#a9b7ae'), (430, 100, 36, '#8b5a34'), (500, 74, 66, '#b8a98a')): K.lapis(kotak(a, 468 - hh, ww, hh, 9), kL(c, .06, .04), by=6, bl=7)
    o['pt_dinding'] = K.jadi((960, 540)); K = Lebar(); K.lapis(poli((x - 40, y), (x - 250, y - 60), (x - 250, 1190), (x - 40, 1190)), kL('#6a4b33', .08, .15), by=16, bl=18, ba=.7)
    for a in (.3, .68): K.datar(G(5, (x - 40 - 210 * a, y - 60 * a), (x - 40 - 210 * a, 1190)), kL('#33241a'), alpha=.7)
    o['pt_daun'] = K.jadi((x - 40, 640)); return o
@sprite('km_latar', 'km_kasur', 'km_jendela_siang', 'km_tirai')
def _kamar7():
    """kamar belakang: pintu bertirai di kiri (180-560), jendela kecil, kasur di lantai sebelah kanan"""
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#2f2a26', .07, .06), ba=0, tepi=0, dalam=0); _papanL(K, -170, 2100, -110, 860, ['#5c5044', '#54493e', '#63574a', '#4d4338'], 132); K.lapis(poli((-180, 836), (2100, 830), (2100, 868), (-180, 874)), kL('#3d2b1f', .07, .13), by=8, bl=9); K.lapis(kotak(-200, 864, 2400, 330), kL('#57402e', .08, .12), ba=0, tepi=.1, dalam=0)
    for i in range(-9, 11): K.datar(G(5, (960 + i * 122, 868), (960 + i * 240, 1180)), kL('#33241a'), alpha=.7)
    K.lapis(kotak(152, 150, 436, 716), kL('#4b3424', .07, .13), by=12, bl=16); K.datar(kotak(188, 186, 364, 680), kL('#17120f', .05)); K.lapis(kotak(1130, 190, 300, 270), kL('#4b3424', .07, .13), by=12, bl=14); K.datar(kotak(1154, 214, 252, 222), kL('#131c24', .05)); K.datar(E(1330, 280, 26, 26), kL('#cfc7ab')); K.lapis(banyak(kotak(1272, 214, 14, 222), kotak(1154, 316, 252, 14)), kL('#4b3424', .07, .13), by=5, bl=6)
    K.lapis(G(4, (760, 250), (1040, 262)), kL('#2a211b')); K.lapis(P(('M', 800, 254), ('L', 900, 258), ('L', 906, 420), ('L', 850, 432), ('L', 792, 418), ('Z',)), kL('#8a6a3a', .07, .06), by=8, bl=9); K.lapis(P(('M', 930, 259), ('L', 1010, 262), ('L', 1016, 380), ('L', 926, 376), ('Z',)), kL('#5c2430', .07, .06), by=8, bl=9); o['km_latar'] = K.jadi((960, 540))
    K = Lebar(); K.datar(kotak(1154, 214, 252, 222), kL('#c4d2cf', .05)); K.lapis(banyak(kotak(1272, 214, 14, 222), kotak(1154, 316, 252, 14)), kL('#4b3424', .07, .13), by=5, bl=6); o['km_jendela_siang'] = K.jadi((1280, 325)); K = Lebar(); K.lapis(P(('M', 860, 900), ('C', 1100, 884, 1600, 884, 1860, 896), ('L', 1900, 1010), ('C', 1600, 1034, 1080, 1034, 820, 1014), ('Z',)), pL(lurik(80, .12), '#a89e88', '#7d8a86'), by=16, bl=18); K.lapis(P(('M', 1560, 884), ('C', 1580, 810, 1800, 806, 1836, 880), ('C', 1846, 930, 1580, 936, 1560, 884), ('Z',)), kL('#cfc6ae', .06, .05), by=12, bl=13); o['km_kasur'] = K.jadi((1360, 1010))
    K = Lebar(); mt = pL(kawung(70), '#6e3230', '#a7715a')
    for a, b in ((176, 372), (366, 566)):
        g = (b - a) / 4; K.lapis(P(('M', a, 190), ('L', b, 190), ('C', b + 6, 420, b - 10, 660, b + 4, 838), *[('L', b - g * (i + .5), 852 - 12 * (i % 2)) for i in range(4)], ('L', a, 842), ('Z',)), mt, by=10, bl=13)
        for i in range(1, 4): K.datar(G(5, (a + g * i, 194), (a + g * i + 6, 470, a + g * i - 8, 650, a + g * i + 2, 836)), kL('#43201f'), alpha=.6)
    o['km_tirai'] = K.jadi((370, 190)); return o
TIR = dict(a=(-60, 1010), b=(910, 1980))
@sprite('td_a', 'td_b')
def _tirai_dekat():
    """dua lembar tirai dilihat sangat dekat, untuk celah tempat Rara mengintip"""
    o = {}; mt = pL(kawung(150), '#6e3230', '#a7715a')
    for k, x0, x1, s in (('td_a', -150, 1000, 1), ('td_b', 920, 2070, -1)):
        K = Lebar(); e = x1 if s > 0 else x0; q = x0 if s > 0 else x1; K.lapis(P(('M', q, -100), ('L', e, -100), ('C', e + 26, 200, e - 34, 500, e + 14, 800), ('L', e - 4, 1180), ('L', q, 1180), ('Z',)), mt, by=16 * s, bl=22, ba=.8)
        for i in range(1, 8): a = q + s * i * 146; K.datar(G(12, (a, -90), (a + 18, 300, a - 20, 700, a + 8, 1180)), kL('#43201f'), alpha=.55)
        o[k] = K.jadi((q, 540))
    return o
@sprite('ps_latar', 'ps_tenda')
def _pasar():
    """pasar pagi: los kain terpal, tumpukan sayur"""
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#a7aa9a', .05, .04), ba=0, tepi=0, dalam=0); K.lapis(poli((-180, 700), (2100, 690), (2100, 1190), (-180, 1190)), kL('#6f5e4a', .1, .06), by=-4, bl=9, dalam=0)
    for x, c in ((-60, '#5b6b72'), (560, '#7a5a42'), (1180, '#5f6e58'), (1720, '#6a5560')): K.lapis(kotak(x, 330, 480, 380), kL('#4a4038', .07, .07), by=8, bl=10); K.lapis(poli((x - 40, 350), (x + 30, 210), (x + 460, 206), (x + 530, 346)), kL(c, .07, .08), by=16, bl=18); [K.lapis(E(x + 60 + i * 74, 640 + (i % 2) * 16, 46, 36), kL(('#7d8a4c', '#a8653a', '#b59a4a')[(i + int(x)) % 3], .08), by=7, bl=8) for i in range(6)]
    o['ps_latar'] = K.jadi((960, 540)); K = Lebar(); K.lapis(poli((-180, 960), (2100, 950), (2100, 1190), (-180, 1190)), kL('#5a4330', .08, .15), by=-14, bl=20)
    for i, (x, r_, c) in enumerate(((160, 70, '#7d8a4c'), (290, 58, '#a8653a'), (420, 66, '#7d8a4c'), (1420, 64, '#b59a4a'), (1560, 72, '#a8653a'), (1700, 60, '#7d8a4c'), (1810, 66, '#b59a4a'))): K.lapis(E(x, 940, r_, r_ * .8), kL(c, .08, .05), by=10, bl=11)
    o['ps_tenda'] = K.jadi((960, 960)); return o
BARIS_BUKU = ('1. Kuli, tangannya luka', '2. Simbah, minta kuahnya saja', '3. Buruh pabrik, baru diberhentikan', '4. Sopir, anaknya sakit', '5. Pedagang, dagangannya sisa', '6. Tukang becak, dari pagi', '7. Bapak, anaknya tiga tahun')
@sprite('bk_buka', 'bk_luntur', 'bk_tutup')
def _buku():
    """buku utang terbuka: kiri coretan utang orang (biasa), kanan halaman terakhir 'Habis.' tujuh baris"""
    o = {}; K = Lebar(); K.lapis(kotak(170, 60, 1580, 980, 16), kL('#3c2a22', .07, .08), by=26, bl=28, ba=.8)
    for x0, x1 in ((206, 958), (962, 1714)):
        K.lapis(poli((x0, 92), (x1, 88), (x1 + 2, 1008), (x0 - 2, 1012)), kL('#d9ccab', .06, .03), by=6, bl=8, tepi=.4); K.datar(banyak(*[G(2.5, (x0 + 30, 226 + i * 104), (x1 - 30, 222 + i * 104)) for i in range(8)]), kL('#8ba0a6'), alpha=.6)
    K.datar(G(26, (960, 96), (956, 540), (960, 1004)), kL('#8a7a5c'), alpha=.45)
    for i, tx in enumerate(('Bu Tini 2 piring', 'Pak Min 3 piring', 'Bu Tini 1 piring', 'Dul 5 piring', 'Pak Min 2 piring', 'Yu Sri 1 piring', 'Dul 4 piring')): K.datar(gores(tx, 246, 318 + i * 104, 50, w=28, lb=4, seed=20 + i, goyang=.6), kL('#4a4038'), kasar=.5, alpha=.75); (i % 3) and K.datar(G(4, (244, 300 + i * 104), (650, 292 + i * 104)), kL('#7a332c'), alpha=.7)
    K.datar(gores('Habis.', 1010, 204, 82, w=52, lb=7.5, seed=3), kL('#5a1f1c'), kasar=.5)
    for i, tx in enumerate(BARIS_BUKU): K.datar(gores(tx, 992, 318 + i * 104, 50, w=21.5 if len(tx) > 32 else 25, lb=4.2, seed=40 + i, goyang=.8), kL('#2b2a35'), kasar=.5, alpha=.92)
    o['bk_buka'] = K.jadi((960, 540)); K = Lebar(); K.datar(banyak(E(1180, 946, 120, 40), E(1420, 960, 96, 34), E(1590, 930, 60, 28)), kL('#8fa0ad'), kasar=3, alpha=.35); K.datar(banyak(*[G(5, (1090 + i * 74, 950), (1094 + i * 74, 990 + (i * 23) % 30)) for i in range(8)]), kL('#2b2a35'), kasar=1.5, alpha=.45); o['bk_luntur'] = K.jadi((960, 540))
    K = Lebar(); K.lapis(kotak(700, 300, 520, 640, 12), kL('#3c2a22', .07, .08), by=20, bl=22); K.lapis(kotak(780, 380, 360, 130), kL('#d9ccab', .06), by=4, bl=5); K.datar(gores('Buku utang', 806, 466, 58, w=33, lb=5, seed=2), kL('#3a2a22')); o['bk_tutup'] = K.jadi((960, 620)); return o
@sprite('bc_belakang', 'bc_depan', 'bc_roda', 'bc_kaki')
def _becak():
    """becak dari samping, menghadap kiri: bak penumpang di depan (kiri), sadel pengemudi di belakang (kanan). Titik sadel (1180,640), tanah y=930"""
    o = {}; K = Lebar(); K.lapis(banyak(G(12, (860, 800), (1180, 812), (1310, 800)), G(12, (1180, 812), (1176, 668)), G(10, (900, 720), (1180, 700)), G(9, (1310, 800), (1200, 700))), kL('#3f5a63', .06, .05), by=6, bl=8); K.lapis(P(('M', 1120, 648), ('C', 1140, 630, 1220, 630, 1240, 652), ('C', 1220, 676, 1140, 672, 1120, 648), ('Z',)), kL('#2a211d', .06), by=6, bl=7); o['bc_belakang'] = K.jadi((1000, 930))
    K = Lebar(); K.lapis(P(('M', 560, 470), ('C', 620, 390, 860, 380, 900, 470), ('L', 906, 560), ('L', 556, 560), ('Z',)), pL(lurik(60, .5), '#8a3a33', '#c9a45e'), by=16, bl=18); K.lapis(banyak(G(9, (880, 540), (884, 760)), G(8, (590, 540), (600, 640))), kL('#3f5a63'), by=5, bl=6); K.lapis(poli((600, 640), (890, 630), (900, 800), (560, 806), (540, 740)), kL('#3d6a78', .06, .06), by=14, bl=16); K.lapis(poli((596, 632), (892, 622), (892, 654), (598, 662)), kL('#c9a45e', .06, .06), by=5, bl=6); K.lapis(poli((500, 800), (620, 796), (620, 818), (500, 822)), kL('#3f5a63'), by=6, bl=7); o['bc_depan'] = K.jadi((1000, 930))
    K = Sprite()
    def rd(c):
        c.set_line_width(15); c.arc(540, 960, 118, 0, 6.2832); c.stroke(); c.set_line_width(3.5)
        for a in range(12): c.move_to(540, 960); c.line_to(540 + 112 * math.cos(a * math.pi / 6), 960 + 112 * math.sin(a * math.pi / 6))
        c.stroke(); c.arc(540, 960, 15, 0, 6.2832); c.fill()
    K.lapis(rd, kertas('#23201f', .06), by=6, bl=7, kasar=.6); o['bc_roda'] = K.jadi((540, 960)); K = Sprite(); K.lapis(P(('M', 500, 300), ('C', 540, 270, 590, 300, 588, 350), ('L', 560, 560), ('L', 510, 560), ('L', 500, 380), ('Z',)), kertas('#4a4a42', .08, .05), by=8, bl=9); K.lapis(E(520, 572, 46, 17), kertas('#2b1c14'), by=5, bl=6); o['bc_kaki'] = K.jadi((544, 310)); return o
@sprite('rl_latar', 'rl_bingkai', 'rl_mik', 'rl_radio')
def _radioL():
    """meja siaran 16:9: panggung kertas lebar di tengah meja (lubang 560-1360 x 250-700)"""
    o = {}; K = Lebar(); K.lapis(kotak(-200, -120, 2400, 1400), kL('#1f2227', .07, .05), ba=0, tepi=0, dalam=0); _papanL(K, -170, 2100, -110, 860, ['#262b31', '#22262c', '#2b3037', '#20242a'], 150); K.lapis(kotak(1500, 90, 280, 112, 14), kL('#3a1512', .06), by=12, bl=14); K.lapis(tulisL('ON AIR', 1640, 146, 58), kL('#ff8a5c', .03), ba=0, tepi=.3, dalam=0, kasar=.4); K.lapis(poli((-180, 800), (2100, 790), (2100, 1190), (-180, 1190)), kL('#5a3d29', .08, .16), by=-18, bl=24, ba=.7); K.lapis(poli((-180, 800), (2100, 790), (2100, 834), (-180, 844)), kL('#6c4b33', .08, .16), by=6, bl=8, ba=.5); o['rl_latar'] = K.jadi((960, 540))
    x, y, w, h = PR_R; K = Lebar(); g = lambda d, e=0: (lambda c: (c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD), c.rectangle(x - d, y - d, w + 2 * d, h + 2 * d), c.rectangle(x, y, w, h), c.fill())); K.lapis(g(62), kL('#7a3b33', .08, .12), by=20, bl=24, ba=.75); K.lapis(g(18), kL('#c39a5c', .07, .1), by=6, bl=7, ba=.5, tepi=.5); K.lapis(P(('M', x - 90, y - 44), ('L', x + w / 2, y - 168), ('L', x + w + 90, y - 44), ('Z',)), kL('#8a453b', .08, .12), by=14, bl=16, ba=.6); K.lapis(tulisL('101,3', x + w / 2, y - 82, 50), kL('#e9d6a8', .05), by=4, bl=4, ba=.5, kasar=.5)
    n = 10; K.lapis(P(('M', x, y), *sum([[('L', x + w * i / n, y), ('C', x + w * (i + .1) / n, y + 52, x + w * (i + .9) / n, y + 52, x + w * (i + 1) / n, y)] for i in range(n)], []), ('L', x, y - 6), ('Z',)), pL(parang(46), '#7a2b30', '#a96a4c'), by=10, bl=12, ba=.6); o['rl_bingkai'] = K.jadi((960, y + h)); K = Lebar(); K.lapis(poli((286, 960), (320, 960), (314, 640), (292, 640)), kL('#33363b', .06, .05), by=8, bl=9); K.lapis(E(303, 966, 104, 24), kL('#2a2d31'), by=8, bl=9); K.lapis(kotak(232, 392, 142, 262, 70), kL('#8f948f', .07, .05), by=14, bl=16, tepi=.5)
    for i in range(6): K.datar(G(5, (246, 446 + i * 28), (360, 446 + i * 28)), kL('#4a4f4e'), alpha=.85)
    K.lapis(kotak(224, 528, 158, 32, 8), kL('#5b2a28', .06), by=4, bl=5, ba=.5); o['rl_mik'] = K.jadi((303, 966)); K = Lebar(); K.lapis(kotak(1500, 660, 330, 230, 22), kL('#7b5230', .08, .14), by=14, bl=16); K.lapis(kotak(1520, 678, 170, 194, 10), kL('#c8b084', .06, .05), by=3, bl=4, ba=.5)
    for i in range(8): K.datar(G(4, (1532, 696 + i * 22), (1678, 696 + i * 22)), kL('#6e4b2c'), alpha=.85)
    K.lapis(E(1760, 734, 40, 40), kL('#efdca0', .04), by=4, bl=5, ba=.5, tepi=.5); K.datar(G(5, (1760, 734), (1782, 710)), kL('#8a2f2a')); [K.lapis(E(xx, 836, 20, 20), kL('#2b2019'), by=4, bl=4) for xx in (1736, 1788)]; o['rl_radio'] = K.jadi((1665, 890)); return o
PR_R = (520, 250, 880, 495)

@sprite('wr_siang', 'wr_lampu_mati', 'pita', 'kr_beras', 'pt_nenek', 'hj_genang')
def _tambahan():
    o = {}; K = Lebar(); K.datar(kotak(148, 178, 374, 324), kL('#c9d6d2', .05)); K.datar(poli((148, 420), (260, 360), (380, 410), (522, 350), (522, 502), (148, 502)), kL('#8fa39a', .06)); K.lapis(banyak(kotak(326, 178, 18, 324), kotak(148, 330, 374, 18)), kL('#5b3f2b', .07, .13), by=6, bl=7); o['wr_siang'] = K.jadi((335, 340))
    K = Lebar(); K.lapis(G(5, (960, -160), (960, 60)), kL('#161211'), by=4, bl=4); K.lapis(E(960, 126, 30, 32), kL('#6f6a5c', .04), by=4, bl=5, tepi=.4, dalam=.2); K.lapis(poli((916, 56), (1004, 56), (1052, 118), (868, 118)), kL('#4b6a60', .07, .05), by=9, bl=10); o['wr_lampu_mati'] = K.jadi((960, -90))
    K = Sprite(); K.lapis(banyak(P(('M', 706, 690), ('C', 750, 640, 800, 650, 784, 700), ('C', 776, 724, 740, 722, 706, 700), ('Z',)), P(('M', 706, 694), ('C', 680, 640, 630, 632, 640, 680), ('C', 646, 706, 680, 712, 706, 700), ('Z',)), E(708, 694, 17, 17)), kertas('#a3322f', .05), by=6, bl=7); o['pita'] = K.jadi((540, 1015))
    K = Sprite(); K.lapis(P(('M', 330, 1180), ('C', 300, 980, 320, 800, 372, 700), ('C', 440, 676, 640, 676, 708, 700), ('C', 762, 800, 780, 980, 750, 1180), ('C', 640, 1206, 440, 1206, 330, 1180), ('Z',)), kertas('#c4ae82', .08, .1), by=16, bl=18); K.lapis(E(540, 702, 168, 46), kertas('#efe9da', .08), by=4, bl=5); K.datar(tulis('BERAS', 540, 930, 96), kertas('#7a3b30'), kasar=.8, alpha=.85); K.lapis(poli((590, 560), (850, 548), (854, 676), (594, 688)), kertas('#ece1c4', .06), by=10, bl=11); K.lapis(G(7, (640, 684), (640, 740)), kertas('#5a4330'), by=3, bl=4); K.datar(gores('Naik', 624, 652, 76, w=44, lb=8, seed=7), kertas('#7a2622'), kasar=.5); o['kr_beras'] = K.jadi((540, 1190))
    w, h = 300, 372; x0, y0 = 390, 774; K = Sprite(); K.lapis(kotak(x0 - 34, y0 - 34, w + 68, h + 68), kertas('#4b2f1f', .07, .14), by=12, bl=14); K.lapis(kotak(x0 - 12, y0 - 12, w + 24, h + 24), kertas('#d8cdb2', .05), by=3, bl=4, ba=.5); K.datar(kotak(x0, y0, w, h), kertas('#8c7a5c', .06)); o['pt_nenek'] = K.jadi((540, 960)); K = Lebar(); K.datar(banyak(E(400, 1010, 260, 26), E(1240, 1050, 330, 28), E(1720, 980, 180, 18)), kL('#3d4a52', .05), kasar=2, alpha=.7); o['hj_genang'] = K.jadi((960, 1010)); return o
_foto_n = {}
def foto_nenek_dinding():
    if 'n' not in _foto_n:
        sp = {k: v for k, v in S['pt_nenek'].items() if k != '_h'}; sp['im'] = sp['im'].copy(); g = np.zeros((H, W, 3), np.uint8); g[:] = tuple(int(q) for q in warna('#a08d6c') / 1.6 * 255); orang(g, (1, 540, 960, 540, 960), 'n', (540, 1026), .54, .4, kaki=None, kepala=dict(senyum=True)); c = rona('#d9bf94', .3, .98)(g.astype(np.float32)); ax, ay = 390 - sp['x'], 774 - sp['y']; sp['im'][ay:ay + 372, ax:ax + 300, :3] = np.clip(c[774:1146, 390:690], 0, 255).astype(np.uint8); _foto_n['n'] = sp
    return _foto_n['n']
def hujanL(im, t, k=1.0, n=230, seed=0, batas=None):
    """hujan 16:9: garis lurus ke bawah; batas = kotak layar"""
    x0, y0, x1, y1 = [int(q) for q in (batas or (0, 0, LW, LH))]; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(LW, x1), min(LH, y1)
    if x1 - x0 < 8 or y1 - y0 < 8 or k <= .01: return
    r = np.random.default_rng(seed + 70); a, b, v, q = r.uniform(0, 1, n), r.uniform(0, 1, n), r.uniform(.75, 1.25, n), r.uniform(.35, 1, n); h = y1 - y0; L = np.zeros((h, x1 - x0), np.uint8)
    for i in range(max(10, int(n * (x1 - x0) / LW))): pj = int(56 + 66 * v[i]); y = (b[i] * (h + pj) + t * 1900 * v[i]) % (h + pj) - pj; x = int(a[i] * (x1 - x0)); cv2.line(L, (x * 8, int(y * 8)), (x * 8, int((y + pj) * 8)), int(150 * q[i]), 2 if q[i] > .7 else 1, cv2.LINE_AA, 3)
    d = im[y0:y1, x0:x1]; im[y0:y1, x0:x1] = cv2.add(d, cv2.merge([cv2.convertScaleAbs(L, alpha=.42 * k), cv2.convertScaleAbs(L, alpha=.38 * k), cv2.convertScaleAbs(L, alpha=.33 * k)]))
def tetesL(im, cam, t, x, y0, y1, per=1.7, fase=0.0, s=.5):
    """satu tetes: menggantung 0,5 dtk, jatuh dipercepat, lenyap di y1"""
    u = ((t + fase) % per); g = min(1, u / .5); v = max(0, u - .5); y = y0 + 900 * v * v
    if y < y1: tempel(im, S['n_air'], dx=x - 270, dy=y - 768, sx=s * g, cam=cam)

@sprite(*['lbj_' + n for n in ('n', 'ku', 'bw', 'dn')], 'grs')
def _lengan_panjang():
    """lengan baju panjang untuk tangan dekat: pangkalnya selalu keluar layar, supaya ujung lengan tidak terlihat terpotong"""
    o = {}; T = dict(n=pola(parang(76), '#5c2430', '#93594a'), ku=_kain(PR['ku'], 1.3), bw=_kain(PR['bw'], 1.3), dn=_kain(PR['dn'], 1.3)); M_ = dict(n='#c9b48a', ku=PR['ku']['kerah'], bw=PR['bw']['kerah'], dn=PR['dn']['kerah'])
    for n in T: K = Sprite(); K.lapis(P(('M', 462, 316), ('C', 440, 560, 404, 900, 390, 1500), ('L', 694, 1500), ('C', 676, 900, 640, 560, 618, 316), ('Z',)), T[n], by=14, bl=18, dalam=.2); K.lapis(poli((448, 280), (630, 276), (635, 330), (444, 335)), kertas(M_[n], .06, .05), by=6, bl=7); o['lbj_' + n] = K.jadi((540, 300))
    K = Lebar(); K.datar(G(7, (992, 540), (1180, 534, 1420, 548, 1650, 538)), kL('#8a2f2a', .1), kasar=.8, alpha=.85); o['grs'] = K.jadi((992, 540)); return o
def lengan_bj(im, cam, n, xy, s, rot): r = 150 * s; tempel(im, S['lbj_' + n], dx=xy[0] - r * math.sin(rot) - 540, dy=xy[1] + r * math.cos(rot) - 300, sx=s, rot=rot, cam=cam)
