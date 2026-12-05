/* ===== SET POM BENSIN SORE + PENAMPANG NOZEL OTOMATIS (Kiki, 5 Des 2026, video T-01 pom bensin) =====
 * Muat SETELAH aset-set.js (dan tebe-rig.js, tokoh-nadia.js). Dipakai bersama studio-aset/cetakan-shorts. Permukaan tanah y=0.
 * Palet SORE HANGAT: oranye + merah + kuning + krem, latar penampang merah tua (beda dari e-toll hijau & sinyal ungu). TANPA biru/hijau/teal.
 * TANPA tulisan/angka/logo/merek SPBU (layar pompa kosong, tanpa nominal). Fungsi murni waktu t → string SVG (koordinat dunia).
 *  POM.C                                  palet
 *  langit(x,y,w,h,t)                      langit sore (gradasi marun→oranye→kuning, matahari rendah, awan bergeser)
 *  latarKota(x,w,t)                       siluet ruko & pohon di cakrawala (y<0)
 *  kanopi(x0,x1,t,o)                      atap kanopi SPBU generik (merah + lis oranye, lampu hangat, 2 tiang), o:{tiang:[x..]}
 *  pulau(x,w)                             pulau pompa (beton bergaris)
 *  pompa(x,t,o)                           dispenser generik, layar KOSONG; pangkal selang: POM.pangkal(x)
 *  selang(x1,y1,x2,y2,t)                  selang melengkung (pompa → nozel)
 *  nozel(x,y,s,rot,t,o)                   nozel luar (bingkai lokal sama dengan penampang): o:{cermin, klik 0..1 (tuas tersentak), aliran 0..1}
 *  titikNozel(x,y,s,rot,cermin,lx,ly)     titik lokal nozel → dunia (mis. ujung -760,0 ; genggaman 1000,100)
 *  skuter(x,s,t,o)                        skuter matik generik hadap kanan, jok terangkat, tangki di bawah jok: o:{isi 0..1, tembus 0..1,
 *                                         ukur 0..1 (penggaris khayalan), coret 0..1 (silang merah), warna}. Mulut tangki: POM.mulut(x,s)
 *  penampang(o)                           PENAMPANG BESAR nozel + leher & tangki (dunia 'lab'): jalur menyempit, pipa kecil ke lubang ujung,
 *                                         selaput, kait, tuas, pegas, katup. o:{t, rot, nx, ny, isi(y permukaan), alir, udara, hisap, sorot,
 *                                         sorotSempit, tutup, selaput, kait, tuas, katup, muncrat, busa, rot0, tangkiDX}. Titik: POM.tp(o,lx,ly)
 *  lubangWajah(x,y,s,t,o)                 close-up ujung nozel tampak luar, lubang kecil = mulut berwajah: o:{naik (permukaan 0..1),
 *                                         tahan (menahan napas), pingsan, ciprat, sorot}
 *  pikiranChip(x,y,s,t,o)                 gelembung khayalan Nadia: chip + kabel + lampu kedip, o:{a, letus 0..1}
 *  chipJatuh(x,y,s,k)                     chip & kabel khayalan jatuh lalu putus (k 0..1)
 *  terasMalam(t,o) · meteran(x,y,s,t,o)   cuplikan janji seri: teras rumah malam + meteran prabayar generik (layar strip kosong), o:{nyala, ketik}
 */
(function (root) {
  const A = (root.ASET = root.ASET || {});
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  const f2 = (v) => v.toFixed(2);
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
  const lin = (t, a, b) => cl((t - a) / (b - a));
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const C = {
    MARUN: "#5A1A22", MARUN2: "#6E2430", MARUN3: "#3A1218", MERAH: "#D93A2B", MERAH2: "#B32A1F", ORANYE: "#FF8A3D", ORANYE2: "#F06A28",
    KUNING: "#FFC93C", KUNING2: "#FFE38A", KREM: "#FFF4DC", KREM2: "#F3E3C8", KREM3: "#E2C9A6", BETON: "#D9B79A", BETON2: "#C39A7C",
    LOGAM: "#F1DCC0", LOGAM2: "#D4B48F", LOGAM3: "#A8805F", GELAP: "#3A1218", KARET: "#4A2A2A", BBM: "#FFB12E", BBM2: "#FFCF5C", BBM3: "#E8901A",
    UDARA: "#FFF8EC", KULIT: "#F4C9A1", SKUTER: "#E8483B", SKUTER2: "#B9352B", RODA: "#3A2A2A", LAYAR: "#4A2228",
  };
  let _id = 0; const uid = (p) => `${p}pb${++_id}`;
  const acak = (s) => () => (s = (s * 9301 + 49297) % 233280) / 233280;

  // ---------- langit sore ----------
  function langit(x, y, w, h, t, o = {}) {
    const id = uid("lg");
    let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A2E3A"/><stop offset=".55" stop-color="#E86A3A"/><stop offset="1" stop-color="#FFD27A"/></linearGradient></defs><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id})"/>`;
    const sx = o.suryaX ?? x + w * 0.72, sy = o.suryaY ?? y + h - 260;
    s += `<circle cx="${f1(sx)}" cy="${f1(sy)}" r="300" fill="#FFE2A6" opacity=".25"/><circle cx="${f1(sx)}" cy="${f1(sy)}" r="150" fill="#FFF1C9"/>`;
    const r = acak(o.benih || 5);
    for (let i = 0; i < 7; i++) { const cx = x + ((r() * w + t * (14 + i * 3)) % w), cy = y + h * (0.15 + r() * 0.5), cw = 220 + r() * 260;
      s += `<rect x="${f1(cx)}" y="${f1(cy)}" width="${f1(cw)}" height="${f1(34 + r() * 20)}" rx="22" fill="#FFB27A" opacity="${f2(0.35 + r() * 0.3)}"/>`; }
    return s;
  }
  function latarKota(x, w, t) {
    const r = acak(17); let s = "", xx = x;
    while (xx < x + w) { const bw = 160 + r() * 200, bh = 180 + r() * 360;
      s += `<rect x="${f1(xx)}" y="${f1(-bh)}" width="${f1(bw)}" height="${f1(bh + 10)}" fill="#9A4440" opacity=".55"/>`;
      if (r() > 0.5) s += `<circle cx="${f1(xx + bw * 0.5)}" cy="${f1(-bh - 30)}" r="${f1(60 + r() * 40)}" fill="#8A3A3A" opacity=".5"/>`;
      xx += bw + 30; }
    return s;
  }
  // ---------- kanopi ----------
  function kanopi(x0, x1, t, o = {}) {
    const y = o.y ?? -1250, tg = o.tiang || [x0 + 300, x1 - 300];
    let s = tg.map((x) => `<rect x="${x - 50}" y="${y + 160}" width="100" height="${-y - 160}" fill="${C.KREM2}"/><rect x="${x - 50}" y="${y + 160}" width="24" height="${-y - 160}" fill="${C.KREM3}"/><rect x="${x - 70}" y="-60" width="140" height="60" rx="10" fill="${C.BETON2}"/>`).join("");
    s += `<rect x="${x0}" y="${y}" width="${x1 - x0}" height="170" fill="${C.MERAH}"/><rect x="${x0}" y="${y + 110}" width="${x1 - x0}" height="34" fill="${C.ORANYE}"/><rect x="${x0}" y="${y + 144}" width="${x1 - x0}" height="26" fill="${C.MERAH2}"/>`;
    s += `<rect x="${x0}" y="${y + 170}" width="${x1 - x0}" height="40" fill="#5A2A30" opacity=".5"/>`;
    for (let x = x0 + 160; x < x1 - 80; x += 380) { const k = 0.85 + 0.15 * Math.sin(t * 3 + x);
      s += `<ellipse cx="${x}" cy="${y + 230}" rx="230" ry="120" fill="#FFE9B8" opacity="${f2(0.13 * k)}"/><rect x="${x - 70}" y="${y + 196}" width="140" height="20" rx="8" fill="${C.KUNING2}"/>`; }
    return s;
  }
  function pulau(x, w) {
    let s = `<rect x="${x}" y="-46" width="${w}" height="56" rx="10" fill="${C.BETON}"/>`;
    for (let xx = x + 20; xx < x + w - 40; xx += 120) s += `<rect x="${xx}" y="-46" width="60" height="56" fill="${C.KUNING}" opacity=".85"/>`;
    return s;
  }
  // ---------- pompa (layar KOSONG) ----------
  const pangkal = (x) => [x + 170, -560];
  function pompa(x, t, o = {}) {
    let s = `<g transform="translate(${f1(x)} 0)">`;
    s += `<rect x="-170" y="-860" width="340" height="814" rx="26" fill="${C.KREM}"/><rect x="-170" y="-860" width="340" height="110" rx="26" fill="${C.MERAH}"/><rect x="-170" y="-780" width="340" height="30" fill="${C.ORANYE}"/>`;
    s += `<rect x="-130" y="-710" width="260" height="170" rx="16" fill="${C.GELAP}"/><rect x="-114" y="-694" width="228" height="138" rx="10" fill="${C.LAYAR}"/>`;
    s += `<rect x="-96" y="-660" width="190" height="14" rx="7" fill="#FFB27A" opacity="${f2(0.25 + 0.1 * Math.sin(t * 2))}"/><rect x="-96" y="-620" width="120" height="14" rx="7" fill="#FFB27A" opacity=".2"/>`;
    s += `<rect x="-130" y="-500" width="260" height="380" rx="14" fill="${C.KREM2}"/><rect x="-110" y="-470" width="220" height="10" rx="5" fill="${C.KREM3}"/><rect x="-110" y="-440" width="220" height="10" rx="5" fill="${C.KREM3}"/>`;
    s += `<rect x="150" y="-600" width="60" height="100" rx="14" fill="${C.MERAH2}"/>`;
    return s + `</g>`;
  }
  function selang(x1, y1, x2, y2, t) {
    const my = Math.max(y1, y2) + 240 + 6 * Math.sin(t * 2);
    const d = `M${f1(x1)} ${f1(y1)} C${f1(x1 + 60)} ${f1(my)} ${f1(x2 - 160)} ${f1(my)} ${f1(x2)} ${f1(y2)}`;
    return `<path d="${d}" fill="none" stroke="${C.GELAP}" stroke-width="22" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#6E3438" stroke-width="8" stroke-linecap="round" opacity=".7"/>`;
  }
  // ---------- nozel luar (bingkai lokal: inlet selang x 1150, ujung corong x -760, sumbu y 0) ----------
  function titikNozel(x, y, s, rot, cermin, lx, ly) {
    const a = (rot * Math.PI) / 180, X = (cermin ? -lx : lx) * s, Y = ly * s;
    return [x + X * Math.cos(a) - Y * Math.sin(a), y + X * Math.sin(a) + Y * Math.cos(a)];
  }
  function nozel(x, y, s, rot, t, o = {}) {
    const kl = o.klik ?? -1, ts = kl >= 0 && kl < 1 ? Math.exp(-kl * 5) * Math.sin(kl * 28) : 0, tarik = o.tarik ?? (kl >= 0 ? 0 : 1);
    const tuasR = lerp(14, 0, tarik) + ts * 10;
    let b = `<path d="M-760 -26 L160 -40 L160 40 L-760 22 Q-784 0 -760 -26Z" fill="${C.LOGAM2}"/><path d="M-760 -26 L160 -40 L160 -14 L-760 -8Z" fill="${C.LOGAM}"/><rect x="-200" y="-52" width="80" height="104" rx="18" fill="${C.LOGAM3}"/>`;
    b += `<path d="M120 -150 Q140 -200 280 -200 L1060 -170 Q1180 -160 1180 -40 L1180 70 Q1160 140 1040 140 L280 140 Q140 130 120 70Z" fill="${C.KARET}"/>`;
    b += `<path d="M280 -160 L1040 -136" stroke="#7A4040" stroke-width="30" stroke-linecap="round"/><rect x="1140" y="-90" width="150" height="170" rx="30" fill="${C.GELAP}"/>`;
    // pelindung + tuas
    b += `<path d="M300 130 Q300 380 600 390 L1100 390 Q1180 380 1160 140" fill="none" stroke="${C.KARET}" stroke-width="44" stroke-linecap="round"/>`;
    b += `<g transform="rotate(${f1(tuasR)} 1060 170)"><rect x="400" y="160" width="700" height="84" rx="40" fill="${C.KUNING}"/><rect x="430" y="176" width="640" height="20" rx="10" fill="${C.KUNING2}"/></g>`;
    if (o.aliran > 0.01) { const a = o.aliran; for (let i = 0; i < 4; i++) { const ph = (t * 3 + i / 4) % 1; b += `<rect x="${f1(-760 - ph * 120)}" y="${f1(-10 + i * 6)}" width="60" height="10" rx="5" fill="${C.BBM}" opacity="${f2(a * (1 - ph))}"/>`; } }
    const sc = o.cermin ? `scale(${-s} ${s})` : `scale(${s})`;
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) ${sc}">${b}</g>`;
  }
  // ---------- skuter matik generik (hadap kanan; jok terangkat) ----------
  const mulut = (x, s) => [x - 40 * s, -330 * s];
  function roda(x, y, r) { return `<circle cx="${x}" cy="${y}" r="${r}" fill="${C.RODA}"/><circle cx="${x}" cy="${y}" r="${f1(r * 0.55)}" fill="${C.LOGAM2}"/><circle cx="${x}" cy="${y}" r="${f1(r * 0.18)}" fill="${C.LOGAM3}"/>`; }
  function skuter(x, s, t, o = {}) {
    const w = o.warna || C.SKUTER, w2 = o.warnaG || C.SKUTER2, tb = cl(o.tembus || 0), isi = cl(o.isi ?? 0.5);
    let b = `<ellipse cx="0" cy="6" rx="420" ry="26" fill="#3A1218" opacity=".22"/>` + roda(-260, -90, 90) + roda(300, -90, 90);
    b += `<path d="M-400 -170 Q-410 -330 -260 -340 L120 -340 Q160 -330 170 -280 L180 -180 L250 -180 L260 -140 L-300 -130 Q-390 -130 -400 -170Z" fill="${w}"/>`;
    b += `<path d="M100 -180 L280 -180 L290 -140 L100 -140Z" fill="${w2}"/><path d="M230 -140 L250 -520 L330 -540 L350 -160Z" fill="${w}"/><path d="M250 -520 L330 -540 L330 -480 L256 -470Z" fill="${w2}"/>`;
    b += `<path d="M250 -590 L380 -600" stroke="${C.GELAP}" stroke-width="22" stroke-linecap="round"/><ellipse cx="356" cy="-470" rx="22" ry="32" fill="${C.KUNING2}"/><path d="M300 -150 L300 -90" stroke="${C.LOGAM3}" stroke-width="22"/>`;
    // tangki (tembus pandang) di bawah jok
    const ty0 = -322, ty1 = -180, ly = lerp(ty1, ty0 + 14, isi);
    b += `<rect x="-200" y="${ty0}" width="300" height="${ty1 - ty0}" rx="26" fill="${C.MARUN3}" opacity="${f2(tb * 0.85)}"/>`;
    if (tb > 0.01) { const id = uid("tk"); b += `<clipPath id="${id}"><rect x="-200" y="${ty0}" width="300" height="${ty1 - ty0}" rx="26"/></clipPath><g clip-path="url(#${id})" opacity="${f2(tb)}"><path d="M-220 ${f1(ly + 4 * Math.sin(t * 7))} Q-50 ${f1(ly - 8 * Math.sin(t * 7))} 120 ${f1(ly + 4 * Math.sin(t * 7))} L120 ${ty1 + 20} L-220 ${ty1 + 20}Z" fill="${C.BBM}"/><rect x="-220" y="${f1(ly - 2)}" width="340" height="10" fill="${C.BBM2}" opacity=".8"/></g>`;
      b += `<rect x="-200" y="${ty0}" width="300" height="${ty1 - ty0}" rx="26" fill="none" stroke="${C.KUNING2}" stroke-width="8" opacity="${f2(tb)}"/>`; }
    // leher tangki + mulut
    b += `<rect x="-70" y="-350" width="60" height="40" rx="8" fill="${C.LOGAM3}"/><ellipse cx="-40" cy="-350" rx="40" ry="12" fill="${C.GELAP}"/>`;
    // jok terangkat (engsel depan)
    b += `<g transform="rotate(38 150 -350)"><path d="M-330 -350 Q-330 -400 -260 -400 L130 -396 Q170 -390 160 -350Z" fill="${C.KARET}"/><path d="M-300 -396 L120 -392" stroke="#6A3A3A" stroke-width="10" stroke-linecap="round"/></g>`;
    // penggaris khayalan (ukur) + silang (coret)
    const uk = cl(o.ukur || 0), cr = cl(o.coret || 0);
    if (uk > 0.01) { b += `<g opacity="${f2(uk)}"><rect x="-150" y="${f1(-560 + 40 * (1 - uk))}" width="56" height="${f1(380)}" rx="10" fill="${C.KUNING}"/>`;
      for (let i = 0; i < 9; i++) b += `<rect x="-150" y="${f1(-530 + 40 * (1 - uk) + i * 40)}" width="${i % 2 ? 22 : 36}" height="8" rx="3" fill="${C.GELAP}"/>`; b += `</g>`; }
    if (cr > 0.01) { const L = 220 * halus(cr * 2), L2 = 220 * halus(cr * 2 - 1);
      b += `<path d="M-232 -480 l${f1(L)} ${f1(L)}" stroke="${C.MERAH}" stroke-width="34" stroke-linecap="round"/>${L2 > 1 ? `<path d="M-12 -480 l${f1(-L2)} ${f1(L2)}" stroke="${C.MERAH}" stroke-width="34" stroke-linecap="round"/>` : ""}`; }
    return `<g transform="translate(${f1(x)} 0) scale(${s})">${b}</g>`;
  }

  // ---------- PENAMPANG BESAR (bingkai lokal nozel; diputar o.rot di titik (nx,ny)) ----------
  // Lokal: badan x 150..1150, jalur utama y -45..45; jalur menyempit x 430..520 (leher y ±16); katup x 760 (cakram naik di kantong atas);
  // ruang selaput x 480..640 y 100..200 (selaput y 150); kait berengsel (600,240); tuas y 262 dari x 560 ke 1080; corong x 160..-760; lubang (-700, 40).
  const TUBE = [[-700, 44], [-700, 30], [160, 30], [200, 68], [475, 68], [475, 18]];
  function titikTube(k) { // 0..1 sepanjang pipa kecil (dari lubang ke leher)
    let L = 0; const seg = []; for (let i = 1; i < TUBE.length; i++) { const d = Math.hypot(TUBE[i][0] - TUBE[i - 1][0], TUBE[i][1] - TUBE[i - 1][1]); seg.push(d); L += d; }
    let u = cl(k) * L; for (let i = 0; i < seg.length; i++) { if (u <= seg[i]) { const q = u / seg[i]; return [lerp(TUBE[i][0], TUBE[i + 1][0], q), lerp(TUBE[i][1], TUBE[i + 1][1], q)]; } u -= seg[i]; }
    return TUBE[TUBE.length - 1];
  }
  const tp = (o, lx, ly) => { const a = ((o.rot ?? -28) * Math.PI) / 180; return [(o.nx || 0) + lx * Math.cos(a) - ly * Math.sin(a), (o.ny || 0) + lx * Math.sin(a) + ly * Math.cos(a)]; };
  const tp0 = (o, lx, ly) => tp(Object.assign({}, o, { rot: o.rot0 ?? -28, nx: o.nx0 ?? 0, ny: o.ny0 ?? 0 }), lx, ly);
  function penampang(o = {}) {
    const t = o.t || 0, alir = cl(o.alir ?? 1), sel = cl(o.selaput || 0), kait = cl(o.kait || 0), tuas = cl(o.tuas || 0), katup = cl(o.katup || 0);
    const rot = o.rot ?? -28, nx = o.nx || 0, ny = o.ny || 0;
    let s = "";
    // --- latar lab: lantai garis ---
    // --- tangki (dunia) + leher (bingkai dasar rot0) ---
    const N = [[-1000, -120], [-330, -120], [-330, 120], [-1000, 120]].map(([a, b]) => tp0(o, a, b));
    const leher = `M${N.map((p) => f1(p[0]) + " " + f1(p[1])).join(" L")}Z`;
    const ujungLeher = tp0(o, -1000, 0);
    const TK = { x: ujungLeher[0] - 520 + (o.tangkiDX || 0), y: ujungLeher[1] - 40, w: 900, h: 700 };
    const tangki = `M${f1(TK.x)} ${f1(TK.y + 60)} Q${f1(TK.x)} ${f1(TK.y)} ${f1(TK.x + 60)} ${f1(TK.y)} L${f1(TK.x + TK.w - 60)} ${f1(TK.y)} Q${f1(TK.x + TK.w)} ${f1(TK.y)} ${f1(TK.x + TK.w)} ${f1(TK.y + 60)} L${f1(TK.x + TK.w)} ${f1(TK.y + TK.h - 60)} Q${f1(TK.x + TK.w)} ${f1(TK.y + TK.h)} ${f1(TK.x + TK.w - 60)} ${f1(TK.y + TK.h)} L${f1(TK.x + 60)} ${f1(TK.y + TK.h)} Q${f1(TK.x)} ${f1(TK.y + TK.h)} ${f1(TK.x)} ${f1(TK.y + TK.h - 60)}Z`;
    s += `<path d="${tangki}" fill="${C.MARUN3}" opacity=".9"/><path d="${leher}" fill="${C.MARUN3}" opacity=".9"/>`;
    const lv = o.isi ?? TK.y + TK.h - 120, idc = uid("bb");
    s += `<clipPath id="${idc}"><path d="${tangki}"/><path d="${leher}"/></clipPath><g clip-path="url(#${idc})">`;
    const gel = (k) => 7 * Math.sin(t * 5 + k) + (o.muncrat || 0) * 14 * Math.sin(t * 13 + k * 3);
    let gp = `M${f1(TK.x - 400)} ${f1(lv + gel(0))}`; for (let i = 1; i <= 14; i++) gp += ` L${f1(TK.x - 400 + i * 160)} ${f1(lv + gel(i))}`;
    s += `<path d="${gp} L${f1(TK.x + 1900)} ${f1(TK.y + TK.h + 400)} L${f1(TK.x - 400)} ${f1(TK.y + TK.h + 400)}Z" fill="${C.BBM}"/><path d="${gp}" fill="none" stroke="${C.BBM2}" stroke-width="14"/>`;
    if ((o.busa || 0) > 0.01) { const r = acak(31); for (let i = 0; i < 26; i++) { const bx = TK.x + 80 + r() * (TK.w + 300), rr = 14 + r() * 22, by = lv - rr * 0.4 + 6 * Math.sin(t * 6 + i); s += `<circle cx="${f1(bx)}" cy="${f1(by)}" r="${f1(rr * o.busa)}" fill="${C.KREM}" opacity=".9"/>`; } }
    s += `</g><path d="${tangki}" fill="none" stroke="${C.LOGAM2}" stroke-width="14"/><path d="${leher}" fill="none" stroke="${C.LOGAM2}" stroke-width="12"/>`;
    // --- aliran bensin dari ujung corong ke permukaan ---
    const tip = tp(o, -770, 0);
    if (alir > 0.01 && tip[1] < lv - 10) { const a = alir; s += `<path d="M${f1(tip[0])} ${f1(tip[1])} Q${f1(tip[0] - 60)} ${f1((tip[1] + lv) / 2)} ${f1(tip[0] - 80)} ${f1(lv)}" fill="none" stroke="${C.BBM}" stroke-width="${f1(40 * a)}" stroke-linecap="round"/>`;
      for (let i = 0; i < 4; i++) { const ph = (t * 2.4 + i / 4) % 1; const yy = lerp(tip[1], lv, ph); s += `<rect x="${f1(tip[0] - 70 * ph - 6)}" y="${f1(yy)}" width="12" height="40" rx="6" fill="${C.BBM2}" opacity="${f2(a * 0.9)}"/>`; } }
    // --- cipratan ke lubang (muncrat) ---
    const lub = tp(o, -700, 46);
    if ((o.muncrat || 0) > 0.01) { const m = o.muncrat, imp = [tip[0] - 80, lv];
      for (let i = 0; i < 9; i++) { const ph = (t * 1.6 + i / 9) % 1, tx = lerp(imp[0] + (i % 3 - 1) * 120, lub[0] + (i % 2 ? 30 : -50), (o.kena ?? 0.5) + (1 - (o.kena ?? 0.5)) * (i % 4 === 0 ? 1 : 0.4));
        const x = lerp(imp[0], tx, ph), y = lerp(imp[1], lub[1] + (i % 4 === 0 ? 0 : 120), ph) - 260 * Math.sin(Math.PI * ph) * (i % 4 === 0 ? 0.6 : 1);
        s += `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(12 + (i % 3) * 5)}" fill="${C.BBM2}" opacity="${f2(m * (1 - ph * 0.6))}"/>`; } }
    // --- nozel penampang (bingkai lokal) ---
    let b = "";
    // badan luar (logam krem) + benjolan ruang selaput (bawah) + kantong katup (atas)
    b += `<path d="M150 -110 L1150 -110 L1150 110 L660 110 L660 220 L460 220 L460 110 L150 110Z" fill="${C.LOGAM}"/><rect x="700" y="-200" width="130" height="100" rx="14" fill="${C.LOGAM}"/>`;
    b += `<path d="M160 -46 L-770 -36 L-770 46 L160 56Z" fill="${C.LOGAM}"/>`; // corong
    b += `<path d="M150 -110 L1150 -110" stroke="${C.LOGAM2}" stroke-width="10"/>`;
    // jalur utama (rongga) — menyempit di x 430..520
    const jalur = `M1150 -45 L560 -45 L520 -16 L430 -16 L390 -45 L160 -45 L160 -24 L-770 -22 L-770 20 L160 22 L160 45 L390 45 L430 16 L520 16 L560 45 L1150 45Z`;
    b += `<path d="${jalur}" fill="${C.MARUN3}"/>`;
    // isi bensin di jalur: hulu katup selalu; hilir mengikuti alir
    const idj = uid("jl");
    b += `<clipPath id="${idj}"><path d="${jalur}"/></clipPath><g clip-path="url(#${idj})"><rect x="800" y="-50" width="360" height="100" fill="${C.BBM}"/><rect x="-780" y="-50" width="1580" height="100" fill="${C.BBM}" opacity="${f2(0.25 + 0.75 * alir)}"/>`;
    for (let i = 0; i < 16; i++) { const ph = (t * (0.9 + 0.5 * alir) + i / 16) % 1, x = lerp(1150, -780, ph), sempit = x > 420 && x < 530; const len = sempit ? 120 : 60;
      b += `<rect x="${f1(x)}" y="${f1(-8 + (i % 3 - 1) * (sempit ? 6 : 18))}" width="${len}" height="10" rx="5" fill="${C.KREM}" opacity="${f2(alir * 0.75)}"/>`; }
    // gelembung udara yang ikut terbawa dari leher ke ujung
    if ((o.udara || 0) > 0.01) for (let i = 0; i < 8; i++) { const ph = (t * 1.1 + i / 8) % 1, x = lerp(470, -770, ph); b += `<circle cx="${f1(x)}" cy="${f1(-4 + 8 * Math.sin(i * 2 + t * 4))}" r="9" fill="${C.UDARA}" opacity="${f2(o.udara * alir * 0.9)}"/>`; }
    b += `</g>`;
    if ((o.sorotSempit || 0) > 0.01) b += `<path d="M380 -64 L440 -32 L510 -32 L570 -64 M380 64 L440 32 L510 32 L570 64" fill="none" stroke="${C.KUNING}" stroke-width="12" stroke-linecap="round" opacity="${f2(o.sorotSempit)}"/>`;
    // pipa kecil (lubang → leher) + cabang ke ruang selaput
    const tubeD = "M" + TUBE.map((p) => p.join(" ")).join(" L");
    const hisap = cl(o.hisap || 0), tut = cl(o.tutup || 0);
    b += `<path d="${tubeD}" fill="none" stroke="${C.LOGAM3}" stroke-width="16" stroke-linejoin="round"/><path d="${tubeD}" fill="none" stroke="${C.MARUN3}" stroke-width="8" stroke-linejoin="round"/>`;
    b += `<path d="M475 68 L560 68 L560 104" fill="none" stroke="${C.LOGAM3}" stroke-width="16"/><path d="M475 68 L560 68 L560 104" fill="none" stroke="${C.MARUN3}" stroke-width="8"/>`;
    if (hisap > 0.01) b += `<path d="${tubeD}" fill="none" stroke="${C.KUNING}" stroke-width="6" stroke-dasharray="14 18" stroke-dashoffset="${f1(t * 90)}" opacity="${f2(hisap)}"/>`;
    // gelembung udara di pipa (masuk dari lubang) — berhenti saat lubang tertutup
    const ud = cl(o.udara || 0);
    if (ud > 0.01) for (let i = 0; i < 7; i++) { const jal = (1 - tut); const ph = ((o.tUdara ?? t) * 0.45 + i / 7) % 1; const [x, y] = titikTube(ph * (0.15 + 0.85 * jal) + (1 - jal) * 0.02 * i);
      b += `<circle cx="${f1(x)}" cy="${f1(y)}" r="7" fill="${C.UDARA}" opacity="${f2(ud * (tut > 0.5 ? 0.4 : 1))}"/>`; }
    // lubang kecil di ujung (bawah corong) + sorot
    b += `<rect x="-712" y="34" width="24" height="16" fill="${tut > 0.5 ? C.BBM : C.MARUN3}"/>`;
    if ((o.sorot || 0) > 0.01) { const sr = o.sorot; b += `<circle cx="-700" cy="46" r="${f1(46 + 6 * Math.sin(t * 8))}" fill="none" stroke="${C.KUNING}" stroke-width="10" opacity="${f2(sr)}"/>`; }
    // ruang selaput (bawah) + selaput lentur
    b += `<rect x="480" y="104" width="160" height="100" rx="12" fill="${C.MARUN3}"/>`;
    const sy = 160 - 34 * sel;
    b += `<path d="M482 160 Q560 ${f1(sy * 2 - 160)} 638 160" fill="none" stroke="${C.ORANYE}" stroke-width="12" stroke-linecap="round"/>`;
    if ((o.sorotSelaput || 0) > 0.01) b += `<rect x="470" y="94" width="180" height="120" rx="18" fill="none" stroke="${C.KUNING}" stroke-width="8" opacity="${f2(o.sorotSelaput)}"/>`;
    // batang dari selaput ke kait
    b += `<path d="M560 ${f1(sy)} L560 ${f1(236 - 30 * sel)}" stroke="${C.LOGAM3}" stroke-width="12" stroke-linecap="round"/>`;
    // kait berengsel di (600,236): ujung kait menahan ujung kiri tuas; berputar lepas saat ditarik
    b += `<g transform="rotate(${f1(-55 * kait)} 600 236)"><path d="M560 ${f1(236)} L600 236 L600 290 L560 290" fill="none" stroke="${C.ORANYE}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/></g><circle cx="600" cy="236" r="9" fill="${C.GELAP}"/>`;
    // tuas (dipegang di kanan, x 1080): ujung kiri turun saat lepas
    const tl = 274 + 175 * tuas;
    b += `<path d="M560 ${f1(tl)} L1100 274" stroke="${C.KUNING}" stroke-width="30" stroke-linecap="round"/><path d="M570 ${f1(tl - 8)} L1090 266" stroke="${C.KUNING2}" stroke-width="8" stroke-linecap="round"/>`;
    // katup: cakram + batang + pegas di kantong atas
    const turun = 105 * katup, dy0 = -150 + turun;
    const lvTuas = lerp(tl, 274, (760 - 560) / 540);
    b += `<path d="M760 ${f1(dy0 + 90)} L760 ${f1(Math.max(dy0 + 90, Math.min(lvTuas - 12, dy0 + 90 + 322)))}" stroke="${C.LOGAM3}" stroke-width="14"/>`;
    b += `<rect x="716" y="${f1(dy0)}" width="88" height="90" rx="12" fill="${C.ORANYE2}"/><rect x="726" y="${f1(dy0 + 10)}" width="68" height="16" rx="6" fill="${C.ORANYE}"/>`;
    const pk = -190, pn = dy0; let zz = `M760 ${pk}`; for (let i = 1; i <= 8; i++) zz += ` L${i % 2 ? 736 : 784} ${f1(pk + (pn - pk) * i / 8)}`; zz += ` L760 ${f1(pn)}`;
    b += `<path d="${zz}" fill="none" stroke="${C.KUNING2}" stroke-width="9" stroke-linejoin="round"/>`;
    if ((o.sorotKatup || 0) > 0.01) b += `<rect x="690" y="-210" width="140" height="${f1(330)}" rx="18" fill="none" stroke="${C.KUNING}" stroke-width="8" opacity="${f2(o.sorotKatup)}"/>`;
    // inlet selang
    b += `<rect x="1150" y="-70" width="160" height="140" rx="20" fill="${C.KARET}"/>`;
    s += `<g transform="translate(${f1(nx)} ${f1(ny)}) rotate(${f1(rot)})">${b}</g>`;
    return s;
  }
  // ---------- close-up lubang berwajah (tampak luar corong, horizontal) ----------
  function lubangWajah(x, y, s, t, o = {}) {
    const naik = cl(o.naik || 0), tahan = cl(o.tahan || 0), pg = cl(o.pingsan || 0), cp = cl(o.ciprat || 0);
    let b = `<rect x="-560" y="-120" width="1120" height="240" rx="40" fill="${C.LOGAM}"/><rect x="-560" y="-120" width="1120" height="70" rx="30" fill="#FFF6E6" opacity=".7"/><ellipse cx="-560" cy="0" rx="50" ry="120" fill="${C.LOGAM2}"/><ellipse cx="-560" cy="0" rx="26" ry="84" fill="${C.MARUN3}"/>`;
    // mata
    const ex = [-90, 90];
    for (const e of ex) {
      if (pg > 0.5) { b += `<path d="M${e - 30} -40 l60 0 M${e} -70 l0 60" stroke="${C.GELAP}" stroke-width="12" stroke-linecap="round" transform="rotate(${f1(45 + t * 200)} ${e} -40)"/>`; }
      else if (tahan > 0.5) b += `<path d="M${e - 34} -40 Q${e} -64 ${e + 34} -40" fill="none" stroke="${C.GELAP}" stroke-width="12" stroke-linecap="round"/>`;
      else b += `<ellipse cx="${e}" cy="-40" rx="22" ry="30" fill="${C.GELAP}"/><circle cx="${e + 7}" cy="-50" r="8" fill="#FFF"/>`;
    }
    // mulut = lubang kecil
    if (tahan > 0.5) b += `<circle cx="-150" cy="30" r="${f1(36 * tahan)}" fill="#FF8A8A" opacity=".55"/><circle cx="150" cy="30" r="${f1(36 * tahan)}" fill="#FF8A8A" opacity=".55"/><path d="M-34 40 L34 40" stroke="${C.GELAP}" stroke-width="12" stroke-linecap="round"/>`;
    else b += `<ellipse cx="0" cy="40" rx="${f1(pg > 0.5 ? 30 : 26)}" ry="${f1(pg > 0.5 ? 18 : 26)}" fill="${C.MARUN3}"/>`;
    if ((o.sorot || 0) > 0.01) b += `<circle cx="0" cy="40" r="${f1(60 + 6 * Math.sin(t * 8))}" fill="none" stroke="${C.KUNING}" stroke-width="10" opacity="${f2(o.sorot)}"/>`;
    // permukaan bensin naik dari bawah
    if (naik > 0.01) { const ly = lerp(260, -150, naik); let p = `M-900 ${f1(ly)}`; for (let i = 1; i <= 12; i++) p += ` L${-900 + i * 150} ${f1(ly + 12 * Math.sin(t * 5 + i))}`;
      b += `<path d="${p} L900 400 L-900 400Z" fill="${C.BBM}" opacity=".8"/><path d="${p}" fill="none" stroke="${C.BBM2}" stroke-width="12"/>`;
      if (tahan > 0.3) for (let i = 0; i < 4; i++) { const ph = (t * 1.3 + i / 4) % 1; b += `<circle cx="${f1(-20 + 40 * Math.sin(i * 3 + t * 3))}" cy="${f1(lerp(60, ly - 120, ph))}" r="${f1(10 + i * 4)}" fill="none" stroke="${C.KREM}" stroke-width="6" opacity="${f2(1 - ph)}"/>`; } }
    if (cp > 0.01) for (let i = 0; i < 7; i++) { const ph = cl(cp * 1.4 - i * 0.05), a = (-150 + i * 22) * Math.PI / 180; b += `<circle cx="${f1(Math.cos(a) * 200 * ph)}" cy="${f1(40 + 160 * (1 - ph) + Math.sin(a) * 60 * ph)}" r="${f1(20 - i)}" fill="${C.BBM2}" opacity="${f2(1 - halus(cp))}"/>`; }
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">${b}</g>`;
  }
  // ---------- gelembung khayalan chip ----------
  function chipGambar(k) { return `<rect x="-60" y="-60" width="120" height="120" rx="14" fill="#5A2A30"/><rect x="-36" y="-36" width="72" height="72" rx="8" fill="${C.KUNING}"/>${[-40, -14, 14, 40].map((v) => `<rect x="-84" y="${v - 5}" width="24" height="10" fill="${C.LOGAM2}"/><rect x="60" y="${v - 5}" width="24" height="10" fill="${C.LOGAM2}"/>`).join("")}<circle cx="0" cy="0" r="14" fill="#7A2A2A"/><circle cx="0" cy="0" r="14" fill="#FF5A4A" opacity="${f2(cl(k))}"/>`; }
  function pikiranChip(x, y, s, t, o = {}) {
    const a = cl(o.a ?? 1), le = cl(o.letus || 0); if (a <= 0.01 || le >= 1) return "";
    const sk = le > 0 ? 1 + le * 0.5 : 1, op = a * (1 - halus(le));
    let b = `<circle cx="-150" cy="200" r="20" fill="${C.KREM}"/><circle cx="-100" cy="140" r="32" fill="${C.KREM}"/><ellipse cx="0" cy="0" rx="230" ry="160" fill="${C.KREM}"/>`;
    b += `<path d="M-160 40 Q-80 -60 0 20 T 160 -10" fill="none" stroke="${C.MERAH}" stroke-width="10" stroke-linecap="round"/>` + `<g transform="translate(30 -10)">${chipGambar(0.5 + 0.5 * Math.sin(t * 7))}</g>`;
    if (le > 0.01) for (let i = 0; i < 8; i++) { const an = (i / 8) * Math.PI * 2; b += `<path d="M${f1(Math.cos(an) * 200)} ${f1(Math.sin(an) * 150)} l${f1(Math.cos(an) * 80 * le)} ${f1(Math.sin(an) * 60 * le)}" stroke="${C.KUNING}" stroke-width="12" stroke-linecap="round"/>`; }
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f2(s * sk)})" opacity="${f2(op)}">${b}</g>`;
  }
  function chipJatuh(x, y, s, k) {
    if (k <= 0.001 || k >= 1) return "";
    const jatuh = 700 * k * k, putus = halus(lin(k, 0.45, 0.7)), a = 1 - halus(lin(k, 0.8, 1));
    return `<g transform="translate(${f1(x)} ${f1(y + jatuh)}) scale(${s}) rotate(${f1(40 * k)})" opacity="${f2(a)}"><g transform="translate(${f1(-90 * putus)} 0) rotate(${f1(-30 * putus)})">${chipGambar(0)}<path d="M84 0 Q140 40 ${f1(200 - 60 * putus)} 10" fill="none" stroke="${C.MERAH}" stroke-width="12" stroke-linecap="round"/></g>
      <path d="M${f1(240 + 40 * putus)} ${f1(10 + 30 * putus)} Q300 -40 380 0" fill="none" stroke="${C.MERAH}" stroke-width="12" stroke-linecap="round"/></g>`;
  }
  // ---------- teras malam + meteran prabayar generik ----------
  function terasMalam(t, o = {}) {
    const ny = cl(o.nyala || 0);
    let s = `<rect x="-1200" y="-2400" width="3600" height="2400" fill="#1F2740"/>`;
    for (let i = 0; i < 40; i++) s += `<circle cx="${-1100 + ((i * 137) % 3400)}" cy="${-2300 + ((i * 251) % 1400)}" r="${3 + (i % 3)}" fill="${C.KREM}" opacity="${f2(0.4 + 0.4 * Math.sin(t * 2 + i))}"/>`;
    s += `<rect x="-600" y="-1500" width="2200" height="1500" fill="#8A6E64"/><rect x="-600" y="-1500" width="2200" height="1500" fill="#E9C9A0" opacity="${f2(ny)}"/>`;
    s += `<rect x="-700" y="-1580" width="2400" height="100" fill="${C.MERAH2}"/><rect x="-40" y="-1180" width="360" height="1180" rx="10" fill="#7A4A3A"/>`;
    s += `<rect x="560" y="-1100" width="420" height="380" rx="10" fill="#3A3550"/><rect x="560" y="-1100" width="420" height="380" rx="10" fill="${C.KUNING2}" opacity="${f2(ny)}"/><rect x="764" y="-1100" width="12" height="380" fill="#7A4A3A"/>`;
    s += `<circle cx="140" cy="-1380" r="${f1(260)}" fill="#FFE38A" opacity="${f2(0.35 * ny)}"/><rect x="128" y="-1480" width="24" height="60" fill="#5A4A4A"/><circle cx="140" cy="-1400" r="34" fill="#8A8070"/><circle cx="140" cy="-1400" r="34" fill="#FFF1C9" opacity="${f2(ny)}"/>`;
    s += `<rect x="-1200" y="0" width="3600" height="1400" fill="#5A4A44"/><rect x="-1200" y="0" width="3600" height="30" fill="#6E5A50"/>`;
    return s;
  }
  function meteran(x, y, s, t, o = {}) {
    const ketik = o.ketik || 0, ny = cl(o.nyala || 0);
    let b = `<rect x="-170" y="-260" width="340" height="520" rx="30" fill="${C.KREM2}"/><rect x="-130" y="-220" width="260" height="110" rx="12" fill="#3A3A40"/>`;
    for (let i = 0; i < 6; i++) b += `<rect x="${-110 + i * 38}" y="-170" width="26" height="10" rx="4" fill="${ny > 0.5 ? "#FFE38A" : "#9A9AA0"}"/>`;
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const idx = r * 3 + c, ditekan = Math.floor(ketik) % 12 === idx && ketik > 0 ? 1 : 0;
      b += `<rect x="${-105 + c * 75}" y="${-70 + r * 75 + ditekan * 6}" width="60" height="58" rx="12" fill="${ditekan ? C.ORANYE : C.KREM3}"/>`; }
    b += `<circle cx="120" cy="-240" r="12" fill="${ny > 0.5 ? "#FF8A3D" : "#7A2A2A"}"/>`;
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">${b}</g>`;
  }

  root.POM = { C, langit, latarKota, kanopi, pulau, pompa, pangkal, selang, nozel, titikNozel, skuter, mulut, penampang, tp, titikTube, lubangWajah, pikiranChip, chipJatuh, terasMalam, meteran };
  Object.assign(A, { pomPompa: pompa, pomNozel: nozel, pomSkuter: skuter, pomPenampangNozel: penampang });
})(typeof window !== "undefined" ? window : globalThis);
