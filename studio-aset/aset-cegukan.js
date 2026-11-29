/* ===== SET CEGUKAN — WARUNG MAKAN KORAL + PENAMPANG DADA "PINTU PITA SUARA" (Kiki, 29 Nov 2026, video B4-02 "cegukan") =====
 * Muat SETELAH tebe-rig.js dan tokoh-nadia.js. Gaya datar tanpa garis hitam di set; palet MERAH BATA/KORAL + KREM siang
 * (beda dari B4-01 kedutan ungu, B3-11 cicak tosca, T-07 kobalt). Fungsi murni (fungsi waktu kontinu t) → string SVG.
 * Tanpa tulisan/angka/logo/merek di dalam gambar (palang hijau generik & simbol boleh).
 *  CEG.C                                   palet
 *  titikTebe(px,py,cx,cy,w)                titik rig (400x520) → dunia
 *  tebeSVG(p,cx,cy,w,o)                    Tebe (tebe-rig) di dunia SVG; o.tutupMulut 0..1, o.dada 0..1 (jendela tembus pandang dada:
 *                                          paru krem + otot kubah koral), o.sentak 0..1 (otot menyentak di jendela), o.perut 0..1 (perut melebar)
 *  nadiaDi(e,cx,cy,w,o)                    Nadia (tokoh-nadia.js) di dunia SVG; o.bicara, o.rot, o.a, o.e2 + o.k (silang-pudar ekspresi)
 *  warung(t,o)                             dunia warung 2 ruang (x −500..3200): dinding bata koral, jendela langit (o.matahari 0..2 = hari),
 *                                          jam tanpa angka (o.jam sudut), rak toples, lampu gantung; luar: klinik palang hijau generik (x 2150..2900)
 *  meja(t,o)                               meja kayu depan (o.isi = svg benda di atas meja, digambar di antara papan & rok meja)
 *  piring(x,y,s,gunung,t) · gelas(x,y,s) · sendok(x,y,s,rot,isi) · gelembung(x,y,s,a,pecah) · payung(x,y,s,k)
 *  penampang(t,o)                          Tebe tembus pandang (siluet kepala "?" + badan hoodie): mulut, tenggorokan dengan 2 daun PINTU pita suara,
 *                                          paru krem, otot kubah koral (diafragma), lambung; o.paru o.otot o.turun o.garis o.napas o.pintu o.benturan
 *                                          o.kabel o.lambung o.mulut o.alir{mulai,tutup,akhir} o.redup
 *  jamDinding · kalender(x,y,s,t,o) · siluet(x,y,s,o) · stempel(x,y,s,k) · ikonKaget(x,y,s,a) · kartu(x,y,s,rot) · pembaca(x,y,s,t,o)
 *  efekKata(teks,x,y,s,k,warna,rot)        kata efek komik HTML (HIK!, DOR!, BRAK!)
 */
(function (root) {
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const C = {
    BATA0: "#C65A45", BATA1: "#A8463A", BATA2: "#8C3A31", BATA3: "#6A2A25", BATA4: "#4A1C1A", BATA5: "#2C0F0E",
    KORAL: "#FF7A5C", KORAL2: "#F25A43", KORAL3: "#FFA48C", KORAL4: "#FFD0C2",
    KREM: "#FFF1DC", KREM2: "#F6DDBB", KREM3: "#E8C79C", KUNING: "#FFC93C", KUNING2: "#FFE38A",
    KAYU: "#B57A4E", KAYU2: "#8E5A38", KAYU3: "#5E3A24", LANGIT: "#FFDDBF", LANGIT2: "#FFB99A",
    HIJAU: "#3DBE6E", TEAL: "#2EC4B6", PUTIH: "#FFFFFF", GARIS: "#1E1E1E", KULIT: "#F4C9A1", KULIT2: "#E3AE82", HOODIE: "#FFC93C",
  };

  // ---------- Tebe di dunia SVG ----------
  function titikTebe(px, py, cx, cy, w) { return [cx - w / 2 + px * w / 400, cy - w * 0.65 + py * w / 400]; }
  function tambahKepala(p, o) {
    let g = "";
    if ((o.tutupMulut || 0) > 0.001) {
      const k2 = o.tutupMulut;
      g += `<g opacity="${cl(k2 * 2).toFixed(3)}" transform="translate(0 ${((1 - k2) * 60).toFixed(1)})"><ellipse cx="200" cy="252" rx="38" ry="26" fill="${C.KULIT}" stroke="${C.GARIS}" stroke-width="6"/>`
        + `<path d="M176 236 l0 -10 M192 232 l0 -12 M208 232 l0 -12 M224 236 l0 -10" stroke="${C.GARIS}" stroke-width="5" stroke-linecap="round"/></g>`;
    }
    if ((o.gembung || 0) > 0.001) { // pipi menggembung (mengunyah)
      const k = o.gembung;
      g += `<ellipse cx="130" cy="236" rx="${f1(20 + 10 * k)}" ry="${f1(14 + 7 * k)}" fill="${C.KORAL3}" opacity="${(0.55 * k).toFixed(3)}"/><ellipse cx="270" cy="236" rx="${f1(20 + 10 * k)}" ry="${f1(14 + 7 * k)}" fill="${C.KORAL3}" opacity="${(0.55 * k).toFixed(3)}"/>`;
    }
    return g;
  }
  function tambahBadan(o) {
    let g = "";
    const pr = cl(o.perut || 0);
    if (pr > 0.001) { // perut melebar (kekenyangan)
      const rx = 64 + 52 * pr, ry = 40 + 24 * pr;
      g += `<ellipse cx="200" cy="${f1(386 + 6 * pr)}" rx="${f1(rx)}" ry="${f1(ry)}" fill="${C.HOODIE}" stroke="${C.GARIS}" stroke-width="6"/>`
        + `<path d="M${f1(200 - rx * .55)} ${f1(380 + 6 * pr)} Q200 ${f1(372 + 6 * pr)} ${f1(200 + rx * .55)} ${f1(380 + 6 * pr)}" fill="none" stroke="#E5A91A" stroke-width="7" stroke-linecap="round"/>`;
    }
    const d = cl(o.dada || 0);
    if (d > 0.001) { // jendela tembus pandang di dada
      const R = 50 * halus(d), s = cl(o.sentak || 0), pk = lerp(366, 384, s);
      g += `<defs><clipPath id="jdada"><ellipse cx="200" cy="352" rx="${f1(R * 1.15)}" ry="${f1(R)}"/></clipPath></defs>`
        + `<ellipse cx="200" cy="352" rx="${f1(R * 1.15 + 5)}" ry="${f1(R + 5)}" fill="${C.KUNING2}"/>`
        + `<g clip-path="url(#jdada)"><rect x="120" y="280" width="160" height="150" fill="${C.BATA4}"/>`
        + `<ellipse cx="176" cy="344" rx="20" ry="30" fill="${C.KREM}"/><ellipse cx="224" cy="344" rx="20" ry="30" fill="${C.KREM}"/>`
        + `<path d="M140 392 Q200 ${f1(2 * pk - 392)} 260 392" fill="none" stroke="${C.KORAL2}" stroke-width="11" stroke-linecap="round"/>`
        + (s > 0.05 ? `<path d="M150 404 l0 12 M200 ${f1(pk + 14)} l0 12 M250 404 l0 12" stroke="${C.KUNING}" stroke-width="5" stroke-linecap="round" opacity="${s.toFixed(3)}"/>` : "")
        + `</g>`;
    }
    return g;
  }
  function tebeSVG(p, cx, cy, w, o = {}) {
    let s = root.tebeRigSVG(p);
    if (o.tanpaBayang) s = s.replace(/<ellipse cx="200" cy="502"[^>]*\/>/, "");
    const kp = tambahKepala(p, o);
    if (kp) {
      const gk = `<g transform="translate(0 ${(-(p.nafas || 0) * 2 + (p.kepalaAngguk || 0)).toFixed(2)}) rotate(${(p.kepalaMiring || 0).toFixed(2)} 200 300)">${kp}</g>`;
      const i = s.lastIndexOf(" </g>\n</g></svg>");
      if (i > 0) s = s.slice(0, i) + gk + s.slice(i);
    }
    const bd = tambahBadan(o);
    if (bd) { // sisip setelah badan hoodie (sebelum lengan) supaya lengan tetap di depan
      const m = s.indexOf("translate(200 410) scale(1 "), k = m > 0 ? s.indexOf("</g>", m) : -1;
      if (k > 0) s = s.slice(0, k + 4) + bd + s.slice(k + 4);
    }
    const h = w * 1.3, x = cx - w / 2, y = cy - h / 2;
    s = s.replace(/<svg [^>]*>/, `<svg x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" viewBox="0 0 400 520" overflow="visible">`);
    if (o.cermin) s = `<g transform="translate(${f1(2 * cx)} 0) scale(-1 1)">${s}</g>`;
    if (o.rot) s = `<g transform="rotate(${f1(o.rot)} ${f1(cx)} ${f1(cy + h * .4)})">${s}</g>`;
    return s;
  }
  function nadiaSatu(e, cx, cy, w, o, a) {
    let s = root.nadiaSVG({ ekspresi: e, bicara: o.bicara || 0, kedip: !!o.kedip });
    if (o.tanpaBayang !== false) s = s.replace(/<ellipse cx="200" cy="504"[^>]*\/>/, "");
    const h = w * 1.3, x = cx - w / 2, y = cy - h / 2;
    s = s.replace(/<svg [^>]*>/, `<svg x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" viewBox="0 0 400 520" overflow="visible">`);
    const r = o.rot || 0, sy = o.sy || 1;
    return `<g opacity="${a.toFixed(3)}" transform="rotate(${f1(r)} ${f1(cx)} ${f1(cy + h * .45)}) translate(${f1(cx)} ${f1(cy + h * .45)}) scale(${(2 - sy).toFixed(3)} ${sy.toFixed(3)}) translate(${f1(-cx)} ${f1(-cy - h * .45)})">${s}</g>`;
  }
  function nadiaDi(e, cx, cy, w, o = {}) {
    const a = o.a ?? 1, k = cl(o.k || 0);
    if (!o.e2 || k <= 0.001) return nadiaSatu(e, cx, cy, w, o, a);
    if (k >= 0.999) return nadiaSatu(o.e2, cx, cy, w, o, a);
    return nadiaSatu(e, cx, cy, w, o, a * (1 - k)) + nadiaSatu(o.e2, cx, cy, w, o, a * k);
  }

  // ---------- dunia warung ----------
  let BATA_CACHE = "";
  function polaBata() {
    if (BATA_CACHE) return BATA_CACHE;
    let s = "";
    for (let r = 0; r < 26; r++) {
      const y = -400 + r * 58, off = r % 2 ? 0 : 66;
      for (let c = -1; c < 19; c++) {
        const x = -500 + c * 132 + off;
        const v = ((r * 7 + c * 13) % 5);
        s += `<rect x="${x}" y="${y + 4}" width="122" height="50" rx="6" fill="${v < 2 ? C.BATA2 : C.BATA0}" opacity="${v < 2 ? .32 : .16}"/>`;
      }
    }
    return (BATA_CACHE = s);
  }
  function jamDinding(x, y, r, sudut) {
    let s = `<circle cx="${x}" cy="${y}" r="${r + 10}" fill="${C.BATA3}"/><circle cx="${x}" cy="${y}" r="${r}" fill="${C.KREM}"/>`;
    for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; s += `<line x1="${f1(x + Math.cos(a) * r * .78)}" y1="${f1(y + Math.sin(a) * r * .78)}" x2="${f1(x + Math.cos(a) * r * .9)}" y2="${f1(y + Math.sin(a) * r * .9)}" stroke="${C.BATA2}" stroke-width="${i % 3 ? 4 : 8}" stroke-linecap="round"/>`; }
    const a1 = sudut * Math.PI * 2 / 12 - Math.PI / 2, a2 = sudut * Math.PI * 2 - Math.PI / 2;
    s += `<line x1="${x}" y1="${y}" x2="${f1(x + Math.cos(a1) * r * .45)}" y2="${f1(y + Math.sin(a1) * r * .45)}" stroke="${C.BATA4}" stroke-width="10" stroke-linecap="round"/>`
      + `<line x1="${x}" y1="${y}" x2="${f1(x + Math.cos(a2) * r * .7)}" y2="${f1(y + Math.sin(a2) * r * .7)}" stroke="${C.KORAL2}" stroke-width="6" stroke-linecap="round"/><circle cx="${x}" cy="${y}" r="9" fill="${C.BATA4}"/>`;
    return s;
  }
  function toples(x, y, s, warna) {
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><rect x="-44" y="-120" width="88" height="120" rx="18" fill="${C.KREM}" opacity=".55"/>
<circle cx="-16" cy="-40" r="20" fill="${warna}"/><circle cx="14" cy="-58" r="18" fill="${warna}" opacity=".9"/><circle cx="10" cy="-24" r="17" fill="${warna}"/><circle cx="-12" cy="-84" r="16" fill="${warna}" opacity=".85"/>
<rect x="-48" y="-138" width="96" height="24" rx="8" fill="${C.KORAL2}"/><rect x="-34" y="-110" width="12" height="90" rx="6" fill="${C.PUTIH}" opacity=".35"/></g>`;
  }
  function warung(t, o = {}) {
    let s = "";
    // luar (kanan): langit + klinik generik
    s += `<rect x="1850" y="-500" width="1500" height="2100" fill="${C.LANGIT}"/>`;
    s += `<rect x="2150" y="260" width="760" height="1250" fill="${C.KREM}"/><rect x="2120" y="200" width="820" height="90" rx="20" fill="${C.BATA0}"/>`
      + `<rect x="2230" y="420" width="170" height="200" rx="16" fill="${C.LANGIT2}" opacity=".7"/><rect x="2660" y="420" width="170" height="200" rx="16" fill="${C.LANGIT2}" opacity=".7"/>`
      + `<circle cx="2530" cy="520" r="92" fill="${C.PUTIH}"/><rect x="2505" y="455" width="50" height="130" rx="10" fill="${C.HIJAU}"/><rect x="2465" y="495" width="130" height="50" rx="10" fill="${C.HIJAU}"/>`
      + `<rect x="2430" y="900" width="200" height="610" rx="14" fill="${C.KAYU2}"/><circle cx="2600" cy="1220" r="12" fill="${C.KUNING}"/>`
      + `<rect x="1850" y="1500" width="1500" height="1100" fill="${C.KREM3}"/>`;
    // dinding warung
    s += `<rect x="-600" y="-500" width="2460" height="2010" fill="${C.BATA1}"/>${polaBata()}`;
    s += `<rect x="-600" y="1080" width="2460" height="430" fill="${C.KREM2}"/>`;
    for (let i = 0; i < 20; i++) s += `<rect x="${-600 + i * 124}" y="1080" width="6" height="430" fill="${C.KREM3}"/>`;
    s += `<rect x="-600" y="1070" width="2460" height="22" fill="${C.KAYU2}"/>`;
    // jendela + langit + matahari (o.matahari: 0..2 = dua hari, terbit-tenggelam)
    const mh = o.matahari ?? 0.35, u = mh - Math.floor(mh), sx = lerp(130, 490, u), sy = 760 - Math.sin(Math.PI * u) * 360;
    const malam = mh > 0.02 && mh < 1.98 ? Math.pow(Math.max(0, Math.cos(Math.PI * u)), 8) : 0;
    s += `<defs><clipPath id="cjend"><rect x="110" y="350" width="400" height="430" rx="18"/></clipPath><linearGradient id="glangit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.LANGIT2}"/><stop offset="1" stop-color="${C.LANGIT}"/></linearGradient></defs>`
      + `<rect x="80" y="320" width="460" height="490" rx="26" fill="${C.KREM}"/><g clip-path="url(#cjend)"><rect x="110" y="350" width="400" height="430" fill="url(#glangit)"/>`
      + `<rect x="110" y="350" width="400" height="430" fill="${C.BATA4}" opacity="${(0.55 * malam).toFixed(3)}"/>`
      + `<circle cx="${f1(sx)}" cy="${f1(sy)}" r="46" fill="${C.KUNING}"/><circle cx="${f1(sx)}" cy="${f1(sy)}" r="70" fill="${C.KUNING2}" opacity=".35"/>`
      + `<path d="M110 700 L170 650 L230 690 L300 630 L370 680 L430 640 L510 690 L510 780 L110 780 Z" fill="${C.BATA0}" opacity=".85"/></g>`
      + `<rect x="302" y="350" width="16" height="430" fill="${C.KREM}"/><rect x="110" y="556" width="400" height="16" fill="${C.KREM}"/>`
      + `<path d="M90 330 Q170 420 120 560 L90 560 Z" fill="${C.KORAL}" opacity=".9"/><path d="M530 330 Q450 420 500 560 L530 560 Z" fill="${C.KORAL}" opacity=".9"/>`;
    // jam dinding tanpa angka
    s += jamDinding(800, 470, 78, o.jam ?? 2.2);
    // rak + toples kerupuk + tumpukan piring
    s += `<rect x="1040" y="620" width="520" height="26" rx="6" fill="${C.KAYU}"/><rect x="1060" y="646" width="20" height="40" fill="${C.KAYU2}"/><rect x="1520" y="646" width="20" height="40" fill="${C.KAYU2}"/>`
      + toples(1120, 620, .9, C.KUNING2) + toples(1240, 620, .9, C.KREM3) + toples(1360, 620, .9, C.KUNING)
      + `<ellipse cx="1480" cy="612" rx="54" ry="10" fill="${C.KREM}"/><ellipse cx="1480" cy="598" rx="54" ry="10" fill="${C.KREM2}"/><ellipse cx="1480" cy="584" rx="54" ry="10" fill="${C.KREM}"/>`;
    // lampu gantung
    const ay = Math.sin(t * 1.1) * 3;
    s += `<g transform="rotate(${f1(ay)} 640 -500)"><line x1="640" y1="-500" x2="640" y2="140" stroke="${C.BATA4}" stroke-width="6"/>`
      + `<circle cx="640" cy="200" r="${f1(160 + 6 * Math.sin(t * 2))}" fill="${C.KUNING2}" opacity=".16"/><path d="M560 200 L600 130 L680 130 L720 200 Z" fill="${C.KORAL2}"/><ellipse cx="640" cy="204" rx="40" ry="14" fill="${C.KUNING2}"/></g>`;
    // tiang pemisah ke luar
    s += `<rect x="1840" y="-500" width="90" height="2010" fill="${C.BATA3}"/>`;
    // lantai
    s += `<rect x="-600" y="1510" width="2530" height="1100" fill="${C.BATA3}"/>`;
    for (let i = 0; i < 14; i++) s += `<rect x="${-600 + i * 190}" y="1510" width="8" height="1100" fill="${C.BATA4}" opacity=".5"/>`;
    s += `<rect x="-600" y="1510" width="3950" height="14" fill="${C.BATA4}" opacity=".5"/>`;
    return s;
  }
  function meja(t, o = {}) {
    return `<rect x="200" y="1338" width="1180" height="34" rx="10" fill="${C.KAYU}"/>${o.isi || ""}`
      + `<rect x="220" y="1370" width="1140" height="96" fill="${C.KAYU2}"/><rect x="220" y="1370" width="1140" height="12" fill="${C.KAYU3}" opacity=".5"/>`
      + `<rect x="260" y="1466" width="40" height="420" fill="${C.KAYU3}"/><rect x="1280" y="1466" width="40" height="420" fill="${C.KAYU3}"/>`;
  }
  function piring(x, y, s, gunung, t) {
    const h = 46 + 300 * gunung, lb = 120 + 30 * gunung;
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><ellipse cx="0" cy="0" rx="170" ry="34" fill="${C.KREM3}"/><ellipse cx="0" cy="-6" rx="150" ry="26" fill="${C.KREM}"/>`;
    g += `<path d="M${-lb} -8 Q${-lb * .9} ${f1(-h * .9)} 0 ${f1(-h)} Q${lb * .9} ${f1(-h * .9)} ${lb} -8 Z" fill="${C.PUTIH}"/>`;
    for (let i = 0; i < 14; i++) { const a = (i * 37) % 100 / 100, b = (i * 61) % 100 / 100; const yy = -12 - b * h * .85, xx = (a - .5) * lb * 1.5 * (1 - b * .7);
      g += `<ellipse cx="${f1(xx)}" cy="${f1(yy)}" rx="9" ry="5" fill="${C.KREM2}" transform="rotate(${(i * 40) % 180} ${f1(xx)} ${f1(yy)})"/>`; }
    g += `<ellipse cx="128" cy="-14" rx="40" ry="16" fill="${C.PUTIH}"/><circle cx="132" cy="-18" r="13" fill="${C.KUNING}"/><ellipse cx="-122" cy="-12" rx="30" ry="12" fill="${C.KORAL2}"/></g>`;
    return g;
  }
  function gelas(x, y, s) {
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><path d="M-44 -150 L44 -150 L36 0 L-36 0 Z" fill="${C.KREM}" opacity=".45"/><path d="M-40 -100 L40 -100 L36 0 L-36 0 Z" fill="${C.LANGIT2}" opacity=".55"/><rect x="-30" y="-140" width="10" height="120" rx="5" fill="${C.PUTIH}" opacity=".5"/></g>`;
  }
  function sendok(x, y, s, rot, isi) {
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${s})"><rect x="-6" y="0" width="12" height="96" rx="6" fill="#C9CED6"/><ellipse cx="0" cy="-14" rx="24" ry="30" fill="#DDE2E8"/>`
      + (isi ? `<ellipse cx="0" cy="-22" rx="22" ry="17" fill="${C.PUTIH}"/><ellipse cx="-6" cy="-26" rx="6" ry="3.5" fill="${C.KREM2}"/><ellipse cx="7" cy="-18" rx="6" ry="3.5" fill="${C.KREM2}"/>` : "") + `</g>`;
  }
  function gelembung(x, y, s, a, pecah = 0) {
    if (a <= 0.001) return "";
    if (pecah > 0.001) {
      const k = halus(pecah); let g = "";
      for (let i = 0; i < 8; i++) { const an = i * Math.PI / 4 + .3, r = (40 + 90 * k) * s;
        g += `<circle cx="${f1(x + Math.cos(an) * r)}" cy="${f1(y + Math.sin(an) * r)}" r="${f1((12 - 9 * k) * s)}" fill="${C.KREM}" opacity="${((1 - k) * a).toFixed(3)}"/>`; }
      return g + `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1((60 + 50 * k) * s)}" fill="none" stroke="${C.KREM}" stroke-width="${f1(8 * (1 - k) * s)}" opacity="${((1 - k) * a).toFixed(3)}"/>`;
    }
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})" opacity="${a.toFixed(3)}"><rect x="-80" y="-52" width="160" height="104" rx="44" fill="${C.KREM}"/><path d="M-30 46 L-54 82 L4 50 Z" fill="${C.KREM}"/>`
      + `<circle cx="-36" cy="0" r="11" fill="${C.KORAL2}"/><circle cx="0" cy="0" r="11" fill="${C.KORAL2}"/><circle cx="36" cy="0" r="11" fill="${C.KORAL2}"/></g>`;
  }
  function payung(x, y, s, k) {
    if (k <= 0.001) return "";
    const b = halus(cl(k)), sx = 0.3 + 0.7 * b;
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${(s * sx).toFixed(3)} ${(s * (0.6 + 0.4 * b)).toFixed(3)})" opacity="${cl(k * 3).toFixed(3)}">`
      + `<path d="M-130 0 Q-130 -110 0 -116 Q130 -110 130 0 Q108 -18 87 0 Q65 -18 43 0 Q22 -18 0 0 Q-22 -18 -43 0 Q-65 -18 -87 0 Q-108 -18 -130 0 Z" fill="${C.KORAL2}"/>`
      + `<path d="M-43 0 Q-30 -80 0 -116 M43 0 Q30 -80 0 -116" stroke="${C.KORAL3}" stroke-width="6" fill="none"/>`
      + `<path d="M0 -116 L0 70 Q0 96 -24 96 Q-44 96 -44 74" stroke="${C.KREM}" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
  }

  // ---------- penampang dada (Tebe tembus pandang) ----------
  const PEN = { mulut: [540, 610], pintuY: 812, dinding: [500, 580], diaE: 1350, diaRelaks: 1262, diaTurun: 1336 };
  const JALUR = [[540, 600], [540, 700], [540, 812], [540, 990], [540, 1010]];
  function titikJalur(s, kiri) {
    // panjang ruas: mulut→pintu 212, pintu→percabangan 198, cabang ke paru ±150
    const L1 = 212, L2 = 198, L3 = 160, tot = L1 + L2 + L3, d = s * tot;
    if (d <= L1) return [540, 600 + d, 0, 1];
    if (d <= L1 + L2) return [540, 812 + (d - L1), 0, 1];
    const u = (d - L1 - L2) / L3, ex = kiri ? 420 : 660, ey = 1130;
    return [lerp(540, ex, u), lerp(1010, ey, u), (ex - 540) / L3, (ey - 1010) / L3];
  }
  const S_PINTU = 212 / 570;
  function kubah(turun, dorong) {
    const E = PEN.diaE, P = lerp(PEN.diaRelaks, PEN.diaTurun, turun);
    let d = "";
    for (let i = 0; i <= 40; i++) {
      const x = 270 + i * 540 / 40, q = (x - 540) / 270;
      let y = E - (E - P) * (1 - q * q);
      y -= (dorong || 0) * 46 * Math.exp(-Math.pow((x - 660) / 95, 2));
      d += (i ? " L" : "M") + f1(x) + " " + f1(y);
    }
    return d;
  }
  function pintu(xh, y, arah, buka) { // arah +1: engsel kiri (daun ke kanan), −1: engsel kanan
    const a = 90 * buka * arah;
    return `<g transform="translate(${xh} ${y}) rotate(${f1(a)}) scale(${arah} 1)"><rect x="0" y="-8" width="44" height="16" rx="6" fill="${C.KREM}"/><rect x="4" y="-3" width="34" height="3" rx="1.5" fill="${C.KREM3}"/><circle cx="36" cy="0" r="4" fill="${C.KAYU2}"/></g>`;
  }
  function penampang(t, o = {}) {
    let s = `<defs><radialGradient id="gpen" cx=".5" cy=".55" r=".75"><stop offset="0" stop-color="${C.BATA2}"/><stop offset=".7" stop-color="${C.BATA4}"/><stop offset="1" stop-color="${C.BATA5}"/></radialGradient>
<radialGradient id="gkor" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="${C.KORAL}" stop-opacity=".7"/><stop offset="1" stop-color="${C.KORAL}" stop-opacity="0"/></radialGradient></defs>`;
    s += `<rect x="-1000" y="-800" width="3080" height="3520" fill="url(#gpen)"/>`;
    for (let i = 0; i < 16; i++) for (let j = 0; j < 26; j++) s += `<circle cx="${-100 + i * 90}" cy="${-100 + j * 90}" r="3" fill="${C.KREM}" opacity=".07"/>`;
    const tb = cl(o.tembus ?? 1);
    // siluet Tebe: badan hoodie, leher, kepala, telinga, jambul "?"
    s += `<g opacity="${tb.toFixed(3)}">`;
    s += `<path d="M250 900 Q540 826 830 900 Q884 1220 852 1570 Q540 1622 228 1570 Q196 1220 250 900 Z" fill="${C.HOODIE}" opacity=".16"/>`
      + `<path d="M250 900 Q540 826 830 900 Q884 1220 852 1570 Q540 1622 228 1570 Q196 1220 250 900 Z" fill="none" stroke="${C.HOODIE}" stroke-width="8" opacity=".55"/>`
      + `<rect x="468" y="700" width="144" height="190" rx="40" fill="${C.KULIT}" opacity=".16"/>`
      + `<circle cx="248" cy="470" r="44" fill="${C.KULIT}" opacity=".2"/><circle cx="832" cy="470" r="44" fill="${C.KULIT}" opacity=".2"/>`
      + `<ellipse cx="540" cy="455" rx="290" ry="272" fill="${C.KULIT}" opacity=".16"/><ellipse cx="540" cy="455" rx="290" ry="272" fill="none" stroke="${C.KREM2}" stroke-width="8" opacity=".5"/>`
      + `<g transform="rotate(${f1(o.jambul || 0)} 548 200)"><path d="M462 98 C456 6 640 -4 636 92 C634 150 548 132 544 196" fill="none" stroke="${C.KUNING}" stroke-width="40" stroke-linecap="round" opacity=".85"/></g>`;
    // mata Tebe (identitas) + otak + mulut
    const mk = o.mataKaget || 0;
    for (const ex of [450, 630]) s += `<ellipse cx="${ex}" cy="455" rx="${f1(36 + 10 * mk)}" ry="${f1(44 + 12 * mk)}" fill="${mk > .5 ? C.KREM : C.BATA5}"/>`
      + (mk > .5 ? `<circle cx="${ex}" cy="460" r="17" fill="${C.BATA5}"/>` : `<circle cx="${ex - 10}" cy="438" r="13" fill="${C.KREM}"/><circle cx="${ex + 12}" cy="470" r="6" fill="${C.KREM}"/>`);
    s += `<path d="M450 300 Q470 250 540 252 Q612 250 630 300 Q640 340 600 352 Q540 366 480 352 Q440 340 450 300 Z" fill="${C.KORAL3}" opacity=".55"/>`
      + `<path d="M490 300 Q510 284 530 300 M550 300 Q570 284 590 300" stroke="${C.KORAL4}" stroke-width="6" fill="none" opacity=".6"/>`;
    const mb = cl(o.mulut || 0);
    s += `<ellipse cx="540" cy="610" rx="${f1(40 + 14 * mb)}" ry="${f1(8 + 30 * mb)}" fill="${C.BATA5}"/>`;
    s += `</g>`;
    // kabel perintah (sadar) dari otak — redup, putus-putus: "tanpa kamu suruh"
    const kb = cl(o.kabel || 0);
    if (kb > 0.001) s += `<path d="M470 340 Q330 560 300 900 Q290 1150 300 1320" fill="none" stroke="${C.KREM2}" stroke-width="7" stroke-dasharray="6 22" stroke-linecap="round" opacity="${(0.4 * kb).toFixed(3)}"/>`
      + `<circle cx="470" cy="340" r="${f1(16 * kb)}" fill="${C.BATA3}" stroke="${C.KREM2}" stroke-width="4" opacity="${(0.9 * kb).toFixed(3)}"/><path d="M462 340 l16 0" stroke="${C.KREM2}" stroke-width="4" opacity="${(0.9 * kb).toFixed(3)}"/>`;
    // saluran napas
    s += `<path d="M540 640 L540 990 M540 990 Q520 1010 430 1080 M540 990 Q560 1010 650 1080" fill="none" stroke="${C.KORAL4}" stroke-width="64" stroke-linecap="round" opacity="${(0.32 * tb).toFixed(3)}"/>`
      + `<path d="M540 640 L540 990" fill="none" stroke="${C.BATA4}" stroke-width="46" stroke-linecap="round" opacity="${(0.9 * tb).toFixed(3)}"/>`;
    for (let y = 870; y < 990; y += 26) s += `<path d="M512 ${y} Q540 ${y + 8} 568 ${y}" stroke="${C.KORAL4}" stroke-width="6" fill="none" opacity="${(0.55 * tb).toFixed(3)}"/>`;
    // paru-paru (mengembang saat napas)
    const np = 1 + 0.07 * (o.napas || 0), pr = cl(o.paru || 0);
    const paru = (cx, arah) => `<g transform="translate(${cx} 1120) scale(${np.toFixed(3)}) translate(${-cx} -1120)"><path d="M${cx} 950 Q${cx + arah * 120} 960 ${cx + arah * 120} 1150 Q${cx + arah * 118} 1290 ${cx} 1296 Q${cx - arah * 80} 1300 ${cx - arah * 84} 1180 Q${cx - arah * 90} 1040 ${cx} 950 Z" fill="${C.KREM}" opacity="${(0.78 + 0.22 * pr).toFixed(3)}"/>`
      + `<path d="M${cx - arah * 40} 1060 Q${cx} 1100 ${cx + arah * 60} 1080 M${cx - arah * 30} 1160 Q${cx + arah * 10} 1190 ${cx + arah * 70} 1170" stroke="${C.KORAL4}" stroke-width="7" fill="none"/></g>`;
    if (pr > 0.01) s += `<ellipse cx="540" cy="1120" rx="${f1(300 + 20 * pr)}" ry="${f1(220 + 14 * pr)}" fill="url(#gkor)" opacity="${(0.5 * pr).toFixed(3)}"/>`;
    s += paru(420, -1) + paru(660, 1);
    // lambung (di bawah otot, sisi kanan layar)
    const lb = cl(o.lambung || 0), lp = cl(o.perutTampak ?? 1);
    if (lp > 0.001) { const rx = 110 + 70 * lb, ry = 74 + 56 * lb;
      s += `<g opacity="${lp.toFixed(3)}"><ellipse cx="660" cy="${f1(1350 + 50 + 74 - ry * .2 + 30)}" rx="${f1(rx)}" ry="${f1(ry)}" fill="${C.KORAL4}"/>`
        + `<path d="M${f1(660 - rx * .6)} ${f1(1454 - ry * .2)} Q660 ${f1(1454 + ry * .3)} ${f1(660 + rx * .6)} ${f1(1454 - ry * .2)}" stroke="${C.KORAL3}" stroke-width="8" fill="none"/></g>`; }
    // otot kubah (diafragma)
    const ot = cl(o.otot ?? 1), turun = cl(o.turun || 0);
    const dk = kubah(turun, o.dorong || 0);
    if (ot > 0.001) {
      s += `<path d="${dk}" fill="none" stroke="${C.KORAL}" stroke-width="64" stroke-linecap="round" opacity="${(0.25 * ot * (0.6 + 0.4 * (o.nyala ?? 1))).toFixed(3)}" pathLength="1" stroke-dasharray="${ot.toFixed(3)} 1"/>`
        + `<path d="${dk}" fill="none" stroke="${C.KORAL2}" stroke-width="38" stroke-linecap="round" pathLength="1" stroke-dasharray="${ot.toFixed(3)} 1"/>`
        + `<path d="${dk}" fill="none" stroke="${C.KORAL3}" stroke-width="10" stroke-linecap="round" pathLength="1" stroke-dasharray="${ot.toFixed(3)} 1" transform="translate(0 -9)"/>`;
    }
    const gr = cl(o.garis || 0);
    if (gr > 0.001) { const P = lerp(PEN.diaRelaks, PEN.diaTurun, turun);
      for (const [x, dy] of [[360, 0], [450, -14], [540, -20], [630, -14], [720, 0]]) {
        const yy = (x === 540 ? P : PEN.diaE - (PEN.diaE - P) * (1 - Math.pow((x - 540) / 270, 2))) + 40;
        s += `<path d="M${x} ${f1(yy)} l0 ${f1(30 + 40 * gr)}" stroke="${C.KUNING}" stroke-width="10" stroke-linecap="round" opacity="${gr.toFixed(3)}"/>`; } }
    // udara kesedot: partikel putih dari mulut ke paru, tertahan pintu saat menutup
    if (o.alir) s += udara(t, o.alir);
    // pintu pita suara
    const pb = 1 - cl(o.pintu || 0);
    s += `<rect x="486" y="790" width="14" height="44" rx="6" fill="${C.KAYU2}" opacity="${tb.toFixed(3)}"/><rect x="580" y="790" width="14" height="44" rx="6" fill="${C.KAYU2}" opacity="${tb.toFixed(3)}"/>`
      + pintu(PEN.dinding[0], PEN.pintuY, 1, pb) + pintu(PEN.dinding[1], PEN.pintuY, -1, pb);
    const bt = cl(o.benturan || 0);
    if (bt > 0.001) { let g = ""; for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4 + .4, r0 = 30 + 40 * bt, r1 = r0 + 40 * (1 - bt) + 10;
        g += `<path d="M${f1(540 + Math.cos(a) * r0)} ${f1(800 + Math.sin(a) * r0 * .7)} L${f1(540 + Math.cos(a) * r1)} ${f1(800 + Math.sin(a) * r1 * .7)}" stroke="${C.KUNING}" stroke-width="9" stroke-linecap="round"/>`; }
      s += `<g opacity="${(1 - bt * .9).toFixed(3)}">${g}</g>`; }
    if ((o.redup || 0) > 0.001) s += `<rect x="-1000" y="-800" width="3080" height="3520" fill="${C.BATA5}" opacity="${(0.5 * o.redup).toFixed(3)}"/>`;
    return s;
  }
  function udara(t, a) {
    let s = "";
    const laju = a.laju || 1.25, N = 16;
    for (let i = 0; i < N; i++) {
      const lahir = a.mulai + i * (0.9 / N) * 1.0, umur = t - lahir;
      if (umur <= 0) continue;
      let sr = umur * laju, kk = Math.floor(sr), sp = sr - kk, al = 1;
      if (a.akhir != null && lahir + kk / laju > a.akhir) continue;    // tidak ada putaran baru setelah akhir
      if (a.tutup != null && t > a.tutup) {
        const st = (a.tutup - lahir) * laju; if (st < 0) continue;
        const kt = Math.floor(st), spt = st - kt;
        if (kk > kt) continue;                                         // lahir lagi sesudah pintu menutup: tidak ada
        if (spt < S_PINTU) { sp = Math.min(sp, S_PINTU - 0.03 - 0.012 * (i % 6)); al = 1 - cl((t - a.tutup) / 0.7); }
      }
      const kiri = (i + kk) % 2 === 0, [x, y, dx, dy] = titikJalur(sp, kiri);
      al *= cl(sp / 0.05) * cl((1 - sp) / 0.12);
      if (al <= 0.01) continue;
      const L = 30, n = Math.hypot(dx, dy) || 1, ox = (i % 3 - 1) * 9;
      s += `<path d="M${f1(x + ox - dx / n * L)} ${f1(y - dy / n * L)} L${f1(x + ox)} ${f1(y)}" stroke="${C.PUTIH}" stroke-width="9" stroke-linecap="round" opacity="${al.toFixed(3)}"/>`;
    }
    return s;
  }

  // ---------- benda kecil lain ----------
  function kalender(x, y, s, t, o = {}) {
    const b = o.balik || 0, u = b - Math.floor(b);
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><rect x="-130" y="-150" width="260" height="300" rx="20" fill="${C.KREM}"/><rect x="-130" y="-150" width="260" height="70" rx="20" fill="${C.KORAL2}"/>`
      + `<circle cx="-70" cy="-150" r="12" fill="${C.BATA4}"/><circle cx="70" cy="-150" r="12" fill="${C.BATA4}"/>`;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 5; c++) g += `<rect x="${-104 + c * 44}" y="${-56 + r * 46}" width="32" height="30" rx="6" fill="${C.KREM3}" opacity=".7"/>`;
    if (b > 0) g += `<g transform="translate(0 -80) scale(1 ${(Math.cos(Math.PI * u)).toFixed(3)})"><rect x="-130" y="0" width="260" height="230" rx="16" fill="${C.KREM2}" opacity="${(1 - u * .6).toFixed(3)}"/></g>`;
    return g + `</g>`;
  }
  function siluet(x, y, s, o = {}) {
    const j = o.sentak || 0;
    return `<g transform="translate(${f1(x)} ${f1(y - 26 * j)}) scale(${s})"><circle cx="0" cy="-200" r="70" fill="${C.KREM3}"/><path d="M-90 -110 Q0 -150 90 -110 L110 120 L-110 120 Z" fill="${C.KREM3}"/>`
      + (j > .05 ? `<path d="M-120 -230 l-30 -14 M120 -230 l30 -14 M-126 -190 l-34 0 M126 -190 l34 0" stroke="${C.KUNING}" stroke-width="10" stroke-linecap="round" opacity="${cl(j * 1.5).toFixed(3)}"/>` : "") + `</g>`;
  }
  function stempel(x, y, s, k) {
    if (k <= 0.001) return "";
    const m = k < .3 ? 1.8 - 0.8 * halus(k / .3) : 1, a = cl(k * 4);
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${(s * m).toFixed(3)}) rotate(-12)" opacity="${a.toFixed(3)}"><circle r="120" fill="none" stroke="${C.KORAL2}" stroke-width="22"/>`
      + `<path d="M-70 -70 L70 70 M70 -70 L-70 70" stroke="${C.KORAL2}" stroke-width="30" stroke-linecap="round"/></g>`;
  }
  function ikonKaget(x, y, s, a) {
    if (a <= 0.001) return "";
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})" opacity="${a.toFixed(3)}"><circle r="100" fill="${C.KREM}"/><path d="M-20 -70 L30 -70 L5 -12 L40 -12 L-30 78 L-8 10 L-42 10 Z" fill="${C.KUNING}" stroke="${C.BATA3}" stroke-width="8" stroke-linejoin="round"/></g>`;
  }
  function kartu(x, y, s, rot) {
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${s})"><rect x="-80" y="-50" width="160" height="100" rx="14" fill="${C.KREM}"/><rect x="-80" y="-50" width="160" height="26" rx="12" fill="${C.KORAL}"/>`
      + `<rect x="-62" y="-8" width="36" height="28" rx="6" fill="${C.KUNING}"/><path d="M-44 -8 v28 M-62 6 h36" stroke="#E5A91A" stroke-width="3"/></g>`;
  }
  function pembaca(x, y, s, t, o = {}) {
    const ny = cl(o.nyala || 0), gel = o.gelombang || 0;
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><rect x="-70" y="-110" width="140" height="150" rx="22" fill="${C.BATA4}"/><rect x="-50" y="-90" width="100" height="70" rx="12" fill="${C.BATA3}"/>`
      + `<circle cx="0" cy="12" r="14" fill="${ny > .5 ? C.HIJAU : C.KORAL2}"/>${ny > .5 ? `<circle cx="0" cy="12" r="${f1(14 + 20 * ny)}" fill="${C.HIJAU}" opacity="${(0.35 * (1 - ny * .5)).toFixed(3)}"/>` : ""}`;
    if (gel > 0.001) for (let i = 0; i < 3; i++) { const u = ((t * 1.4 + i / 3) % 1);
      g += `<path d="M${f1(-30 - 30 * u)} ${f1(-150 - 40 * u)} Q0 ${f1(-180 - 60 * u)} ${f1(30 + 30 * u)} ${f1(-150 - 40 * u)}" stroke="${C.KREM}" stroke-width="7" fill="none" stroke-linecap="round" opacity="${(gel * (1 - u)).toFixed(3)}"/>`; }
    return g + `</g>`;
  }
  function efekKata(teks, x, y, s, k, warna = C.KUNING, rot = -8) {
    if (k <= 0.001) return "";
    const m = k < 0.25 ? 0.6 + 0.6 * halus(k / 0.25) : 1.2 - 0.2 * halus(cl((k - 0.25) / 0.2)), a = cl(k * 6) * (1 - halus(cl((k - 0.8) / 0.2)));
    return `<div style="position:absolute;left:${f1(x - 300)}px;width:600px;top:${f1(y - 60)}px;text-align:center;opacity:${a.toFixed(3)};transform:rotate(${rot}deg) scale(${(m * s).toFixed(3)});font:700 104px/1 Poppins;letter-spacing:-2px;color:${warna};-webkit-text-stroke:16px ${C.BATA5};paint-order:stroke fill;text-shadow:0 10px 0 rgba(44,15,14,.55)">${teks}</div>`;
  }

  root.ASET = root.ASET || {};
  root.ASET.CEGUKAN = { C, PEN, S_PINTU, titikTebe, tebeSVG, nadiaDi, warung, meja, piring, gelas, sendok, gelembung, payung, penampang, udara, kubah,
    jamDinding, kalender, siluet, stempel, ikonKaget, kartu, pembaca, efekKata, toples };
})(typeof window !== "undefined" ? window : globalThis);
