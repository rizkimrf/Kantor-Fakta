/* ===== SET SINYAL — KONSER MALAM, TOWER, GELAS ES TEH + SEDOTAN, KAMAR MALAM (Kiki, 4 Des 2026, video T-06 sinyal penuh lemot) =====
 * Muat SETELAH aset-set.js (file ini memakai root.ASET = root.ASET || {} dan namespace SINYAL). Dipakai bersama studio-aset/cetakan-shorts.
 * Palet MALAM UNGU + MAGENTA + KUNING (tanpa hijau/biru-teal; beda dari e-toll hijau & eskalator salem). Gaya datar tanpa garis hitam di set.
 * TANPA tulisan/angka/logo/merek/logo operator. Fungsi murni waktu t → string SVG (koordinat dunia, tanah y=0 kecuali disebut lain).
 *  SINYAL.C                               palet
 *  langit(x,y,w,h,t,o)                    langit malam ungu (gradasi + bintang berkedip, o.bulan:[x,y], o.senja:true = ungu-jingga)
 *  panggung(x,w,t,o)                      panggung konser generik: lantai, rangka, layar polos, lampu sorot magenta menyapu (o.diam 0..1 membekukan)
 *  tower(x,s,t,o)                         menara BTS rangka (kaki y=0, tinggi 1000*s), antena panel, lampu merah berkedip. o:{gelombang 0..1, a, warna}
 *  puncakTower(x,s)                       titik antena (untuk garis/gelombang)
 *  hp(x,y,s,t,o)                          HP generik 120x220 (pusat). o:{bar 0..4, muter 0..1 (lingkaran loading), main 0..1 (video jalan),
 *                                         rot, cahaya 0..1, speedo 0..1 (speedometer mini, jarum o.jarum 0..1)}
 *  speedometer(x,y,s,jarum,t)             speedometer kartun tanpa angka (jarum 0 = loyo, 1 = penuh)
 *  kerumunan(x0,x1,y,t,o)                 lautan penonton siluet + HP terangkat → {svg, hp:[[x,y,s],…]}. o:{baris 3, benih, muter 0..1, bar 0..4, warna, senja}
 *  gelas(x,y,s,t,o)                       gelas es teh raksasa (dasar di y, tinggi 640*s), o:{isi 0..1, a, embun:true} ; mulutGelas(x,y,s) → [x,yAtas,lebar]
 *  sedotan(x0,y0,x1,y1,t,o)               sedotan dari HP ke gelas, o:{alir 0..1 (tetes teh bergerak ke bawah), lebar 14, warna, a}
 *  sedotanTidur(x,y,s,t,o)                sedotan rebah bertopi tidur + "z z z" (bentuk, bukan huruf), o:{a, fase}
 *  truk(x,s,t,o)                          truk kecil generik membawa tower lipat (o.naik 0..1), o.laju (roda berputar)
 *  kamar(t,o)                             kamar malam: dinding ungu, jendela (bulan + tower di kejauhan), kasur + selimut, jam dinding (jarum jam 3, tanpa angka), lampu tidur
 *  rumahTidur(x,s,t,o)                    deret rumah gelap (jendela padam) + bulan
 *  bola(x,y,r,t,o)                        bola dunia kartun berputar (benua blob), o.titik 0..1 menyalakan titik kota
 *  grafik(x,y,w,h,t,o)                    garis gelombang kecepatan sepanjang hari (puncak dini hari), o.gambar 0..1, ikon bulan/matahari (tanpa angka)
 *  pompa(x,s,t,o)                         dispenser BBM generik + selang + nosel di tangki motor, o.klik 0..1 (nosel tersentak berhenti)
 */
(function (root) {
  const A = (root.ASET = root.ASET || {});
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const C = {
    LANGIT: ["#140B2B", "#3A1656"], SENJA: ["#2A1145", "#B4497A"], UNGU: "#2A1447", UNGU2: "#3C1D62", UNGU3: "#55307E", UNGU4: "#7A4FA8",
    MAGENTA: "#E0368F", MAGENTA2: "#FF6FB5", KUNING: "#FFC93C", KUNING2: "#FFE38A", KREM: "#FFF4DC", MERAH: "#FF4D5E", GELAP: "#120A22",
    TEH: "#C9651E", TEH2: "#E08A2E", TEH3: "#F2B25C", KACA: "#E9DDFB", ES: "#FBF6FF", SILU: "#1B0F33", SILU2: "#24143F", KULIT: "#F4C9A1",
    LAYAR: "#3B2470", LAYAR2: "#5B3A9A", PUTIH: "#FFFFFF",
  };
  let _id = 0; const uid = (p) => `${p}s${++_id}`;
  const acak = (s) => () => (s = (s * 9301 + 49297) % 233280) / 233280;

  function langit(x, y, w, h, t, o = {}) {
    const id = uid("lg"), L = o.senja ? C.SENJA : C.LANGIT, r = acak(o.benih || 7);
    let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${L[0]}"/><stop offset="1" stop-color="${L[1]}"/></linearGradient></defs><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id})"/>`;
    const n = o.bintang ?? 60;
    for (let i = 0; i < n; i++) { const bx = x + r() * w, by = y + r() * h * 0.75, k = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * (1 + r() * 2) + i)); s += `<circle cx="${f1(bx)}" cy="${f1(by)}" r="${f1(2 + r() * 4)}" fill="${C.KREM}" opacity="${(k * (o.senja ? 0.5 : 0.9)).toFixed(2)}"/>`; }
    if (o.bulan) s += `<circle cx="${o.bulan[0]}" cy="${o.bulan[1]}" r="190" fill="${C.KUNING2}" opacity=".12"/><circle cx="${o.bulan[0]}" cy="${o.bulan[1]}" r="90" fill="${C.KUNING2}"/><circle cx="${o.bulan[0] + 40}" cy="${o.bulan[1] - 26}" r="80" fill="${L[0]}" opacity=".92"/>`;
    return s;
  }

  function panggung(x, w, t, o = {}) {
    const d = cl(o.diam || 0), tt = t * (1 - d) + (o.tBeku || 0) * d, id = uid("pg");
    let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.MAGENTA2}" stop-opacity=".55"/><stop offset="1" stop-color="${C.MAGENTA}" stop-opacity="0"/></linearGradient></defs>`;
    s += `<rect x="${x}" y="-760" width="${w}" height="40" fill="${C.UNGU3}"/><rect x="${x}" y="-760" width="40" height="560" fill="${C.UNGU3}"/><rect x="${x + w - 40}" y="-760" width="40" height="560" fill="${C.UNGU3}"/>`;
    s += `<rect x="${x + 90}" y="-680" width="${w - 180}" height="360" rx="16" fill="${C.UNGU2}"/><rect x="${x + 110}" y="-660" width="${w - 220}" height="320" rx="12" fill="${C.MAGENTA}" opacity="${(0.25 + 0.15 * Math.sin(tt * 3)).toFixed(3)}"/>`;
    s += `<rect x="${x - 40}" y="-220" width="${w + 80}" height="220" fill="${C.UNGU}"/><rect x="${x - 40}" y="-220" width="${w + 80}" height="22" fill="${C.UNGU4}"/>`;
    for (let i = 0; i < 5; i++) {
      const lx = x + 80 + i * (w - 160) / 4, a = Math.sin(tt * 1.3 + i * 1.4) * 22 + (i - 2) * 6;
      s += `<g transform="rotate(${f1(a)} ${f1(lx)} -740)"><path d="M${f1(lx - 18)} -740 L${f1(lx + 18)} -740 L${f1(lx + 210)} 300 L${f1(lx - 210)} 300Z" fill="url(#${id})" opacity="${(0.55 + 0.25 * Math.sin(tt * 2 + i)).toFixed(3)}"/></g>`;
      s += `<circle cx="${f1(lx)}" cy="-740" r="20" fill="${i % 2 ? C.MAGENTA2 : C.KUNING}"/>`;
    }
    return s;
  }

  const puncakTower = (x, s) => [x, -1000 * s + 40 * s];
  function tower(x, s, t, o = {}) {
    const a = o.a ?? 1, w = o.warna || C.UNGU4, H = 1000;
    let g = `<g transform="translate(${f1(x)} 0) scale(${s})" opacity="${a.toFixed(3)}">`;
    g += `<path d="M-130 0 L-24 ${-H + 120} M130 0 L24 ${-H + 120}" stroke="${w}" stroke-width="22" stroke-linecap="round"/>`;
    for (let k = 0; k < 8; k++) { const y0 = -k * (H - 120) / 8, y1 = -(k + 1) * (H - 120) / 8, w0 = lerp(130, 24, k / 8), w1 = lerp(130, 24, (k + 1) / 8);
      g += `<path d="M${f1(-w0)} ${f1(y0)} L${f1(w1)} ${f1(y1)} M${f1(w0)} ${f1(y0)} L${f1(-w1)} ${f1(y1)} M${f1(-w1)} ${f1(y1)} L${f1(w1)} ${f1(y1)}" stroke="${w}" stroke-width="9" opacity=".85"/>`; }
    g += `<rect x="-8" y="${-H - 20}" width="16" height="160" fill="${w}"/>`;
    for (const [px, py] of [[-46, -H + 90], [46, -H + 90], [-40, -H + 200], [40, -H + 200]]) g += `<rect x="${px - 13}" y="${py - 46}" width="26" height="92" rx="8" fill="${C.KREM}" opacity=".9"/>`;
    const kd = 0.5 + 0.5 * Math.sin(t * 5);
    g += `<circle cx="0" cy="${-H - 26}" r="${f1(30 * kd)}" fill="${C.MERAH}" opacity=".35"/><circle cx="0" cy="${-H - 26}" r="13" fill="${C.MERAH}" opacity="${(0.5 + 0.5 * kd).toFixed(2)}"/>`;
    const gl = cl(o.gelombang || 0);
    if (gl > 0.01) for (let i = 0; i < 4; i++) { const ph = (t * 0.8 + i / 4) % 1, r = 80 + ph * 520;
      g += `<path d="M${f1(-r * 0.8)} ${f1(-H + 60 - r * 0.45)} Q0 ${f1(-H + 60 - r * 0.95)} ${f1(r * 0.8)} ${f1(-H + 60 - r * 0.45)}" fill="none" stroke="${C.KUNING}" stroke-width="14" stroke-linecap="round" opacity="${(gl * (1 - ph) * 0.85).toFixed(3)}"/>`; }
    return g + `</g>`;
  }

  function spinner(cx, cy, r, t, a) {
    if (a <= 0.01) return "";
    let s = `<g opacity="${a.toFixed(3)}">`;
    for (let i = 0; i < 8; i++) { const q = i * Math.PI / 4 + t * 7; s += `<circle cx="${f1(cx + r * Math.cos(q))}" cy="${f1(cy + r * Math.sin(q))}" r="${f1(r * 0.24)}" fill="${C.PUTIH}" opacity="${(0.15 + 0.85 * i / 7).toFixed(2)}"/>`; }
    return s + `</g>`;
  }
  function speedometer(x, y, s, jarum, t) {
    const ang = lerp(-170, -10, cl(jarum)) * Math.PI / 180;
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><path d="M-100 0 A100 100 0 0 1 100 0 Z" fill="${C.UNGU2}"/><path d="M-84 0 A84 84 0 0 1 84 0" fill="none" stroke="${C.UNGU4}" stroke-width="18"/>`;
    g += `<path d="M-84 0 A84 84 0 0 1 -59 -59" fill="none" stroke="${C.MERAH}" stroke-width="18"/><path d="M59 -59 A84 84 0 0 1 84 0" fill="none" stroke="${C.KUNING}" stroke-width="18"/>`;
    g += `<path d="M0 0 L${f1(78 * Math.cos(ang))} ${f1(78 * Math.sin(ang))}" stroke="${C.KREM}" stroke-width="10" stroke-linecap="round"/><circle r="14" fill="${C.KREM}"/></g>`;
    return g;
  }
  function hp(x, y, s, t, o = {}) {
    const bar = o.bar ?? 4, mu = cl(o.muter || 0), main = cl(o.main || 0), id = uid("hp");
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(o.rot || 0)}) scale(${s})">`;
    if (o.cahaya) g += `<rect x="-120" y="-170" width="240" height="340" rx="60" fill="${C.LAYAR2}" opacity="${(0.35 * o.cahaya).toFixed(3)}"/>`;
    g += `<rect x="-60" y="-110" width="120" height="220" rx="18" fill="${C.GELAP}"/><clipPath id="${id}"><rect x="-52" y="-100" width="104" height="200" rx="11"/></clipPath><g clip-path="url(#${id})">`;
    g += `<rect x="-52" y="-100" width="104" height="200" fill="${C.LAYAR}"/>`;
    // area video (pemandangan sederhana yang bergeser saat main)
    const gs = (t * 60 * main) % 104;
    g += `<rect x="-52" y="-46" width="104" height="80" fill="${C.UNGU3}"/>`;
    for (let k = -1; k < 3; k++) { const bx = -52 + k * 52 - gs; g += `<path d="M${f1(bx)} 34 L${f1(bx + 26)} -10 L${f1(bx + 52)} 34Z" fill="${C.MAGENTA}" opacity=".8"/>`; }
    g += `<circle cx="${f1(26 - gs * 0.3)}" cy="-26" r="10" fill="${C.KUNING2}"/>`;
    g += `<rect x="-44" y="44" width="88" height="6" rx="3" fill="${C.UNGU4}"/><rect x="-44" y="44" width="${f1(14 + 74 * (main > 0 ? ((t * 0.12) % 1) : 0))}" height="6" rx="3" fill="${C.MAGENTA2}"/>`;
    if (mu > 0.01) g += `<rect x="-52" y="-46" width="104" height="80" fill="${C.GELAP}" opacity="${(0.45 * mu).toFixed(3)}"/>` + spinner(0, -6, 20, t, mu);
    if (main > 0.01) for (let i = 0; i < 3; i++) { const ph = (t * 3 + i / 3) % 1; g += `<path d="M${f1(-40 + ph * 70)} ${-30 + i * 22} l22 0" stroke="${C.KREM}" stroke-width="5" stroke-linecap="round" opacity="${(main * 0.8 * (1 - ph)).toFixed(2)}"/>`; }
    g += `</g>`;
    // garis sinyal (4 batang) di atas layar
    for (let i = 0; i < 4; i++) { const on = cl(bar - i); g += `<rect x="${12 + i * 10}" y="${-70 - i * 6}" width="7" height="${10 + i * 6}" rx="2" fill="${C.UNGU4}"/><rect x="${12 + i * 10}" y="${-70 - i * 6}" width="7" height="${10 + i * 6}" rx="2" fill="${C.KUNING}" opacity="${on.toFixed(2)}"/>`; }
    if (o.speedo) g += `<g opacity="${cl(o.speedo).toFixed(3)}">${speedometer(0, 86, 0.34, o.jarum ?? 0.1, t)}</g>`;
    return g + `</g>`;
  }

  function kerumunan(x0, x1, y, t, o = {}) {
    const r = acak(o.benih || 21), baris = o.baris || 3, mu = cl(o.muter || 0), hpTitik = [];
    let s = "";
    for (let row = 0; row < baris; row++) {
      const sc = 0.7 + row * 0.18, yy = y + row * 90 - (baris - 1) * 90, step = 120 * sc;
      const warna = row === baris - 1 ? C.SILU : C.SILU2;
      for (let xx = x0 + (row % 2) * step / 2; xx < x1; xx += step * (0.8 + r() * 0.4)) {
        const bob = Math.sin(t * 4 + xx * 0.03 + row) * 8 * sc, angkat = r() < (o.angkat ?? 0.55);
        s += `<g transform="translate(${f1(xx)} ${f1(yy + bob)}) scale(${f1(sc)})"><path d="M-46 160 Q-48 40 0 36 Q48 40 46 160Z" fill="${warna}"/><circle cy="0" r="36" fill="${warna}"/>`;
        if (angkat) {
          const hx = 34 + Math.sin(t * 2 + xx) * 4, hy = -96;
          s += `<path d="M26 60 L${f1(hx)} ${f1(hy + 20)}" stroke="${warna}" stroke-width="22" stroke-linecap="round"/>`;
          s += `<rect x="${f1(hx - 15)}" y="${f1(hy - 26)}" width="30" height="52" rx="6" fill="${C.GELAP}"/><rect x="${f1(hx - 11)}" y="${f1(hy - 21)}" width="22" height="42" rx="3" fill="${C.LAYAR2}"/>`;
          if (mu > 0.01) s += spinner(hx, hy, 7, t + xx * 0.01, mu);
          if ((o.bar ?? 0) > 0) for (let i = 0; i < 4; i++) s += `<rect x="${f1(hx + 1 + i * 3)}" y="${f1(hy - 17 - i * 2)}" width="2" height="${3 + i * 2}" fill="${C.KUNING}"/>`;
          s += `<rect x="${f1(hx - 26)}" y="${f1(hy - 40)}" width="52" height="80" rx="14" fill="${C.LAYAR2}" opacity="${(0.18 + 0.1 * Math.sin(t * 3 + xx)).toFixed(2)}"/>`;
          hpTitik.push([xx + hx * sc, yy + bob + hy * sc, sc]);
        }
        s += `</g>`;
      }
    }
    return { svg: s, hp: hpTitik };
  }

  const mulutGelas = (x, y, s) => [x, y - 640 * s, 440 * s];
  function gelas(x, y, s, t, o = {}) {
    const isi = cl(o.isi ?? 0.85), a = o.a ?? 1, id = uid("gl");
    const top = -640, bw = 300, tw = 440, ytea = lerp(-40, top + 60, isi), wAt = (yy) => lerp(bw, tw, (yy) / top);
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f1(s)})" opacity="${a.toFixed(3)}">`;
    g += `<ellipse cx="0" cy="10" rx="${bw / 2 + 60}" ry="30" fill="${C.GELAP}" opacity=".35"/>`;
    g += `<clipPath id="${id}"><path d="M${-bw / 2} 0 L${-tw / 2} ${top} L${tw / 2} ${top} L${bw / 2} 0Z"/></clipPath>`;
    g += `<path d="M${-bw / 2} 0 L${-tw / 2} ${top} L${tw / 2} ${top} L${bw / 2} 0Z" fill="${C.KACA}" opacity=".35"/><g clip-path="url(#${id})">`;
    const gel = Math.sin(t * 3) * 8;
    g += `<path d="M-300 ${f1(ytea + gel)} Q0 ${f1(ytea - gel)} 300 ${f1(ytea + gel)} L300 20 L-300 20Z" fill="${C.TEH}"/><path d="M-300 ${f1(ytea + gel)} Q0 ${f1(ytea - gel)} 300 ${f1(ytea + gel)} L300 ${f1(ytea + 30)} L-300 ${f1(ytea + 30)}Z" fill="${C.TEH3}" opacity=".6"/>`;
    for (let i = 0; i < 6; i++) { const ix = -130 + i * 52 + Math.sin(t * 1.5 + i) * 6, iy = Math.max(ytea + 10, -120 - (i % 3) * 110) + Math.sin(t * 2 + i) * 5;
      g += `<rect x="${f1(ix - 40)}" y="${f1(iy - 40)}" width="80" height="80" rx="16" fill="${C.ES}" opacity=".55" transform="rotate(${f1(12 * Math.sin(i * 2.1) + 4 * Math.sin(t + i))} ${f1(ix)} ${f1(iy)})"/>`; }
    g += `</g><path d="M${-tw / 2 + 30} ${top + 20} L${-bw / 2 + 24} -20" stroke="${C.PUTIH}" stroke-width="22" stroke-linecap="round" opacity=".35"/>`;
    g += `<ellipse cx="0" cy="${top}" rx="${tw / 2}" ry="26" fill="none" stroke="${C.KACA}" stroke-width="12" opacity=".8"/>`;
    if (o.embun !== false) for (let i = 0; i < 9; i++) { const ex = -140 + (i * 37) % 260, ey = -100 - ((i * 71) % 420), tet = ((t * 0.3 + i * 0.13) % 1) * 40; g += `<ellipse cx="${ex}" cy="${f1(ey + tet)}" rx="7" ry="10" fill="${C.PUTIH}" opacity=".5"/>`; }
    return g + `</g>`;
  }
  function sedotan(x0, y0, x1, y1, t, o = {}) {
    const w = o.lebar || 14, a = o.a ?? 1, al = cl(o.alir || 0), warna = o.warna || C.MAGENTA2;
    let g = `<g opacity="${a.toFixed(3)}"><path d="M${f1(x0)} ${f1(y0)} L${f1(x1)} ${f1(y1)}" stroke="${warna}" stroke-width="${w}" stroke-linecap="round"/>`;
    g += `<path d="M${f1(x0)} ${f1(y0)} L${f1(x1)} ${f1(y1)}" stroke="${C.PUTIH}" stroke-width="${f1(w * 0.35)}" stroke-dasharray="${w * 1.4} ${w * 1.4}" opacity=".5"/>`;
    if (al > 0.01) { const L = Math.hypot(x1 - x0, y1 - y0), off = (t * 260) % (w * 4);
      g += `<path d="M${f1(x1)} ${f1(y1)} L${f1(x0)} ${f1(y0)}" stroke="${C.TEH2}" stroke-width="${f1(w * 0.55)}" stroke-linecap="round" stroke-dasharray="${f1(w * 4 * al)} ${f1(w * 4 * (1 - al) + 0.1)}" stroke-dashoffset="${f1(-off)}" opacity="${(0.3 + 0.7 * al).toFixed(2)}"/>`; void L; }
    return g + `</g>`;
  }
  function sedotanTidur(x, y, s, t, o = {}) {
    const a = o.a ?? 1, f = o.fase || 0, naf = 1 + 0.04 * Math.sin(t * 2 + f);
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f1(s)})" opacity="${a.toFixed(3)}">`;
    g += `<path d="M-90 0 L60 0 Q80 0 90 -24" fill="none" stroke="${C.MAGENTA2}" stroke-width="20" stroke-linecap="round" transform="scale(1 ${naf.toFixed(3)})"/>`;
    g += `<path d="M70 -20 Q96 -78 136 -40 Q118 -30 104 -10Z" fill="${C.UNGU4}"/><circle cx="140" cy="-40" r="10" fill="${C.KREM}"/>`;
    for (let i = 0; i < 3; i++) { const ph = (t * 0.6 + i / 3 + f) % 1, zx = 120 + ph * 70, zy = -70 - ph * 110, zs = 10 + ph * 14;
      g += `<path d="M${f1(zx - zs)} ${f1(zy - zs)} L${f1(zx + zs)} ${f1(zy - zs)} L${f1(zx - zs)} ${f1(zy + zs)} L${f1(zx + zs)} ${f1(zy + zs)}" fill="none" stroke="${C.KREM}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" opacity="${(Math.sin(ph * Math.PI) * 0.85).toFixed(2)}"/>`; }
    return g + `</g>`;
  }

  function truk(x, s, t, o = {}) {
    const n = halus(o.naik || 0), rd = (t * (o.laju || 0)) / 60 * 57;
    let g = `<g transform="translate(${f1(x)} 0) scale(${s})">`;
    g += `<rect x="-260" y="-210" width="380" height="140" rx="16" fill="${C.UNGU3}"/><path d="M120 -200 L220 -200 Q262 -200 272 -150 L282 -70 L120 -70Z" fill="${C.KREM}"/><path d="M150 -186 L214 -186 Q240 -186 248 -146 L252 -120 L150 -120Z" fill="${C.LAYAR2}"/>`;
    g += `<rect x="-270" y="-82" width="560" height="30" rx="10" fill="${C.UNGU2}"/>`;
    for (const wx of [-170, 190]) g += `<g transform="rotate(${f1(rd)} ${wx} -40)"><circle cx="${wx}" cy="-40" r="44" fill="${C.GELAP}"/><circle cx="${wx}" cy="-40" r="18" fill="${C.UNGU4}"/><rect x="${wx - 4}" y="-80" width="8" height="30" fill="${C.UNGU4}"/></g>`;
    // tower lipat: dari rebah (horizontal di bak) ke berdiri
    g += `<g transform="rotate(${f1(lerp(-90, 0, n))} -80 -210)">${tower(-80, 0.62, t, { gelombang: o.gelombang || 0 }).replace(/translate\(-80 0\)/, "translate(-80 -210)")}</g>`;
    return g + `</g>`;
  }

  function rumahTidur(x, s, t, o = {}) {
    let g = `<g transform="translate(${f1(x)} 0) scale(${s})">`;
    const R = [[-900, 300, 260], [-560, 260, 330], [-240, 320, 240], [140, 280, 300], [480, 300, 260], [820, 260, 340]];
    for (const [rx, rw, rh] of R) { g += `<rect x="${rx}" y="${-rh}" width="${rw}" height="${rh}" fill="${C.UNGU2}"/><path d="M${rx - 30} ${-rh} L${rx + rw / 2} ${-rh - 130} L${rx + rw + 30} ${-rh}Z" fill="${C.UNGU3}"/>`;
      g += `<rect x="${rx + 40}" y="${-rh + 60}" width="70" height="70" rx="6" fill="${C.SILU}"/><rect x="${rx + rw - 110}" y="${-rh + 60}" width="70" height="70" rx="6" fill="${C.SILU}"/>`; }
    return g + `</g>`;
  }

  function kamar(t, o = {}) {
    let g = `<rect x="-1200" y="-1600" width="3600" height="4200" fill="${C.UNGU}"/><rect x="-1200" y="1180" width="3600" height="1400" fill="${C.SILU2}"/>`;
    // jendela: bulan + tower di kejauhan
    const id = uid("jd");
    g += `<rect x="560" y="300" width="420" height="480" rx="20" fill="${C.UNGU3}"/><clipPath id="${id}"><rect x="580" y="320" width="380" height="440" rx="12"/></clipPath><g clip-path="url(#${id})">${langit(580, 320, 380, 440, t, { bintang: 14, bulan: [860, 420] })}<g transform="translate(700 760) scale(.32)">${tower(0, 1, t, {})}</g><rect x="580" y="700" width="380" height="60" fill="${C.SILU}"/></g>`;
    g += `<rect x="766" y="320" width="10" height="440" fill="${C.UNGU3}"/><rect x="580" y="534" width="380" height="10" fill="${C.UNGU3}"/>`;
    // jam dinding (tanpa angka): jarum pendek ke "3", jarum panjang ke "12"
    const jx = 230, jy = 430;
    g += `<circle cx="${jx}" cy="${jy}" r="110" fill="${C.KREM}"/><circle cx="${jx}" cy="${jy}" r="96" fill="${C.PUTIH}"/>`;
    for (let i = 0; i < 12; i++) { const q = i * Math.PI / 6; g += `<circle cx="${f1(jx + 80 * Math.cos(q))}" cy="${f1(jy + 80 * Math.sin(q))}" r="${i % 3 ? 5 : 9}" fill="${C.UNGU3}"/>`; }
    const dt = Math.sin(t * 6) * 1.5;
    g += `<path d="M${jx} ${jy} L${jx + 56} ${jy}" stroke="${C.GELAP}" stroke-width="14" stroke-linecap="round"/><path d="M${jx} ${jy} L${jx} ${jy - 78}" stroke="${C.GELAP}" stroke-width="9" stroke-linecap="round"/>`;
    g += `<path d="M${jx} ${jy} L${f1(jx + 70 * Math.sin((t * 6 + dt) * 0.1))} ${f1(jy - 70 * Math.cos((t * 6) * 0.1))}" stroke="${C.MERAH}" stroke-width="4" stroke-linecap="round"/><circle cx="${jx}" cy="${jy}" r="10" fill="${C.GELAP}"/>`;
    // lampu tidur
    g += `<circle cx="160" cy="1000" r="260" fill="${C.KUNING2}" opacity=".12"/><rect x="130" y="1010" width="60" height="170" fill="${C.UNGU3}"/><path d="M90 1010 L230 1010 L200 920 L120 920Z" fill="${C.KUNING}"/>`;
    // kasur
    g += `<rect x="260" y="1000" width="820" height="190" rx="30" fill="${C.UNGU4}"/><rect x="1020" y="840" width="60" height="350" rx="20" fill="${C.UNGU3}"/><rect x="240" y="900" width="50" height="290" rx="20" fill="${C.UNGU3}"/>`;
    return g;
  }
  function selimut(x, y, w, t) { const n = Math.sin(t * 1.6) * 6; return `<path d="M${x} ${y + 30} Q${x + w * 0.3} ${f1(y - 30 + n)} ${x + w * 0.6} ${f1(y + n)} Q${x + w * 0.85} ${y + 10} ${x + w} ${y + 20} L${x + w} ${y + 150} L${x} ${y + 150}Z" fill="${C.MAGENTA}"/><path d="M${x} ${y + 30} Q${x + w * 0.3} ${f1(y - 30 + n)} ${x + w * 0.6} ${f1(y + n)}" fill="none" stroke="${C.MAGENTA2}" stroke-width="16" stroke-linecap="round"/>`; }

  function bola(x, y, r, t, o = {}) {
    const id = uid("bl"), rot = (t * 60) % 800, tk = cl(o.titik || 0);
    let g = `<g transform="translate(${f1(x)} ${f1(y)})"><circle r="${r + 30}" fill="${C.MAGENTA}" opacity=".15"/><circle r="${r}" fill="${C.UNGU3}"/><clipPath id="${id}"><circle r="${r}"/></clipPath><g clip-path="url(#${id})">`;
    const B = [[-300, -60, 120, 90], [-120, 80, 90, 130], [60, -90, 140, 80], [240, 40, 110, 120], [420, -40, 130, 100], [580, 90, 90, 70]];
    const T2 = [[-300, -40], [-110, 100], [80, -80], [250, 60], [430, -30], [600, 100]];
    for (const off of [0, 800]) { for (const [bx, by, bw, bh] of B) g += `<ellipse cx="${f1(bx - rot + off - 200)}" cy="${by * r / 300}" rx="${bw * r / 300}" ry="${bh * r / 300}" fill="${C.UNGU4}"/>`;
      T2.forEach(([bx, by], i) => { const k = cl(tk * 6 - i * 0.8); if (k > 0) { const px = bx - rot + off - 200, py = by * r / 300; g += `<circle cx="${f1(px)}" cy="${f1(py)}" r="${f1(30 * k)}" fill="${C.KUNING}" opacity=".35"/><circle cx="${f1(px)}" cy="${f1(py)}" r="${f1(12 * k)}" fill="${C.KUNING}"/>`; } }); }
    g += `</g><path d="M${-r * 0.6} ${-r * 0.55} Q${-r * 0.2} ${-r * 0.9} ${r * 0.3} ${-r * 0.8}" fill="none" stroke="${C.PUTIH}" stroke-width="14" stroke-linecap="round" opacity=".3"/></g>`;
    return g;
  }
  function grafik(x, y, w, h, t, o = {}) {
    const gb = cl(o.gambar || 0), N = 48;
    // kecepatan sepanjang hari: rendah sore/malam ramai, puncak dini hari (bentuk kualitatif, tanpa angka)
    const v = (u) => 0.35 + 0.5 * Math.exp(-Math.pow((u - 0.18) / 0.1, 2)) - 0.12 * Math.exp(-Math.pow((u - 0.85) / 0.12, 2)) + 0.04 * Math.sin(u * 20);
    let d = "";
    for (let i = 0; i <= N * gb; i++) { const u = i / N; d += `${i ? "L" : "M"}${f1(x + u * w)} ${f1(y + h - v(u) * h)} `; }
    let g = `<rect x="${x - 30}" y="${y - 40}" width="${w + 60}" height="${h + 110}" rx="30" fill="${C.UNGU2}" opacity=".85"/><path d="M${x} ${y + h} L${x + w} ${y + h}" stroke="${C.UNGU4}" stroke-width="6"/>`;
    if (d) g += `<path d="${d}" fill="none" stroke="${C.KUNING}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>`;
    // ikon bulan (dini hari) di bawah puncak, matahari di tengah
    g += `<g transform="translate(${f1(x + 0.18 * w)} ${y + h + 36})"><circle r="20" fill="${C.KUNING2}"/><circle cx="9" cy="-6" r="17" fill="${C.UNGU2}"/></g><g transform="translate(${f1(x + 0.55 * w)} ${y + h + 36})"><circle r="16" fill="${C.KUNING}"/>${[0, 1, 2, 3, 4, 5, 6, 7].map((i) => `<path d="M${f1(24 * Math.cos(i * 0.785))} ${f1(24 * Math.sin(i * 0.785))} L${f1(32 * Math.cos(i * 0.785))} ${f1(32 * Math.sin(i * 0.785))}" stroke="${C.KUNING}" stroke-width="5" stroke-linecap="round"/>`).join("")}</g>`;
    if (gb > 0.3) { const k = cl((gb - 0.3) / 0.2), px = x + 0.18 * w, py = y + h - v(0.18) * h; g += `<circle cx="${f1(px)}" cy="${f1(py)}" r="${f1(16 + 18 * k * (0.6 + 0.4 * Math.sin(t * 6)))}" fill="${C.KUNING}" opacity="${(0.35 * k).toFixed(2)}"/><circle cx="${f1(px)}" cy="${f1(py)}" r="${f1(14 * k)}" fill="${C.KREM}"/>`; }
    return g;
  }
  function pompa(x, s, t, o = {}) {
    const kl = cl(o.klik || 0), sent = kl > 0 ? Math.exp(-kl * 6) * Math.sin(kl * 30) * 6 : 0;
    let g = `<g transform="translate(${f1(x)} 0) scale(${s})">`;
    g += `<rect x="-480" y="-760" width="300" height="760" rx="24" fill="${C.KREM}"/><rect x="-480" y="-760" width="300" height="90" rx="24" fill="${C.MAGENTA}"/><rect x="-440" y="-640" width="220" height="140" rx="14" fill="${C.GELAP}"/><rect x="-424" y="-624" width="188" height="108" rx="8" fill="${C.LAYAR2}" opacity=".7"/>`;
    g += `<rect x="-180" y="-520" width="40" height="80" rx="10" fill="${C.UNGU3}"/><path d="M-160 -460 C-60 -200 40 -480 120 -330" fill="none" stroke="${C.GELAP}" stroke-width="22" stroke-linecap="round"/>`;
    // tangki motor
    g += `<path d="M60 -230 Q80 -330 220 -330 Q340 -320 360 -230Z" fill="${C.MAGENTA2}"/><rect x="40" y="-240" width="340" height="40" rx="18" fill="${C.UNGU3}"/><circle cx="90" cy="-120" r="90" fill="${C.GELAP}"/><circle cx="90" cy="-120" r="36" fill="${C.UNGU4}"/>`;
    // nosel
    g += `<g transform="translate(${f1(170 + sent)} ${f1(-340 + sent * 0.5)}) rotate(${f1(18 + sent)})"><rect x="-80" y="-30" width="110" height="56" rx="16" fill="${C.KUNING}"/><rect x="20" y="-14" width="90" height="22" rx="8" fill="${C.UNGU4}"/><path d="M-60 26 Q-40 70 0 26" fill="none" stroke="${C.KUNING}" stroke-width="12"/></g>`;
    if (kl > 0.01 && kl < 1) g += `<circle cx="210" cy="-330" r="${f1(40 + 120 * kl)}" fill="none" stroke="${C.KUNING}" stroke-width="10" opacity="${(1 - kl).toFixed(2)}"/>`;
    return g + `</g>`;
  }

  root.SINYAL = { C, langit, panggung, tower, puncakTower, hp, speedometer, spinner, kerumunan, gelas, mulutGelas, sedotan, sedotanTidur, truk, rumahTidur, kamar, selimut, bola, grafik, pompa };
  Object.assign(A, { sinyalTower: tower, sinyalHP: hp, gelasEsTeh: gelas, sedotan, kerumunanKonser: kerumunan });
})(typeof window !== "undefined" ? window : globalThis);
