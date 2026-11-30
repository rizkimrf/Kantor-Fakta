/* bab3.js — PANAS & PENGAP → AC SENTRAL (naskah.json adegan 44–59). Pemilik: Kiki (30 Nov 2026). Hanya ubah file ini.
 * Semua waktu peragaan = waktu kata asli (audio/waktu_kata.json) lewat kt("kata", perkiraan_detik_global).
 * Satu dunia penampang mal dipakai berulang (duniaAC) supaya air/pipa/AHU/menara tetap nyambung antar-potongan;
 * close-up (tangki, AHU tembus pandang, diagram putaran) disisipkan dengan transisi dorong 0,5 dtk.
 * adegan/fase/efek = getter → dihitung setelah BAB (video.html) siap, jadi u relatif selalu benar walau batas bab bergeser. */
(function () {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-9%) supaya layar tidak monoton/tersendat (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.045 + 0.045 * Math.sin(T * 1.1)); return v; } });
  const C = M.C, mix = M.mix;
  const nrm = (s) => s.toLowerCase().replace(/[^a-z0-9\-]/g, "");
  const kt = (kata, kira, akhir) => { let b = null; for (const k of W.kata) if (nrm(k.kata) === nrm(kata) && Math.abs(k.m - kira) < 5 && (!b || Math.abs(k.m - kira) < Math.abs(b.m - kira))) b = k; return b ? (akhir ? b.s : b.m) : kira; };
  const f1 = (v) => Math.round(v * 10) / 10;
  const oBack = (x, c = 1.6) => (x <= 0 ? 0 : x >= 1 ? 1 : 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2));
  const pop = (T, a, d = 0.35) => oBack(lin(T, a, a + d));
  // Tebe: kunci waktu MUTLAK → animasi lokal (pegas jambul dihitung dari awal adegan, ringan)
  const animAbs = (kunci, benih = 5) => {
    const t0 = kunci[0].t, sh = (r) => r && [r[0] - t0, r[1] - t0];
    const A = tebeAnimasi(kunci.map((k) => ({ ...k, t: k.t - t0, bicara: sh(k.bicara), jalan: sh(k.jalan) })), { benih });
    return (T) => A(Math.max(0, T - t0));
  };
  // titik viewBox Tebe (400x520) → koordinat layar untuk tokoh di (x,y) setinggi h
  const tP = (x, y, h, vx, vy) => [x - (h * 400) / 520 / 2 + (vx * h) / 520, y - (h * 500) / 520 + (vy * h) / 520];

  // ===== waktu kata (detik global) =====
  const t = {
    ribuan: kt("Ribuan", 168.51), lampu: kt("Lampu", 171.31), lima: kt("Lima", 173.23), keringat: kt("keringat", 174.39), basah: kt("basah.", 176.11),
    rambut: kt("Rambut", 176.99), lepek1: kt("lepek,", 177.39), kemeja: kt("kemeja", 177.95), lepek2: kt("lepek,", 178.43), mood: kt("mood", 179.15), lepek3: kt("lepek.", 180.43),
    gampang: kt("Gampang!", 181.18), seribu: kt("seribu", 183.66), biji: kt("biji!", 184.22, 1),
    bayangin: kt("Bayangin", 184.96), ditempel: kt("ditempelin", 187.6), semua: kt("semua.", 189.04, 1), berisik: kt("Berisik,", 189.84), jelek: kt("jelek,", 190.72),
    netes: kt("netes", 191.84), kepala: kt("kepala", 192.4), jadi: kt("Jadi", 193.76), pabrik: kt("pabrik", 195.0), tempat: kt("tempat", 196.24),
    yang: kt("Yang", 197.28), bukan: kt("bukan", 198.4), tapi: kt("Tapi", 199.64), air: kt("air.", 200.08),
    airD: kt("Air", 200.88), dipompa: kt("dipompa", 201.52), naik: kt("naik", 203.04), lantai: kt("lantai.", 203.76, 1), diTiap: kt("Di", 204.56), kotak: kt("kotak", 205.64), kipas: kt("kipas", 206.8),
    kipasnya: kt("Kipasnya", 208.24), niup: kt("niup", 208.88), pipa2: kt("pipa-pipa", 210.32), dinginItu: kt("itu.", 211.76, 1),
    udaranya: kt("Udaranya", 212.48), adem: kt("adem.", 213.52), airnya: kt("Airnya", 214.48), hangat: kt("hangat,", 215.4), balik: kt("balik", 216.24), keP: kt("pabrik.", 216.64, 1),
    diPabrik: kt("pabrik,", 217.56), lagi: kt("lagi.", 218.96), muter: kt("Muter", 219.6), eskalator: kt("eskalator", 220.88),
    terus: kt("Terus", 222.08), dibuang: kt("Dibuang", 223.6), atap: kt("atap,", 224.08), menara: kt("menara", 225.04),
    ini: kt("Ini", 226.16), sentral: kt("sentral.", 227.44), jantung: kt("jantung", 228.72), gedung: kt("gedung.", 230.16),
    pantesan: kt("Pantesan", 230.8), masuk: kt("masuk", 231.44), kulkas: kt("kulkas", 232.8), gedungmu: kt("Gedungmu", 234.16),
  };

  // ===== aset lokal (datar, tanpa garis hitam, tanpa tulisan) =====
  function termometer(x, y, s, k, T) {
    const h = 300, isi = lerp(0.25, 0.95, k), gt = k > 0.8 ? Math.sin(T * 40) * 2 * (k - 0.8) * 5 : 0;
    let o = `<g transform="translate(${f1(x + gt)} ${f1(y)}) scale(${s})"><rect x="-26" y="${-h}" width="52" height="${h}" rx="26" fill="#FFFFFF" opacity=".92"/>`;
    o += `<rect x="-12" y="${f1(-h * isi)}" width="24" height="${f1(h * isi)}" rx="12" fill="${mix(C.dingin, C.panas, k)}"/>`;
    for (let i = 1; i < 6; i++) o += `<rect x="14" y="${-i * 48}" width="10" height="4" fill="${C.rangka}" opacity=".5"/>`;
    o += `<circle cx="0" cy="18" r="44" fill="#FFFFFF" opacity=".92"/><circle cx="0" cy="18" r="32" fill="${mix(C.dingin, C.panas, k)}"/></g>`;
    return o;
  }
  function tetes(x, y, T, k, n = 3, jauh = 150, sp = 0.9) {
    if (k <= 0.01) return ""; let o = "";
    for (let i = 0; i < n; i++) {
      const u = (T * sp + i / n) % 1, xx = x + (i - (n - 1) / 2) * 34 + Math.sin(i * 2.3) * 10, yy = y + u * u * jauh;
      o += `<path d="M${f1(xx)} ${f1(yy - 18)} q12 16 0 24 q-12 -8 0 -24z" fill="${C.airT}" opacity="${(k * Math.min(1, (1 - u) * 2.5)).toFixed(3)}"/>`;
    }
    return o;
  }
  function tasBelanja(x, y, s, warna, lepek = 0, rot = 0) {
    const h = lerp(150, 70, lepek), w = 120 + lepek * 16;
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${s})"><path d="M${-w / 2} 0 L${-w / 2 + 6} ${f1(-h)} Q0 ${f1(-h + lepek * 26)} ${w / 2 - 6} ${f1(-h)} L${w / 2} 0Z" fill="${warna}"/>`
      + `<path d="M-30 ${f1(-h)} q30 ${f1(-60 + lepek * 70)} 60 0" fill="none" stroke="${mix(warna, "#000", 0.3)}" stroke-width="9" stroke-linecap="round"/>`
      + `<rect x="${-w / 2}" y="${f1(-h * 0.45)}" width="${w}" height="12" fill="#fff" opacity=".35"/></g>`;
  }
  function jamKecil(x, y, r, T, laju) {
    return `<g transform="translate(${x} ${y})"><circle r="${r}" fill="#FFFFFF"/><circle r="${r * 0.82}" fill="${C.krem}"/><rect x="-6" y="${-r - 18}" width="12" height="16" rx="3" fill="${C.rangka}"/>`
      + `<line x1="0" y1="0" x2="0" y2="${-r * 0.7}" stroke="${C.panas}" stroke-width="7" stroke-linecap="round" transform="rotate(${f1(T * laju)})"/><circle r="7" fill="${C.rangka}"/></g>`;
  }
  function acLuar(x, y, s, T, getar = 0, i = 0) { // unit outdoor kecil (kotak + kipas bundar)
    const gx = getar * Math.sin(T * 55 + i * 1.7) * 2.2, gy = getar * Math.cos(T * 47 + i) * 1.4;
    return `<g transform="translate(${f1(x + gx)} ${f1(y + gy)}) scale(${s})"><rect x="-50" y="-36" width="100" height="72" rx="6" fill="#E9EDF2"/><rect x="-50" y="26" width="100" height="10" fill="#C8CFDA"/>`
      + `<circle cx="-12" cy="-4" r="26" fill="#9AA3B6"/>${M.kipas(-12, -4, 22, T + i * 0.3, { laju: 3 })}${[0, 1, 2, 3].map((k) => `<rect x="24" y="${-26 + k * 12}" width="18" height="5" fill="#C8CFDA"/>`).join("")}</g>`;
  }
  function acRumah(x, y, s, kilau = 0) {
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">${kilau > 0 ? `<circle r="170" fill="#FFF3B0" opacity="${(0.10 * kilau).toFixed(3)}"/><circle r="120" fill="#FFF3B0" opacity="${(0.14 * kilau).toFixed(3)}"/>` : ""}<rect x="-130" y="-42" width="260" height="84" rx="22" fill="#FFFFFF"/>`
      + `<rect x="-118" y="18" width="236" height="10" rx="5" fill="#DCE3EA"/><rect x="-118" y="30" width="236" height="6" rx="3" fill="#C2CBD6"/><circle cx="96" cy="-14" r="6" fill="${C.hijau}"/>`
      + `${kilau > 0 ? [[-170, -70], [160, -80], [-150, 60], [180, 40]].map(([a, b], k) => `<path d="M${a} ${b} l6 -16 l6 16 l16 6 l-16 6 l-6 16 l-6 -16 l-16 -6z" fill="#FFF6C8" opacity="${(kilau * (0.6 + 0.4 * Math.sin(k * 2))).toFixed(2)}"/>`).join("") : ""}</g>`;
  }
  function truk(x, y, s, T, tumpuk, putar) {
    let o = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><ellipse cx="0" cy="4" rx="330" ry="14" fill="${C.bayang}"/>`;
    o += `<rect x="-300" y="-70" width="460" height="40" fill="#5A6188"/><path d="M170 -30 L170 -170 L250 -170 L300 -110 L300 -30Z" fill="${C.toko[5]}"/><path d="M186 -156 L240 -156 L280 -112 L186 -112Z" fill="${C.kacaT}"/>`;
    // tumpukan AC (baris demi baris muncul)
    const kol = 4;
    for (let r = 0; r < 9; r++) for (let c = 0; c < kol; c++) {
      const k = cl(tumpuk * 9 - r - c * 0.15); if (k <= 0) continue;
      o += `<g opacity="${cl(k * 3).toFixed(2)}">${acLuar(-250 + c * 106, -110 - r * 76 - (1 - oBack(k)) * 40, 1, T, 0, r * 4 + c)}</g>`;
    }
    for (const rx of [-200, 60, 230]) o += `<circle cx="${rx}" cy="-26" r="30" fill="${C.karet}"/><circle cx="${rx}" cy="-26" r="13" fill="${C.logam}"/><line x1="${rx}" y1="-26" x2="${f1(rx + Math.cos(putar) * 13)}" y2="${f1(-26 + Math.sin(putar) * 13)}" stroke="${C.logamG}" stroke-width="4"/>`;
    return o + `</g>`;
  }
  // kartu nama besar (momen "nama asli") — muncul pop, lalu tetap sampai adegan berganti
  function kartuNama(T, a, teks, o = {}) {
    const k = pop(T, a, 0.45), op = cl(lin(T, a, a + 0.18)) * (1 - lin(T, o.b ?? 1e9, (o.b ?? 1e9) + 0.3));
    if (op <= 0.001) return "";
    return `<div style="position:absolute;left:0;width:1920px;top:${o.y ?? 168}px;text-align:center;opacity:${op.toFixed(3)}"><span style="display:inline-block;transform:scale(${(0.7 + 0.3 * k).toFixed(3)});font:800 ${o.uk || 96}px/1.1 Poppins;letter-spacing:-1px;color:#fff;background:${o.warna || C.teal};border-radius:28px;padding:10px 46px 4px;box-shadow:0 12px 30px rgba(0,0,0,.3)">${teks}</span></div>`;
  }

  // ===== DUNIA PENAMPANG AC SENTRAL (satu set, semua parameter = fungsi waktu) =====
  const GX = 960, GY = 820, GS = 0.62, NL = 5, TL = 150, LB = 1400;
  // sistem AC lokal (lebih terkendali dari M.acSentral): chiller → pipa dingin naik (biru) → AHU+kipas tiap lantai → balik (jingga) ;
  // kondensor (merah) dari chiller ke menara pendingin di atap (panas dibuang).
  function sistemAC(T, p) {
    const L = -LB / 2, R = LB / 2, xs = -646, xr = -600, yTop = -NL * TL - 40, ax = -560;
    let o = "";
    const pipa = (x1, y1, x2, y2, warna, w = 9, k = 1, arah = 1, kec = 1) => {
      if (k <= 0) return "";
      const X2 = lerp(x1, x2, k), Y2 = lerp(y1, y2, k);
      return `<line x1="${x1}" y1="${y1}" x2="${f1(X2)}" y2="${f1(Y2)}" stroke="${mix(C.logamG, warna, 0.35)}" stroke-width="${w * 2}" stroke-linecap="round"/>`
        + `<line x1="${x1}" y1="${y1}" x2="${f1(X2)}" y2="${f1(Y2)}" stroke="${warna}" stroke-width="${w}" stroke-linecap="round"/>`
        + `<line x1="${x1}" y1="${y1}" x2="${f1(X2)}" y2="${f1(Y2)}" stroke="#FFFFFF" stroke-width="${f1(w * 0.45)}" stroke-dasharray="10 26" stroke-dashoffset="${f1(-arah * T * 110 * kec * p.alir)}" opacity="${(0.75 * p.alir).toFixed(2)}" stroke-linecap="round"/>`;
    };
    // --- kondensor ke menara (kanan) ---
    const xc1 = R - 40, xc2 = R - 70, cx = R - 230, ct = -NL * TL - 40;
    if (p.kond > 0) {
      const k = p.kond, seg1 = cl(k * 3), seg2 = cl(k * 3 - 1), seg3 = cl(k * 3 - 2);
      o += pipa(-400, 70, xc1, 70, C.panas, 8, seg1, 1, 1.2) + pipa(xc1, 70, xc1, ct - 20, C.panas, 8, seg2, 1, 1.2) + pipa(xc1, ct - 20, cx + 90, ct - 20, C.panas, 8, seg3, 1, 1.2);
      o += pipa(cx + 90, ct + 8, xc2, ct + 8, "#F6B37A", 7, seg3, 1) + pipa(xc2, ct + 8, xc2, 104, "#F6B37A", 7, seg2, 1) + pipa(xc2, 104, -400, 104, "#F6B37A", 7, seg1, 1);
      if (p.panasNaik > 0) for (let i = 0; i < 4; i++) { const u = (T * 0.45 + i / 4) % 1, yy = lerp(70, ct - 20, u); o += `<circle cx="${xc1}" cy="${f1(yy)}" r="13" fill="${C.panas}" opacity="${(p.panasNaik * Math.sin(Math.PI * u) * 0.9).toFixed(2)}"/>`; }
    }
    // --- menara pendingin di atap ---
    if (p.atap > 0) {
      const a = p.atap, sc = 0.6 + 0.4 * oBack(a);
      let mt = `<path d="M-90 0 L-70 -150 L70 -150 L90 0Z" fill="${C.logam}"/><rect x="-74" y="-120" width="148" height="60" fill="${C.logamG}" opacity=".5"/>`;
      for (let k = 0; k < 6; k++) mt += `<rect x="${-70 + k * 24}" y="-116" width="12" height="52" fill="${C.logamT}" opacity=".5"/>`;
      mt += `<ellipse cx="0" cy="-152" rx="68" ry="12" fill="${C.logamG}"/><g transform="translate(0 -156) scale(1 .28)">${M.kipas(0, 0, 60, T, { laju: 2 * p.alir })}</g>`;
      for (let k = 0; k < 6; k++) { const u = (T * 0.38 + k / 6) % 1; mt += `<circle cx="${f1(Math.sin(k * 2 + T) * 20 + (k - 2.5) * 16)}" cy="${f1(-170 - u * 200)}" r="${f1(22 + u * 40)}" fill="${C.uap}" opacity="${(p.uap * (1 - u) * 0.6).toFixed(2)}"/>`; }
      mt += M.gelombangPanas(-80, -420, 80, -170, T, p.uap * 0.9);
      o += `<g transform="translate(${cx} ${ct}) scale(${sc.toFixed(3)})" opacity="${cl(a * 2).toFixed(2)}">${mt}</g>`;
    }
    // --- pipa dingin naik + balik ---
    const yF = lerp(60, yTop, p.naik);
    o += pipa(xs, 60, xs, yTop, C.dingin, 14, p.naik, -1, 1);
    if (p.naik > 0 && p.naik < 1) o += `<circle cx="${xs}" cy="${f1(yF)}" r="16" fill="${C.dinginT}" opacity=".9"/><circle cx="${xs}" cy="${f1(yF)}" r="30" fill="${C.dingin}" opacity=".25"/>`;
    const wB = mix(C.dingin, C.balik, p.hangat);
    o += pipa(xr, yTop, xr, 60, wB, 14, p.balik, -1, 1);
    if (p.naik > 0.98) o += `<path d="M${xs} ${yTop} Q${xs} ${yTop - 20} ${(xs + xr) / 2} ${yTop - 20} Q${xr} ${yTop - 20} ${xr} ${yTop}" fill="none" stroke="${C.dingin}" stroke-width="10" opacity="${p.balik > 0 ? 1 : 0}"/>`;
    // gelembung air yang mengalir (supaya aliran jelas bergerak)
    if (p.alir > 0 && p.naik > 0) for (let i = 0; i < 7; i++) { const u = (T * 0.32 * p.alir + i / 7) % 1, yy = lerp(60, yTop, u); if (yy < yF) continue; o += `<circle cx="${xs}" cy="${f1(yy)}" r="6" fill="#FFFFFF" opacity="${(0.8 * p.alir).toFixed(2)}"/>`; }
    if (p.alir > 0 && p.balik > 0.98) for (let i = 0; i < 7; i++) { const u = (T * 0.32 * p.alir + i / 7) % 1, yy = lerp(yTop, 60, u); o += `<circle cx="${xr}" cy="${f1(yy)}" r="6" fill="#FFFFFF" opacity="${(0.7 * p.alir).toFixed(2)}"/>`; }
    // --- AHU tiap lantai ---
    for (let i = 0; i < NL; i++) {
      const yy = -i * TL - TL / 2 - 14, sampai = yF <= yy + 10;
      const kb = sampai ? cl(p.cabang * NL - i * 0.6) : 0, ka = pop(p.ahu * (NL + 1.5), i * 0.9 + 0.2, 1);
      if (kb > 0) o += pipa(xs, yy, ax, yy, C.dingin, 7, halus(kb), 1) + (p.balik > 0 ? pipa(ax, yy + 26, xr, yy + 26, wB, 7, halus(kb), 1) : "");
      if (ka > 0.01) {
        const sc = ka, px = ax + 55, py = yy + 6;
        o += `<g transform="translate(${px} ${py}) scale(${sc.toFixed(3)})"><rect x="-55" y="-40" width="110" height="80" rx="6" fill="${C.logam}"/><rect x="-48" y="-33" width="44" height="66" fill="${C.dingin}" opacity=".75"/>`
          + `${[0, 1, 2, 3].map((k) => `<rect x="-46" y="${-28 + k * 16}" width="40" height="5" fill="${C.dinginT}" opacity=".8"/>`).join("")}${M.kipas(26, 0, 24, T + i * 0.13, { laju: 1.8 * Math.max(0.15, p.alir) })}</g>`;
        o += `<rect x="${ax + 110}" y="${-i * TL - TL + 18}" width="${R - 120 - ax - 110}" height="16" rx="4" fill="${C.logamT}" opacity="${(0.85 * ka).toFixed(2)}"/>`;
        for (let j = 0; j < 4; j++) o += M.hembus(ax + 260 + j * 230, -i * TL - TL + 52, 1, T + j * 0.2 + i * 0.1, p.hembus * ka);
      }
      o += M.gelombangPanas(ax + 200, -i * TL - TL + 40, R - 60, -i * TL - 24, T + i * 0.3, p.panas);
    }
    // --- chiller "pabrik dingin" + denyut jantung ---
    const d = p.denyut > 0 ? p.denyut * Math.pow(Math.max(0, Math.sin(T * 6.2)), 6) : 0;
    o += `<g>${d > 0 ? `<ellipse cx="-540" cy="90" rx="${f1(170 + d * 40)}" ry="${f1(90 + d * 24)}" fill="${C.dingin}" opacity="${(0.18 + 0.3 * d).toFixed(2)}"/>` : ""}`
      + `<rect x="-680" y="22" width="290" height="132" rx="10" fill="${C.logam}"/><rect x="-670" y="34" width="270" height="16" fill="${C.logamT}"/>`
      + `<rect x="-662" y="62" width="110" height="80" rx="8" fill="${mix(C.balik, C.dingin, p.dingin)}"/>${[0, 1, 2, 3, 4].map((k) => `<rect x="${-652 + k * 20}" y="70" width="9" height="62" fill="${C.dinginT}" opacity="${(0.25 + 0.5 * p.dingin).toFixed(2)}"/>`).join("")}`
      + `<rect x="-540" y="62" width="140" height="80" fill="${C.logamG}"/>${M.kipas(-470, 102, 30, T, { laju: 2 * Math.max(0.2, p.alir) })}</g>`;
    return o;
  }
  // parameter dunia AC = fungsi waktu global
  function pAC(T) {
    return {
      alir: lin(T, t.dipompa - 0.6, t.dipompa), naik: halus(lin(T, t.dipompa, t.lantai + 0.3)), cabang: halus(lin(T, t.naik - 0.6, t.lantai + 1.0)),
      ahu: halus(lin(T, t.diTiap - 0.6, t.kotak + 0.4)), hembus: lin(T, t.udaranya, t.adem), balik: halus(lin(T, t.balik - 0.8, t.balik + 0.8)), hangat: lin(T, t.airnya, t.hangat + 0.3),
      dingin: lin(T, t.pabrik, t.yang) * (1 - 0.5 * lin(T, t.balik, t.diPabrik)) + 0.5 * lin(T, t.diPabrik, t.lagi + 0.4),
      kond: halus(lin(T, t.dibuang - 0.6, t.atap + 0.6)), panasNaik: lin(T, t.dibuang - 0.4, t.dibuang), atap: lin(T, t.atap - 0.5, t.atap + 0.2), uap: lin(T, t.atap, t.menara),
      panas: 0.9 * (1 - lin(T, t.udaranya, t.adem + 0.4)), denyut: lin(T, t.jantung - 0.5, t.jantung),
    };
  }
  const tampakPen = (T) => halus(lin(T, t.jadi + 0.2, t.pabrik));
  function duniaAC(T, o = {}) {
    const p = pAC(T), pen = o.pen ?? 1;
    let s = M.langitKota(1920, 1080, T, { senja: 0.55 }).replace(/<rect[^>]*width="1920"[^>]*\/>/, (m) => m) ;
    const gm = M.gedungMal(GX, GY, GS, T, { lantai: NL, maks: NL, tinggiLantai: TL, bawah: o.bawah ?? 1, atap: 1, ramai: 0.55, penampang: pen, lampu: 1 });
    return s + `<rect x="-2000" y="${GY + 2}" width="6000" height="1400" fill="#5B4C43"/>` + gm + `<g transform="translate(${GX} ${GY}) scale(${GS})" opacity="${(o.op ?? 1) * pen}">${sistemAC(T, p)}</g>`;
  }
  // titik dunia → koordinat layar sebelum kamera
  const dW = (lx, ly) => ({ x: GX + lx * GS, y: GY + ly * GS });

  // ===== ADEGAN =====
  // S1 koridor sesak & panas
  const tebeS2 = animAbs([{ t: t.lima - 0.3, pose: "semangat", jalan: [t.lima - 0.3, t.keringat - 0.2] }, { t: t.keringat, pose: "mengipas" }, { t: t.basah, pose: "sedih" }], 4);
  function s1(T) {
    const c = KP.jalur(T, { cx: 960, cy: 600, z: 1.0 }, [[t.ribuan - 0.4, t.lima, { cx: 1000, cy: 640, z: 1.16 }, (x) => x]]);
    const lampu = lin(T, t.lampu, t.lampu + 0.5), panas = lin(T, t.ribuan, t.lima);
    const isi = svg(`<rect width="1920" height="1080" fill="${C.dinding2}"/>` + M.gedungMal(960, 1180, 1.55, T, { lantai: 4, maks: 4, tinggiLantai: 150, ramai: 1, penampang: 1, lampu: 0.55 + 0.45 * lampu, atap: 0 })
      + (lampu > 0 ? `<rect width="1920" height="1080" fill="#FFE9A8" opacity="${(0.16 * lampu).toFixed(3)}"/>` : "")
      + [0, 1, 2].map((i) => M.gelombangPanas(200, 960 - i * 232 - 160, 1720, 960 - i * 232, T + i * 0.4, panas)).join("")
      + M.kerumunan(-200, 2120, 1090, 1.9, T, { n: 13, seed: 11, jalan: 0.6 }));
    return KP.kamera(isi, c) + svg(`<rect width="1920" height="1080" fill="${C.panas}" opacity="${(0.12 * panas).toFixed(3)}"/>` + termometer(170, 860, 1.05, lin(T, t.ribuan, t.lima - 0.3), T));
  }
  function s2(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[t.lima - 0.4, t.rambut, { cx: 900, cy: 520, z: 1.12 }, (x) => x]]);
    const bg = `<div style="position:absolute;inset:0;filter:blur(5px)">${svg(`<rect width="1920" height="1080" fill="${C.dinding2}"/>` + M.gedungMal(960, 1240, 1.7, T, { lantai: 3, maks: 3, ramai: 1, penampang: 1, atap: 0 }) + M.kerumunan(-200, 2120, 1150, 2.2, T, { n: 9, seed: 3, jalan: 0.5 }))}</div>`;
    const x = 860, y = 1030, h = 760, p = tebeS2(T), basah = halus(lin(T, t.basah - 0.1, t.basah + 0.7)), kr = lin(T, t.keringat - 0.1, t.keringat + 0.2);
    const [bx, by] = tP(x, y, h, 200, 360), [kx, ky] = tP(x, y, h, 200, 92), [tx, ty] = tP(x, y, h, 110, 430);
    let lap = svg((basah > 0 ? `<ellipse cx="${f1(bx)}" cy="${f1(by)}" rx="${f1(30 + 90 * basah)}" ry="${f1(24 + 60 * basah)}" fill="${C.hoodieGelap || "#C98A12"}" opacity="${(0.55 * basah).toFixed(3)}"/>` : "")
      + tetes(kx - 140, ky + 40, T, kr, 2, 260, 1.1) + tetes(kx + 150, ky + 60, T + 0.4, kr, 2, 240, 1.0) + tasBelanja(tx - 40, ty + 150, 1.2, C.toko[3], basah * 0.3, -6));
    lap = lap.replace(C.hoodieGelap || "#C98A12", "#D99A14");
    const jam = svg(jamKecil(1500, 330, 80, T, 260 * lin(T, t.lima, t.keringat)));
    return bg + KP.kamera(KP.tebe(p, x, y, h) + lap, c) + `<div style="opacity:${(cl(lin(T, t.lima - 0.2, t.lima + 0.2)) * (1 - lin(T, t.basah, t.basah + 0.4))).toFixed(3)}">${jam}</div>`
      + svg(`<rect width="1920" height="1080" fill="${C.panas}" opacity=".10"/>`);
  }
  // S3 tiga kartu "lepek"
  function kartuLepek(T, i, a, lp, x) {
    const k = pop(T, a, 0.4), w = 470, h = 540, d = halus(lin(T, lp, lp + 0.55)), y = 560;
    let isi = `<rect x="${-w / 2}" y="${-h / 2}" width="${w}" height="${h}" rx="34" fill="#FFF8EC"/><rect x="${-w / 2}" y="${h / 2 - 70}" width="${w}" height="70" rx="0" fill="${mix("#FFF8EC", C.panas, 0.12)}"/>`;
    if (i === 0) { // rambut: jambul tegak → lepek
      isi += `<circle cx="0" cy="40" r="120" fill="${C.kulit[0]}"/>`;
      let dd = "M-118 30 "; for (let j = 0; j <= 6; j++) { const bx = -118 + j * 39.3, tipX = bx + 18 + d * (j < 3 ? -26 : 26), tipY = lerp(-150, -40, d) + (j % 2) * 14; dd += `Q${f1(bx + 6)} ${f1(lerp(-60, -40, d))} ${f1(tipX)} ${f1(tipY)} Q${f1(bx + 30)} ${f1(lerp(-80, -50, d))} ${f1(bx + 39.3)} ${f1(lerp(-40, -20, d))} `; }
      dd += `L118 ${f1(30 + d * 40)} Q60 ${f1(-30 + d * 20)} 0 ${f1(-20 + d * 30)} Q-60 ${f1(-30 + d * 20)} -118 ${f1(30 + d * 40)}Z`;
      isi += `<path d="${dd}" fill="${C.kulit.length ? "#3A2618" : "#333"}"/><ellipse cx="-44" cy="70" rx="14" ry="${f1(16 - d * 8)}" fill="#2A1E16"/><ellipse cx="44" cy="70" rx="14" ry="${f1(16 - d * 8)}" fill="#2A1E16"/>`;
      isi += `<path d="M-30 ${f1(118 - d * 6)} q30 ${f1(18 - d * 30)} 60 0" fill="none" stroke="#7A2B2B" stroke-width="8" stroke-linecap="round"/>` + tetes(80, 0, T, d, 2, 120, 1.2);
    } else if (i === 1) { // kemeja di gantungan: lengan terkulai, basah
      const ra = lerp(-28, 22, d);
      isi += `<path d="M-40 -190 q40 -40 80 0" fill="none" stroke="${C.rangka}" stroke-width="10"/><path d="M0 -200 l0 -30" stroke="${C.rangka}" stroke-width="8"/><path d="M-150 -150 L150 -150" stroke="${C.rangka}" stroke-width="10" stroke-linecap="round"/>`;
      const warna = mix(C.toko[5], "#3A5F8A", d * 0.5);
      isi += `<g transform="rotate(${f1(-ra)} -110 -130)"><path d="M-110 -140 L-200 ${f1(-40 + d * 30)} L-160 ${f1(-10 + d * 40)} L-100 -70Z" fill="${warna}"/></g><g transform="rotate(${f1(ra)} 110 -130)"><path d="M110 -140 L200 ${f1(-40 + d * 30)} L160 ${f1(-10 + d * 40)} L100 -70Z" fill="${warna}"/></g>`;
      isi += `<path d="M-110 -145 Q0 ${f1(-120 + d * 20)} 110 -145 L${f1(105 + d * 8)} ${f1(190 + d * 24)} Q0 ${f1(205 + d * 34)} ${f1(-105 - d * 8)} ${f1(190 + d * 24)}Z" fill="${warna}"/>`;
      isi += `<path d="M-40 -146 L0 ${f1(-90 + d * 30)} L40 -146" fill="${mix(warna, "#fff", 0.4)}"/>`;
      if (d > 0) isi += [[-50, 0], [40, 60], [-20, 120], [60, -40]].map(([a, b], k) => `<ellipse cx="${a}" cy="${b}" rx="${f1(30 * d)}" ry="${f1(22 * d)}" fill="#26476E" opacity="${(0.45 * d).toFixed(2)}"/>`).join("") + tetes(0, 210, T, d, 3, 50, 1.3);
    } else { // tas belanja melorot & jatuh
      const rot = lerp(0, -78, halus(lin(T, lp + 0.25, lp + 0.8)));
      isi += `<rect x="-200" y="200" width="400" height="10" rx="5" fill="${C.dindingG}" opacity=".6"/>` + tasBelanja(40, 205, 1.8, C.toko[0], d, rot);
      if (d > 0.5) isi += `<ellipse cx="-80" cy="206" rx="${f1(60 * d)}" ry="10" fill="${C.bayang}"/>`;
    }
    return `<g transform="translate(${x} ${y}) scale(${(0.6 + 0.4 * k).toFixed(3)}) rotate(${f1((i - 1) * 2.5)})" opacity="${cl(k * 2).toFixed(2)}">${isi}</g>`;
  }
  function s3(T) {
    const c = KP.jalur(T, { cx: 900, cy: 560, z: 1.06 }, [[t.rambut - 0.3, t.lepek3 + 0.6, { cx: 1020, cy: 540, z: 1.0 }, (x) => x]]);
    const bg = `<div style="position:absolute;inset:0;filter:blur(7px)">${svg(`<rect width="1920" height="1080" fill="${C.dinding2}"/>` + M.gedungMal(960, 1200, 1.6, T, { lantai: 3, maks: 3, ramai: 1, penampang: 1, atap: 0 }))}</div>`;
    return bg + svg(`<rect width="1920" height="1080" fill="${C.panas}" opacity=".16"/>`) + KP.kamera(svg(kartuLepek(T, 0, t.rambut, t.lepek1, 420) + kartuLepek(T, 1, t.kemeja, t.lepek2, 960) + kartuLepek(T, 2, t.mood, t.lepek3, 1500)), c);
  }
  // S4 Nadia: AC rumah seribu biji
  const nadS4 = KP.nadiaAnimasi([{ t: t.gampang - 0.6, ekspresi: "yakin", bicara: [t.gampang, t.biji] }, { t: t.seribu, ekspresi: "senang" }]);
  const tebeS4 = animAbs([{ t: t.gampang - 0.5, pose: "penasaran" }, { t: t.seribu + 0.3, pose: "curiga" }], 9);
  function s4(T) {
    const c = KP.jalur(T, { cx: 1000, cy: 560, z: 1.08 }, [[t.gampang - 0.4, t.biji + 0.6, { cx: 900, cy: 520, z: 0.96 }, (x) => x]]);
    const tx = lerp(-700, 520, halus(lin(T, t.gampang - 0.3, t.gampang + 1.4))), roda = (tx + 700) / 30;
    const dunia = svg(M.langitKota(1920, 1080, T, { senja: 0.45 }) + `<rect x="-400" y="900" width="2800" height="400" fill="${C.jalan}"/><rect x="-400" y="890" width="2800" height="16" fill="${C.jalanB}"/>`
      + M.gedungMal(1500, 900, 0.5, T, { lantai: 5, maks: 5, penampang: 0, ramai: 0.3 })
      + truk(tx, 960, 0.95, T, lin(T, t.gampang + 0.6, t.seribu + 0.2) * 0.45 + 0.55 * halus(lin(T, t.seribu, t.biji + 0.3)), roda));
    const d = KP.masuk(T, t.gampang - 0.45, null, { dari: "kanan", jarak: 700 });
    const ac = svg(acRumah(1410, 300 + Math.sin(T * 3) * 8, 1.15 * pop(T, t.gampang + 0.6, 0.4), lin(T, t.gampang + 0.6, t.gampang + 1)));
    return KP.kamera(dunia, c) + KP.tebe(tebeS4(T), 230, 1040, 380, { op: cl(lin(T, t.gampang, t.gampang + 0.4)) }) + tokoh(KP.nadia(nadS4(T), 1410, 1060, 640) + ac, d);
  }
  // S5–S7 fasad penuh kotak AC → berisik, netes → copot semua → penampang + pabrik dingin di basement
  const KOTAK = (() => { const r = []; let s = 17; const ac = () => (s = (s * 9301 + 49297) % 233280) / 233280; for (let f = 0; f < NL; f++) for (let b = 0; b < 2; b++) for (let k = 0; k < 11; k++) r.push({ lx: -600 + k * 120 + (b ? 60 : 0), ly: -f * TL - 40 - b * 62, w: ac(), a: ac(), v: ac() }); return r; })();
  const nadS5 = KP.nadiaAnimasi([{ t: t.berisik, ekspresi: "yakin" }, { t: t.kepala + 0.15, ekspresi: "kaget" }, { t: t.jadi + 0.3, ekspresi: "malu" }]);
  const tebeS7 = animAbs([{ t: t.jadi - 0.3, pose: "menarikTuas" }, { t: t.pabrik - 0.2, pose: "menjelaskan", tanda: "!" }, { t: t.tempat, pose: "bangga" }], 2);
  function s5(T) {
    const lepas = lin(T, t.jadi - 0.05, t.jadi + 0.9), pen = tampakPen(T);
    const c = KP.jalur(T, { cx: 960, cy: 520, z: 1.12 }, [
      [t.bayangin - 0.3, t.semua, { cx: 960, cy: 500, z: 0.98 }, (x) => x],
      [t.jelek, t.kepala - 0.2, { cx: 1180, cy: 780, z: 1.75 }],
      [t.jadi - 0.2, t.jadi + 0.7, { cx: 960, cy: 540, z: 1.0 }],
      [t.pabrik - 0.5, t.pabrik + 0.6, { cx: 640, cy: 880, z: 2.1 }]]);
    const S = 0.95, Y = 860; // fasad besar
    let kotak = "";
    const ber = lin(T, t.berisik - 0.1, t.berisik + 0.2);
    KOTAK.forEach((b, i) => {
      const ta = t.ditempel + b.a * (t.semua - t.ditempel + 0.2), k = pop(T, ta, 0.3);
      if (k <= 0.001) return;
      const fly = lepas > 0 ? halus(cl((lepas - b.w * 0.4) / 0.6)) : 0;
      if (fly >= 1) return;
      const x = 960 + b.lx * S + (b.lx > 0 ? 1 : -1) * fly * (300 + 400 * b.v), y = Y + b.ly * S - fly * (500 + 300 * b.v) + fly * fly * 900;
      kotak += `<g opacity="${(1 - fly).toFixed(3)}" transform="rotate(${f1(fly * (b.v - 0.5) * 300)} ${f1(x)} ${f1(y)})">${acLuar(x, y, 0.5 * k, T, ber, i)}</g>`;
    });
    // tetesan air dari kotak ke trotoar
    let tts = "";
    if (lepas < 1) for (let i = 0; i < 14; i++) { const b = KOTAK[i * 7 % KOTAK.length]; const x = 960 + b.lx * S, k = lin(T, t.netes - 0.3, t.netes) * (1 - lepas); tts += tetes(x, Y + b.ly * S + 20, T + i * 0.17, k, 1, Math.max(60, -b.ly * S + 30), 0.8); }
    const bising = ber * (1 - lepas) > 0 ? [0, 1, 2, 3, 4, 5].map((i) => { const x = 380 + i * 230, y = 260 + (i % 3) * 170; return `<path d="M${x} ${y} q12 -14 24 0 q12 14 24 0 q12 -14 24 0" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="${(ber * (1 - lepas) * (0.5 + 0.5 * Math.sin(T * 14 + i))).toFixed(2)}"/>`; }).join("") : "";
    const dunia = svg(M.langitKota(1920, 1080, T, { senja: 0.5 }) + `<rect x="-1500" y="${Y + 2}" width="5000" height="1400" fill="#5B4C43"/><rect x="-1500" y="${Y - 2}" width="5000" height="40" fill="${C.jalanB}"/>`
      + M.gedungMal(960, Y, S, T, { lantai: NL, maks: NL, tinggiLantai: TL, penampang: pen, bawah: pen, ramai: 0.6, lampu: 1 })
      + `<g transform="translate(960 ${Y}) scale(${S})" opacity="${pen.toFixed(3)}">${sistemAC(T, { alir: 0.4 * pen, naik: 0, cabang: 0, ahu: 0, hembus: 0, balik: 0, hangat: 0, dingin: lin(T, t.pabrik, t.yang), kond: 0, panasNaik: 0, atap: 0, uap: 0, panas: 0, denyut: 0.6 * lin(T, t.pabrik, t.pabrik + 0.4) })}</g>`
      + kotak + tts + bising
      + M.kerumunan(700, 1700, Y + 30, 0.9, T, { n: 6, seed: 21, jalan: 1 }) + M.pengunjung(1320, Y + 34, 0.95, T, { warna: 5, payung: lin(T, t.kepala - 0.2, t.kepala + 0.3) > 0.5 }));
    const dn = KP.masuk(T, t.berisik - 0.2, t.jadi + 1.2, { dari: "kanan", jarak: 400 });
    const nad = dn.op > 0.01 ? `<div style="position:absolute;left:${f1(dn.dx)}px;top:0;width:1920px;height:1080px;opacity:${dn.op.toFixed(3)}">${KP.nadia(nadS5(T), 1180, Y + 40, 230)}${svg(tetes(1180, Y - 220, T, lin(T, t.netes, t.netes + 0.3) * (1 - lepas), 1, 30, 1.2))}</div>` : "";
    const tb = KP.tebe(tebeS7(T), 700, Y + 0.95 * 176, 150, { op: halus(lin(T, t.pabrik - 0.6, t.pabrik)) });
    return KP.kamera(dunia + nad + tb, c) + KP.efekKata(T, t.berisik, "BRRRM!", 960, 210, { warna: "#FFFFFF", rot: -4, uk: 100 }) + KP.efekKata(T, t.kepala, "TES! TES!", 1420, 300, { warna: C.airT, rot: 6, uk: 96 })
      + KP.efekKata(T, t.jadi + 0.1, "COPOT!", 960, 300, { warna: C.kuning, rot: -5 });
  }
  // S8 close-up tangki: yang didinginin AIR, bukan udara
  const tebeS8 = animAbs([{ t: t.yang - 0.3, pose: "berpikir" }, { t: t.bukan, pose: "bingung" }, { t: t.air - 0.1, pose: "menjelaskan", tanda: "!" }], 8);
  function s8(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[t.yang - 0.3, t.airD, { cx: 1000, cy: 540, z: 1.1 }, (x) => x]]);
    const k = halus(lin(T, t.air - 0.1, t.air + 0.8)), muka = 560 + Math.sin(T * 2.4) * 8;
    let tg = `<rect width="1920" height="1080" fill="#2C3354"/><rect y="880" width="1920" height="200" fill="#232945"/>`;
    for (let i = 0; i < 6; i++) tg += `<rect x="${i * 340 - 40}" y="120" width="26" height="760" fill="#38406A"/>`;
    tg += `<rect x="620" y="300" width="640" height="600" rx="70" fill="${C.logamT}" opacity=".95"/><rect x="650" y="330" width="580" height="540" rx="54" fill="#E7F3FA"/>`;
    const air = (y0, w) => `<path d="M650 ${f1(y0)} Q800 ${f1(y0 - 20 + Math.sin(T * 3) * 10)} 940 ${f1(y0)} T1230 ${f1(y0)} L1230 816 Q1230 870 1176 870 L704 870 Q650 870 650 816Z" fill="${w}"/>`;
    tg += air(muka, C.balik) + (k > 0 ? air(lerp(880, muka, k), C.dingin) + `<rect x="650" y="${f1(lerp(880, muka, k) - 6)}" width="580" height="10" fill="${C.dinginT}" opacity="${(0.8 * (1 - k)).toFixed(2)}"/>` : "");
    for (let i = 0; i < 8; i++) { const u = (T * 0.3 + i / 8) % 1; tg += `<circle cx="${700 + i * 66}" cy="${f1(860 - u * 280)}" r="${f1(6 + (i % 3) * 3)}" fill="#FFFFFF" opacity="${(0.45 * (1 - u)).toFixed(2)}"/>`; }
    // bunga es di tepi tangki
    for (let i = 0; i < 14; i++) { const a = i / 14, x = 640 + (i % 2 ? 0 : 600), y = 340 + a * 520, kk = cl(k * 1.6 - a * 0.6); if (kk <= 0) continue; tg += `<g transform="translate(${x} ${f1(y)}) scale(${(kk * (0.6 + (i % 3) * 0.2)).toFixed(2)})"><path d="M0 -26 L0 26 M-22 -13 L22 13 M-22 13 L22 -13" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/></g>`; }
    tg += `<rect x="760" y="230" width="360" height="80" rx="16" fill="${C.logam}"/><rect x="900" y="160" width="80" height="80" fill="${C.logamG}"/>`;
    // ikon "udara" dicoret
    const ud = cl(lin(T, t.bukan - 0.3, t.bukan)) * (1 - lin(T, t.air + 0.4, t.air + 0.9)), xk = halus(lin(T, t.bukan + 0.3, t.bukan + 0.7));
    let udara = "";
    if (ud > 0) {
      udara = `<g opacity="${ud.toFixed(3)}" transform="translate(1520 360)"><circle r="130" fill="#FFFFFF" opacity=".16"/>` + [0, 1, 2].map((i) => `<path d="M-80 ${-40 + i * 40} q40 -26 80 0 t80 0" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linecap="round" stroke-dasharray="200" stroke-dashoffset="${f1(-T * 120 % 200)}"/>`).join("")
        + `<path d="M-100 -100 L${f1(-100 + 200 * xk)} ${f1(-100 + 200 * xk)} M100 -100 L${f1(100 - 200 * xk)} ${f1(-100 + 200 * xk)}" stroke="${C.merah}" stroke-width="22" stroke-linecap="round"/></g>`;
    }
    return KP.kamera(svg(tg + udara) + KP.tebe(tebeS8(T), 380, 960, 430), c) + kartuNama(T, t.air, "AIR", { y: 380, uk: 120, warna: C.dingin, b: t.airD - 0.4 });
  }
  // S9–S10 pipa air dingin naik ke tiap lantai, AHU muncul
  function s9(T) {
    const yF = dW(0, lerp(60, -NL * TL - 40, pAC(T).naik)).y;
    const c = KP.jalur(T, { cx: 760, cy: 900, z: 1.7 }, [[t.dipompa - 0.3, t.lantai + 1.0, { cx: 700, cy: 560, z: 1.15 }], [t.lantai - 0.3, t.kotak + 0.3, { cx: 960, cy: 540, z: 1.0 }]]);
    c.cy = lerp(c.cy, Math.min(c.cy, yF + 160), halus(lin(T, t.dipompa, t.naik)) * (1 - halus(lin(T, t.lantai - 0.2, t.lantai + 0.9))));
    return KP.kamera(svg(duniaAC(T)), c);
  }
  // S11 close-up AHU tembus pandang: kipas raksasa, udara panas lewat pipa air dingin → adem
  const tebeS11 = animAbs([{ t: t.udaranya - 0.3, pose: "mengipas" }, { t: t.adem, pose: "bangga" }], 6);
  function s11(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.12 }, [[t.kotak - 0.2, t.kipas + 0.5, { cx: 900, cy: 520, z: 1.0 }], [t.udaranya, t.hangat, { cx: 1080, cy: 540, z: 1.04 }, (x) => x]]);
    const tembus = halus(lin(T, t.kipas - 0.2, t.kipas + 0.4)), angin = lin(T, t.niup - 0.2, t.niup + 0.3), lewat = lin(T, t.pipa2 - 0.3, t.pipa2 + 0.4), keluar = lin(T, t.udaranya - 0.2, t.adem);
    const hangat = lin(T, t.airnya, t.hangat + 0.3);
    let s = `<rect width="1920" height="1080" fill="${C.dinding2}"/><rect y="0" width="1920" height="220" fill="${C.plat}"/><rect y="200" width="1920" height="24" fill="${C.platG}"/>`;
    s += `<rect x="1300" y="224" width="700" height="900" fill="${mix(C.dinding, C.dinginT, keluar * 0.5)}"/>`;
    // kotak AHU
    s += `<rect x="260" y="300" width="1000" height="520" rx="30" fill="${C.logamG}"/><rect x="280" y="320" width="960" height="480" rx="20" fill="#39405E"/>`;
    // kipas raksasa
    s += `<circle cx="480" cy="560" r="200" fill="${C.rangka}"/>${M.kipas(480, 560, 180, T, { laju: 1.6 })}`;
    // koil pipa air dingin (zig-zag) di tengah
    const wc = mix(C.dingin, C.balik, hangat * 0.7);
    let koil = "M760 350 "; for (let i = 0; i < 8; i++) koil += `L${i % 2 ? 760 : 980} ${350 + i * 56} L${i % 2 ? 760 : 980} ${406 + i * 56} `;
    s += `<path d="${koil}" fill="none" stroke="${mix(C.logamG, wc, 0.4)}" stroke-width="30" stroke-linejoin="round"/><path d="${koil}" fill="none" stroke="${wc}" stroke-width="18" stroke-linejoin="round"/><path d="${koil}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="12 30" stroke-dashoffset="${f1(-T * 90)}" opacity=".8"/>`;
    // pipa masuk (dingin) & keluar (balik) dari atas
    s += `<rect x="790" y="0" width="34" height="356" fill="${C.dingin}"/><rect x="${f1(940)}" y="0" width="34" height="${f1(810 - 0)}" fill="${wc}" opacity=".0"/>`;
    s += `<path d="M960 798 L960 860 L1240 860 L1240 0" fill="none" stroke="${mix(C.logamG, wc, 0.4)}" stroke-width="40"/><path d="M960 798 L960 860 L1240 860 L1240 0" fill="none" stroke="${mix(C.dingin, C.balik, hangat)}" stroke-width="24"/>`
      + `<path d="M960 798 L960 860 L1240 860 L1240 0" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-dasharray="12 34" stroke-dashoffset="${f1(T * 100)}" opacity=".7"/>`;
    s += `<rect x="790" y="0" width="34" height="356" fill="${C.dingin}"/><rect x="798" y="0" width="18" height="356" fill="#FFFFFF" opacity=".2"/>`;
    // panel depan (opaque → tembus pandang)
    if (tembus < 1) s += `<rect x="260" y="300" width="1000" height="520" rx="30" fill="${C.logam}" opacity="${(1 - tembus).toFixed(3)}"/>` + `<g opacity="${(1 - tembus).toFixed(3)}">${[0, 1, 2, 3, 4, 5].map((i) => `<rect x="320" y="${350 + i * 72}" width="880" height="14" rx="7" fill="${C.logamT}"/>`).join("")}</g>`;
    // panah udara: masuk merah (kiri) → koil → keluar biru (kanan)
    let pan = "";
    if (angin > 0) for (let i = 0; i < 9; i++) {
      const u = (T * 0.42 + i / 9) % 1, x = lerp(120, 1700, u), y = 420 + (i % 3) * 120 + Math.sin(u * 9 + i) * 10;
      const dingin = cl((x - 760) / 260) * lewat, w = mix(C.panas, C.dingin, dingin), maxU = lewat > 0 ? (keluar > 0 ? 1 : 0.62) : 0.36;
      if (u > maxU) continue;
      const op = angin * Math.min(1, u * 8, (maxU - u) * 8);
      pan += `<g transform="translate(${f1(x)} ${f1(y)})" opacity="${op.toFixed(2)}"><path d="M-60 0 L20 0" stroke="${w}" stroke-width="16" stroke-linecap="round"/><path d="M14 -20 L44 0 L14 20Z" fill="${w}"/></g>`;
    }
    // pengunjung yang kepanasan → adem (tidak mengipas lagi), kilau dingin
    const org = M.pengunjung(1520, 1010, 1.9, T, { warna: 2, tas: true }) + M.pengunjung(1720, 1030, 1.8, T, { warna: 4 });
    const kilau = keluar > 0 ? [[1480, 560], [1660, 620], [1800, 520], [1560, 700]].map(([x, y], k) => `<path d="M${x} ${y} l7 -18 l7 18 l18 7 l-18 7 l-7 18 l-7 -18 l-18 -7z" fill="#FFFFFF" opacity="${(keluar * (0.5 + 0.5 * Math.sin(T * 5 + k * 2))).toFixed(2)}"/>`).join("") : "";
    const tb = KP.tebe(tebeS11(T), 1440, 1070, 380, { op: halus(lin(T, t.udaranya - 0.4, t.udaranya + 0.1)) });
    return KP.kamera(svg(s + pan + org + kilau) + tb + svg(tetes(1500, 760, T, (1 - keluar) * lin(T, t.kotak, t.kotak + 0.3), 2, 140, 1)), c);
  }
  // S12 air hangat balik ke pabrik → didinginkan lagi (penampang, kamera ikut turun)
  function s12(T) {
    const c = KP.jalur(T, { cx: 620, cy: 560, z: 1.25 }, [[t.balik - 0.4, t.diPabrik, { cx: 640, cy: 840, z: 1.85 }], [t.diPabrik, t.lagi + 0.4, { cx: 660, cy: 860, z: 2.0 }, (x) => x]]);
    return KP.kamera(svg(duniaAC(T)) + KP.efekKata(T, t.lagi - 0.4, "SEJUK LAGI!", 600, 640, { warna: C.dinginT, uk: 70 }), c);
  }
  // S13 diagram putaran (loop) + eskalator kecil berputar
  function s13(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.08 }, [[t.muter - 0.3, t.terus, { cx: 960, cy: 540, z: 1.0 }, (x) => x]]);
    let s = `<rect width="1920" height="1080" fill="#26305A"/>`;
    for (let i = 0; i < 12; i++) s += `<circle cx="${(i * 173) % 1920}" cy="${(i * 311) % 1080}" r="${60 + (i % 4) * 30}" fill="#2E3A6C" opacity=".6"/>`;
    const x0 = 420, x1 = 1260, y0 = 230, y1 = 850, rr = 80;
    const d = `M${x0 + rr} ${y1} L${x1 - rr} ${y1} Q${x1} ${y1} ${x1} ${y1 - rr} L${x1} ${y0 + rr} Q${x1} ${y0} ${x1 - rr} ${y0} L${x0 + rr} ${y0} Q${x0} ${y0} ${x0} ${y0 + rr} L${x0} ${y1 - rr} Q${x0} ${y1} ${x0 + rr} ${y1}Z`;
    const P = 2 * (x1 - x0 + y1 - y0) - 8 * rr + 2 * Math.PI * rr;
    s += `<path d="${d}" fill="none" stroke="#1B2246" stroke-width="54"/>`;
    s += `<path d="M${x0} ${y1 - rr} L${x0} ${y0 + rr} Q${x0} ${y0} ${x0 + rr} ${y0} L${x1 - rr} ${y0}" fill="none" stroke="${C.dingin}" stroke-width="34"/><path d="M${x1 - rr} ${y0} Q${x1} ${y0} ${x1} ${y0 + rr} L${x1} ${y1 - rr} Q${x1} ${y1} ${x1 - rr} ${y1} L${x0 + rr} ${y1} Q${x0} ${y1} ${x0} ${y1 - rr}" fill="none" stroke="${C.balik}" stroke-width="34"/>`;
    s += `<path d="${d}" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-dasharray="16 40" stroke-dashoffset="${f1(T * 160 % P)}" opacity=".8"/>`;
    // tetes air berjalan di loop (warna mengikuti sisi)
    // pabrik (bawah kiri) & AHU (atas kanan)
    s += `<g transform="translate(${x0} ${y1})"><rect x="-150" y="-80" width="300" height="160" rx="24" fill="${C.logam}"/><rect x="-130" y="-60" width="110" height="120" rx="12" fill="${C.dingin}"/>${M.kipas(60, 0, 50, T, { laju: 2 })}</g>`;
    s += `<g transform="translate(${x1} ${y0})"><rect x="-130" y="-80" width="260" height="160" rx="24" fill="${C.logam}"/>${M.kipas(-40, 0, 56, T, { laju: 2 })}${M.hembus(120, 0, 1, T, 1)}</g>`;
    // eskalator kecil yang ikut muter
    const ek = halus(lin(T, t.eskalator - 0.4, t.eskalator + 0.2));
    s += `<g opacity="${ek.toFixed(3)}" transform="translate(0 ${f1((1 - ek) * 60)})">${M.eskalator(1420, 760, 0.62, T, { laju: 2.4, penampang: 1, naik: 300 })}</g>`;
    return KP.kamera(svg(s), c);
  }
  // S14 panas ke mana? → kondensor merah naik ke menara pendingin di atap
  const tebeS14 = animAbs([{ t: t.terus - 0.3, pose: "bingung" }, { t: t.menara, pose: "menjelaskan", tanda: "!" }], 3);
  function s14(T) {
    const c = KP.jalur(T, { cx: 1100, cy: 860, z: 1.6 }, [[t.dibuang - 0.2, t.atap + 0.4, { cx: 1180, cy: 420, z: 1.45 }], [t.menara - 0.2, t.ini, { cx: 1220, cy: 330, z: 1.7 }, (x) => x]]);
    const top = dW(0, -NL * TL - 40), tb = KP.tebe(tebeS14(T), 1050, top.y - 10, 108, { op: halus(lin(T, t.dibuang, t.atap)) });
    return KP.kamera(svg(duniaAC(T)) + tb, c) + KP.efekKata(T, t.menara + 0.2, "WUSSS!", 1300, 250, { warna: "#FFFFFF", uk: 90 });
  }
  // S15 nama asli: AC SENTRAL, jantung dingin berdenyut
  function s15(T) {
    const c = KP.jalur(T, { cx: 960, cy: 500, z: 1.06 }, [[t.ini - 0.3, t.pantesan, { cx: 940, cy: 540, z: 0.94 }, (x) => x]]);
    return KP.kamera(svg(duniaAC(T)), c) + kartuNama(T, t.ini + 0.6, "AC SENTRAL", { y: 150 });
  }
  // S16 masuk mal = masuk kulkas raksasa
  const tebeS16 = animAbs([{ t: t.pantesan - 0.3, pose: "mengipas", jalan: [t.pantesan - 0.3, t.kulkas - 0.2] }, { t: t.kulkas - 0.1, pose: "tertawa", loncat: true }, { t: t.gedungmu + 0.2, pose: "bangga" }], 12);
  function s16(T) {
    const c = KP.jalur(T, { cx: 760, cy: 560, z: 1.12 }, [[t.pantesan - 0.3, t.kulkas, { cx: 1080, cy: 560, z: 1.12 }, (x) => x], [t.gedungmu - 0.2, t.gedungmu + 1.4, { cx: 1100, cy: 520, z: 0.92 }]]);
    const x = lerp(380, 1240, halus(lin(T, t.pantesan - 0.3, t.kulkas - 0.1))), dingin = halus(lin(T, t.masuk + 0.2, t.kulkas + 0.2));
    const buka = halus(lin(T, t.masuk - 0.5, t.masuk + 0.1)) * (1 - halus(lin(T, t.kulkas + 0.8, t.kulkas + 1.4)));
    let s = `<rect width="2400" height="1080" x="-200" fill="#F2A77E"/>` + M.gelombangPanas(0, 200, 820, 900, T, 1) + `<rect x="-200" y="900" width="1100" height="200" fill="#C9805E"/>`;
    s += `<rect x="880" y="0" width="1400" height="1080" fill="${mix(C.dinding, "#D9F1FF", 0.6)}"/><rect x="880" y="900" width="1400" height="200" fill="#B9D7E6"/>` + M.gedungMal(1700, 1130, 1.2, T, { lantai: 2, maks: 2, ramai: 0.8, penampang: 1, atap: 0 }).replace(/^/, "") ;
    s += `<rect x="860" y="140" width="40" height="770" fill="${C.logamG}"/>`;
    // pintu kaca geser
    s += `<rect x="${f1(880 - buka * 180)}" y="160" width="180" height="740" fill="${C.kaca}" opacity=".45"/><rect x="${f1(880 + buka * 180)}" y="160" width="180" height="740" fill="${C.kaca}" opacity=".45"/>`;
    s += M.hembus(900, 400, -1, T, buka, "#FFFFFF") + M.hembus(900, 600, -1, T + 0.3, buka, "#FFFFFF");
    const tb = KP.tebe(tebeS16(T), x, 1000, 470, {});
    const [hx, hy] = tP(x, 1000, 470, 200, 200);
    const es = dingin > 0 ? [[-170, -120], [160, -150], [-200, 60], [190, 40], [-60, -230], [90, 140]].map(([a, b], k) => `<g transform="translate(${f1(hx + a)} ${f1(hy + b + Math.sin(T * 3 + k) * 10)}) scale(${(dingin * (0.7 + 0.3 * Math.sin(T * 4 + k))).toFixed(2)})"><path d="M0 -22 L0 22 M-19 -11 L19 11 M-19 11 L19 -11" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/></g>`).join("") : "";
    const getar = dingin > 0 && T < t.gedungmu ? Math.sin(T * 60) * 3 * dingin : 0;
    return KP.kamera(svg(s) + `<div style="position:absolute;inset:0;transform:translateX(${f1(getar)}px)">${tb}</div>` + svg(es + (dingin > 0 ? `<rect x="880" width="1400" height="1080" fill="#BFE8FF" opacity="${(0.12 * dingin).toFixed(3)}"/>` : "")), c)
      + KP.efekKata(T, t.kulkas + 0.1, "BRRR!", 1360, 260, { warna: C.dinginT });
  }

  BABF[3] = {
    judul: "Panas & pengap", sorot: "pengap",
    get fase() { const A = babA(3); return [{ u: 0, label: "MASALAH" }, { u: t.jadi - A, label: "SOLUSI", judul: "Pabrik dingin", sorot: "dingin" }, { u: t.ini + 0.6 - A, label: "SOLUSI", judul: "AC sentral", sorot: "sentral" }]; },
    get adegan() {
      const A = babA(3), m = (x) => x - A;
      return [
        { u: 0, f: (T) => s1(T) },
        { u: m(t.lima - 0.2), tr: "dorong", d: 0.5, f: (T) => s2(T) },
        { u: m(t.rambut - 0.18), tr: "dorong", d: 0.45, f: (T) => s3(T) },
        { u: m(t.gampang - 0.1), tr: "geser", d: 0.5, f: (T) => s4(T) },
        { u: m(t.bayangin - 0.05), tr: "dorong", d: 0.45, f: (T) => s5(T) },
        { u: m(t.yang - 0.15), tr: "dorong", d: 0.45, f: (T) => s8(T) },
        { u: m(t.airD - 0.15), tr: "dorong", d: 0.45, f: (T) => s9(T) },
        { u: m(t.kotak - 0.25), tr: "dorong", d: 0.45, f: (T) => s11(T) },
        { u: m(t.balik - 0.3), tr: "dorong", d: 0.45, f: (T) => s12(T) },
        { u: m(t.muter - 0.25), tr: "dorong", d: 0.45, f: (T) => s13(T) },
        { u: m(t.terus - 0.2), tr: "dorong", d: 0.45, f: (T) => s14(T) },
        { u: m(t.ini - 0.08), tr: "dorong", d: 0.45, f: (T) => s15(T) },
        { u: m(t.pantesan - 0.12), tr: "geser", d: 0.5, f: (T) => s16(T) },
      ];
    },
    get efek() {
      const A = babA(3);
      return [{ u: t.berisik - A, sfx: "bzzt", vol: 0.35 }, { u: t.kepala - A, sfx: "tetes", vol: 0.5 }, { u: t.jadi + 0.1 - A, sfx: "brak", vol: 0.4 },
        { u: t.air - A, sfx: "ding", vol: 0.4 }, { u: t.menara + 0.2 - A, sfx: "wus", vol: 0.4 }, { u: t.ini + 0.6 - A, sfx: "pop", vol: 0.45 }, { u: t.kulkas + 0.1 - A, sfx: "cring", vol: 0.4 }];
    },
  };
})();
