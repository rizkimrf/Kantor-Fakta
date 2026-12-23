"""bangun ulang audio (tepi bersih) + linimasa versi 24 Des ronde QC-2. python bangun.py"""
import json, os, subprocess, sys, shutil
sys.path.insert(0, '/home/claude/repo-kantor/scripts')
R = '/home/claude/repo-kantor'; A = {'k04': 'antrean/2026-12-22_k04-jemuran-sampai-malam', 'k05b': 'antrean/2026-12-22_k05-dipanggil-sekali', 'k06b': 'antrean/2026-12-23_k06-potong-kuku-malam', 'k07b': 'antrean/2026-12-23_k07-cermin-ditutup-kain'}
import susun_ulang as SU
def asal(k):
    d = f'/tmp/ev/asal/{k}'; os.makedirs(d + '/audio', exist_ok=True)
    for f in ('naskah_suara.txt', 'linimasa.json', 'audio/narasi.mp3', 'audio/waktu_kata.json'):
        open(f'{d}/{f}', 'wb').write(subprocess.run(['git', '-C', R, 'show', f'HEAD:{A[k]}/{f}'], check=True, capture_output=True).stdout)
    return d
def audio(k, urutan):
    d = asal(k); json.dump({'urutan': urutan}, open(d + '/susun_ulang.json', 'w')); SU.main(d, True)
    w = f'/tmp/ev/uji/{k}'
    for f in ('naskah_suara.txt', 'audio/narasi.mp3', 'audio/waktu_kata.json'): shutil.copy(f'{d}/_susun/{f}', f'{w}/{f}')
    P = json.load(open(w + '/susun_ulang.json')); P['urutan'] = urutan; json.dump(P, open(w + '/susun_ulang.json', 'w'), ensure_ascii=False, indent=1)
def pot(L, i, ad, **kw):
    for p in L['baris'][i]['potong']:
        if p['adegan'] == ad: p.update(kw); return
    raise SystemExit(ad)
def simpan(k, L, dari):
    L['susun_ulang'] = {'tanggal': '2026-12-24', 'dari_baris': dari, 'catatan': 'tanpa suara baru (0 kredit ElevenLabs)'}; json.dump(L, open(f'/tmp/ev/uji/{k}/linimasa.json', 'w'), ensure_ascii=False, indent=1)
def muat(k): return json.load(open(f'/tmp/ev/uji/{k}/linimasa.json'))
def dari(U): return [u['dari'] for u in U]
# K04
U = json.load(open('/tmp/ev/uji/k04/susun_ulang.json'))['urutan']; audio('k04', U); L = muat('k04')
L['baris'][7]['sub_y'] = 265; pot(L, 7, 'k04_kaki', sub_y=265); pot(L, 7, 'k04_naik', sub_y=265); simpan('k04', L, dari(U))
# K05: baris 2 & 3 ditukar (reaksi Bayu dulu, baru kata Nenek)
U = json.load(open('/tmp/ev/uji/k05b/susun_ulang.json'))['urutan']; L = muat('k05b')
if dari(U)[2:4] == [3, 4]: U[2], U[3] = U[3], U[2]; L['baris'][2], L['baris'][3] = L['baris'][3], L['baris'][2]
audio('k05b', U); L['baris'][5]['adegan'] = 'k05b_kaki'; L['baris'][5]['gerak'] = 'diam'; simpan('k05b', L, dari(U))
# K06
U = json.load(open('/tmp/ev/uji/k06b/susun_ulang.json'))['urutan']; audio('k06b', U); L = muat('k06b')
pot(L, 1, 'k06_buang', sub_y=265); L['baris'][4]['adegan'] = 'k06b_hitung'
for p in L['baris'][8]['potong']: p['adegan'] = 'k06b_langit'; p['sub_y'] = 265
simpan('k06b', L, dari(U))
# K07: "Tia dilarang mendekat." dibuang (latar cukup dua kalimat pendek)
U = json.load(open('/tmp/ev/uji/k07b/susun_ulang.json'))['urutan']; L = muat('k07b')
if len(U) == 12:
    assert L['baris'][6]['adegan'] == 'k07_diam'; U.pop(6); L['baris'].pop(6); L['sfx'] = [dict(e, baris=e['baris'] - (e['baris'] > 6)) for e in L['sfx'] if e['baris'] != 6]
audio('k07b', U); L['baris'][4]['sub_y'] = 60; simpan('k07b', L, dari(U))
for k in A: print(k, [b['adegan'] for b in muat(k)['baris']]); print(open(f'/tmp/ev/uji/{k}/naskah_suara.txt').read())
