"""Apakah kata-katanya terdengar tanpa teks layar? Pengenal suara mendengarkan campuran jadi, lalu dicocokkan dengan naskah (Ken, 31 Des 2026).
python3 alat/dengar_ulang.py <folder cerita> [campuran.wav]     (tanpa wav: dibuat dulu dengan mesin.py --suara-ke, gratis)
Sekali pasang: pip install --break-system-packages sherpa-onnx; unduh sherpa-onnx-whisper-turbo.tar.bz2 (MIT, rilis "asr-models" GitHub k2-fsa/sherpa-onnx) dan buka di /tmp/asr.
Patokan 31 Des: Cerita 19 91,4% · Cerita 20 86,7% · Tujuh Termos 91,9%. Di bawah 85%, atau baris di bawah 60%: dengarkan/lihat gelombangnya. Nama orang dan kata daerah boleh salah eja."""
import difflib, json, os, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, scipy.io.wavfile as wf
R = Path(__file__).resolve().parents[1]; F = Path(sys.argv[1]).resolve(); M = os.environ.get('MODEL_DENGAR', '/tmp/asr/sherpa-onnx-whisper-turbo') + '/'
T = Path(tempfile.mkdtemp()); W = Path(sys.argv[2]) if len(sys.argv) > 2 else T / 'suara.wav'
if len(sys.argv) < 3:
    for a in (['--cek', '0'], ['--suara-ke', str(W), '--audio-saja']): subprocess.run([sys.executable, str(R / 'studio-aset/cetakan-horor/mesin.py'), str(F), *a], check=True, stdout=subprocess.DEVNULL)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(W), '-ac', '1', '-ar', '16000', str(T / 'k.wav')], check=True); sr, x = wf.read(T / 'k.wav'); x = x.astype(np.float32) / 32768
import sherpa_onnx
rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=M + 'turbo-encoder.int8.onnx', decoder=M + 'turbo-decoder.int8.onnx', tokens=M + 'turbo-tokens.txt', language='id', task='transcribe', num_threads=2)
G = []
for c in json.loads((F / '_kerja/rencana.json').read_text())['cap']:      # potongan teks digabung per ucapan
    if G and G[-1]['siapa'] == c['siapa'] and c['a'] - G[-1]['b'] < .45 and G[-1]['b'] - G[-1]['a'] < 9: G[-1]['b'] = c['b']; G[-1]['kata'] += c['kata']
    else: G.append(dict(a=c['a'], b=c['b'], siapa=c['siapa'], kata=list(c['kata'])))
bersih = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower().replace('nggak', 'gak').replace('enggak', 'gak').replace('ngga ', 'gak ')).split(); tot = ok = 0
for g in G:
    s = rec.create_stream(); s.accept_waveform(sr, np.concatenate([np.zeros(sr // 4, np.float32), x[max(0, int((g['a'] - .15) * sr)):int((g['b'] + .25) * sr)], np.zeros(sr // 2, np.float32)])); rec.decode_stream(s); t = s.result.text.strip()
    A, B = bersih(' '.join(g['kata'])), bersih(t); m = sum(q.size for q in difflib.SequenceMatcher(None, A, B).get_matching_blocks()); tot += len(A); ok += m
    print(f"{'  ' if m / max(1, len(A)) >= .6 else '? '}{g['a']:7.2f} {g['siapa']:<9} {m}/{len(A)} | {' '.join(g['kata'])} => {t}", flush=True)
print(f'KATA TERDENGAR {ok}/{tot} = {100 * ok / tot:.1f}%', 'LULUS' if ok / tot >= .85 else 'PERIKSA')
