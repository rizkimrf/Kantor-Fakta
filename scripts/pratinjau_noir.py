"""python scripts/pratinjau_noir.py awalan out.jpg [nama[@lt] ...] : lembar bingkai adegan noir tanpa audio"""
import sys,re,io,glob
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
aw,out,*pil=sys.argv[1:]
js=''.join(Path('studio-aset/cetakan-horor/'+f).read_text()+'\n' for f in ('noir.js','rumah.js') if Path('studio-aset/cetakan-horor/'+f).exists())
nama=[n for n in re.findall(r"adegan\('([^']+)'",js) if n.startswith(aw)]
dft=[(n,l,{}) for n in nama for l in (1.3,)]
if pil: dft=[(q[0],float(q[1]) if len(q)>1 else 1.3,{a.split('=')[0]:float(a.split('=')[1]) for a in (q[2].split(',') if len(q)>2 else [])}) for q in (p.split('@') for p in pil)]   # adegan@detik@param=nilai,param=nilai
exe=sorted(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux64/chrome'))[-1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=exe);pg=b.new_page(viewport={'width':1080,'height':1920});er=[];pg.on('pageerror',lambda e:er.append(str(e)))
    pg.set_content('<body style="margin:0;background:#000"><div id=v style="position:absolute;left:-60px;top:-60px"><div id=padam></div></div>');pg.add_script_tag(content=js)
    pg.add_style_tag(content='.L{display:none;position:absolute}')
    im=[]
    for n,l,pr in dft:
        try: pg.evaluate("([n,l,pr])=>{document.querySelectorAll('.L').forEach(e=>e.style.display='none');const e=document.getElementById('S_'+n);e.style.display='block';const c=e.querySelector('canvas').getContext('2d');NOIR[n](e,7+l,{a:7,b:10,n,...pr},l/3)}",[n,l,pr])
        except Exception as e: er.append(n+': '+str(e)[:200]); continue
        im.append(Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=90))).resize((360,640)))
    b.close()
k=min(6,len(im));L=Image.new('RGB',(k*366,((len(im)+k-1)//k)*646))
for i,m in enumerate(im):L.paste(m,(i%k*366,i//k*646))
L.save(out,quality=88);print([n for n,*_ in dft],er)
