/* ===== SET TELEPON — TERAS SORE KOBALT, PENAMPANG PIPI + HP, KONTER HP PINGGIR JALAN, GERBANG TOL SENJA
 * (Kiki, 29 Nov 2026, video T-07 "layar HP mati pas nelpon")
 * Muat SETELAH tebe-rig.js. Gaya datar tanpa garis hitam di set; palet BIRU KOBALT + aksen ORANYE senja
 * (beda dari B4-01 kedutan ungu-magenta & B3-11 cicak tosca-fuchsia). Fungsi murni (fungsi waktu kontinu t) → string SVG.
 * Tanpa tulisan/angka/logo/merek di dalam gambar. HP & kartu generik.
 *  TEL.C                                   palet
 *  titikTebe(px,py,cx,cy,w)                titik rig (400x520) → dunia
 *  tebeSVG(p,cx,cy,w,o)                    Tebe sebagai <svg> bersarang; o.hp {x,y,h,fw,rot,nyala,prot,kilau,tekan,ui} = HP di tangan kanan-layar
 *                                          (digambar di koordinat badan rig + tangan digambar ulang di atas HP), o.panas 0..1 (pipi memerah),
 *                                          o.tanya 0..1 (tanda ? melayang), o.hati 0..1, o.tutupTelinga 0..1 (tangan menangkup telinga kiri-layar)
 *  hpPose(k, jarak)                        k 0 = HP menempel pipi (miring, layar ke pipi) … 1 = HP di depan dada menghadap kamera; jarak 0..1 menjauh dari pipi
 *                                          → {x,y,h,fw,rot,tangan:[x,y]}
 *  hpRig(o)                                HP 3/4 di koordinat rig (dipakai tebeSVG) · hpDepan(x,y,s,rot,o) HP menghadap kamera di dunia
 *  teras(t,o)                              dunia teras rumah sore (x −300..2600): dinding kobalt, jendela oranye, pintu, kursi plastik, pot, langit senja
 *  termometer(x,y,s,t,a) · api(x,y,s,t,a) · silang(x,y,s,k,warna) · hati(x,y,s,a) · tanyaIkon(x,y,s,a)
 *  penampang(t,o)                          layar 1080x1920: kepala Tebe close-up + HP tembus pandang (sisi) + sensor jarak (pemancar & penerima),
 *                                          berkas inframerah tipis samar + pantulan; o.d 0..1 jarak, o.nyala, o.berkas, o.hantu, o.sorot, o.sensor,
 *                                          o.meter, o.mati, o.badge, o.prot, o.kotor, o.kacau, o.p (pose Tebe), o.ping
 *  konter(t,o)                             dunia konter aksesori HP pinggir jalan malam (tenda oranye-krem, papan casing warna-warni, etalase kaca,
 *                                          3 HP generik beda bentuk di dudukan), o.gelombang 0..1 (gelombang suara dari HP tengah), o.pantulSuara
 *  gerbangTol(t,o)                         dunia gerbang tol kartun senja: kanopi, gardu, palang (o.palang 0..1 naik)
 *  pembacaKartu(x,y,tp,t)                  tiang pembaca kartu generik di latar depan (tp 0..1 menyala) · mobilAtap(t,{x}) sebelum Tebe
 *  mobilDepan(t,o) · kartu(x,y,s,rot,o)    bodi mobil di depan Tebe · kartu tipis generik tanpa logo (o.balik −1..1, o.terawang)
 *  scratch(x,y,s,a) · ikonBerkas(x,y,s,a) · gelombang(x,y,t,k,o)
 *  efekKata(teks,x,y,s,k,warna,rot)        kata efek komik bergaya stiker (HTML)
 */
(function (root) {
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const lerp = (a, b, k) => a + (b - a) * k;
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  let _n = 0; const uid = (p) => `${p}T${++_n}`;
  const C = {
    KOB1: "#3A72E0", KOB2: "#2A5CC4", KOB3: "#1E47A0", KOB4: "#16367E", KOB5: "#0E2559", KOB6: "#09183E",
    LANGIT1: "#2B57B8", LANGIT2: "#F49A52",
    OR: "#FF8A2B", OR2: "#FFB061", OR3: "#FFD6A6", OR4: "#E2651B", KREM: "#FFF2DE",
    TEAL: "#2FD3C2", TEAL2: "#1A9E92", IR: "#FFC6B4", IR2: "#FF9E86",
    LAYAR: "#E4F6FF", LAYAR2: "#A9DDFF", GLOW: "#A6E8FF", GELAP: "#0B1430",
    HIJAU: "#3FCB7A", MERAH: "#F0443A", KUNING: "#FFC93C", PINK: "#FF8FB8",
    KULIT: "#F4C9A1", KULIT2: "#E3AE82", GARIS: "#1E1E1E", PUTIH: "#FFFFFF",
    DAUN: "#3E9E6A", DAUN2: "#2E7F55", POT: "#C8643A",
  };

  function titikTebe(px, py, cx, cy, w) { return [cx - w / 2 + px * w / 400, cy - w * 0.65 + py * w / 400]; }

  // ---------- HP 3/4 di koordinat rig ----------
  function hpPose(k, jarak = 0) {
    k = cl(k); const j = cl(jarak);
    const x = lerp(304, 268, k) + 70 * j * (1 - k), y = lerp(236, 300, k) + 6 * j * (1 - k);
    return { x, y, h: lerp(196, 150, k), fw: lerp(26 + 22 * j, 84, k), rot: lerp(-5 + 6 * j, 0, k), tangan: [x + lerp(8, 0, k), y + lerp(62, 44, k)] };
  }
  function layarUI(w, h, o) { // UI panggilan kartun tanpa huruf
    const n = cl(o.nyala ?? 1);
    let s = `<rect x="${f1(-w / 2)}" y="${f1(-h / 2)}" width="${f1(w)}" height="${f1(h)}" rx="${f1(w * .16)}" fill="${C.GELAP}"/>`
      + `<path d="M${f1(-w * .3)} ${f1(-h * .36)} l${f1(w * .22)} ${f1(-h * .06)}" stroke="#2A3A66" stroke-width="${f1(w * .05)}" stroke-linecap="round"/>`;
    if (n > 0.001) {
      const id = uid("ly");
      s += `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.LAYAR}"/><stop offset="1" stop-color="${C.LAYAR2}"/></linearGradient></defs>`
        + `<g opacity="${n.toFixed(3)}"><rect x="${f1(-w / 2)}" y="${f1(-h / 2)}" width="${f1(w)}" height="${f1(h)}" rx="${f1(w * .16)}" fill="url(#${id})"/>`;
      if (o.ui !== 0) s += `<circle cx="0" cy="${f1(-h * .22)}" r="${f1(w * .2)}" fill="${C.OR2}"/><circle cx="0" cy="${f1(-h * .26)}" r="${f1(w * .08)}" fill="${C.KREM}"/>`
        + `<path d="M${f1(-w * .13)} ${f1(-h * .12)} q${f1(w * .13)} ${f1(-h * .1)} ${f1(w * .26)} 0" fill="${C.KREM}"/>`
        + `<rect x="${f1(-w * .28)} " y="${f1(h * .02)}" width="${f1(w * .56)}" height="${f1(h * .035)}" rx="${f1(h * .017)}" fill="#7FB6E6"/>`
        + `<circle cx="0" cy="${f1(h * .34)}" r="${f1(w * .14 * (1 + .25 * (o.tekan || 0)))}" fill="${C.MERAH}"/>`
        + `<rect x="${f1(-w * .08)}" y="${f1(h * .34 - w * .025)}" width="${f1(w * .16)}" height="${f1(w * .05)}" rx="${f1(w * .025)}" fill="${C.PUTIH}"/>`;
      s += `</g>`;
    }
    return s;
  }
  function hpRig(o) {
    const k = cl((o.fw - 26) / 58), W = 84, H = o.h, sx = o.fw / W, tebal = 10 + 6 * (1 - k);
    let s = `<g transform="translate(${f1(o.x)} ${f1(o.y)}) rotate(${f1(o.rot || 0)})">`;
    // sisi (tebal) di kanan saat HP miring
    s += `<rect x="${f1(o.fw / 2 - 6)}" y="${f1(-H / 2 + 4)}" width="${f1(tebal + 6)}" height="${f1(H - 8)}" rx="${f1(tebal)}" fill="#2B3352"/>`;
    s += `<g transform="scale(${sx.toFixed(4)} 1)"><rect x="${-W / 2}" y="${f1(-H / 2)}" width="${W}" height="${f1(H)}" rx="16" fill="#343D60"/>`;
    s += `<g transform="translate(0 2)">${layarUI(W - 10, H - 22, o)}</g>`;
    s += `<rect x="-14" y="${f1(-H / 2 + 4)}" width="28" height="4" rx="2" fill="#141A30"/><circle cx="22" cy="${f1(-H / 2 + 6)}" r="2.6" fill="#141A30"/>`;
    if ((o.prot || 0) > 0.001) {
      const kk = cl(o.kilau || 0), id = uid("kl");
      s += `<g opacity="${cl(o.prot).toFixed(3)}"><rect x="${-W / 2 - 3}" y="${f1(-H / 2 - 3)}" width="${W + 6}" height="${f1(H + 6)}" rx="18" fill="#CFF6FF" opacity=".18"/>`
        + `<rect x="${-W / 2 - 3}" y="${f1(-H / 2 - 3)}" width="${W + 6}" height="${f1(H + 6)}" rx="18" fill="none" stroke="#E8FCFF" stroke-width="3" opacity=".7"/>`
        + `<defs><clipPath id="${id}"><rect x="${-W / 2}" y="${f1(-H / 2)}" width="${W}" height="${f1(H)}" rx="16"/></clipPath></defs>`
        + (kk > 0 && kk < 1 ? `<g clip-path="url(#${id})"><path d="M${f1(-W + kk * W * 2.4)} ${f1(-H / 2)} l26 0 l-60 ${f1(H)} l-26 0 Z" fill="#FFFFFF" opacity=".75"/></g>` : "") + `</g>`;
    }
    s += `</g></g>`;
    return s;
  }
  function tanganDiAtas(x, y, r = 17) {
    return `<g><circle cx="${f1(x)}" cy="${f1(y)}" r="${r}" fill="${C.KULIT}" stroke="${C.GARIS}" stroke-width="6"/>`
      + `<path d="M${f1(x - 12)} ${f1(y - 8)} q12 -7 24 0 M${f1(x - 12)} ${f1(y + 2)} q12 -6 24 0" fill="none" stroke="${C.KULIT2}" stroke-width="4" stroke-linecap="round"/></g>`;
  }
  function tambahan(p, o) {
    let g = "";
    if ((o.panas || 0) > 0.001) {
      const a = cl(o.panas);
      g += `<ellipse cx="124" cy="226" rx="${f1(24 + 6 * a)}" ry="16" fill="#FF5A4A" opacity="${(.45 * a).toFixed(3)}"/><ellipse cx="276" cy="226" rx="${f1(24 + 6 * a)}" ry="16" fill="#FF5A4A" opacity="${(.45 * a).toFixed(3)}"/>`;
    }
    if (o.hp) {
      const h = o.hp, n = cl(h.nyala ?? 1), pipiK = 1 - cl((h.fw - 26) / 58);
      if (n > 0.001 && pipiK > 0.05) { // cahaya layar menyinari pipi
        const id = uid("gw");
        g += `<defs><radialGradient id="${id}"><stop offset="0" stop-color="${C.GLOW}" stop-opacity=".85"/><stop offset="1" stop-color="${C.GLOW}" stop-opacity="0"/></radialGradient></defs>`
          + `<ellipse cx="${f1(h.x - 30)}" cy="${f1(h.y)}" rx="${f1(60 + 30 * (1 - pipiK))}" ry="96" fill="url(#${id})" opacity="${(.75 * n * pipiK).toFixed(3)}"/>`;
      }
      g += hpRig(h);
      if (o.hp.tangan !== 0) g += tanganDiAtas(p.tanganN[0], p.tanganN[1]);
    }
    if ((o.tutupTelinga || 0) > 0.001) { // tangan kiri-layar menangkup telinga
      const a = cl(o.tutupTelinga);
      g += `<g opacity="${a.toFixed(3)}"><path d="M72 170 q-26 34 0 70" fill="none" stroke="${C.GARIS}" stroke-width="30" stroke-linecap="round"/><path d="M72 170 q-26 34 0 70" fill="none" stroke="${C.KULIT}" stroke-width="18" stroke-linecap="round"/></g>`;
    }
    return g;
  }
  function tebeSVG(p, cx, cy, w, o = {}) {
    let s = root.tebeRigSVG(p);
    if (o.tanpaBayang !== false) s = s.replace(/<ellipse cx="200" cy="502"[^>]*\/>/, "");
    const tb = tambahan(p, o);
    if (tb) { const i = s.lastIndexOf(" </g>\n</g></svg>"); if (i > 0) s = s.slice(0, i) + tb + s.slice(i); }
    let atas = "";
    if ((o.tanya || 0) > 0.001) atas += tanyaIkon(330, 40, 1, o.tanya);
    if ((o.hati || 0) > 0.001) atas += hati(300 + 6 * Math.sin((o.t || 0) * 3), 30 - 14 * cl(o.hati), 1, o.hati);
    if (atas) s = s.replace(/<\/svg>$/, atas + "</svg>");
    const h = w * 1.3, x = cx - w / 2, y = cy - h / 2;
    s = s.replace(/<svg [^>]*>/, `<svg x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" viewBox="0 0 400 520" overflow="visible">`);
    if (o.cermin) s = `<g transform="translate(${f1(2 * cx)} 0) scale(-1 1)">${s}</g>`;
    return s;
  }

  // ---------- ikon kecil ----------
  function tanyaIkon(x, y, s, a) {
    if (a <= 0.001) return "";
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${(s * (0.6 + 0.4 * halus(a))).toFixed(3)})" opacity="${cl(a).toFixed(3)}"><path d="M-22 -26 C-24 -62 34 -64 32 -28 C31 -8 4 -12 2 10" fill="none" stroke="${C.OR}" stroke-width="18" stroke-linecap="round"/><circle cx="2" cy="34" r="10" fill="${C.OR}"/></g>`;
  }
  function hati(x, y, s, a) {
    if (a <= 0.001) return "";
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${(s * (0.6 + 0.4 * halus(a))).toFixed(3)})" opacity="${cl(a).toFixed(3)}"><path d="M0 16 C-34 -6 -26 -36 -8 -34 C-2 -34 0 -28 0 -24 C0 -28 2 -34 8 -34 C26 -36 34 -6 0 16 Z" fill="${C.PINK}"/></g>`;
  }
  function silang(x, y, s, k, warna = C.OR) {
    if (k <= 0.001) return "";
    const a = halus(cl(k * 2)), b = halus(cl(k * 2 - 1)), L = 120 * s;
    return `<g stroke="${warna}" stroke-width="${f1(34 * s)}" stroke-linecap="round"><path d="M${f1(x - L)} ${f1(y - L)} L${f1(x - L + 2 * L * a)} ${f1(y - L + 2 * L * a)}"/>${b > 0 ? `<path d="M${f1(x + L)} ${f1(y - L)} L${f1(x + L - 2 * L * b)} ${f1(y - L + 2 * L * b)}"/>` : ""}</g>`;
  }
  function termometer(x, y, s, t, a = 1) {
    if (a <= 0.001) return "";
    const naik = 0.55 + 0.25 * Math.sin(t * 2.4);
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s}) rotate(${f1(8 * Math.sin(t * 1.7))})" opacity="${cl(a).toFixed(3)}">
<rect x="-26" y="-150" width="52" height="210" rx="26" fill="${C.KREM}"/><circle cx="0" cy="80" r="44" fill="${C.KREM}"/>
<rect x="-11" y="${f1(40 - 170 * naik)}" width="22" height="${f1(170 * naik + 20)}" rx="11" fill="${C.MERAH}"/><circle cx="0" cy="80" r="30" fill="${C.MERAH}"/>
<path d="M14 -120 l18 0 M14 -90 l12 0 M14 -60 l18 0 M14 -30 l12 0" stroke="#C9B9A6" stroke-width="6" stroke-linecap="round"/></g>`;
  }
  function api(x, y, s, t, a = 1) {
    if (a <= 0.001) return "";
    const g = Math.sin(t * 9) * 0.08;
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${(s * (1 + g)).toFixed(3)} ${(s * (1 - g)).toFixed(3)})" opacity="${cl(a).toFixed(3)}">
<path d="M0 -70 C34 -34 44 -4 30 24 C20 44 -20 44 -30 24 C-40 2 -26 -20 -10 -30 C-12 -10 0 0 6 -8 C12 -24 6 -46 0 -70 Z" fill="${C.OR}"/>
<path d="M0 -20 C14 -4 18 10 10 22 C4 30 -8 30 -12 22 C-16 12 -8 2 0 -20 Z" fill="${C.KUNING}"/></g>`;
  }
  function scratch(x, y, s, a) {
    if (a <= 0.001) return "";
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})" opacity="${cl(a).toFixed(3)}" stroke="${C.KREM}" stroke-width="10" stroke-linecap="round"><path d="M-40 30 L10 -30"/><path d="M-14 40 L36 -18"/><path d="M12 44 L44 6"/></g>`;
  }
  function ikonBerkas(x, y, s, a) {
    if (a <= 0.001) return "";
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})" opacity="${cl(a).toFixed(3)}"><circle r="62" fill="${C.KOB6}" opacity=".85"/>
<path d="M-36 10 L30 -22" stroke="${C.IR}" stroke-width="12" stroke-linecap="round"/><path d="M30 -22 L-2 26" stroke="${C.IR}" stroke-width="8" stroke-linecap="round" stroke-dasharray="6 10"/><circle cx="-36" cy="10" r="10" fill="${C.IR2}"/></g>`;
  }
  function gelombang(x, y, t, k, o = {}) { // cincin suara (bukan berkas cahaya) — arah o.arah (rad), o.sebar
    if (k <= 0.001) return "";
    let s = ""; const per = o.per || 0.9, n = 4, ar = o.arah ?? 0, sb = o.sebar ?? 0.9, maks = o.maks || 300;
    for (let i = 0; i < n; i++) {
      const u = (((t / per) + i / n) % 1 + 1) % 1, r = 20 + u * maks, a = k * (1 - u) * 0.9;
      const x0 = x + r * Math.cos(ar - sb), y0 = y + r * Math.sin(ar - sb), x1 = x + r * Math.cos(ar + sb), y1 = y + r * Math.sin(ar + sb);
      s += `<path d="M${f1(x0)} ${f1(y0)} A${f1(r)} ${f1(r)} 0 0 1 ${f1(x1)} ${f1(y1)}" fill="none" stroke="${o.warna || C.TEAL}" stroke-width="${f1(o.tebal || 9)}" stroke-linecap="round" opacity="${a.toFixed(3)}"/>`;
    }
    return s;
  }

  // ---------- dunia 1: teras rumah sore ----------
  function teras(t, o = {}) {
    const id = uid("tr");
    let s = `<defs><linearGradient id="${id}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.LANGIT1}"/><stop offset=".62" stop-color="#7A7FC8"/><stop offset="1" stop-color="${C.LANGIT2}"/></linearGradient>
<radialGradient id="${id}s"><stop offset="0" stop-color="#FFE3B0" stop-opacity=".9"/><stop offset="1" stop-color="#FFE3B0" stop-opacity="0"/></radialGradient>
<radialGradient id="${id}j"><stop offset="0" stop-color="#FFD08A"/><stop offset="1" stop-color="${C.OR4}"/></radialGradient></defs>`;
    // langit + matahari + atap rumah tetangga (kanan, terbuka)
    s += `<rect x="-400" y="0" width="3200" height="1600" fill="url(#${id}l)"/>`;
    s += `<circle cx="2050" cy="1040" r="340" fill="url(#${id}s)"/><circle cx="2050" cy="1040" r="96" fill="#FFD9A0"/>`;
    s += `<path d="M1500 1150 L1640 1060 L1780 1150 Z M1760 1170 L1940 1050 L2120 1170 Z M2100 1150 L2260 1070 L2420 1150 Z" fill="#3A3F8E" opacity=".85"/>`
      + `<rect x="1500" y="1150" width="1100" height="260" fill="#33407F"/>`;
    for (let i = 0; i < 5; i++) s += `<rect x="${1560 + i * 200}" y="1200" width="60" height="70" fill="#FFC27A" opacity="${(.55 + .35 * Math.sin(t * 1.3 + i * 1.7) ** 2).toFixed(3)}"/>`;
    // dinding rumah (kobalt) + panel
    s += `<rect x="-400" y="150" width="1900" height="1400" fill="${C.KOB2}"/>`;
    for (let i = 0; i < 10; i++) s += `<rect x="${-380 + i * 190}" y="250" width="8" height="980" fill="${C.KOB3}" opacity=".35"/>`;
    s += `<rect x="-400" y="1200" width="1900" height="350" fill="${C.KOB3}"/><rect x="-400" y="1196" width="1900" height="14" fill="${C.KOB1}" opacity=".7"/>`;
    // pintu
    s += `<rect x="40" y="470" width="330" height="1080" rx="10" fill="${C.KOB4}"/><rect x="70" y="510" width="270" height="420" rx="8" fill="${C.KOB5}" opacity=".5"/>
<rect x="70" y="960" width="270" height="540" rx="8" fill="${C.KOB5}" opacity=".35"/><circle cx="320" cy="1010" r="16" fill="${C.OR2}"/>`;
    // jendela menyala oranye
    s += `<rect x="830" y="520" width="420" height="380" rx="14" fill="${C.KOB5}"/><rect x="852" y="542" width="376" height="336" rx="8" fill="url(#${id}j)"/>
<rect x="1032" y="542" width="16" height="336" fill="${C.KOB4}"/><rect x="852" y="702" width="376" height="16" fill="${C.KOB4}"/>
<path d="M852 542 L940 542 L852 640 Z" fill="#FFF0D0" opacity=".35"/>`;
    // sinar senja miring dari kanan
    for (let i = 0; i < 4; i++) { const x0 = 1500 - i * 380 + 30 * Math.sin(t * 0.4 + i);
      s += `<path d="M${f1(x0)} 150 L${f1(x0 + 140)} 150 L${f1(x0 - 360)} 1550 L${f1(x0 - 560)} 1550 Z" fill="${C.OR2}" opacity="${(.07 + .02 * Math.sin(t * .8 + i)).toFixed(3)}"/>`; }
    // tiang teras + atap teritis
    s += `<rect x="1480" y="150" width="70" height="1400" fill="${C.KREM}" opacity=".92"/><rect x="1470" y="1500" width="90" height="60" fill="#E7D7BE"/>`;
    s += `<rect x="-400" y="70" width="3200" height="110" fill="${C.KOB6}"/>`;
    for (let i = 0; i < 34; i++) s += `<path d="M${-400 + i * 96} 180 q48 46 96 0" fill="${C.KOB5}"/>`;
    // lampu teras gantung
    const ay = Math.sin(t * 1.1) * 3;
    s += `<rect x="636" y="180" width="6" height="${f1(150 + ay)}" fill="${C.KOB6}"/><path d="M600 ${f1(330 + ay)} L678 ${f1(330 + ay)} L660 ${f1(370 + ay)} L618 ${f1(370 + ay)} Z" fill="${C.KOB6}"/>
<circle cx="639" cy="${f1(384 + ay)}" r="20" fill="#FFE2A8"/><circle cx="639" cy="${f1(384 + ay)}" r="70" fill="#FFE2A8" opacity=".18"/>`;
    // pagar rendah kanan
    s += `<rect x="1550" y="1300" width="1100" height="250" fill="${C.KOB3}"/><rect x="1550" y="1290" width="1100" height="24" fill="${C.KOB1}"/>`;
    for (let i = 0; i < 9; i++) s += `<rect x="${1590 + i * 120}" y="1330" width="50" height="190" rx="10" fill="${C.KOB4}"/>`;
    // lantai keramik
    s += `<rect x="-400" y="1550" width="3200" height="700" fill="#4F72C4"/>`;
    for (let i = 0; i < 20; i++) s += `<path d="M${-400 + i * 180} 1550 L${f1(-700 + i * 260)} 2250" stroke="#4466B6" stroke-width="6"/>`;
    for (let j = 0; j < 4; j++) s += `<rect x="-400" y="${1620 + j * 110 + j * j * 20}" width="3200" height="6" fill="#4466B6"/>`;
    s += `<rect x="-400" y="1550" width="3200" height="12" fill="${C.KOB5}" opacity=".35"/>`;
    // kursi plastik oranye
    if (o.kursi !== 0) s += `<g transform="translate(1240 1560)"><ellipse cx="0" cy="6" rx="190" ry="22" fill="${C.KOB6}" opacity=".25"/>
<path d="M-140 -420 Q0 -470 140 -420 L120 -220 L-120 -220 Z" fill="${C.OR4}"/><path d="M-110 -390 Q0 -425 110 -390 L100 -260 L-100 -260 Z" fill="${C.OR}" opacity=".6"/>
<path d="M-170 -230 L170 -230 L150 -180 L-150 -180 Z" fill="${C.OR}"/><path d="M-150 -180 L-170 0 L-130 0 L-110 -180 Z M150 -180 L170 0 L130 0 L110 -180 Z" fill="${C.OR4}"/>
<path d="M-90 -180 L-80 -40 L-60 -40 L-60 -180 Z M90 -180 L80 -40 L60 -40 L60 -180 Z" fill="${C.OR4}" opacity=".7"/></g>`;
    // pot tanaman
    const gy = Math.sin(t * 1.5) * 4;
    s += `<g transform="translate(1660 1560)"><ellipse cx="0" cy="4" rx="120" ry="18" fill="${C.KOB6}" opacity=".25"/><path d="M-90 -170 L90 -170 L70 0 L-70 0 Z" fill="${C.POT}"/><rect x="-100" y="-190" width="200" height="34" rx="10" fill="#D9774C"/>
<g transform="rotate(${f1(gy * .4)} 0 -190)"><path d="M0 -190 C-120 -260 -170 -380 -150 -470 C-60 -400 -20 -300 0 -190 Z" fill="${C.DAUN}"/><path d="M0 -190 C110 -270 150 -390 120 -470 C40 -390 10 -300 0 -190 Z" fill="${C.DAUN2}"/>
<path d="M0 -190 C-30 -320 -10 -440 20 -520 C50 -420 40 -300 0 -190 Z" fill="${C.DAUN}"/></g></g>`;
    return s;
  }

  // ---------- dunia 2: penampang pipi + HP (layar 1080x1920) ----------
  const PN = { HX: 240, HY: 820, W: 1300, EAR: 653, TOP: 760, BOT: 1300, TB: 84, EY: 842, RY: 884, JAUH: 250 };
  function penampang(t, o = {}) {
    const d = cl(o.d ?? 0), xi = 676 + d * PN.JAUH, n = cl(o.nyala ?? 1), id = uid("pn");
    const prot = cl(o.prot || 0), kot = cl(o.kotor || 0), kac = cl(o.kacau || 0);
    let s = `<defs><radialGradient id="${id}b" cx=".6" cy=".45" r=".8"><stop offset="0" stop-color="${C.KOB3}"/><stop offset="1" stop-color="${C.KOB6}"/></radialGradient>
<radialGradient id="${id}g"><stop offset="0" stop-color="${C.GLOW}" stop-opacity=".9"/><stop offset="1" stop-color="${C.GLOW}" stop-opacity="0"/></radialGradient>
<radialGradient id="${id}i"><stop offset="0" stop-color="${C.IR}" stop-opacity=".95"/><stop offset="1" stop-color="${C.IR}" stop-opacity="0"/></radialGradient></defs>`;
    s += `<rect x="-200" y="-200" width="1480" height="2400" fill="url(#${id}b)"/>`;
    for (let i = 0; i < 12; i++) for (let j = 0; j < 20; j++) s += `<circle cx="${i * 100 + 40}" cy="${j * 100 + 30}" r="3" fill="${C.KOB1}" opacity=".22"/>`;
    // Tebe close-up (kepala kiri), tangan kanan-layar memegang HP bawah
    const p = Object.assign({}, o.p || {});
    const sc = PN.W / 400, hx = xi + 44, hy = PN.BOT - 70;
    p.tanganN = [200 + (hx - PN.HX) / sc, 196 + (hy - PN.HY) / sc]; p.bentukN = "kepal"; p.tekukN = 1;
    s += tebeSVG(p, PN.HX, PN.HY + 208, PN.W, { panas: o.panas || 0 });
    // pantulan cahaya layar ke pipi
    if (n > 0.001) s += `<ellipse cx="${f1(xi - 40)}" cy="1010" rx="${f1(150 + 60 * d)}" ry="300" fill="url(#${id}g)" opacity="${(.55 * n * (1 - .5 * d)).toFixed(3)}"/>`;
    // ---- berkas inframerah (tipis, samar) + pantulan ----
    const b = cl(o.berkas || 0) * (1 - 0.88 * cl(o.hantu || 0));
    const ret = kac > 0 ? lerp(Math.pow(1 - d, 1.2), 0.5 + 0.42 * Math.sin(t * 5.3) * Math.sin(t * 2.1 + 1), kac) : Math.pow(1 - d, 1.2);
    const ex = xi - 10 - 18 * prot, fx = PN.EAR + 2;
    if (b > 0.001 && ex > fx + 6) {
      const sp = 10 + 56 * d, L = ex - fx;
      s += `<path d="M${f1(ex)} ${PN.EY - 6} L${f1(fx)} ${f1(PN.EY - sp)} L${f1(fx)} ${f1(PN.EY + sp)} L${f1(ex)} ${PN.EY + 6} Z" fill="${C.IR}" opacity="${(.2 * b).toFixed(3)}"/>`;
      s += `<path d="M${f1(ex)} ${PN.EY} L${f1(fx)} ${PN.EY}" stroke="${C.IR}" stroke-width="30" opacity="${(.22 * b).toFixed(3)}" stroke-linecap="round"/>`
        + `<path d="M${f1(ex)} ${PN.EY} L${f1(fx)} ${PN.EY}" stroke="${C.IR}" stroke-width="9" stroke-dasharray="16 20" stroke-dashoffset="${f1(-t * 260)}" opacity="${(.75 * b).toFixed(3)}" stroke-linecap="round"/>`;
      // titik pantul di pipi
      s += `<ellipse cx="${f1(fx + 4)}" cy="${PN.EY}" rx="${f1(18 + 10 * Math.sin(t * 9) ** 2)}" ry="${f1(sp + 12)}" fill="url(#${id}i)" opacity="${(.8 * b).toFixed(3)}"/>`
        + (o.kilat > 0.001 ? `<circle cx="${f1(fx + 4)}" cy="${PN.EY}" r="${f1(30 + 90 * o.kilat)}" fill="none" stroke="${C.IR}" stroke-width="8" opacity="${(.8 * (1 - o.kilat) * b).toFixed(3)}"/>` : "");
      // garis balik → penerima (makin dekat makin banyak & tebal); kacau = arah berantakan
      const rx = xi - 10 - 18 * prot;
      for (let i = 0; i < 6; i++) {
        const k = cl(ret * 6.2 - i) * b; if (k <= 0.01) continue;
        const y0 = PN.EY - sp + (2 * sp) * (i / 5);
        if (kac > 0.01) {
          const ang = Math.sin(t * 3.1 + i * 1.9) * 1.1 * kac, len = L * (0.5 + 0.4 * Math.sin(i * 2.3 + t));
          const x1 = fx + Math.cos(ang) * len, y1 = y0 + Math.sin(ang) * len + (PN.RY - y0) * (1 - kac);
          s += `<path d="M${f1(fx)} ${f1(y0)} L${f1(lerp(rx, x1, kac))} ${f1(lerp(PN.RY, y1, kac))}" stroke="${C.IR2}" stroke-width="${f1(3 + 3 * k)}" stroke-dasharray="10 14" stroke-dashoffset="${f1(-t * 220 - i * 9)}" opacity="${(.7 * k).toFixed(3)}" stroke-linecap="round"/>`;
        } else s += `<path d="M${f1(fx)} ${f1(y0)} L${f1(rx)} ${PN.RY}" stroke="${C.IR2}" stroke-width="${f1(4 + 4 * k)}" stroke-dasharray="10 14" stroke-dashoffset="${f1(-t * 220 - i * 9)}" opacity="${(.8 * k).toFixed(3)}" stroke-linecap="round"/>`;
      }
      // cincin "ping" di penerima
      const per = lerp(0.9, 0.32, ret), u = ((t / per) % 1 + 1) % 1;
      s += `<circle cx="${f1(rx + 6)}" cy="${PN.RY}" r="${f1(12 + 40 * u)}" fill="none" stroke="${C.TEAL}" stroke-width="5" opacity="${(b * ret * (1 - u)).toFixed(3)}"/>`;
    }
    if ((o.hantu || 0) > 0.01 && ex > fx + 6) // jejak samar saat "nggak kelihatan"
      s += `<path d="M${f1(ex)} ${PN.EY} L${f1(fx)} ${PN.EY}" stroke="${C.KREM}" stroke-width="3" stroke-dasharray="4 14" opacity="${(.45 * o.hantu).toFixed(3)}"/>`;
    // ---- HP tembus pandang (tampak samping) ----
    const top = PN.TOP, H = PN.BOT - PN.TOP;
    s += `<rect x="${f1(xi - 12)}" y="${top + 10}" width="12" height="${H - 20}" rx="6" fill="${C.GELAP}"/>`;
    if (n > 0.001) s += `<rect x="${f1(xi - 12)}" y="${top + 10}" width="12" height="${H - 20}" rx="6" fill="${C.LAYAR}" opacity="${n.toFixed(3)}"/><rect x="${f1(xi - 22)}" y="${top + 10}" width="10" height="${H - 20}" rx="5" fill="${C.GLOW}" opacity="${(.35 * n).toFixed(3)}"/>`;
    s += `<rect x="${f1(xi)}" y="${top}" width="${PN.TB}" height="${H}" rx="34" fill="${C.KOB1}" opacity=".32"/>`
      + `<rect x="${f1(xi)}" y="${top}" width="${PN.TB}" height="${H}" rx="34" fill="none" stroke="${C.OR3}" stroke-width="6" opacity=".9"/>`;
    s += `<rect x="${f1(xi + 34)}" y="${top + 230}" width="38" height="270" rx="10" fill="${C.KOB1}" opacity=".55"/><rect x="${f1(xi + 40)}" y="${top + 236}" width="26" height="10" rx="4" fill="${C.KREM}" opacity=".4"/>`
      + `<rect x="${f1(xi + 18)}" y="${top + 60}" width="20" height="150" rx="6" fill="${C.TEAL2}" opacity=".55"/><rect x="${f1(xi + 44)}" y="${top + 90}" width="22" height="22" rx="4" fill="${C.TEAL2}" opacity=".6"/>`;
    // celah speaker telepon
    s += `<rect x="${f1(xi - 4)}" y="${top + 28}" width="14" height="40" rx="7" fill="${C.KOB6}"/>`;
    // modul sensor: pemancar (oranye pucat) & penerima (teal)
    const sen = cl(o.sensor ?? 1), sor = cl(o.sorot || 0);
    if (sor > 0.001) s += `<rect x="${f1(xi - 30)}" y="${top + 2}" width="${PN.TB + 50}" height="166" rx="40" fill="none" stroke="${C.KUNING}" stroke-width="8" stroke-dasharray="20 14" stroke-dashoffset="${f1(-t * 60)}" opacity="${sor.toFixed(3)}"/>`;
    s += `<rect x="${f1(xi + 2)}" y="${PN.EY - 24}" width="28" height="${PN.RY - PN.EY + 48}" rx="12" fill="${C.KOB6}" opacity="${(.4 + .6 * sen).toFixed(3)}"/>`;
    if (sen > 0.001) {
      const kd = 0.6 + 0.4 * Math.sin(t * 12) ** 2;
      s += `<circle cx="${f1(xi + 14)}" cy="${PN.EY}" r="${f1(9 + 14 * sen * kd * (o.berkas ? 1 : .4))}" fill="${C.IR}" opacity="${(.25 * sen).toFixed(3)}"/><circle cx="${f1(xi + 14)}" cy="${PN.EY}" r="9" fill="${C.IR2}" opacity="${sen.toFixed(3)}"/>`
        + `<circle cx="${f1(xi + 14)}" cy="${PN.RY}" r="9" fill="${C.TEAL}" opacity="${sen.toFixed(3)}"/>`;
    }
    // anti-gores tebal + kotoran menutup sensor (tanpa memantulkan balik sebagai sebab)
    if (prot > 0.001) s += `<g opacity="${prot.toFixed(3)}"><rect x="${f1(xi - 34)}" y="${top + 4}" width="22" height="${H - 8}" rx="10" fill="#CFF6FF" opacity=".45"/>`
      + `<rect x="${f1(xi - 34)}" y="${top + 4}" width="22" height="${H - 8}" rx="10" fill="none" stroke="#EFFFFF" stroke-width="4" opacity=".8"/>`
      + `<path d="M${f1(xi - 30)} ${top + 120} l10 -40 M${f1(xi - 28)} ${top + 360} l8 -50" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" opacity=".7"/></g>`;
    if (kot > 0.001) s += `<g opacity="${kot.toFixed(3)}" transform="translate(${f1(xi - 24)} ${PN.EY + 22}) scale(${(0.6 + 0.4 * halus(kot)).toFixed(3)})"><ellipse cx="0" cy="0" rx="30" ry="46" fill="#8C7A68"/><circle cx="-14" cy="-30" r="14" fill="#A08C78"/><circle cx="12" cy="26" r="16" fill="#7A6858"/><circle cx="-6" cy="8" r="8" fill="#B5A28C"/></g>`;
    // tangan kanan-layar digambar ulang di atas HP
    s += `<circle cx="${f1(hx)}" cy="${f1(hy)}" r="56" fill="${C.KULIT}" stroke="${C.GARIS}" stroke-width="19"/><path d="M${f1(hx - 40)} ${f1(hy - 20)} q40 -22 80 0 M${f1(hx - 40)} ${f1(hy + 12)} q40 -20 80 0" fill="none" stroke="${C.KULIT2}" stroke-width="10" stroke-linecap="round"/>`;
    // ---- meteran pantulan (tanpa angka) ----
    const mt = cl(o.meter || 0);
    if (mt > 0.001) {
      const x0 = 560, y0 = 640, w = 320, v = cl(ret) * cl(o.berkas ? 1 : 0), amb = 0.72;
      s += `<g opacity="${mt.toFixed(3)}"><rect x="${x0 - 14}" y="${y0 - 14}" width="${w + 28}" height="64" rx="32" fill="${C.KOB6}" opacity=".85"/>
<rect x="${x0}" y="${y0}" width="${w}" height="36" rx="18" fill="${C.KOB4}"/><rect x="${x0}" y="${y0}" width="${f1(Math.max(36, w * v))}" height="36" rx="18" fill="${v > amb ? C.OR : C.IR2}"/>
<path d="M${x0 + w * amb} ${y0 - 22} L${x0 + w * amb} ${y0 + 58}" stroke="${C.KREM}" stroke-width="6" stroke-dasharray="10 8"/></g>`;
    }
    // ---- lencana status layar & sentuhan ----
    const bg = cl(o.badge || 0);
    if (bg > 0.001) {
      const m = cl(o.mati || 0);
      s += `<g opacity="${bg.toFixed(3)}" transform="translate(70 1112)"><rect width="300" height="178" rx="30" fill="${C.KOB6}" opacity=".88"/>
<g transform="translate(78 89)"><rect x="-36" y="-64" width="72" height="128" rx="12" fill="#343D60"/><g transform="translate(0 0)">${layarUI(62, 114, { nyala: 1 - m })}</g></g>
<g transform="translate(212 92)"><rect x="-17" y="-52" width="34" height="74" rx="17" fill="${C.KULIT}"/><circle cx="0" cy="34" r="30" fill="${C.KULIT}"/><rect x="-9" y="-46" width="18" height="16" rx="7" fill="#FCE3CF"/>
${m > 0.01 ? `<circle cx="0" cy="40" r="${f1(46 * halus(m))}" fill="none" stroke="${C.OR}" stroke-width="10" opacity="${m.toFixed(3)}"/>` : `<circle cx="0" cy="-48" r="${f1(16 + 18 * ((t * 1.6) % 1))}" fill="none" stroke="${C.TEAL}" stroke-width="5" opacity="${(1 - (t * 1.6) % 1).toFixed(3)}"/>`}
${silang(0, 0, .42, m)}</g></g>`;
    }
    return s;
  }

  // ---------- dunia 3: konter aksesori HP pinggir jalan (malam) ----------
  const KASING = ["#FF8A2B", "#2FD3C2", "#FF8FB8", "#FFC93C", "#8EE07A", "#B79BFF", "#FFFFFF", "#FF6B5A"];
  function konter(t, o = {}) {
    const id = uid("kt");
    let s = `<defs><linearGradient id="${id}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.KOB5}"/><stop offset="1" stop-color="#3D4FA8"/></linearGradient>
<linearGradient id="${id}k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDEBFF" stop-opacity=".35"/><stop offset="1" stop-color="#BDEBFF" stop-opacity=".1"/></linearGradient></defs>`;
    s += `<rect x="-400" y="-200" width="3400" height="2400" fill="url(#${id}l)"/>`;
    // jalan & lampu jauh
    for (let i = 0; i < 8; i++) s += `<circle cx="${-200 + i * 400}" cy="${360 + 20 * (i % 2)}" r="${f1(10 + 3 * Math.sin(t * 2 + i))}" fill="#FFD9A0" opacity=".8"/><circle cx="${-200 + i * 400}" cy="${360 + 20 * (i % 2)}" r="44" fill="#FFD9A0" opacity=".12"/>`;
    // kios: dinding belakang (papan berlubang)
    s += `<rect x="-100" y="300" width="2500" height="1000" fill="${C.KOB3}"/>`;
    for (let i = 0; i < 25; i++) for (let j = 0; j < 9; j++) s += `<circle cx="${-60 + i * 100}" cy="${360 + j * 100}" r="5" fill="${C.KOB5}" opacity=".6"/>`;
    // casing warna-warni tergantung (bergoyang halus)
    for (let i = 0; i < 14; i++) {
      const x = 0 + i * 170 + (i % 2) * 40, y = 420 + (i % 3) * 210, r = 3 * Math.sin(t * 1.6 + i * 1.3), c = KASING[i % KASING.length];
      s += `<g transform="translate(${x} ${y}) rotate(${f1(r)})"><rect x="-4" y="-40" width="8" height="40" fill="#C9D3F0" opacity=".7"/><rect x="-46" y="0" width="92" height="170" rx="20" fill="${c}"/><circle cx="-20" cy="26" r="12" fill="${C.KOB5}" opacity=".5"/><rect x="-46" y="0" width="92" height="170" rx="20" fill="#FFFFFF" opacity=".08"/></g>`;
    }
    // tenda bergaris oranye-krem
    s += `<rect x="-200" y="160" width="2800" height="150" fill="${C.OR}"/>`;
    for (let i = 0; i < 16; i++) s += `<rect x="${-200 + i * 180}" y="160" width="90" height="150" fill="${C.KREM}"/>`;
    for (let i = 0; i < 31; i++) s += `<path d="M${-200 + i * 90} 310 q45 50 90 0" fill="${i % 2 ? C.KREM : C.OR}"/>`;
    // lampu bohlam
    for (let i = 0; i < 4; i++) { const x = 200 + i * 600, g = 0.85 + 0.15 * Math.sin(t * 3 + i);
      s += `<rect x="${x - 3}" y="300" width="6" height="90" fill="${C.KOB6}"/><circle cx="${x}" cy="404" r="22" fill="#FFE2A8" opacity="${g.toFixed(3)}"/><circle cx="${x}" cy="404" r="110" fill="#FFC27A" opacity="${(.16 * g).toFixed(3)}"/>`; }
    // etalase kaca (meja depan)
    s += `<rect x="-200" y="1170" width="2800" height="420" fill="${C.KOB4}"/><rect x="-200" y="1150" width="2800" height="34" fill="${C.KREM}"/>`;
    s += `<rect x="-160" y="1210" width="2720" height="250" rx="12" fill="url(#${id}k)"/>`;
    for (let i = 0; i < 12; i++) s += `<rect x="${-120 + i * 230}" y="1290" width="${120 + (i % 3) * 20}" height="140" rx="16" fill="${KASING[(i + 3) % KASING.length]}" opacity=".55"/>`;
    s += `<path d="M-160 1220 L2560 1220" stroke="#E8FBFF" stroke-width="6" opacity=".5"/>`;
    for (let i = 0; i < 6; i++) s += `<path d="M${f1(-100 + i * 480 + 40 * Math.sin(t * .5))} 1214 l60 0 l-100 240 l-60 0 Z" fill="#FFFFFF" opacity=".07"/>`;
    // 3 HP generik di dudukan (beda bentuk) di atas meja
    const HP3 = [{ x: 1180, w: 128, h: 250, rx: 30 }, { x: 1400, w: 150, h: 236, rx: 12 }, { x: 1620, w: 136, h: 262, rx: 44 }];
    HP3.forEach((q, i) => {
      const y = 1150 - q.h / 2 - 34;
      s += `<path d="M${q.x - 50} 1150 L${q.x + 50} 1150 L${q.x + 30} ${1150 - 40} L${q.x - 30} ${1150 - 40} Z" fill="#CFE9FF" opacity=".5"/>`
        + `<g transform="translate(${q.x} ${f1(y)})"><rect x="${-q.w / 2}" y="${-q.h / 2}" width="${q.w}" height="${q.h}" rx="${q.rx}" fill="#343D60"/>`
        + `<rect x="${-q.w / 2 + 8}" y="${-q.h / 2 + 14}" width="${q.w - 16}" height="${q.h - 28}" rx="${Math.max(6, q.rx - 8)}" fill="${C.GELAP}"/>`
        + `<path d="M${-q.w / 2 + 18} ${-q.h / 2 + 40} l40 -14" stroke="#2A3A66" stroke-width="8" stroke-linecap="round"/>`
        + `<rect x="-16" y="${-q.h / 2 + 4}" width="32" height="5" rx="2.5" fill="#141A30"/></g>`;
      if (i === 1) s += `<circle cx="${q.x}" cy="${f1(y - q.h / 2 + 6)}" r="${f1(8 + 30 * cl(o.sorotHP || 0))}" fill="${C.TEAL}" opacity="${(.25 * cl(o.sorotHP || 0)).toFixed(3)}"/>`;
    });
    if ((o.gelombang || 0) > 0.001) {
      const q = HP3[1], gx = q.x, gy = 1150 - q.h - 34 + 6;
      s += gelombang(gx, gy, t, o.gelombang, { arah: -0.25, sebar: 0.75, maks: o.maks || 360, per: 1.0 });
      if ((o.pantulSuara || 0) > 0.001) s += gelombang(o.pipiX || 1760, o.pipiY || 900, t + 0.45, o.pantulSuara, { arah: Math.PI + 0.2, sebar: 0.6, maks: 300, per: 1.0, warna: "#7FF0E4", tebal: 7 });
    }
    return s;
  }

  // ---------- dunia 4: gerbang tol senja ----------
  function gerbangTol(t, o = {}) {
    const id = uid("gt");
    let s = `<defs><linearGradient id="${id}l" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.KOB4}"/><stop offset=".55" stop-color="#6A6DC0"/><stop offset="1" stop-color="${C.LANGIT2}"/></linearGradient>
<radialGradient id="${id}r"><stop offset="0" stop-color="${C.TEAL}" stop-opacity=".9"/><stop offset="1" stop-color="${C.TEAL}" stop-opacity="0"/></radialGradient></defs>`;
    s += `<rect x="-400" y="-200" width="3400" height="1700" fill="url(#${id}l)"/>`;
    s += `<circle cx="1900" cy="1180" r="130" fill="#FFD9A0" opacity=".85"/>`;
    s += `<path d="M-400 1260 Q400 1180 1200 1240 T2800 1230 L2800 1500 L-400 1500 Z" fill="#3B3F8C"/>`;
    // kanopi gerbang
    s += `<rect x="-300" y="300" width="3000" height="150" fill="${C.KOB5}"/><rect x="-300" y="450" width="3000" height="26" fill="${C.OR}"/>`;
    for (let i = 0; i < 12; i++) { const g = .7 + .3 * Math.sin(t * 2.2 + i); s += `<rect x="${-250 + i * 260}" y="476" width="120" height="14" rx="7" fill="#FFE2A8" opacity="${g.toFixed(3)}"/><path d="M${-250 + i * 260} 490 l-40 160 l200 0 l-40 -160 Z" fill="#FFE2A8" opacity="${(.06 * g).toFixed(3)}"/>`; }
    s += `<rect x="-120" y="476" width="70" height="1100" fill="${C.KOB4}"/><rect x="2300" y="476" width="70" height="1100" fill="${C.KOB4}"/>`;
    // gardu
    s += `<rect x="1460" y="640" width="380" height="880" rx="20" fill="${C.KOB3}"/><rect x="1440" y="610" width="420" height="60" rx="14" fill="${C.OR}"/>
<rect x="1500" y="720" width="300" height="260" rx="14" fill="#FFC98A" opacity=".9"/><rect x="1500" y="720" width="300" height="60" fill="#FFFFFF" opacity=".15"/>
<rect x="1520" y="1060" width="260" height="20" rx="10" fill="${C.KOB5}"/>`;
    // jalan
    s += `<rect x="-400" y="1500" width="3400" height="800" fill="#3A4470"/>`;
    for (let i = 0; i < 9; i++) s += `<rect x="${f1(-300 + i * 420 - ((t * 0) % 420))}" y="1690" width="200" height="16" rx="8" fill="${C.KREM}" opacity=".5"/>`;
    // palang (pivot di kanan gardu, menunjuk ke kiri melintang jalur di depan mobil)
    const naik = halus(cl(o.palang || 0)) * 78;
    s += `<rect x="1400" y="1060" width="60" height="460" rx="14" fill="${C.KOB4}"/><circle cx="1430" cy="1080" r="34" fill="${C.KREM}"/>`;
    s += `<g transform="rotate(${f1(-naik)} 1430 1080)"><rect x="1430" y="1064" width="800" height="32" rx="16" fill="${C.KREM}"/>`;
    for (let i = 0; i < 5; i++) s += `<rect x="${1470 + i * 160}" y="1064" width="80" height="32" fill="${C.OR}"/>`;
    s += `</g>`;
    return s;
  }
  function pembacaKartu(x, y, tp, t = 0) { // tiang pembaca kartu generik (tanpa tulisan); x,y = pusat kepala pembaca; tp 0..1 menyala
    tp = cl(tp); const id = uid("pb");
    return `<defs><radialGradient id="${id}"><stop offset="0" stop-color="${C.TEAL}" stop-opacity=".9"/><stop offset="1" stop-color="${C.TEAL}" stop-opacity="0"/></radialGradient></defs>
<rect x="${x - 28}" y="${y + 80}" width="56" height="700" rx="14" fill="#5A66A8"/>
<rect x="${x - 100}" y="${y - 100}" width="200" height="200" rx="34" fill="#6C78BE"/><rect x="${x - 74}" y="${y - 74}" width="148" height="70" rx="14" fill="${C.KOB6}"/>
<rect x="${x - 64}" y="${y - 64}" width="128" height="50" rx="10" fill="${tp > 0.01 ? C.HIJAU : "#3A4C8A"}" opacity="${(0.5 + 0.5 * tp).toFixed(3)}"/>
<circle cx="${x}" cy="${y + 44}" r="34" fill="${C.KOB5}"/><circle cx="${x}" cy="${y + 44}" r="${f1(24 + 60 * tp)}" fill="url(#${id})" opacity="${(.3 + .7 * tp).toFixed(3)}"/>`;
  }
  function mobilDepan(t, o = {}) {
    const bob = Math.sin(t * 6) * 1.5, x = o.x || 0;
    return `<g transform="translate(${x} ${f1(bob)})">
<path d="M-300 1100 L1000 1100 L1120 1120 Q1180 1140 1180 1200 L1180 1400 L-300 1400 Z" fill="${C.OR}"/>
<rect x="-300" y="1100" width="1480" height="40" fill="${C.OR4}" opacity=".45"/><rect x="560" y="1150" width="120" height="22" rx="11" fill="${C.OR4}"/>
<path d="M330 860 L380 860 L300 1100 L240 1100 Z" fill="${C.OR4}"/><path d="M900 860 L940 860 L1000 1100 L950 1100 Z" fill="${C.OR4}"/>
<circle cx="80" cy="1400" r="120" fill="#22284A"/><circle cx="80" cy="1400" r="52" fill="#9AA4C8"/><circle cx="960" cy="1400" r="120" fill="#22284A"/><circle cx="960" cy="1400" r="52" fill="#9AA4C8"/>
<rect x="1140" y="1180" width="40" height="60" rx="12" fill="#FFE2A8"/></g>`;
  }
  // bingkai atas jendela mobil (digambar di belakang Tebe agar kepala tampak di dalam)
  function mobilAtap(t, o = {}) {
    const bob = Math.sin(t * 6) * 1.5, x = o.x || 0;
    return `<g transform="translate(${x} ${f1(bob)})"><path d="M330 860 Q340 800 400 790 L880 790 Q930 795 945 860 L900 870 L380 870 Z" fill="${C.OR4}"/><rect x="300" y="870" width="700" height="230" fill="#2A3470" opacity=".55"/></g>`;
  }
  function kartu(x, y, s, rot = 0, o = {}) {
    const b = o.balik ?? 1, sx = Math.max(0.06, Math.abs(b)), muka = b >= 0, id = uid("kr");
    const ter = cl(o.terawang || 0);
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${(s * sx).toFixed(4)} ${s})">
${ter > 0.001 ? `<circle r="${f1(150 + 30 * ter)}" fill="#FFE8B8" opacity="${(.35 * ter).toFixed(3)}"/>` : ""}
<defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${muka ? C.TEAL : "#E9EEF8"}"/><stop offset="1" stop-color="${muka ? C.KOB1 : "#C7D0E6"}"/></linearGradient></defs>
<rect x="-86" y="-54" width="172" height="108" rx="14" fill="url(#${id})"/>
${muka ? `<path d="M-86 10 Q0 -30 86 18 L86 40 Q0 -6 -86 32 Z" fill="#FFFFFF" opacity=".22"/>` : `<rect x="-86" y="-34" width="172" height="20" fill="#8C96B4"/>`}
<rect x="-86" y="-54" width="172" height="108" rx="14" fill="none" stroke="#FFFFFF" stroke-width="4" opacity=".5"/></g>`;
  }

  function efekKata(teks, x, y, s, k, warna = C.KUNING, rot = -8) {
    if (k <= 0.001) return "";
    const m = k < 0.25 ? 0.6 + 0.6 * halus(k / 0.25) : 1.2 - 0.2 * halus(cl((k - 0.25) / 0.2)), a = cl(k * 6) * (1 - halus(cl((k - 0.8) / 0.2)));
    return `<div style="position:absolute;left:${f1(x - 300)}px;width:600px;top:${f1(y - 60)}px;text-align:center;opacity:${a.toFixed(3)};transform:rotate(${rot}deg) scale(${(m * s).toFixed(3)});font:700 104px/1 Poppins;letter-spacing:-2px;color:${warna};-webkit-text-stroke:16px ${C.KOB6};paint-order:stroke fill;text-shadow:0 10px 0 rgba(6,14,40,.55)">${teks}</div>`;
  }

  root.ASET = root.ASET || {};
  root.ASET.TELEPON = { C, PN, titikTebe, tebeSVG, hpPose, hpRig, layarUI, tanganDiAtas, teras, termometer, api, silang, hati, tanyaIkon, scratch,
    ikonBerkas, gelombang, penampang, konter, gerbangTol, pembacaKartu, mobilDepan, mobilAtap, kartu, efekKata };
})(typeof window !== "undefined" ? window : globalThis);
