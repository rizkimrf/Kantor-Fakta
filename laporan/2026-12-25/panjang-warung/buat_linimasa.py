"""Linimasa Tujuh Piring: satu tempat untuk urutan bidikan, jeda, dan bunyi. python buat_linimasa.py -> jadi/linimasa.json
Tiap baris: (adegan, jeda sebelum kalimat, p, [(kata ke-, adegan, p), ...], ubahan)."""
import json
from pathlib import Path
F = Path(__file__).resolve().parent / 'jadi'; N = [q for q in (F / 'naskah_suara.txt').read_text().splitlines() if q.strip()]
Z = {}
B = [
 # 1. Jam dua belas (0-4)
 ('buka', 0, Z, [(5, 'buka2', Z)], dict(tegang=.35)), ('deret', .55, Z, [(4, 'luar_malam', Z), (9, 'suap', Z)], dict(tegang=.35)), ('intip', .5, Z, [(3, 'tujuh', Z)], dict(tegang=.6, jeda_kata={'3': .7})),
 ('henti', 1.1, Z, [(5, 'pesan', Z), (12, 'pesan2', Z)], dict(tegang=.4)), ('sadar', .6, dict(baru='k:1'), [(4, 'tatap', dict())], dict(tegang=.7)),
 # 2. Kucing yang bayar (5-10)
 ('pagi7', 1.6, Z, [(8, 'piring7', Z), (15, 'koin7', Z)], dict(sobek=.5)), ('tanya', .5, Z, []), ('kucing', .55, Z, []), ('bayar', .45, Z, []),
 ('nenek_diam', .7, Z, [(3, 'sapu', Z), (8, 'lima_kaleng', Z)]), ('kamar_pagi', .8, Z, [(8, 'tidur_atas', Z), (13, 'bungkus', Z), (22, 'nasi_hangat', Z), (27, 'rara_senyum', Z)]),
 # 3. Satu kata (11-17)
 ('melayani', .9, Z, [(12, 'buku_kiri', Z), (16, 'nenek_cu', Z)], dict(sobek=.5)), ('becak_tanya', .9, Z, []), ('habis', .55, Z, [], dict(tegang=.2)), ('panci_separuh', .6, Z, [(4, 'rara_lihat', Z)]),
 ('becak_angguk', .5, dict(angguk=1), [(7, 'becak_jalan', Z)]), ('nenek_tutup', .7, Z, []), ('rara_kamera', .8, Z, [], dict(tegang=.2)),
 # 4. Penglaris (18-22)
 ('pasar', .9, Z, [(13, 'pasar_dekat', dict(dekat=1))], dict(sobek=.5)), ('luar_siang', .6, Z, [(14, 'bangku', Z)]), ('tanah', .8, Z, [], dict(tegang=.2)), ('bangku_basah', .9, dict(kering='k:4'), [], dict(tegang=.35)),
 ('rara_duduk', .6, Z, [(5, 'rara_ingat', Z)], dict(tegang=.3)),
 # 5. Masih ada (23-31)
 ('kamar_malam', 1.3, Z, [(6, 'rara_rencana', dict(makan='k:14'))], dict(sobek=.5)), ('danu_cuci', .6, Z, []), ('danu_dekat', .4, dict(dekat=1), []), ('siapkan', .7, Z, [(7, 'kertas', Z)]),
 ('intip2', 1.7, Z, [], dict(tegang=.55)), ('enam_tamu', .7, dict(kosong='k:3'), [], dict(tegang=.6)), ('napas_', .9, Z, [], dict(tegang=.7)),
 ('sebelah', 1.5, dict(basah='k:8'), [(11, 'meja_nunduk', Z), (17, 'bapak_cu', Z)], dict(tegang=.85)), ('tarik_sarung', .8, dict(tarik='k:3'), [(12, 'kosong_sebelah', Z), (20, 'lantai_basah', Z)], dict(tegang=.55)),
 # 6. Hitung mundur (32-38)
 ('pagi6', 1.3, dict(n=6), [(8, 'papan', dict(n=6))], dict(sobek=.5)), ('tamu_ku', 1.5, Z, [(3, 'tangan_ku', Z)], dict(tegang=.3)), ('nuwun', .5, Z, []), ('papan', .5, dict(n=5), []),
 ('tamu_sb', 1.5, Z, [(7, 'papan', dict(n=4))], dict(tegang=.3)), ('tamu_pb', 1.5, Z, [(12, 'papan', dict(n=3))], dict(tegang=.3)), ('piring7', .7, Z, [(7, 'kasur_basah', Z)], dict(tegang=.45)),
 # 7. Nenek tahu (39-45)
 ('marah', 1.4, Z, [], dict(tegang=.4, sobek=.5)), ('rara_takut', .4, Z, []), ('teriak', .35, Z, [], dict(tegang=.4, keras=2.0)), ('nenek_cerita', 1.5, Z, [(11, 'terakhir', Z)], dict(tegang=.55)),
 ('rara_tapi', .8, Z, []), ('nenek_beku', .9, Z, [], dict(tegang=.6)), ('bungkus_tangan', 1.5, Z, [(7, 'jejak_kasur', Z)], dict(tegang=.7)),
 # 8. Halaman terakhir (46-53)
 ('jendela_danu', 1.6, Z, [], dict(tegang=.5)), ('buku_tutup', .7, Z, [(7, 'buku', dict(judul='k:15', baris='k:17'))]), ('baris', .7, dict(b='k:3', c='k:7'), [], dict(tegang=.3)), ('buku_pan', .7, Z, []),
 ('nenek98', .8, dict(takut='k:6'), [(8, 'tujuh_antre', Z), (13, 'panci_separuh', dict(malam=1))], dict(tegang=.3)), ('tanya_danu', .8, Z, []), ('buku_putar', .6, Z, []), ('baris7', .9, Z, [], dict(tegang=.55)),
 # 9. Yang ketujuh (54-64)
 ('nenek_pintu', 1.5, Z, [], dict(tegang=.4)), ('nenek_ingat', .8, Z, [], dict(tegang=.3)), ('bapak_tanya', 3.2, Z, [], dict(tegang=.2)), ('habis98', .6, Z, [], dict(tegang=.3)), ('bapak_sesuap', .7, dict(bukan='k:3'), []),
 ('anak_sarung', .6, Z, []), ('habis98b', .7, Z, [], dict(tegang=.3)), ('bapak_lihat', .8, dict(senyum='k:8'), []), ('bangku98', 2.8, Z, [(12, 'tangan_anak', Z), (25, 'bangku98b', Z)], dict(tegang=.2, sobek=.5)),
 ('rara_tanya', 1.6, Z, [], dict(sobek=.5)), ('nenek_lihat', 2.0, Z, [(7, 'sarung_rara', Z)], dict(tegang=.45)),
 # 10. Piring terakhir (65-78)
 ('masak', 1.8, Z, [(5, 'dua_piring', dict(kertas='k:7')), (11, 'dua_pulang', Z)], dict(sobek=.5)), ('satu', .8, dict(padam='k:akhir:.5'), [], dict(tegang=.5)), ('kaki_lewat', 2.6, Z, [(5, 'hadang', dict(nenek='k:11'))], dict(tegang=.75)),
 ('nenek_mohon', .7, Z, [], dict(tegang=.5)), ('bapak_jawab', 2.0, Z, [], dict(tegang=.2)), ('bapak_jawab2', 1.0, Z, []), ('lihat_panci', 1.1, Z, [(6, 'nenek_nangis', Z)]), ('jongkok', 1.2, dict(jongkok='k:4'), [(8, 'buka_daun', Z)]),
 ('makan_nak', .7, Z, []), ('rara_makan', .8, Z, [(10, 'koin_taruh', dict(satu='k:15'))]), ('rara_nangis', .9, Z, []), ('bapak_diam', 1.2, Z, []), ('dorong', .9, Z, []), ('bapak_makan', 1.2, Z, [(6, 'bangku_kering', Z)]),
 # 11. Sekarang (79-86)
 ('nenek_panggil', 2.0, Z, [], dict(sobek=.5)), ('becak_duduk', .8, Z, []), ('ramai', .7, Z, []), ('rara_dewasa', 1.0, Z, [(6, 'papan_nama', Z), (13, 'foto_dinding', Z)], dict(sobek=.5)), ('taruh', .8, Z, []),
 ('dua_di_bangku', 1.9, dict(dua='k:3'), [], dict(tegang=.4)), ('dua_dekat', .9, Z, [], dict(tegang=.4)), ('radio', 1.0, Z, []),
]
assert len(B) == len(N), (len(B), len(N))
def baris(q, i):
    a, j, p, ptg, *x = q; x = x[0] if x else {}; o = dict(adegan=a, jeda=j, p=p, tr=0, gerak='diam', tegang=x.get('tegang', .08), **{k: v for k, v in x.items() if k != 'tegang'})
    if ptg: o['potong'] = [dict(kata=k, adegan=n, p=pp, tr=0, gerak='diam') for k, n, pp in ptg]
    return o
s = lambda jenis, baris, kata='awal', geser=0, g=.6, **k: dict(jenis=jenis, baris=baris, kata=kata, geser=geser, g=g, **k)
ke = lambda b, k='awal', g=0: dict(baris=b, kata=k, geser=g)
SFX = [
 s('porselen', 0, 'awal', .5, .35), s('porselen', 0, 3, .1, .3, pan=.3), s('porselen', 0, 7, .2, .35, pan=-.1), s('porselen', 1, 'awal', -.4, .35, pan=.2), s('porselen', 1, 9, .1, .55), s('porselen', 1, 'akhir', .1, .45, pan=.3), s('dawai', 2, 'awal', -.2, .55, dur=4.0, naik=.8, benih=11), s('jeda', 2, 3, .25, 1, dur=1.2, sisa=.3), s('dentum', 2, 3, .15, .30, puncak=1, lihat=0),
 s('dawai', 4, 'awal', -.2, .7, dur=3.6, naik=.8, benih=12), s('napas', 4, 'akhir', .1, .4), s('dentum', 5, 'awal', -.8, .20, lihat=0),
 s('cetik', 5, 15, .2, .5), s('cetik', 5, 16, .2, .45), s('tabur', 9, 4, 0, 1.0, dur=1.0), s('cetik', 9, 7, .2, .7), s('kotakmusik', 10, 'awal', .3, .42, sampai=ke(11, 0), pudar=1.2),
 s('langkah', 12, 'awal', -.9, .5, n=2), s('porselen', 13, 'akhir', .15, .35), s('detak', 14, 'awal', .1, .3, n=3, jarak=.7, serang=.03), s('belbecak', 15, 8, .1, .5), s('cungkil', 16, 'awal', .1, .25, dur=.3),
 s('tetes', 19, 'akhir', .15, .8, n=2, jarak=1.1), s('tetes', 21, 'awal', -.5, .8, n=2, jarak=1.2), s('dawai', 21, 3, 0, .45, dur=3.6, naik=.8, benih=14), s('kotakmusik', 22, 5, 0, .34, sampai=ke(23, 0), pudar=1.0),
 s('jamdentang', 23, 'awal', -1.1, .5, n=2), s('porselen', 24, 'awal', -.4, .4), s('porselen', 26, 0, .5, .6), s('sobek', 26, 7, .1, .25, dur=.4),
 s('jamdentang', 27, 'awal', -1.5, .7, n=2, jarak=1.0), s('porselen', 27, 0, .4, .35), s('porselen', 27, 1, .4, .35, pan=.3), s('dawai', 28, 'awal', 0, .6, dur=4.6, naik=.85, benih=15), s('porselen', 28, 'akhir', .2, .3), s('napas', 29, 'akhir', -.2, 1.0, pan=.75),
 s('jeda', 30, 'awal', -1.1, 1, dur=1.0, sisa=.2), s('terkam', 30, 'awal', -.16, .85, dur=1.1, puncak=2), s('dawai', 30, 2, 0, .8, dur=6.0, naik=.7, benih=16), s('tetes', 30, 9, .1, .6, n=1), s('dentum', 30, 17, -.1, .28, lihat=0), s('dawai', 30, 17, 0, .7, dur=4.0, naik=.7, benih=17),
 s('kotakmusik', 31, 0, .2, .36, sampai=ke(31, 12), pudar=.8), s('tetes', 31, 'akhir', .1, .9, n=2, jarak=1.0),
 s('garis', 32, 9, 0, .5), s('jamdentang', 33, 'awal', -1.3, .6, n=1), s('porselen', 33, 1, .2, .3), s('garis', 35, 'awal', -.1, .5), s('jamdentang', 36, 'awal', -1.3, .6, n=1), s('teguk', 36, 4, 0, .5), s('garis', 36, 7, 0, .5), s('jamdentang', 37, 'awal', -1.3, .6, n=1), s('porselen', 37, 6, 0, .35), s('garis', 37, 12, 0, .5), s('tetes', 38, 'akhir', .1, .7, n=2),
 s('bingkai', 39, 'awal', -.85, .7), s('porselen', 39, 'awal', -.8, 1.0), s('jeda', 42, 'awal', -1.2, 1, dur=1.0, sisa=.3), s('dawai', 42, 11, 0, .75, dur=4.2, naik=.85, benih=18), s('jeda', 44, 'awal', -.6, 1, dur=.5, sisa=.3), s('jeda', 45, 'awal', -1.3, 1, dur=1.2, sisa=.25), s('dawai', 45, 2, 0, .7, dur=5.0, naik=.8, benih=19), s('tetes', 45, 'akhir', .2, .8, n=2),
 s('jeda', 46, 'awal', -1.6, 1, dur=.5, sisa=.25), s('ketukan', 46, 'awal', -1.25, .9, n=3, puncak=2), s('sobek', 47, 7, 0, .3, dur=.5), s('dentum', 47, 15, 0, .22, lihat=0), s('porselen', 48, 0, 0, .2), s('garis', 48, 0, .2, .35), s('garis', 48, 3, .2, .35), s('garis', 48, 7, .2, .35),
 s('detak', 50, 8, 0, .35, n=6, jarak=.7, serang=.03), s('sobek', 52, 1, 0, .3, dur=.7), s('dawai', 53, 'awal', -.2, .65, dur=5.0, naik=.8, benih=20),
 s('langkah', 54, 'awal', -1.2, .5, n=2), s('hujanlama', 55, 1, 0, 1.0, naik=2.0, pudar=2.6, sampai=ke(62, 'awal', -.8)), s('guntur', 56, 'awal', -2.6, .5), s('kotakmusik', 58, 'awal', 0, .26, sampai=ke(60, 0), pudar=1.0), s('lampu', 61, 'akhir', .9, .8, n=1), s('tetes', 62, 'awal', -.4, .6, n=2, jarak=1.3),
 s('kotakmusik', 62, 12, 0, .32, sampai=ke(62, 25), pudar=1.0), s('jeda', 62, 26, -.1, 1, dur=1.4, sisa=.3), s('dawai', 64, 0, 0, .55, dur=6.0, naik=.8, benih=21), s('dentum', 64, 8, 0, .22, lihat=0),
 s('porselen', 65, 5, 0, .6), s('porselen', 65, 7, 0, .6, pan=.3), s('jamdentang', 66, 'awal', -.7, .6, n=1), s('lampu', 66, 'akhir', .5, .9, n=1), s('jeda', 67, 'awal', -1.6, 1, dur=.9, sisa=.2), s('dentum', 67, 'awal', -.6, .5, puncak=2, lihat=0), s('langkah', 67, 'awal', -.3, .7, n=5, jarak=.62), s('dawai', 67, 5, 0, .75, dur=6.0, naik=.8, benih=22),
 s('jeda', 69, 'awal', -1.9, 1, dur=1.8, sisa=.2), s('jeda', 70, 'awal', -.9, 1, dur=.8, sisa=.25), s('kotakmusik', 71, 0, 0, .34, sampai=ke(73, 0), pudar=1.0), s('sobek', 72, 8, 0, .25, dur=.5), s('kotakmusik', 74, 0, 0, .40, sampai=ke(75, 'awal', -.3), pudar=.8), s('cetik', 74, 17, 0, .7), s('jeda', 76, 'awal', -1.1, 1, dur=1.0, sisa=.3), s('porselen', 77, 0, .3, .6), s('kotakmusik', 78, 0, 0, .42, sampai=ke(79, 'awal', -1.6), pudar=1.4), s('porselen', 78, 3, 0, .4), s('tetes', 78, 7, 0, .7, n=1),
 s('belbecak', 79, 'awal', -1.2, .9), s('porselen', 80, 2, .1, .5), s('porselen', 81, 1, 0, .35), s('porselen', 81, 4, 0, .35, pan=.4), s('kotakmusik', 82, 0, 0, .32, sampai=ke(83, 'akhir', .2), pudar=1.2), s('porselen', 83, 5, 0, .5), s('jamdentang', 84, 'awal', -1.6, .7, n=2, jarak=1.0), s('porselen', 84, 3, 0, .8), s('dentum', 84, 3, .05, .22, lihat=0), s('dawai', 85, 'awal', 0, .6, dur=4.5, naik=.8, benih=23), s('porselen', 85, 'akhir', .2, .8), s('dentum', 86, 'akhir', 1.0, .16, lihat=0),
]
L = dict(ukuran=[1920, 1080], gaya_visual='kertas', gaya_sub='dna', sub_maks_huruf=44, hook_penuh=True, nama_tamu={k: '' for k in ('tamu_anak', 'tamu_tua', 'tamu_pria', 'bapak', 'becak')}, cepat=1.0, jeda=.35, jeda_napas_maks=.80, maxrate='9000k', fps=60, mengalah=.12, dengung=-20, batas_lapis=-15.5, batas_efek=-8.5,
 latar=dict(jangkrik=None, kodok=None, angin=-37, drone=None, derit=None), seed=707, nada=dict(ratih=-1.2, tamu_tua=-.4, bapak=-1.0, becak=-2.2), ayun=dict(ratih=1.2), labels=[dict(teks='Tegal, 2003', baris=5, kata='awal', geser=-.6, dur=4.5), dict(teks='Tegal, 1998', baris=56, kata='awal', geser=-2.6, dur=4.0)],
 penutup=[dict(adegan='radio', lanjut=True, durasi=2.6, jeda=.2, tegang=.15)], baris=[baris(q, i) for i, q in enumerate(B)], sfx=SFX)
# hujan 1998 dilihat dari depan warung sebelum Bapak bicara
L['baris'][56]['sisip'] = [dict(adegan='hujan98', durasi=2.6, p={}, tr=0, gerak='diam', tegang=.2)]; L['baris'][56]['jeda'] = .6
for i, r, d in ((51, '4-4', 9), (80, '2-2', 4), (69, '0-4', -2.5)):       # kata yang tenggelam atau terlalu keras di speaker HP
    L['baris'][i]['keras_kata'] = {r: d}
(F / 'linimasa.json').write_text(json.dumps(L, ensure_ascii=False, indent=1)); print(len(B), 'baris', sum(1 + len(q[3]) for q in B), 'bidikan', len(SFX), 'bunyi')
