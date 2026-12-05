import base64, json, sys
from pathlib import Path
R = Path("/home/claude/repo-kantor")
JS = (R/"studio-aset/tokoh-kentongan.js").read_text() + (R/"studio-aset/tokoh-kentongan-alt.js").read_text()
F = lambda n: "data:font/ttf;base64," + base64.b64encode(Path(n).read_bytes()).decode()
GF = "/usr/share/fonts/truetype/google-fonts/"
FONTS = f"""@font-face{{font-family:P;src:url({F(GF+'Poppins-Bold.ttf')})}}
@font-face{{font-family:PI;src:url({F(GF+'Poppins-BoldItalic.ttf')})}}
@font-face{{font-family:L;src:url({F(GF+'Lora-Variable.ttf')})}}
@font-face{{font-family:M;src:url({F('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf')})}}"""
HTML = """<!doctype html><html><head><meta charset=utf-8><style>""" + FONTS + r"""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0A1C23}
#v{position:relative;width:1080px;height:1920px;overflow:hidden}
.L{position:absolute;inset:0;opacity:0}
.full{position:absolute;inset:0}
.tok{position:absolute;filter:drop-shadow(0 24px 24px rgba(0,0,0,.5))}
.tok svg{width:100%;height:auto;display:block}
.sky{background:radial-gradient(ellipse at 50% 110%,#1F4B5E 0%,#16384A 38%,#0F2A33 70%,#071419 100%)}
.studio{background:radial-gradient(ellipse at 30% 35%,#3A2A1E 0%,#1E1A18 45%,#0B0D0E 100%)}
.merah{background:radial-gradient(ellipse at 50% 55%,#4A0E16 0%,#1C0709 55%,#050203 100%)}
.kamar{background:radial-gradient(ellipse at 50% 60%,#1B2A3A 0%,#0B121A 60%,#030507 100%)}
.bintang i{position:absolute;width:4px;height:4px;border-radius:50%;background:#EDE6D6}
.scan{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 2px,transparent 2px 6px);pointer-events:none}
.vign{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 45%,rgba(0,0,0,.75) 100%)}
.bawah{position:absolute;left:0;right:0;bottom:0;height:780px;background:linear-gradient(180deg,transparent,rgba(5,8,10,.92) 55%)}
.judul{font-family:L,serif;font-weight:700;color:#EDE6D6;letter-spacing:.05em;text-align:center;text-shadow:0 0 40px rgba(232,145,58,.45),0 6px 0 #05090B}
.frek{font-family:M,monospace;color:#D7263D;text-align:center;text-shadow:0 0 30px rgba(215,38,61,.7)}
.cap{position:absolute;left:70px;right:70px;top:1395px;text-align:center}
.nama{display:inline-block;font-family:P;font-size:34px;letter-spacing:.12em;color:#0A1418;padding:6px 22px;border-radius:12px;margin-bottom:18px}
.teks{font-family:P;font-size:66px;line-height:1.18;color:#F4EEE2;text-shadow:0 4px 0 #05090B,0 0 24px rgba(0,0,0,.8)}
.teks.bisik{font-family:PI;font-size:60px;color:#D8D2C6;letter-spacing:.02em}
.teks.teriak{font-size:84px;color:#FFE3C2;text-shadow:0 5px 0 #4A0E16,0 0 30px rgba(215,38,61,.8)}
.teks.telp{font-family:M;font-size:56px;color:#FF8A96;text-shadow:0 0 18px rgba(215,38,61,.9)}
.teks span{opacity:0}
.onair{position:absolute;display:inline-flex;align-items:center;gap:16px;font-family:P;font-size:46px;color:#fff;background:#D7263D;border-radius:14px;padding:10px 28px;box-shadow:0 0 60px rgba(215,38,61,.9),0 0 0 5px #0A1418}
.onair:before{content:"";width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 0 12px #fff}
.chip{font-family:P;font-size:34px;color:#EDE6D6;border:4px solid #E8913A;border-radius:44px;background:rgba(10,20,24,.65);padding:10px 26px;display:inline-block;margin:8px}
</style></head><body><div id=v>

<!-- 0 INTRO -->
<div class=L id=L0><div class="full sky"></div><div class=bintang id=bt></div>
 <svg class=full viewBox="0 0 1080 1920" id=kota></svg>
 <div class=judul id=j0 style="position:absolute;left:0;right:0;top:560px;font-size:118px;line-height:1.05">RADIO<br>KENTONGAN</div>
 <div class=frek id=f0 style="position:absolute;left:0;right:0;top:850px;font-size:96px">101,3 FM</div>
 <svg id=dial style="position:absolute;left:90px;top:1040px" width=900 height=170 viewBox="0 0 900 170"></svg>
</div>

<!-- 1 RATIH -->
<div class=L id=L1><div class="full studio"></div>
 <div style="position:absolute;left:-200px;top:-200px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(232,145,58,.35),transparent 65%)"></div>
 <div class=onair id=oa style="left:640px;top:170px">ON AIR</div>
 <div class=tok id=t1 style="left:60px;top:260px;width:900px"></div>
 <svg id=mic style="position:absolute;left:560px;top:820px" width=420 height=700 viewBox="0 0 420 700">
  <path d="M210 260 L210 700" stroke="#0A1418" stroke-width="26"/><path d="M120 300 Q210 380 300 300" fill="none" stroke="#2A2A30" stroke-width="18"/>
  <rect x="140" y="40" width="140" height="250" rx="70" fill="#3A3A44" stroke="#0A1418" stroke-width="12"/>
  <path d="M150 110 h120 M150 150 h120 M150 190 h120 M150 230 h120" stroke="#5A5A66" stroke-width="10"/>
 </svg>
 <div class=bawah></div><div class=vign></div>
</div>

<!-- 2 DODI -->
<div class=L id=L2><div class="full studio" style="filter:hue-rotate(160deg) saturate(.7)"></div>
 <div id=lap style="position:absolute;left:180px;top:380px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(120,200,255,.35),transparent 65%)"></div>
 <div class=tok id=t2 style="left:120px;top:230px;width:900px"></div>
 <div class=bawah></div><div class=vign></div>
</div>

<!-- 3 PENELEPON -->
<div class=L id=L3><div class="full merah"></div>
 <div class=tok id=t3 style="left:230px;top:40px;width:620px"></div>
 <div id=jam></div>
 <div class=scan></div><div class=bawah></div><div class=vign></div>
</div>

<!-- 4 NEK IJAH -->
<div class=L id=L4><div class="full sky" style="filter:brightness(.7)"></div><div class=bintang id=bt2></div>
 <svg class=full viewBox="0 0 1080 1920" id=kota2></svg>
 <div id=lentera style="position:absolute;left:330px;top:560px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(232,145,58,.55),transparent 62%)"></div>
 <div class=tok id=t4 style="left:90px;top:220px;width:900px"></div>
 <div id=kabut style="position:absolute;left:-300px;top:1050px;width:1800px;height:500px;background:radial-gradient(ellipse,rgba(200,215,220,.22),transparent 70%)"></div>
 <div class=bawah></div><div class=vign></div>
</div>

<!-- 5 UPIK -->
<div class=L id=L5><div class="full kamar"></div>
 <div id=rglow style="position:absolute;left:140px;top:820px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(215,38,61,.55),transparent 60%)"></div>
 <div class=tok id=t5 style="left:0px;top:-420px;width:1080px"></div>
 <div class=scan></div><div class=bawah></div><div class=vign></div>
</div>

<!-- 6 PENUTUP -->
<div class=L id=L6><div class="full sky"></div><div class=bintang id=bt3></div>
 <div class=tok id=t6p style="left:290px;top:250px;width:500px;opacity:.28"></div>
 <div class=tok id=t6a style="left:-20px;top:640px;width:330px"></div>
 <div class=tok id=t6b style="left:240px;top:600px;width:330px"></div>
 <div class=tok id=t6c style="left:500px;top:610px;width:330px"></div>
 <div class=tok id=t6d style="left:730px;top:560px;width:380px"></div>
 <div class=bawah style="height:640px"></div>
 <div class=judul id=j6 style="position:absolute;left:0;right:0;top:250px;font-size:112px;line-height:1.04">RADIO<br>KENTONGAN</div>
 <div class=frek id=f6 style="position:absolute;left:0;right:0;top:500px;font-size:80px">101,3 FM</div>
 <div id=end6 style="position:absolute;left:40px;right:40px;top:1400px;text-align:center">
  <div class=teks style="font-family:PI;font-size:64px;color:#EDE6D6">Masih ada yang belum tidur?</div>
  <div style="margin-top:34px"><span class=chip>Telepon Masuk</span><span class=chip>Belum Terjawab</span><span class=chip>Pendengar Terakhir</span></div>
  <div class=onair style="position:relative;margin-top:36px;font-size:40px">Tiap malam · 18.30 WITA</div>
 </div>
 <div class=vign></div>
</div>

<div id=capwrap class=cap></div>
<div id=flash class=full style="background:#fff;opacity:0"></div>
<div id=noise class=full style="opacity:0"></div>
</div>
<script>""" + JS + r"""
const B=TOKOH_ALT.B, $=id=>document.getElementById(id);
const put=(id,s)=>{$(id).innerHTML=s};
put('t1',B.penyiar('senyum')); put('t2',B.produser('tenang')); put('t3',TOKOH_RK.penelepon());
put('t4',B.penjaga('kaget')); put('t5',B.anak('kaget'));
put('t6p',TOKOH_RK.penelepon()); put('t6a',B.penjaga('tenang')); put('t6b',B.penyiar('senyum')); put('t6c',B.produser('tenang')); put('t6d',B.anak('senyum'));
// bintang
function rnd(s){let x=Math.sin(s*999.7)*43758.5453;return x-Math.floor(x)}
for(const id of ['bt','bt2','bt3']){let h='';for(let i=0;i<150;i++)h+=`<i style="left:${rnd(i+1)*1080}px;top:${rnd(i+7)*1250}px;opacity:${.15+rnd(i+3)*.7};transform:scale(${.6+rnd(i+5)})"></i>`;$(id).innerHTML=h}
const KOTA=`<g fill="#060E12"><rect x="0" y="1560" width="1080" height="360"/>
<path d="M40 1560v-160h200v160z M90 1560v-260h110v260z M700 1560v-200l90-70 90 70h200v200z"/>
<path d="M860 1500 L890 1080 L920 1500 Z" fill="none" stroke="#060E12" stroke-width="10"/><path d="M870 1360 h40 M878 1240 h24" stroke="#060E12" stroke-width="8"/></g>
<g fill="#E8913A" opacity=".7"><rect x="120" y="1360" width="30" height="40"/><rect x="800" y="1440" width="34" height="44"/></g>
<circle id=LAMP cx="890" cy="1074" r="12" fill="#D7263D"/><circle id=LAMP2 cx="890" cy="1074" r="40" fill="#D7263D" opacity=".25"/>`;
$('kota').innerHTML=KOTA; $('kota2').innerHTML=KOTA.replace(/id=LAMP2?/g,'');
// dial
let d='<rect x="0" y="20" width="900" height="130" rx="20" fill="#0A1418" stroke="#C9A24A" stroke-width="5"/>';
for(let f=88;f<=108;f+=0.5){const x=40+(f-88)/20*820, big=(f%2==0);d+=`<line x1="${x}" y1="${big?50:65}" x2="${x}" y2="95" stroke="#EDE6D6" stroke-width="${big?4:2}" opacity=".7"/>`;if(f%4==0)d+=`<text x="${x}" y="132" fill="#EDE6D6" opacity=".6" font-family="M" font-size="24" text-anchor="middle">${f}</text>`}
d+='<line id=jarum x1="0" y1="34" x2="0" y2="140" stroke="#D7263D" stroke-width="7"/>';$('dial').innerHTML=d;

const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), eo=x=>1-Math.pow(1-cl(x),3), eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
function win(t,a,b,f=.28){return cl((t-a)/f)*cl((b-t)/f)}
const CAP=[
 [2.55,4.95,'RATIH','#E8913A','bisik','Masih ada yang belum tidur?'],
 [5.0,7.0,'DODI','#8FC4E8','','Rat… ada telepon masuk. Jam satu lewat tiga belas.'],
 [7.05,9.2,'PENELEPON','#D7263D','telp','Halo…? Kalian dengar suara kentongan itu juga?'],
 [9.25,10.95,'NEK IJAH','#C9A24A','bisik','Jangan diangkat, Nduk…'],
 [11.0,12.55,'UPIK','#FF6B7A','teriak','NEK! RADIONYA NYALA SENDIRI!'],
];
let capNow=-1;
function render(t){
 const S=[[0,2.65],[2.45,5.05],[4.9,7.1],[6.95,9.3],[9.15,11.05],[10.95,12.65],[12.5,16]];
 S.forEach((s,i)=>$('L'+i).style.opacity=win(t,s[0],s[1],.2));
 // intro
 const nf=88+ (101.3-88)*eio((t-.25)/1.5) + (t<1.75?Math.sin(t*40)*.4*(1-cl((t-.25)/1.5)):0);
 $('jarum').setAttribute('transform',`translate(${40+(nf-88)/20*820},0)`);
 const fl=t<1.8?(Math.sin(t*53)>.2?1:.35):1;
 $('j0').style.opacity=cl((t-.15)/.5)*fl; $('j0').style.transform=`scale(${1.08-.08*eo(t/2.4)})`;
 $('f0').style.opacity=cl((t-1.6)/.3); $('f0').style.transform=`scale(${1+.25*(1-eo((t-1.6)/.4))})`;
 const blink=(Math.floor(t*2)%2)?1:.25; for(const id of ['LAMP','LAMP2'])$(id).style.opacity=blink*(id=='LAMP2'?.25:1);
 // ratih
 let u=(t-2.45)/2.6; $('t1').style.transform=`translateY(${Math.sin(t*2.2)*6}px) scale(${1+.06*u})`; $('t1').style.transformOrigin='50% 30%';
 $('oa').style.opacity=.75+.25*Math.sin(t*9);
 // dodi
 u=(t-4.9)/2.2; $('t2').style.transform=`translateX(${(1-eo(u*2.2))*420}px) translateY(${Math.sin(t*2)*5}px)`;
 $('lap').style.opacity=.7+.3*Math.sin(t*23)*Math.sin(t*7);
 // penelepon
 const g=Math.sin(t*61)*Math.sin(t*17); $('t3').style.transform=`translateX(${g>.55?28:g<-.6?-22:0}px) scale(${1.02+.05*(t-6.95)/2.3})`;
 $('jam').style.opacity=(Math.sin(t*31)>-.3)?.9:.2;
 $('L3').style.filter=`hue-rotate(${g>.7?40:0}deg)`;
 // nek ijah
 u=(t-9.15)/1.9; $('t4').style.transform=`translateY(${Math.sin(t*1.6)*5}px) scale(${1.0+.12*eio(u)})`; $('t4').style.transformOrigin='50% 25%';
 $('lentera').style.opacity=.75+.25*Math.sin(t*13)*Math.sin(t*5.3);
 $('kabut').style.transform=`translateX(${(t-9)*60}px)`;
 // upik
 const sh=(t>11.0&&t<12.4)?1:0; $('t5').style.transform=`translate(${sh*Math.sin(t*90)*12}px,${sh*Math.cos(t*77)*10}px) scale(${1+.04*cl((t-11)/1.5)})`;
 $('rglow').style.opacity=(Math.sin(t*37)>0)?1:.4;
 // penutup
 const e=t-12.5; [['t6a',0],['t6b',.12],['t6c',.24],['t6d',.36]].forEach(([id,dl])=>{$(id).style.transform=`translateY(${(1-eo((e-dl)/.6))*500+Math.sin(t*2+dl*9)*5}px)`});
 $('t6p').style.opacity=.15+.15*Math.sin(t*7);
 $('j6').style.opacity=cl(e/.5); $('f6').style.opacity=cl((e-.4)/.4);
 $('end6').style.opacity=cl((e-.8)/.5); $('end6').style.transform=`translateY(${(1-eo((e-.8)/.6))*60}px)`;
 // flash & noise at cuts
 const cuts=[2.55,7.0,11.0,12.55]; let fv=0; cuts.forEach(c=>{if(t>=c&&t<c+.12)fv=Math.max(fv,.5*(1-(t-c)/.12))}); $('flash').style.opacity=fv;
 // captions
 let idx=CAP.findIndex(c=>t>=c[0]&&t<c[1]);
 const w=$('capwrap');
 if(idx!==capNow){capNow=idx; if(idx<0)w.innerHTML=''; else{const c=CAP[idx];
   w.innerHTML=`<div class=nama style="background:${c[3]}">${c[2]}</div><div class="teks ${c[4]}">${c[5].split(' ').map(x=>`<span>${x}</span>`).join(' ')}</div>`;}}
 if(idx>=0){const c=CAP[idx], sp=w.querySelectorAll('.teks span'), dur=(c[1]-c[0])*.62;
   sp.forEach((s,k)=>{const a=c[0]+.12+k*dur/sp.length; s.style.opacity=cl((t-a)/.1)});
   w.style.opacity=cl((c[1]-t)/.15)*cl((t-c[0])/.08);
   if(c[4]=='teriak')w.style.transform=`translate(${Math.sin(t*80)*6}px,${Math.cos(t*70)*5}px)`; else w.style.transform='';}
}
window.render=render; render(0);
</script></body></html>"""
Path("teaser.html").write_text(HTML)
print("ok")
