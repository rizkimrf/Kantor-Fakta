/* ===== SET E-TOLL — GERBANG TOL HIJAU + PENAMPANG KARTU "LISTRIK PINJAMAN" (Kiki, 1 Des 2026, video T-02 e-toll) =====
 * Muat SETELAH aset-set.js (dan tebe-rig.js, tokoh-nadia.js). Dipakai bersama studio-aset/cetakan-shorts (CS.duniaJalan: permukaan jalan y=0).
 * Palet HIJAU TOL + ORANYE + PUTIH (beda dari S-1 eskalator salem/abu-biru & mal). Gaya datar tanpa garis hitam di set.
 * TANPA tulisan/angka/logo/merek (kartu generik netral, bukan kartu bank mana pun). Fungsi murni waktu t → string SVG (koordinat dunia).
 *  ETOLL.C                                    palet
 *  gerbangTol(x,y,s,t,o)                      gerbang: pulau beton, kios, atap kanopi + tiang, tiang pembaca (kartu ditempel di sini),
 *                                             lampu lalu lintas, palang. o:{buka 0..1, lampu 0..1 (0 merah → 1 hijau), medan 0..1, kartu 0..1
 *                                             (kartu menempel di pembaca), atap:true, kanopiKiri, kanopiKanan, kios:true, tiangAtap:true}. Titik pembaca: ETOLL.titikPembaca(x,y,s)
 *  pembaca(x,y,s,t,o)                         kotak pembaca kartu (layar polos + lampu kecil), o:{nyala 0..1, medan 0..1, kartu 0..1, ok 0..1}
 *  kartu(x,y,s,rot,t,o)                       kartu e-money generik 340x214 (pusat). o:{tembus 0..1 (penampang: kumparan antena + chip),
 *                                             nyala 0..1 (chip menyala), arus 0..1 (arus mengalir di kumparan), jawab 0..1 (kedip balasan/load modulation),
 *                                             tekuk 0..1 (kartu ditekuk), putus 0..1 (kawat putus + retak + percikan), lilitan (4), warna}
 *  medan(x,y,s,t,o)                           gelombang/garis medan magnet dari pembaca. o:{kuat 0..1, arah (derajat, 0 = ke kanan), jangkau (px), gaya 'gelombang'|'garis'}
 *  mobil(x,y,s,t,o)                           mobil sederhana tampak samping (hadap kanan), o:{warna, laju (px/dtk, roda berputar), lengan 0..1 + lenganKe [dx,dy] (tangan sopir
 *                                             menjulur keluar jendela memegang kartu), sopir:true}
 */
(function (root) {
  const f1 = (v) => (Math.round(v * 10) / 10).toString();
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, k) => a + (b - a) * k;
  const halus = (x) => { x = cl(x); return x * x * x * (x * (x * 6 - 15) + 10); };
  const C = {
    HIJAU: "#1F8A5B", HIJAU2: "#176B47", HIJAU3: "#0F4C33", HIJAU4: "#3DBE80", HIJAUM: "#A8E6C4",
    ORANYE: "#FF8A3D", ORANYE2: "#E56F22", ORANYE3: "#FFB27A", PUTIH: "#FFFFFF", KREM: "#F7F4EC", ABU: "#C9CFD6", ABU2: "#9AA3AE", ABU3: "#5E6573",
    BETON: "#D9DDD3", BETON2: "#B7BDB2", KUNING: "#FFC93C", KUNING2: "#FFE38A", MERAH: "#E8483B", LAMPUH: "#3DFF9A", GELAP: "#16202A",
    KARTU: "#EEF1F4", KARTU2: "#D6DCE3", KAWAT: "#C98A3A", KAWATN: "#FFD34D", CHIP: "#E0B54A", CHIP2: "#B88A2A", MEDAN: "#7FE8FF",
  };
  let _id = 0; const uid = (p) => `${p}e${++_id}`;

  // ---------- pembaca kartu ----------
  function pembaca(x, y, s, t, o = {}) {
    const ny = cl(o.nyala || 0), ok = cl(o.ok || 0), md = cl(o.medan || 0);
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">`;
    g += `<rect x="-78" y="-120" width="156" height="200" rx="26" fill="${C.HIJAU3}"/><rect x="-66" y="-108" width="132" height="176" rx="20" fill="${C.HIJAU2}"/>`;
    g += `<rect x="-50" y="-92" width="100" height="60" rx="10" fill="${C.GELAP}"/><rect x="-50" y="-92" width="100" height="60" rx="10" fill="${C.LAMPUH}" opacity="${(0.15 + 0.55 * ok).toFixed(3)}"/>`;
    // area tempel (ikon gelombang generik, bukan tulisan)
    g += `<rect x="-52" y="-16" width="104" height="70" rx="14" fill="${C.HIJAU}"/>`;
    for (let i = 0; i < 3; i++) g += `<path d="M${-14 + i * 12} 4 q12 15 0 30" fill="none" stroke="${C.HIJAUM}" stroke-width="5" stroke-linecap="round" opacity="${(0.5 + 0.5 * md * (0.5 + 0.5 * Math.sin(t * 9 - i))).toFixed(3)}"/>`;
    g += `<circle cx="0" cy="-104" r="0"/><circle cx="56" cy="-100" r="7" fill="${ny > 0.5 ? C.LAMPUH : C.ORANYE}" opacity="${(0.6 + 0.4 * ny).toFixed(3)}"/>`;
    if (ny > 0.01) g += `<rect x="-60" y="-26" width="120" height="90" rx="18" fill="${C.LAMPUH}" opacity="${(0.18 * ny).toFixed(3)}"/>`;
    if (o.kartu > 0.001) g += kartu(0, 18 + (1 - o.kartu) * 0, 0.34, -4, t, { a: o.kartu });
    return g + `</g>`;
  }
  const titikPembaca = (x, y, s) => [x + 260 * s, y - 330 * s];

  // ---------- gerbang tol (tampak samping-depan; tanah y=0) ----------
  function gerbangTol(x, y, s, t, o = {}) {
    const buka = halus(o.buka || 0), lampu = cl(o.lampu ?? 0), kiri = o.kanopiKiri ?? -900, kanan = o.kanopiKanan ?? 1500;
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">`;
    if (o.atap !== false) { // kanopi hijau-putih + tiang
      g += `<rect x="${kiri}" y="-1080" width="${kanan - kiri}" height="150" fill="${C.HIJAU}"/><rect x="${kiri}" y="-950" width="${kanan - kiri}" height="26" fill="${C.HIJAU3}" opacity=".5"/>`;
      g += `<rect x="${kiri}" y="-1100" width="${kanan - kiri}" height="28" fill="${C.PUTIH}"/>`;
      for (let xx = kiri + 120; xx < kanan; xx += 330) g += `<rect x="${xx}" y="-1066" width="190" height="110" rx="12" fill="${C.HIJAU2}"/>`; // panel polos (tanpa tulisan)
      for (let k = 0; k < 4; k++) g += `<circle cx="${f1(kiri + 200 + k * (kanan - kiri - 400) / 3)}" cy="-925" r="16" fill="${C.KUNING2}" opacity=".9"/>`;
      if (o.tiangAtap !== false) g += `<rect x="-130" y="-930" width="60" height="930" fill="${C.BETON2}"/><rect x="-130" y="-930" width="16" height="930" fill="${C.PUTIH}" opacity=".35"/>`;
    }
    // pulau beton bergaris oranye-putih
    g += `<rect x="-420" y="-46" width="620" height="60" rx="10" fill="${C.BETON}"/>`;
    for (let xx = -420; xx < 200; xx += 62) g += `<rect x="${xx}" y="-14" width="31" height="28" fill="${(xx / 62) % 2 ? C.ORANYE : C.PUTIH}"/>`;
    // kios petugas (o.kios:false bila menutupi mobil)
    if (o.kios !== false) g += `<rect x="-380" y="-560" width="300" height="520" rx="18" fill="${C.KREM}"/><rect x="-360" y="-500" width="260" height="190" rx="12" fill="${C.HIJAUM}" opacity=".55"/>`
      + `<rect x="-400" y="-600" width="340" height="60" rx="14" fill="${C.HIJAU}"/><rect x="-380" y="-240" width="300" height="20" fill="${C.HIJAU2}" opacity=".4"/>`;
    // tiang pembaca + pembaca
    g += `<rect x="236" y="-560" width="48" height="520" rx="10" fill="${C.ABU}"/><rect x="236" y="-560" width="14" height="520" fill="${C.PUTIH}" opacity=".4"/>`;
    g += pembaca(260, -330, 1, t, { nyala: o.medan > 0.2 ? o.medan : 0, medan: o.medan || 0, kartu: o.kartu || 0, ok: lampu });
    // lampu lalu lintas di puncak tiang (di atas pembaca)
    g += `<rect x="200" y="-720" width="120" height="150" rx="22" fill="${C.GELAP}"/>`
      + `<circle cx="260" cy="-682" r="26" fill="${C.MERAH}" opacity="${(0.25 + 0.75 * (1 - lampu)).toFixed(3)}"/><circle cx="260" cy="-610" r="26" fill="${C.LAMPUH}" opacity="${(0.2 + 0.8 * lampu).toFixed(3)}"/>`;
    if (lampu > 0.01) g += `<circle cx="260" cy="-610" r="54" fill="${C.LAMPUH}" opacity="${(0.25 * lampu).toFixed(3)}"/>`;
    if (lampu < 0.99) g += `<circle cx="260" cy="-682" r="54" fill="${C.MERAH}" opacity="${(0.22 * (1 - lampu)).toFixed(3)}"/>`;
    // palang: poros di tiang palang, lengan ke kanan (lajur), naik saat buka
    const px = 440, py = -230, rot = -82 * buka;
    g += `<rect x="${px - 40}" y="${py - 30}" width="80" height="${-py - 16}" rx="12" fill="${C.HIJAU3}"/><rect x="${px - 54}" y="${py - 54}" width="108" height="70" rx="16" fill="${C.HIJAU}"/>`;
    g += `<g transform="rotate(${f1(rot)} ${px} ${py - 18})"><rect x="${px}" y="${py - 34}" width="760" height="32" rx="16" fill="${C.PUTIH}"/>`;
    for (let k = 0; k < 5; k++) g += `<rect x="${px + 60 + k * 140}" y="${py - 34}" width="68" height="32" fill="${C.ORANYE}"/>`;
    g += `<circle cx="${px + 740}" cy="${py - 18}" r="10" fill="${C.MERAH}"/></g><circle cx="${px}" cy="${py - 18}" r="18" fill="${C.ABU}"/>`;
    return g + `</g>`;
  }

  // ---------- medan magnet dari pembaca ----------
  function medan(x, y, s, t, o = {}) {
    const k = cl(o.kuat ?? 1); if (k <= 0.001) return "";
    const R = o.jangkau || 420, a = o.arah || 0;
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(a)}) scale(${s})" opacity="${k.toFixed(3)}">`;
    if (o.gaya === "garis") { // garis medan: lengkung tertutup keluar-masuk pembaca, panah bergerak (dash)
      for (let i = 1; i <= 4; i++) { const w = R * i / 4, h = 70 + 55 * i;
        g += `<path d="M0 ${-24} C${f1(w * 0.6)} ${-h} ${f1(w)} ${f1(-h * 0.5)} ${f1(w)} 0 C${f1(w)} ${f1(h * 0.5)} ${f1(w * 0.6)} ${h} 0 24" fill="none" stroke="${C.MEDAN}" stroke-width="${f1(7 - i)}" stroke-dasharray="22 16" stroke-dashoffset="${f1(-t * 90)}" opacity="${(1 - i * 0.16).toFixed(3)}" stroke-linecap="round"/>`; }
    } else { // gelombang bolak-balik: busur mengembang & memudar
      for (let i = 0; i < 6; i++) { const r = ((t * 220 + i * R / 6) % R) + 20, op = (1 - r / R) * 0.9;
        g += `<path d="M${f1(r * Math.cos(-0.75))} ${f1(r * Math.sin(-0.75))} A${f1(r)} ${f1(r)} 0 0 1 ${f1(r * Math.cos(0.75))} ${f1(r * Math.sin(0.75))}" fill="none" stroke="${C.MEDAN}" stroke-width="${f1(12 - 6 * r / R)}" stroke-linecap="round" opacity="${op.toFixed(3)}"/>`; }
    }
    return g + `</g>`;
  }

  // ---------- kartu generik + penampang ----------
  const KW = 170, KH = 107; // setengah lebar/tinggi
  function kartu(x, y, s, rot, t, o = {}) {
    const tb = cl(o.tembus || 0), ny = cl(o.nyala || 0), ar = cl(o.arus || 0), jw = cl(o.jawab || 0), tk = cl(o.tekuk || 0), pt = cl(o.putus || 0), a = o.a ?? 1;
    // lengkung tekuk: titik (px,py) → kartu melengkung di garis tengah x=0 (ditekuk ke atas)
    const wp = (px, py) => { const u = px / KW; return [px * (1 - 0.06 * tk), py - tk * 70 * (1 - u * u)]; };
    const P = (px, py) => { const [a1, b1] = wp(px, py); return `${f1(a1)} ${f1(b1)}`; };
    const tepi = (r) => { // garis tepi kartu (rounded rect) sebagai daftar titik, mengikuti tekuk
      const pts = []; const L = KW - r, T = KH - r;
      for (let xx = -L; xx <= L; xx += 10) pts.push([xx, -KH]);
      for (let i = 0; i <= 6; i++) { const q = -Math.PI / 2 + i * Math.PI / 12; pts.push([L + r * Math.cos(q), -T + r * Math.sin(q)]); }
      for (let yy = -T; yy <= T; yy += 10) pts.push([KW, yy]);
      for (let i = 0; i <= 6; i++) { const q = i * Math.PI / 12; pts.push([L + r * Math.cos(q), T + r * Math.sin(q)]); }
      for (let xx = L; xx >= -L; xx -= 10) pts.push([xx, KH]);
      for (let i = 0; i <= 6; i++) { const q = Math.PI / 2 + i * Math.PI / 12; pts.push([-L + r * Math.cos(q), T + r * Math.sin(q)]); }
      for (let yy = T; yy >= -T; yy -= 10) pts.push([-KW, yy]);
      for (let i = 0; i <= 6; i++) { const q = Math.PI + i * Math.PI / 12; pts.push([-L + r * Math.cos(q), -T + r * Math.sin(q)]); }
      return pts;
    };
    const jalur = (pts) => pts.map((p, i) => (i ? "L" : "M") + P(p[0], p[1])).join(" ");
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot || 0)}) scale(${s})" opacity="${a.toFixed(3)}">`;
    g += `<path d="${jalur(tepi(18))} Z" transform="translate(6 10)" fill="${C.GELAP}" opacity=".22"/>`;
    g += `<path d="${jalur(tepi(18))} Z" fill="${o.warna || C.KARTU}"/>`;
    // muka kartu (memudar saat tembus): pita hijau-oranye generik + chip kontak
    const muka = 1 - 0.82 * tb;
    g += `<g opacity="${muka.toFixed(3)}"><path d="M${P(-KW + 4, 30)} L${P(KW - 4, -20)} L${P(KW - 4, 30)} L${P(-KW + 4, 80)} Z" fill="${C.HIJAU4}" opacity=".55"/>`
      + `<path d="M${P(-KW + 4, 62)} L${P(KW - 4, 12)} L${P(KW - 4, 34)} L${P(-KW + 4, 84)} Z" fill="${C.ORANYE3}" opacity=".7"/>`
      + `<circle cx="${P(120, -60).split(" ")[0]}" cy="${P(120, -60).split(" ")[1]}" r="22" fill="${C.KARTU2}"/></g>`;
    // penampang: kumparan kawat keliling + chip
    if (tb > 0.01) {
      const n = o.lilitan || 4, cx0 = -98, cy0 = -6;
      g += `<path d="${jalur(tepi(18))} Z" fill="${C.HIJAU3}" opacity="${(0.55 * tb).toFixed(3)}"/>`;
      const loop = (i) => { const ins = 16 + i * 9; return tepi(Math.max(4, 16 - i * 2)).map(([px, py]) => [px * (KW - ins) / KW, py * (KH - ins) / KH]); };
      for (let i = 0; i < n; i++) {
        const pts = loop(i);
        // putus: buang titik di sekitar garis tekuk atas (x≈0, y<0)
        const pot = []; let cur = [];
        for (const p of pts) { if (pt > 0.3 && Math.abs(p[0]) < 7 && p[1] < 0) { if (cur.length) pot.push(cur); cur = []; } else cur.push(p); }
        if (cur.length) pot.push(cur);
        for (const c of pot) {
          const d = c.map((p, j) => (j ? "L" : "M") + P(p[0], p[1])).join(" ");
          g += `<path d="${d}" fill="none" stroke="${C.KAWAT}" stroke-width="3.4" stroke-linejoin="round" opacity="${tb.toFixed(3)}"/>`;
          const nyalaKawat = ar * (1 - pt);
          if (nyalaKawat > 0.01) g += `<path d="${d}" fill="none" stroke="${C.KAWATN}" stroke-width="5" stroke-dasharray="14 22" stroke-dashoffset="${f1(-t * 160 - i * 9)}" stroke-linecap="round" opacity="${(nyalaKawat * tb * (jw > 0.01 ? 0.55 + 0.45 * (Math.sin(t * 40) > 0 ? 1 : 0) * jw + 0.45 * (1 - jw) : 1)).toFixed(3)}"/>`;
        }
      }
      // kaki kumparan → chip
      g += `<path d="M${P(-KW + 16, -6)} L${P(cx0 - 26, -6)} M${P(-KW + 16 + 9 * (n - 1), 14)} L${P(cx0 - 26, 14)}" stroke="${C.KAWAT}" stroke-width="3.4" opacity="${tb.toFixed(3)}"/>`;
      // chip
      const [chx, chy] = wp(cx0, cy0);
      if (ny > 0.01) g += `<circle cx="${f1(chx)}" cy="${f1(chy)}" r="${f1(40 + 14 * Math.sin(t * 12) * ny)}" fill="${C.KUNING2}" opacity="${(0.45 * ny).toFixed(3)}"/><circle cx="${f1(chx)}" cy="${f1(chy)}" r="70" fill="${C.KUNING}" opacity="${(0.15 * ny).toFixed(3)}"/>`;
      g += `<g opacity="${tb.toFixed(3)}"><rect x="${f1(chx - 26)}" y="${f1(chy - 22)}" width="52" height="44" rx="7" fill="${ny > 0.5 ? C.KUNING : C.CHIP2}"/><rect x="${f1(chx - 17)}" y="${f1(chy - 13)}" width="34" height="26" rx="4" fill="${C.CHIP}"/>`;
      for (let k = 0; k < 4; k++) g += `<rect x="${f1(chx - 34)}" y="${f1(chy - 17 + k * 10)}" width="8" height="4" fill="${C.CHIP2}"/><rect x="${f1(chx + 26)}" y="${f1(chy - 17 + k * 10)}" width="8" height="4" fill="${C.CHIP2}"/>`;
      if (ny > 0.01) g += `<rect x="${f1(chx - 17)}" y="${f1(chy - 13)}" width="34" height="26" rx="4" fill="${C.PUTIH}" opacity="${(0.65 * ny * (0.7 + 0.3 * Math.sin(t * 20))).toFixed(3)}"/>`;
      g += `</g>`;
    }
    // garis lipat + retak + percikan saat putus
    if (tk > 0.05) g += `<path d="M${P(0, -KH)} L${P(0, KH)}" stroke="${C.PUTIH}" stroke-width="${f1(2 + 4 * tk)}" opacity="${(0.6 * tk).toFixed(3)}"/>`;
    if (pt > 0.01) {
      const [rx, ry] = wp(0, -KH + 34);
      g += `<path d="M${f1(rx)} ${f1(ry - 34)} l-10 18 l14 10 l-12 20 l10 14" fill="none" stroke="${C.MERAH}" stroke-width="5" stroke-linejoin="round" opacity="${pt.toFixed(3)}"/>`;
      for (let k = 0; k < 6; k++) { const q = k * Math.PI / 3 + t * 2, kd = 0.5 + 0.5 * Math.sin(t * 23 + k * 2.1), r0 = 16, r1 = 16 + 26 * kd;
        g += `<path d="M${f1(rx + r0 * Math.cos(q))} ${f1(ry + r0 * Math.sin(q))} L${f1(rx + r1 * Math.cos(q))} ${f1(ry + r1 * Math.sin(q))}" stroke="${k % 2 ? C.KUNING : C.ORANYE}" stroke-width="5" stroke-linecap="round" opacity="${(pt * kd).toFixed(3)}"/>`; }
    }
    return g + `</g>`;
  }

  // ---------- mobil sederhana (hadap kanan; roda di y=0) ----------
  function mobil(x, y, s, t, o = {}) {
    const c = o.warna || C.ORANYE, cg = o.warnaG || C.ORANYE2, put = (t * (o.laju || 0)) / 46 * 57.3;
    const roda = (cx) => `<g transform="rotate(${f1(put)} ${cx} -46)"><circle cx="${cx}" cy="-46" r="46" fill="${C.GELAP}"/><circle cx="${cx}" cy="-46" r="22" fill="${C.ABU}"/><rect x="${cx - 4}" y="-66" width="8" height="40" fill="${C.ABU2}"/></g>`;
    let g = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})"><ellipse cx="0" cy="4" rx="250" ry="18" fill="${C.GELAP}" opacity=".18"/>`;
    g += `<path d="M-230 -60 Q-236 -120 -180 -130 L-110 -136 L-60 -210 Q-44 -226 -6 -226 L96 -226 Q126 -226 146 -200 L190 -138 L222 -130 Q246 -118 242 -62 L238 -40 L-230 -40Z" fill="${c}"/>`;
    g += `<path d="M-230 -84 L242 -84 L240 -60 L-230 -60Z" fill="${cg}"/>`;
    g += `<path d="M-84 -140 L-42 -200 Q-34 -210 -18 -210 L24 -210 L24 -140Z" fill="#BFE6F0"/><path d="M40 -210 L92 -210 Q112 -210 126 -192 L164 -140 L40 -140Z" fill="#BFE6F0"/>`;
    if (o.sopir !== false) g += `<circle cx="70" cy="-176" r="24" fill="${C.GELAP}" opacity=".55"/><path d="M48 -140 q22 -26 44 0Z" fill="${C.GELAP}" opacity=".55"/>`;
    g += `<rect x="214" y="-120" width="26" height="20" rx="6" fill="${C.KUNING2}"/><rect x="-232" y="-118" width="18" height="18" rx="5" fill="${C.MERAH}"/>`;
    g += roda(-130) + roda(140);
    const l = cl(o.lengan || 0);
    if (l > 0.01) { // tangan sopir menjulur dari jendela dengan kartu
      const [dx, dy] = o.lenganKe || [190, -120], ex = 110 + dx * l, ey = -160 + dy * l;
      g += `<path d="M96 -162 Q${f1((96 + ex) / 2)} ${f1(Math.min(-162, ey) - 30 * l)} ${f1(ex)} ${f1(ey)}" fill="none" stroke="#F4C9A1" stroke-width="22" stroke-linecap="round"/><circle cx="${f1(ex)}" cy="${f1(ey)}" r="16" fill="#F4C9A1"/>`;
      g += kartu(ex + 18, ey - 14, 0.26, -12, t, {});
    }
    return g + `</g>`;
  }

  root.ASET = root.ASET || {};
  root.ASET.ETOLL = { C, pembaca, titikPembaca, gerbangTol, medan, kartu, mobil };
  root.ETOLL = root.ASET.ETOLL;
})(typeof window !== "undefined" ? window : globalThis);
