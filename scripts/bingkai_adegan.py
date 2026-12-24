"""python scripts/bingkai_adegan.py out_dir adegan@detik[@param=nilai,...] ... : satu bingkai penuh 1080x1920 per adegan + terang L* (target rata-rata >= 26, malam >= 20)"""
import sys,io,glob
from pathlib import Path
import numpy as np,cv2
from playwright.sync_api import sync_playwright
out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
js=''.join(Path('studio-aset/cetakan-horor/'+f).read_text()+'\n' for f in ('noir.js','rumah.js'))
exe=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe);pg=b.new_page(viewport={'width':1080,'height':1920});er=[];pg.on('pageerror',lambda e:er.append(str(e)))
    pg.set_content('<body style="margin:0;background:#000"><div id=v style="position:absolute;left:-60px;top:-60px"><div id=padam></div></div>');pg.add_script_tag(content=js);pg.add_style_tag(content='.L{display:none;position:absolute}')
    for i,q in enumerate(sys.argv[2:]):
        n,*r=q.split('@'); l=float(r[0]) if r else 1.0; pr={a.split('=')[0]:float(a.split('=')[1]) for a in (r[1].split(',') if len(r)>1 else [])}
        try: pg.evaluate("([n,l,pr])=>{document.querySelectorAll('.L').forEach(e=>e.style.display='none');const e=document.getElementById('S_'+n);e.style.display='block';NOIR[n](e,7+l,{a:7,b:10,n,...pr},l/3)}",[n,l,pr])
        except Exception as e: print(n,'GAGAL',str(e)[:200]); continue
        im=cv2.imdecode(np.frombuffer(pg.screenshot(type='jpeg',quality=92),np.uint8),1); f=out/f'{i:02d}_{n}.jpg'; cv2.imwrite(str(f),im)
        L=cv2.cvtColor(cv2.resize(im,(108,192),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2LAB)[:,:,0].astype(float)/2.55; print(f'{n}@{l} terang {L.mean():.0f} gelap(<15) {(L<15).mean()*100:.0f}% {f}')
    b.close(); print(er[:3])
