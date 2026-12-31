"""Linimasa Tujuh Termos Hajatan: satu tempat untuk urutan bidikan, jeda, dan bunyi. python buat_linimasa.py -> jadi/linimasa.json
Tiap baris: (adegan, jeda sebelum kalimat, p, [(kata ke-, adegan, p), ...], ubahan)."""
import json
from pathlib import Path
F = Path(__file__).resolve().parent / 'jadi'; N = [q for q in (F / 'naskah_suara.txt').read_text().splitlines() if q.strip()]; Z = {}
B = [
 # 1. Satu jadi dua, jadi tiga (0-11)
 ('termos1', 0, Z, [(8, 'termos_nama', Z), (11, 'termos_tutup', Z)], dict(tegang=.15)), ('dua_termos', .35, Z, []), ('n_teh', .35, Z, [(4, 'gembok', Z)]), ('om_kunci', .3, Z, [(3, 'kunci_saku', Z)]),
 ('dua_tutup', .45, Z, [(2, 'uap_dua', Z)], dict(tegang=.35)), ('tenda_malam', .8, dict(n=2), [(4, 'terpal_ketuk', dict(a='k:akhir:.2', b='k:akhir:.62', c='k:akhir:1.04'))], dict(tegang=.45, sobek=.5)), ('siluet', 2.2, Z, [], dict(tegang=.6)),
 ('rara_tarik', .45, Z, []), ('om_knob', .35, Z, []), ('barisan', .9, dict(n=3, tambah='k:1:.15'), [], dict(tegang=.35, sobek=.5)), ('n_mana', .45, Z, []), ('om_bus', .4, Z, []),
 # 2. Cuma sekali (12-19)
 ('undangan', .7, Z, [(6, 'luar_tenda', Z)], dict(sobek=.5)), ('om_bangga', .4, Z, []), ('rara_kamera', .6, Z, [(7, 'speaker', dict(a='k:akhir:.35', b='k:akhir:.77', c='k:akhir:1.19'))]), ('gantung_kal', 1.75, Z, [(6, 'kalender', dict(n=3)), (13, 'barisan', dict(n=3))]),
 ('mbah_teras', .8, Z, [(7, 'tulis_nama', Z), (17, 'mbah_lupa', Z)], dict(sobek=.5)), ('permen_tangan', .5, dict(b='k:9', c='k:12'), [(14, 'mbah_tiup', Z), (19, 'rara_minum', Z)]), ('r_pulang', .6, Z, []), ('n_siapa', .5, Z, [(3, 'tiga_nama', Z)], dict(tegang=.3)),
 # 3. Yang ditanya Rara (20-24)
 ('darmo_kerja', .8, Z, [], dict(sobek=.5)), ('dm_bukan', .35, Z, [(3, 'tumpukan', Z), (10, 'pagar_kecil', Z)]), ('r_siapa', .4, Z, []), ('dm_wah', .5, Z, [(1, 'om_jauh', Z)], dict(tegang=.3)),
 ('tenda_kosong', .7, Z, [], dict(tegang=.35)),
 # 4. Sebesar uang logam (25-35)
 ('kolong_meja', 1.0, Z, [(8, 'sandal_', Z), (13, 'kolong_dekat', dict(dekat=1))], dict(tegang=.35, sobek=.5)), ('speaker_mati', .8, Z, [(4, 'kolong_ketuk', dict(a='k:4:.1', b='k:4:.52', c='k:4:.94'))], dict(tegang=.6)), ('kolong_cu', 1.0, Z, [], dict(tegang=.75)),
 ('sobekan', .8, Z, [(8, 'rara_intip', Z)], dict(tegang=.6)), ('lubang_mata', .7, dict(mata='k:3:.25'), [], dict(tegang=.8)), ('mbah_hantu', .9, Z, [(4, 'mbah_hantu_cu', Z)], dict(tegang=.6)), ('rara_lubang', .6, Z, [], dict(tegang=.4)), ('mbah_bicara', .6, Z, [(5, 'pagar_tutup', Z)], dict(tegang=.45)),
 ('rara_lubang2', .5, Z, [(6, 'lepas_pita', Z)]), ('pita_tangan', .5, Z, [(4, 'pita_dorong', Z), (8, 'pita_tarik', Z)], dict(tegang=.35)), ('jari_sentuh', .5, Z, [(4, 'rara_dingin', Z)], dict(tegang=.5)),
 # 5. Halo, Nur (36-46)
 ('barisan_np', .9, dict(n=4), [(3, 'tutup_isi', dict(isi='permen'))], dict(sobek=.5, tegang=.3)), ('r_permen', .4, Z, [(3, 'permen_nenek', Z)]), ('om_mimpi', .45, Z, []), ('r_pita', .4, Z, []), ('om_diam', .5, Z, [(4, 'speaker_np', Z), (7, 'kursi_kosong', Z)], dict(tegang=.25)),
 ('wartel', .9, Z, [(7, 'angka_telepon', Z)], dict(sobek=.5)), ('n_halo', .8, Z, []), ('n_sunyi', .9, Z, [(3, 'r_menengok', Z)], dict(tegang=.4)), ('n_nggak', .8, Z, [], dict(tegang=.55)), ('gagang', .5, Z, [], dict(tegang=.45)), ('r_masih', .5, Z, [], dict(tegang=.35)),
 # 6. Obat (47-51)
 ('barisan_np', .9, dict(n=5, dingin=1), [(8, 'termos_dingin', dict(dingin=1)), (12, 'tutup_isi', dict(isi='air'))], dict(tegang=.35, sobek=.5)), ('r_obat', .4, Z, [(8, 'tutup_isi', dict(isi='obat'))], dict(tegang=.4)), ('nenek_tiang', .6, Z, [(5, 'mbah_obat', Z)], dict(tegang=.4)), ('n_bus', .5, Z, []), ('om_lirik', .5, dict(a='k:5', b='k:7'), [], dict(tegang=.3)),
 # 7. Malam pertama (52-59)
 ('om_mengaku', .8, Z, [], dict(tegang=.4)), ('mbah_celah', 1.9, Z, [], dict(tegang=.3, sobek=.5)), ('tenda_malam', .5, dict(n=0), [(3, 'speaker', Z), (7, 'mbah_peluk', dict(sesak=1))]), ('mbah_sodor', .5, Z, []), ('ambil', .5, Z, [(2, 'meja_diam', Z)]), ('om_celah', .5, Z, []),
 ('tutup_terpal', .5, Z, [(2, 'speaker', Z), (4, 'terpal_ketuk', dict(a='k:7:.1', b='k:7:.52', c='k:7:.94', kuat=.6))], dict(tegang=.45)), ('r_dengar', .6, Z, [], dict(sobek=.5)),
 # 8. Di balik pagar (60-70)
 ('tarik_meja', .8, dict(darmo='k:4'), [(7, 'rara_senter', Z), (10, 'pagar_kecil', dict(malam=1))], dict(tegang=.45)), ('buka_pagar', .4, Z, [], dict(tegang=.4)), ('teras_mbah', 1.1, Z, [(8, 'teras_dekat', Z)], dict(tegang=.2)), ('tangan_dua', .8, Z, [(3, 'tutup_mata', Z)], dict(tegang=.25)),
 ('darmo_kal', .8, Z, [(7, 'kal_sobek', Z)], dict(tegang=.4)), ('r_bukan', .5, Z, [], dict(tegang=.35)), ('barisan_malam', .7, dict(n=5), [(6, 'pangkuan', Z)], dict(tegang=.5)), ('pita_gagang', 1.0, dict(pita='k:2'), [], dict(tegang=.7)),
 ('n_maaf', 1.6, Z, []), ('tuang', .8, Z, [(6, 'rara_tiup', Z), (8, 'taruh_teh', Z)]), ('r_gantian', .6, Z, []),
 # 9. Malam ketujuh (71-74)
 ('n_undur', 1.0, Z, [], dict(sobek=.5)), ('om_sebar', .4, Z, []), ('kalender', .8, dict(n=7, coret='k:1:.2', malam=1), [(4, 'pesta', Z)], dict(tegang=.3, sobek=.5)), ('tamu_pulang', .6, Z, [(6, 'om_kursi', Z)], dict(tegang=.35)),
 # 10. Pagarnya ketutup (75-85)
 ('terpal_turun', .8, dict(b='k:8', c='k:11', d='k:15'), [], dict(tegang=.7)), ('speaker_sendiri', .6, Z, [(6, 'om_dorong', Z), (10, 'dorong_dekat', Z)], dict(tegang=.75)), ('om_teriak', .4, Z, [], dict(tegang=.8)), ('luar_malam', .5, Z, [(7, 'rara_tidur', Z)], dict(tegang=.4)), ('om_napas', .5, Z, [], dict(tegang=.8)),
 ('speaker_kecil', .7, dict(kecil=1), [(2, 'terpal_ketuk', dict(a='k:2:.1', b='k:2:.52', c='k:2:.94')), (6, 'celah_buka', dict(mode=0))], dict(tegang=.7)), ('mbah_balik', 1.3, dict(mode=1), [], dict(tegang=.6)), ('celah_tutup', .8, dict(mode=2), [], dict(tegang=.6)),
 ('subuh_tenda', 1.2, Z, [(4, 'om_duduk', Z), (8, 'om_duduk', dict(bisu=1)), (11, 'luar_pagi', Z)], dict(sobek=.5)), ('pangkuan_om', .8, Z, [], dict(tegang=.35)), ('r_jaga', .6, Z, []),
 # 11. Rumah belakang (86-91)
 ('rd_rumah', 1.5, Z, [(6, 'gang_kota', Z)], dict(sobek=.5)), ('buka_pintu', .8, Z, [(8, 'termos_kota', Z), (10, 'uap_kota', Z)], dict(tegang=.35)), ('nama_lain', .7, Z, [(9, 'rd_bingung', Z)], dict(tegang=.45)), ('rumah_belakang', .9, dict(bawah=1), [], dict(tegang=.5)), ('rd_lari', .7, Z, [(4, 'ketuk_pagar', dict(a='k:6:.1', b='k:6:.52', c='k:6:.94'))], dict(tegang=.5)), ('pagar_diam', 1.9, dict(a='k:akhir:.80', b='k:akhir:1.22', c='k:akhir:1.64'), [], dict(tegang=.45)),
]
assert len(B) == len(N) == 92, (len(B), len(N))
def baris(q, i):
    a, j, p, ptg, *x = q; x = x[0] if x else {}; o = dict(adegan=a, jeda=j, p=p, tr=0, gerak='diam', tegang=x.get('tegang', .08), **{k: v for k, v in x.items() if k != 'tegang'})
    if ptg: o['potong'] = [dict(kata=k, adegan=n, p=pp, tr=0, gerak='diam') for k, n, pp in ptg]
    return o
s = lambda jenis, baris, kata='awal', geser=0, g=.6, **k: dict(jenis=jenis, baris=baris, kata=kata, geser=geser, g=g, **k)
ke = lambda b, k='awal', g=0: dict(baris=b, kata=k, geser=g)
SFX = [
 s('porselen', 0, 'awal', .05, .35), s('garis', 0, 8, .1, .25), s('dawai', 1, 2, 0, .45, dur=3.4, naik=.8, benih=31), s('cetik', 3, 3, .1, .6), s('porselen', 4, 'awal', -.1, .4), s('dentum', 4, 5, .05, .20, lihat=0),
 s('ketukan', 5, 'akhir', .2, .8, n=3), s('dawai', 6, 'awal', -.2, .6, dur=4.0, naik=.8, benih=32), s('cetik', 8, 'awal', -.2, .5), s('porselen', 9, 1, .15, .7), s('dentum', 9, 1, .15, .20, lihat=0),
 s('sobek', 12, 'awal', -.2, .2, dur=.4), s('orkes', 14, 7, -.1, .75, sampai=ke(15, 1), pudar=1.0), s('ketukan', 14, 'akhir', .35, .62, n=3, serang=8), s('garis', 15, 10, 0, .5), s('kotakmusik', 16, 0, .1, .36, sampai=ke(18, 0), pudar=1.2), s('garis', 16, 7, .1, .35), s('cetik', 17, 9, 0, .6), s('cetik', 17, 12, 0, .6), s('dawai', 19, 4, 0, .5, dur=3.6, naik=.8, benih=33),
 s('langkah', 20, 'awal', -.5, .45, n=3), s('bingkai', 21, 4, .1, .35), s('dawai', 23, 3, 0, .45, dur=3.4, naik=.8, benih=34), s('dawai', 24, 0, 0, .55, dur=3.6, naik=.85, benih=35),
 s('jamdentang', 25, 'awal', -.9, .5, n=1), s('orkes', 25, 0, 0, .30, sampai=ke(26, 2), pudar=.12, pita=(260, 1500)), s('jeda', 26, 3, .2, 1, dur=1.2, sisa=.3), s('ketukan', 26, 4, .1, 1.0, n=3, puncak=1), s('napas', 27, 'awal', -.8, .5, pan=.6), s('dawai', 27, 'awal', 0, .55, dur=4.2, naik=.8, benih=36),
 s('jeda', 29, 3, -.7, 1, dur=.8, sisa=.25), s('terkam', 29, 3, .25, .80, dur=1.1, puncak=2), s('dawai', 30, 'awal', -.4, .75, dur=6.5, naik=.7, benih=37), s('bingkai', 32, 5, 0, .3), s('kotakmusik', 33, 0, 0, .28, sampai=ke(34, 8), pudar=1.0), s('sobek', 33, 7, 0, .2, dur=.4), s('sobek', 34, 9, 0, .28, dur=.8), s('jeda', 35, 3, .3, 1, dur=.7, sisa=.3), s('dentum', 35, 4, 0, .22, lihat=0),
 s('porselen', 36, 'awal', -.1, .5), s('cetik', 36, 8, .1, .6), s('orkes', 40, 4, -.1, .85, sampai=ke(41, 'awal', -.2), pudar=.6), s('getar', 41, 7, 0, .30), s('cetik', 41, 8, .1, .5), s('cetik', 41, 9, .1, .5), s('cetik', 41, 10, .1, .5), s('detak', 43, 'awal', 0, .3, n=4, jarak=.7, serang=.03), s('jeda', 44, 'awal', -.8, 1, dur=.7, sisa=.3), s('dawai', 44, 1, 0, .6, dur=4.6, naik=.8, benih=38),
 s('porselen', 47, 7, .1, .6), s('dentum', 47, 7, .1, .20, lihat=0), s('tuang', 47, 12, 0, .4), s('garis', 48, 8, 0, .45), s('dawai', 48, 8, 0, .5, dur=3.8, naik=.8, benih=39), s('bingkai', 49, 'awal', .1, .45), s('kotakmusik', 49, 5, 0, .30, sampai=ke(50, 0), pudar=.8), s('jeda', 52, 'awal', -.7, 1, dur=.6, sisa=.3),
 s('ketukan', 53, 'awal', -1.75, .42, n=3, serang=16), s('orkes', 54, 3, 0, .6, sampai=ke(55, 'awal', -.1), pudar=.6), s('napas', 54, 'akhir', -.5, .6), s('kotakmusik', 55, 0, 0, .28, sampai=ke(57, 0), pudar=.8), s('porselen', 56, 1, 0, .4), s('jeda', 57, 'awal', -.5, 1, dur=.4, sisa=.3), s('sobek', 58, 0, .1, .3, dur=.7), s('orkes', 58, 2, 0, .95, sampai=ke(59, 'awal', -.2), pudar=.5), s('ketukan', 58, 7, .1, .5, n=3, jarak=.9),
 s('bingkai', 60, 1, 0, .8), s('bingkai', 60, 5, 0, .6), s('cetik', 60, 7, .1, .6), s('derit', 61, 'awal', 0, .4), s('jeda', 62, 'awal', -1.0, 1, dur=1.0, sisa=.25), s('dawai', 62, 2, 0, .5, dur=6.0, naik=.8, benih=40), s('sobek', 64, 2, 0, .2, dur=.4), s('dentum', 64, 8, 0, .24, lihat=0), s('dawai', 66, 6, 0, .55, dur=4.2, naik=.85, benih=41),
 s('jeda', 67, 'awal', -.8, 1, dur=.7, sisa=.3), s('jeda', 67, 2, -.5, 1, dur=.5, sisa=.25), s('dentum', 67, 3, .1, .5, puncak=2, lihat=0), s('dawai', 67, 3, 0, .7, dur=5.5, naik=.5, benih=42), s('kotakmusik', 68, 0, 0, .34, sampai=ke(71, 'awal', -.4), pudar=1.4), s('tuang', 69, 1, 0, .5), s('porselen', 69, 10, 0, .5),
 s('garis', 73, 1, .2, .5), s('orkes', 73, 4, -.1, .9, sampai=ke(74, 6), pudar=1.0), s('langkah', 74, 3, 0, .4, n=4, jarak=.42), s('bingkai', 74, 12, 0, .35), s('sobek', 75, 'awal', .1, .6, dur=.5), s('dentum', 75, 'awal', .35, .3, lihat=0), s('sobek', 75, 8, 0, .6, dur=.4), s('dentum', 75, 8, .2, .35, lihat=0), s('sobek', 75, 11, 0, .6, dur=.4), s('dentum', 75, 11, .2, .4, lihat=0), s('dentum', 75, 15, .2, .55, lihat=0), s('dawai', 75, 6, 0, .7, dur=6.0, naik=.8, benih=43),
 s('orkes', 76, 2, -.1, 1.35, sampai=ke(78, 0), pudar=.12, masuk=.1), s('bingkai', 76, 13, 0, .5), s('orkes', 78, 0, 0, .55, sampai=ke(79, 'awal', -.1), pudar=.1, pita=(200, 900)), s('orkes', 79, 'awal', -.1, 1.15, sampai=ke(80, 2), pudar=1.1, masuk=.08), s('napas', 79, 'akhir', .05, .8), s('ketukan', 80, 2, .1, .9, n=3, jarak=.5), s('sobek', 80, 6, 0, .3, dur=.8),
 s('jeda', 81, 'awal', -1.1, 1, dur=1.0, sisa=.2), s('dawai', 81, 'awal', 0, .6, dur=5.0, naik=.8, benih=44), s('sobek', 82, 2, 0, .3, dur=.8), s('dentum', 82, 'akhir', .3, .2, lihat=0), s('langkah', 83, 'awal', -.8, .45, n=4), s('kotakmusik', 83, 11, 0, .28, sampai=ke(85, 0), pudar=1.0), s('porselen', 84, 3, .1, .6),
 s('kotakmusik', 86, 0, .1, .32, sampai=ke(87, 5), pudar=1.4), s('derit', 87, 'awal', .3, .35), s('porselen', 87, 7, 0, .5), s('dawai', 88, 0, 0, .5, dur=5.0, naik=.8, benih=45), s('garis', 88, 4, 0, .35), s('jeda', 89, 'awal', -.7, 1, dur=.6, sisa=.25), s('dentum', 89, 5, .05, .4, puncak=1, lihat=0), s('langkah', 90, 1, 0, .6, n=5, jarak=.26), s('jeda', 90, 4, -.1, 1, dur=.8, sisa=.3), s('ketukan', 90, 6, .1, 1.0, n=3, jarak=.5), s('jeda', 91, 'awal', -1.6, 1, dur=1.5, sisa=.25), s('ketukan', 91, 'akhir', .80, .95, n=3, puncak=0), s('derit', 91, 'akhir', 2.3, .45),
]
L = dict(ukuran=[1920, 1080], gaya_visual='kertas', gaya_sub='dna', sub_maks_huruf=44, hook_penuh=True, nama_tamu={k: '' for k in ('tamu_anak', 'tamu_tua', 'tamu_pria', 'buyut', 'kakek')}, cepat=1.0, jeda=.35, jeda_napas_maks=.80, maxrate='9000k', fps=60, mengalah=.12, dengung=-16.5, batas_lapis=-15.5, batas_efek=-8.5,
 latar=dict(jangkrik=None, kodok=None, angin=-31, drone=None, derit=None), seed=733, nada=dict(ratih=-1.2, tamu_tua=-.4, buyut=-2.0, kakek=-1.4), ayun=dict(ratih=1.25, buyut=1.2), labels=[dict(teks='Klaten, 2003', baris=12, kata='awal', geser=-.4, dur=4.5), dict(teks='Sekarang', baris=86, kata='awal', geser=-.8, dur=4.0)],
 penutup=[dict(adegan='radio', lanjut=True, durasi=3.7, jeda=.2, tegang=.15)], kompres='acompressor=threshold=-19dB:ratio=2:attack=12:release=220', baris=[baris(q, i) for i, q in enumerate(B)], sfx=SFX)
for i, r, d in ((85, '4-4', 9), (64, '0-0', 7), (52, '3-4', 5), (47, '15-15', 3.5), (30, '0-1', 2), (18, '4-4', 3), (1, '0-0', 3)): L['baris'][i]['keras_kata'] = {r: d}      # kata yang tenggelam di speaker HP
# 31 Des (cek ulang Bos 18.54): dulu semua kalimat sama kerasnya (S p10-p90 cuma 2,5 LU). Sekarang berbisik di malam keempat, pecah di pagar dan di tenda, lalu turun lagi. Satuan dB.
KERAS = {5: -2, 6: -1, 24: -1.5, 25: -2.5, 26: -1.1, 27: -1.5, 28: -3, 29: -2.5, 30: -3, 31: -2.5, 32: -1, 33: -2, 34: -2.5, 35: -2.5, 43: -3, 44: -1, 45: -2, 50: 1.5, 51: -1, 52: -2.5, 53: -1, 54: -2, 55: -1.5, 56: -2, 57: -1, 58: -1.5, 59: -1, 60: 1.5, 61: 3.5, 62: -2.5, 63: -3, 64: -3.5, 65: -1, 66: -2, 67: -2, 68: -2, 69: -2.5, 70: -2.5, 74: -1, 76: 2.5, 77: 4.5, 78: -1.5, 79: 3.5, 80: -0.5, 81: -2.5, 82: -2.5, 83: -2, 84: -2, 85: -1, 88: -1.5, 89: -3, 90: 1, 91: -2}
for i, d in KERAS.items(): L['baris'][i]['keras'] = d
(F / 'linimasa.json').write_text(json.dumps(L, ensure_ascii=False, indent=1)); print(len(B), 'baris', sum(1 + len(q[3]) for q in B), 'bidikan', len(SFX), 'bunyi')
