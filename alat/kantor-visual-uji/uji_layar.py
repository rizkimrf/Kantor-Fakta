import json,http.server,threading,functools,shutil,sys,glob
from pathlib import Path
from playwright.sync_api import sync_playwright
U=Path('/tmp/ev/kvbaru/uji'); A=Path('/home/claude/repo-kantor/alat'); shutil.copy(A/'kantor-visual-hp.html',U/'index.html'); shutil.copy(A/'kantor-visual-kalender.js',U/'kalender.js')
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=str(U),**k)
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); P=sv.server_port; threading.Thread(target=sv.serve_forever,daemon=True).start()
d='/tmp/claude-tool-results/b2c367d1-883a-5ec0-baeb-fd53c4aa9a78/'; R='/home/claude/repo-kantor/_kv/'
baca=lambda f:[json.loads(l) for l in open(d+f) if l.strip().startswith('{')]
D={'kantor/status':json.load(open(R+'status.json')),'kantor/usulan':json.load(open(R+'usulan.json')),'kantor/kalender':json.load(open(R+'kalender.json')),'kantor/rapor':baca('mcp-claude-artifacts-blob-1798141009826-htiixf-5e7ba24d.txt')[0]['data'],'kantor/laporan':baca('mcp-claude-artifacts-blob-1798141010386-vypt0l-bfce7f7a.txt')[0]['data']}
for x in baca('mcp-claude-artifacts-blob-1798141013649-1djt7x-0741e08d.txt'): D['unggah_manual/'+x['id']]=x['data']
for x in baca('mcp-claude-artifacts-blob-1798141015167-fwre33-f7d4c8af.txt'): D['keputusan_ide/'+x['id']]=x['data']
for x in baca('mcp-claude-artifacts-blob-1798141015890-tvfyxb-44d0b59e.txt'): D['pesan/'+x['id']]=x['data']
STUB="""(()=>{const D=%s, L={}; const kab=p=>(L[p]||[]).forEach(f=>f()); const kol=c=>Object.keys(D).filter(k=>k.startsWith(c+'/')&&k.split('/').length===2);
const dok=p=>({onSnapshot(f){const g=()=>f({exists:p in D,data:()=>D[p]});(L[p]=L[p]||[]).push(g);setTimeout(g,120)},async set(v){D[p]=v;kab(p);kab(p.split('/')[0])},async delete(){delete D[p];kab(p);kab(p.split('/')[0])}});
const co=c=>({doc:i=>dok(c+'/'+i),onSnapshot(f){const g=()=>f({docs:kol(c).map(k=>({id:k.split('/')[1],data:()=>D[k]}))});(L[c]=L[c]||[]).push(g);setTimeout(g,120)},orderBy(){return this},limit(){return this},async add(v){D[c+'/x'+Date.now()]=v;kab(c)}});
window.__D=D; window.claude={use:async n=>n==='db'?{doc:dok,collection:co}:null};})();"""%json.dumps(D)
def buka(p,lebar=412,tinggi=870,skala=2):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=b.new_context(viewport=dict(width=lebar,height=tinggi),device_scale_factor=skala,has_touch=True,permissions=['clipboard-read','clipboard-write']); g=c.new_page(); salah=[]
    g.on('pageerror',lambda e:salah.append(str(e))); g.on('console',lambda m:salah.append(m.text) if m.type=='error' and 'ERR_' not in m.text and 'Failed to load' not in m.text else None); g.route('**/fonts.g*',lambda r:r.abort()); g.route('**/_blob/**',lambda r:r.abort()); g.add_init_script(STUB); g.goto(f'http://127.0.0.1:{P}/index.html'); g.wait_for_timeout(900); return b,g,salah
if __name__=='__main__':
    with sync_playwright() as p:
        b,g,salah=buka(p)
        for i,t in enumerate(('Kantor','Kalender','Naskah','Produksi','Evaluasi','Pesan')): g.click(f'nav button:has-text("{t}")'); g.wait_for_timeout(420); g.screenshot(path=f'/tmp/ev/kvbaru/t{i}.png'); print(t,'lebar',g.evaluate('document.documentElement.scrollWidth'),'tinggi',g.evaluate('document.documentElement.scrollHeight'))
        print('galat',salah); b.close()
