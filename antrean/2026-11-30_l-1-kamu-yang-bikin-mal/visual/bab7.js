/* bab7.js — HARUS KELUAR → TANGGA DARURAT → TOKO BESAR DI UJUNG (naskah.json adegan 118–128). Pemilik: Kiki (30 Nov 2026). Hanya ubah file ini.
 * Semua waktu = detik GLOBAL dari waktu kata (tk), diubah ke relatif bab lewat babA(7) secara malas (getter) karena BAB baru ada setelah file ini dimuat.
 * Helper dibungkus IIFE (tidak bentrok dengan bab lain). window.K78 dipakai bersama bab8.js (denah toko besar bersambung lintas bab).
 * Nasihat umum keselamatan: tanpa korban, tanpa api besar (asap & cahaya jingga samar saja). */
(function () {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-9%) supaya layar tidak monoton/tersendat (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.045 + 0.045 * Math.sin(T * 1.1)); return v; } });
  const C = M.C, mix = M.mix, oBack = KS.oBack;
  const f1 = (v) => Math.round(v * 10) / 10, f2 = (v) => Math.round(v * 100) / 100;
  // waktu kata (detik video global): kata pertama yang cocok setelah t0; cadangan = angka dari audio/waktu_kata.json
  const tk = (kata, t0, cad) => { const n = KS.norm(kata), k = W.kata.find((x) => x.m >= t0 - 0.3 && KS.norm(x.kata) === n); return k ? k.m : cad; };
  const pop = (T, t0, d = 0.4) => (T < t0 ? 0 : T > t0 + d ? 1 : oBack(lin(T, t0, t0 + d)));
  const R = (x, y, w, h, fill, o = "") => `<rect x="${f1(x)}" y="${f1(y)}" width="${f1(Math.max(0, w))}" height="${f1(Math.max(0, h))}" fill="${fill}" ${o}/>`;
  const G = (x, y, s, isi, op = 1) => `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f2(s)})" opacity="${f2(op)}">${isi}</g>`;

  // ---------- aset lokal ----------
  function bel(x, y, s, T, k) { // bel alarm merah + gelombang bunyi
    const gt = k * Math.sin(T * 40) * 5;
    let isi = `<g transform="rotate(${f1(gt)})"><circle cx="0" cy="0" r="46" fill="${C.merahG}"/><circle cx="0" cy="0" r="38" fill="${C.merah}"/><circle cx="-10" cy="-12" r="10" fill="#fff" opacity=".35"/><circle cx="0" cy="0" r="9" fill="${C.logamG}"/></g>`;
    for (let i = 0; i < 3 && k > 0; i++) { const u = (T * 1.6 + i / 3) % 1; isi += `<circle cx="0" cy="0" r="${f1(56 + u * 90)}" fill="none" stroke="${C.merah}" stroke-width="6" opacity="${f2(k * (1 - u) * 0.6)}"/>`; }
    return G(x, y, s, isi);
  }
  function tombolLift(x, y, s, nyala) {
    let isi = `<rect x="-34" y="-70" width="68" height="140" rx="12" fill="${C.logam}"/><rect x="-26" y="-62" width="52" height="124" rx="8" fill="${C.logamT}"/>`;
    isi += `<circle cx="0" cy="-26" r="18" fill="${mix("#9AA0AE", C.kuning, nyala)}"/><path d="M-8 -22 l8 -12 l8 12z" fill="${C.rangka}"/>`;
    isi += `<circle cx="0" cy="28" r="18" fill="#9AA0AE"/><path d="M-8 24 l8 12 l8 -12z" fill="${C.rangka}"/>`;
    if (nyala > 0) isi += `<circle cx="0" cy="-26" r="40" fill="${C.kuning}" opacity="${f2(0.35 * nyala)}"/>`;
    return G(x, y, s, isi);
  }
  function kabinLift(x, y, w, h, pintu, o = {}) { // (x,y) = tengah bawah kabin
    const L = x - w / 2, buka = halus(pintu) * (w / 2 - 10);
    let s = R(L, y - h, w, h, C.logamG) + R(L + 8, y - h + 8, w - 16, h - 16, o.dalam || "#FFF3D6");
    s += R(L + 8, y - h + 8, w / 2 - 8 - buka, h - 16, C.logam) + R(x + buka, y - h + 8, w / 2 - 8 - buka, h - 16, C.logamT);
    s += R(x - 2, y - h + 8, 4, h - 16, C.logamG, `opacity="${f2(1 - halus(pintu))}"`);
    return s;
  }
  function petugas(x, y, s, T, lambai) { // petugas keamanan: seragam biru tua + topi, tangan melambai ke arah keluar
    const a = -60 - 30 * lambai * (0.5 + 0.5 * Math.sin(T * 6));
    let isi = `<ellipse cx="0" cy="0" rx="24" ry="5" fill="${C.bayang}"/>` + R(-9, -54, 8, 54, "#1F2A44") + R(1, -54, 8, 54, "#1A2338");
    isi += `<rect x="-17" y="-112" width="34" height="64" rx="12" fill="#2C3E6B"/>` + R(-4, -108, 8, 30, "#F3E4CF");
    isi += `<g transform="translate(14 -100) rotate(${f1(a)})"><rect x="-5" y="0" width="10" height="46" rx="5" fill="#2C3E6B"/><circle cx="0" cy="48" r="7" fill="${C.kulit[1]}"/></g>`;
    isi += `<circle cx="0" cy="-128" r="16" fill="${C.kulit[1]}"/><path d="M-18 -134 q18 -22 36 0z" fill="#1F2A44"/>` + R(-20, -136, 44, 6, "#1F2A44") + `<circle cx="-12" cy="-90" r="4" fill="${C.kuning}"/>`;
    return G(x, y, s, isi);
  }
  const ikonEsk = (x, y, s) => G(x, y, s, `<rect x="-60" y="-60" width="120" height="120" rx="22" fill="${C.krem}"/><path d="M-40 30 h22 l40 -48 h22" stroke="${C.rangka}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="0" cy="-28" r="8" fill="${C.rangka}"/>`);
  const ikonToko = (x, y, s) => G(x, y, s, `<rect x="-60" y="-60" width="120" height="120" rx="22" fill="${C.krem}"/><path d="M-40 -24 h80 l-8 18 h-64z" fill="${C.toko[0]}"/><rect x="-34" y="-6" width="68" height="40" fill="${C.toko[1]}"/><rect x="-10" y="8" width="20" height="26" fill="${C.krem}"/>`);
  const silang = (x, y, s, k) => k <= 0 ? "" : G(x, y, s, `<path d="M-52 -52 L52 52 M52 -52 L-52 52" stroke="${C.merah}" stroke-width="16" stroke-linecap="round" stroke-dasharray="148" stroke-dashoffset="${f1(148 * (1 - k))}"/>`);
  function panahTurun(x, y, s, T, k) {
    let isi = "";
    for (let i = 0; i < 3; i++) { const u = (T * 1.2 + i / 3) % 1; isi += `<path d="M-50 ${f1(-60 + i * 50)} l50 40 l50 -40" stroke="${C.hijau}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="${f2(k * (0.35 + 0.65 * Math.sin(Math.PI * u)))}"/>`; }
    return G(x, y, s, isi);
  }
  function asapKoridor(x0, x1, y0, y1, T, k, seed = 1) { // gumpalan asap abu, depan berhenti di x1
    if (k <= 0) return ""; let s = "";
    for (let i = 0; i < 14; i++) { const r = ((i * 37 + seed * 11) % 17) / 17, xx = lerp(x0, x1, ((i * 0.13 + r * 0.4) % 1)) + Math.sin(T * 0.8 + i) * 14, yy = lerp(y0, y1, (i * 0.29 + r) % 1) + Math.cos(T * 0.6 + i * 2) * 10;
      s += `<circle cx="${f1(Math.min(xx, x1 - 40))}" cy="${f1(yy)}" r="${f1(50 + r * 50)}" fill="${C.asap}" opacity="${f2(k * (0.28 + 0.2 * r))}"/>`; }
    return s;
  }
  // koridor toko tampak samping (dunia lebar 2800): toko berderet, pintu tangga darurat di xPintu, tanda keluar di plafon
  function koridor(T, o = {}) {
    const xP = o.xPintu ?? 2350, lantai = 830, plafon = 190;
    let s = R(-400, 0, 3600, 1100, "#E9DCC6") + R(-400, plafon - 40, 3600, 40, C.plat) + R(-400, lantai, 3600, 300, "#CDBEA6") + R(-400, lantai, 3600, 10, C.dindingG);
    for (let j = 0; j < 8; j++) { const x = -300 + j * 330; if (x + 300 > xP - 120 && x < xP + 200) continue; const w = C.toko[j % C.toko.length];
      s += R(x, 300, 290, 530, mix("#FFF3D6", w, 0.22)) + `<path d="M${x - 6} 300 h302 l-14 40 h-274z" fill="${w}"/>` + R(x + 20, 380, 250, 8, mix(w, "#fff", 0.3)) + R(x + 30, 400, 40, 60, C.toko[(j + 2) % 7]) + R(x + 100, 410, 50, 50, C.toko[(j + 4) % 7]) + R(x + 180, 395, 44, 65, C.toko[(j + 5) % 7]); }
    for (let j = 0; j < 12; j++) s += R(-300 + j * 280, plafon + 4, 90, 8, "#FFF6D8", 'opacity=".9"');
    // dinding polos + pintu tangga darurat (warna netral, mudah terlewat)
    const sor = o.sorot || 0;
    s += R(xP - 140, 300, 320, 530, mix("#DCCFB8", "#F0E6D4", sor)) + R(xP - 80, 440, 200, 390, C.dindingG) + R(xP - 70, 450, 180, 380, mix("#B7B9C4", "#D6D9E2", sor)) + R(xP + 70, 630, 26, 10, C.logamG) + R(xP - 30, 480, 80, 60, C.kacaT, 'opacity=".8"');
    s += M.tandaKeluar(xP + 20, 395, 0.5, T, { nyala: o.nyalaPintu ?? 1 });
    if (sor > 0) s += `<ellipse cx="${xP + 20}" cy="640" rx="260" ry="330" fill="#FFF6C8" opacity="${f2(0.22 * sor)}"/><ellipse cx="${xP + 20}" cy="${lantai + 4}" rx="200" ry="24" fill="#FFF6C8" opacity="${f2(0.4 * sor)}"/>`;
    // rantai tanda keluar di plafon menuju pintu
    (o.tanda || []).forEach((tx, i) => { const ny = o.nyalaTanda ? o.nyalaTanda(i) : 1; s += R(tx - 3, plafon, 6, 40, C.rangka) + M.tandaKeluar(tx, plafon + 78, 0.5, T, { nyala: ny }) + (ny > 0.05 ? `<path d="M${tx + 50} ${plafon + 78} l26 0 m-12 -12 l12 12 l-12 12" stroke="${C.hijau}" stroke-width="6" fill="none" stroke-linecap="round" opacity="${f2(ny)}"/>` : ""); });
    return s;
  }
  // denah lantai tampak atas: toko kecil berderet, TOKO BESAR di dua ujung, pintu masuk di tengah bawah; titik "kamu" berjalan ke toko besar kanan
  function denahBesar(T, o = {}) {
    const ag = o.anchor || 0, k = o.jalan || 0, gelap = o.gelap || 0;
    const pxy = (q) => (q < 0.33 ? [0, lerp(300, 0, q / 0.33)] : [lerp(0, 600, (q - 0.33) / 0.67), 0]);
    const [px, py] = pxy(k);
    let s = `<rect x="-840" y="-340" width="1680" height="680" rx="30" fill="${C.dindingG}"/>` + R(-820, -320, 1640, 640, C.dinding) + R(-600, -70, 1200, 140, mix(C.dinding, "#fff", 0.45));
    for (let r = 0; r < 2; r++) for (let j = 0; j < 8; j++) {
      const x = -590 + j * 147.5, y = r ? 80 : -310; if (r && j >= 3 && j <= 4) continue; // celah pintu masuk
      const w = C.toko[(j * 2 + r) % 7], lewat = k > 0 ? cl((px - (x + 70)) / 50) * (py < 30 ? 1 : 0) : 0, terang = Math.max(lewat, o.semuaTerang || 0);
      s += `<rect x="${f1(x)}" y="${y}" width="135" height="230" rx="12" fill="${mix(mix(w, C.dinding, 0.6), w, terang)}"/>`;
      if (lewat > 0 && lewat < 1) s += `<rect x="${f1(x)}" y="${y}" width="135" height="230" rx="12" fill="#fff" opacity="${f2(0.35 * Math.sin(Math.PI * lewat))}"/>`;
    }
    // toko besar di kedua ujung
    for (const sx of [-1, 1]) {
      const cx = sx * 710, sk = 1 + 0.06 * (pop(T, o.tAnchor ?? 1e9, 0.5) - 1) + 0.0, warna = sx < 0 ? C.toko[3] : C.toko[0];
      s += `<g transform="translate(${cx} 0) scale(${f2(lerp(0.96, 1, ag) * (ag > 0 ? 1 : 1))})"><rect x="-100" y="-310" width="200" height="620" rx="18" fill="${mix(mix(warna, C.dinding, 0.65), warna, ag)}"/>` +
        `<rect x="-70" y="-250" width="140" height="80" rx="10" fill="#fff" opacity="${f2(0.25 + 0.2 * ag)}"/><rect x="-70" y="-120" width="140" height="240" rx="10" fill="#fff" opacity="${f2(0.15 + 0.15 * ag)}"/></g>`;
      if (ag > 0) s += `<rect x="${cx - 112}" y="-322" width="224" height="644" rx="24" fill="none" stroke="${C.kuning}" stroke-width="10" opacity="${f2(ag * (0.65 + 0.35 * Math.sin(T * 5)))}"/>`;
      void sk;
    }
    // pintu masuk (tengah bawah)
    s += R(-70, 312, 140, 26, C.kaca) + `<path d="M0 400 l-26 -40 h52z" fill="${C.teal}"/>`;
    if (k > 0) {
      s += `<polyline points="0,300 0,0 600,0" fill="none" stroke="${C.kuning}" stroke-width="10" stroke-dasharray="6 22" stroke-linecap="round" stroke-dashoffset="${f1(-T * 40)}" opacity=".35"/>`;
      const pts = k < 0.33 ? `0,300 ${f1(px)},${f1(py)}` : `0,300 0,0 ${f1(px)},${f1(py)}`;
      s += `<polyline points="${pts}" fill="none" stroke="${C.kuning}" stroke-width="12" stroke-dasharray="6 22" stroke-linecap="round" stroke-dashoffset="${f1(-T * 40)}"/>`;
      s += `<circle cx="${f1(px)}" cy="${f1(py)}" r="30" fill="${C.kuning}" opacity=".35"/><circle cx="${f1(px)}" cy="${f1(py)}" r="22" fill="${C.toko[3]}"/><circle cx="${f1(px)}" cy="${f1(py)}" r="10" fill="${C.kulit[1]}"/>`;
    }
    if (o.kiri) s += `<polyline points="0,0 -600,0" fill="none" stroke="${C.kuning}" stroke-width="10" stroke-dasharray="6 22" stroke-linecap="round" opacity="${f2(0.35 * o.kiri)}"/>`;
    if (gelap > 0) s += R(-900, -400, 1800, 800, C.gelap, `opacity="${f2(0.7 * gelap)}"`);
    return s;
  }
  window.K78 = { tk, pop, R, G, denahBesar, koridor, petugas, bel, f1, f2 };

  // ---------- jadwal (waktu global) ----------
  const t = {
    tapi: tk("Tapi", 448, 448.31), ribuan: tk("Ribuan", 450, 450.55), alarm: tk("Alarm", 452, 452.62), lari: tk("lari", 454, 454.87), orang: tk("Orang-orang", 454, 454.38),
    ya: tk("Ya", 456.5, 456.82), naik: tk("naik", 457.5, 458.02), cepat: tk("cepat!", 458.5, 459.06), nah: tk("Nah,", 459.5, 459.97), lift: tk("Lift", 461.5, 461.97),
    kebakaran: tk("kebakaran.", 463, 463.61), jadi: tk("Jadi", 464.3, 464.61), dinding: tk("dindingnya", 466, 466.45), pintunya: tk("Pintunya", 467.5, 467.97),
    nutup: tk("nutup", 468, 468.53), asap: tk("asap", 469, 469.49), nggak1: tk("Nggak", 470.5, 470.85), toko: tk("toko.", 472, 472.45), cuma: tk("Cuma", 473, 473.17),
    ini: tk("Ini", 474.3, 474.61), darurat: tk("darurat.", 475.5, 475.97), jalannya: tk("Jalannya", 476.5, 476.85), hijau: tk("hijau.", 478, 478.29),
    anehnya: tk("Anehnya,", 479, 479.25), mana: tk("mana.", 482, 482.45), jadi2: tk("Jadi", 483, 483.25), petugas: tk("petugas.", 486, 486.29),
    satu: tk("Satu", 487, 487.25), toko2: tk("Toko-toko", 488.5, 488.93), ujung: tk("ujung.", 490.3, 490.61), buat: tk("Buat", 491, 491.41), dulu: tk("dulu.", 493.5, 493.77),
  };
  window.K78.t7 = t;

  // ---------- tokoh ----------
  const tebe1 = tebeAnimasi([{ t: 446, pose: "berpikir" }, { t: t.ribuan, pose: "kaget" }, { t: t.alarm - 0.05, pose: "kaget", loncat: true }], { benih: 7 });
  const tebe2 = tebeAnimasi([{ t: 452, pose: "kaget" }, { t: t.orang, pose: "bingung" }, { t: t.ya + 0.5, pose: "curiga" }, { t: t.nah - 0.1, pose: "menjelaskan", bicara: [t.nah, t.lift - 0.3] }], { benih: 8 });
  const nad2 = KP.nadiaAnimasi([{ t: 455, ekspresi: "yakin", bicara: [t.ya, t.cepat + 0.45] }, { t: t.nah + 0.3, ekspresi: "kaget" }]);
  const tebe3 = tebeAnimasi([{ t: 461, pose: "menjelaskan", bicara: [t.lift, t.kebakaran + 0.6] }, { t: t.kebakaran, pose: "menarikTuas" }], { benih: 9 });
  const nad3 = KP.nadiaAnimasi([{ t: 461, ekspresi: "kaget" }, { t: t.kebakaran + 0.6, ekspresi: "malu" }]);
  const tebe4 = tebeAnimasi([{ t: 464, pose: "semangat", bicara: [t.jadi, t.dinding + 1] }, { t: t.dinding + 0.6, pose: "bangga", tanda: "!" }], { benih: 10 });
  const tebe5 = tebeAnimasi([{ t: 467, pose: "menjelaskan", bicara: [t.pintunya, t.asap + 0.7] }, { t: t.asap + 0.4, pose: "bangga" }], { benih: 11 });
  const tebe7 = tebeAnimasi([{ t: 474, pose: "menjelaskan", jalan: [t.ini - 0.2, t.hijau + 0.4], bicara: [t.ini, t.hijau + 0.3] }], { benih: 12 });
  const tebe8 = tebeAnimasi([{ t: 478.8, pose: "angkatBahu", bicara: [t.anehnya, t.mana + 0.3] }, { t: t.mana - 0.6, pose: "bingung" }], { benih: 13 });
  const tebe9 = tebeAnimasi([{ t: 483, pose: "netral", jalan: [t.jadi2, t.petugas + 1] }], { benih: 14 });
  const nad9 = KP.nadiaAnimasi([{ t: 483, ekspresi: "paham" }]);
  const tebe10 = tebeAnimasi([{ t: 486.8, pose: "berbisik", bicara: [t.satu, t.ujung + 0.4] }, { t: t.buat - 0.1, pose: "menjelaskan", bicara: [t.buat, t.dulu + 0.4] }], { benih: 15 });
  window.K78.tebe10 = tebe10;

  // ---------- adegan ----------
  const sc = {
    s1: (T) => { // mal penampang terang lagi → ribuan orang masih harus keluar
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.22 }, [[t.tapi - 0.6, t.ribuan + 1.2, { cx: 960, cy: 540, z: 0.96 }]]);
      const ar = halus(lin(T, t.ribuan, t.ribuan + 0.8));
      let panah = "";
      for (let i = 0; i < 5; i++) { const y = 900 - i * 142.5 - 50; for (let j = 0; j < 4; j++) { const u = (T * 0.7 + j / 4) % 1, x = lerp(960, 1560, u), x2 = lerp(960, 360, u);
        panah += `<path d="M${f1(x)} ${y - 14} l18 14 l-18 14" stroke="${C.kuning}" stroke-width="7" fill="none" stroke-linecap="round" opacity="${f2(ar * Math.sin(Math.PI * u))}"/><path d="M${f1(x2)} ${y - 14} l-18 14 l18 14" stroke="${C.kuning}" stroke-width="7" fill="none" stroke-linecap="round" opacity="${f2(ar * Math.sin(Math.PI * u))}"/>`; } }
      return svg(M.langitKota(1920, 1080, T, { malam: 0.85, senja: 0.3 })) + KP.kamera(svg(`<rect y="900" width="1920" height="200" fill="${C.jalan}"/>` + M.gedungMal(960, 900, 0.95, T, { lantai: 5, maks: 5, penampang: 1, ramai: 1, lampu: 1 }) + panah
        + [-1, 1].map((sx) => M.lampuDarurat(960 + sx * 520, 236, 0.32, T, { nyala: 1 - halus(lin(T, t.tapi, t.tapi + 1.5)) * 0.6 })).join("")), c)
        + KP.tebe(tebe1(T), 170, 1060, 270);
    },
    s2: (T) => { // alarm, orang lari ke eskalator & lift, Nadia memencet tombol lift
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.04 }, [[t.alarm - 0.4, t.lift, { cx: 1010, cy: 560, z: 1.0 }, (x) => x], [t.ya - 0.3, t.ya + 0.6, { cx: 1120, cy: 600, z: 1.08 }]]);
      const al = halus(lin(T, t.alarm - 0.05, t.alarm + 0.3));
      let s = R(-300, -100, 2600, 1300, "#E9DCC6") + R(-300, 140, 2600, 30, C.plat) + R(-300, 600, 2600, 26, C.plat) + R(-300, 626, 2600, 8, C.platG) + R(-300, 960, 2600, 300, "#CDBEA6");
      for (let j = 0; j < 4; j++) { const x = 60 + j * 300; s += R(x, 250, 260, 350, mix("#FFF3D6", C.toko[j], 0.2)) + `<path d="M${x - 6} 250 h272 l-12 34 h-248z" fill="${C.toko[j]}"/>` + R(x + 20, 330, 220, 8, mix(C.toko[j], "#fff", 0.3)) + R(x + 30, 345, 40, 55, C.toko[(j + 2) % 7]) + R(x + 100, 355, 50, 45, C.toko[(j + 4) % 7]) + R(x + 180, 340, 44, 60, C.toko[(j + 5) % 7]); }
      s += M.eskalator(160, 960, 0.75, T, { naik: 480, laju: 1.3, penampang: 0, orang: 0 });
      // poros lift + kabin di lantai dasar + tombol
      s += R(1330, 150, 300, 810, "#5A6180") + R(1350, 640, 260, 320, "#3F4562") + kabinLift(1480, 958, 240, 300, 0) + R(1330, 610, 300, 24, C.plat) + kabinLift(1480, 598, 240, 300, 0, { dalam: "#FFF3D6" });
      const tekan = [t.naik, t.naik + 0.32, t.naik + 0.8, t.cepat].reduce((m, q) => Math.max(m, T >= q && T < q + 0.28 ? 1 - lin(T, q, q + 0.28) * 0.6 : 0), 0);
      s += tombolLift(1690, 800, 1, Math.max(tekan, T > t.naik ? 0.4 : 0));
      // pengunjung lari: 3 ke eskalator (kiri), 3 ke lift (kanan) — menumpuk di depan pintu lift
      for (let i = 0; i < 6; i++) { const kiri = i < 3, x0 = 760 + i * 70, x1 = kiri ? 300 + i * 70 : 1300 + (i - 3) * 75, a = t.orang + i * 0.12, k = halus(lin(T, a, a + 1.8));
        s += M.pengunjung(lerp(x0, x1, k), 958 + (i % 2) * 8, 1.15, T, { warna: i + 1, jalan: k > 0 && k < 1 ? 1 : 0, arah: kiri ? -1 : 1, tas: i % 2 === 0 }); }
      s += M.kerumunan(500, 1250, 598, 1.0, T, { n: 4, seed: 9, jalan: 1 - al * 0.5 });
      s += bel(960, 200, 0.9, T, al);
      return KP.kamera(svg(s) + KP.tebe(tebe2(T), 560, 1000, 330) + tokoh(KP.nadia(nad2(T), 1790, 1010, 360), KP.masuk(T, t.ya - 0.7, null, { dari: "kanan", jarak: 500 })), c)
        + svg(`<rect width="1920" height="1080" fill="${C.merah}" opacity="${f2(al * 0.07 * (0.6 + 0.4 * Math.sin(T * 7)))}"/>`)
        + KP.efekKata(T, t.alarm, "KRIIING!", 960, 380, { warna: "#FF6B6B" });
    },
    s3: (T) => { // penampang poros lift: kabin berhenti di lantai yang berasap
      const tl = 200, yb = 1000, xP = 700, fl = (i) => yb - i * tl; // lantai i (0 = dasar)
      const kab = lerp(4, 2, halus(lin(T, t.lift - 0.2, t.kebakaran - 0.05))), pintu = lin(T, t.kebakaran + 0.15, t.kebakaran + 0.7);
      const c = KP.jalur(T, { cx: 960, cy: 300, z: 1.25 }, [[t.lift - 0.3, t.kebakaran + 0.2, { cx: 960, cy: 520, z: 1.0 }]]);
      let s = svg(M.langitKota(1920, 1080, T, { malam: 0.9 }));
      let w = R(260, fl(5) - 20, 1440, tl * 5 + 20, C.dindingG) + R(280, fl(5), 1400, tl * 5, "#E9DCC6");
      for (let i = 0; i < 5; i++) { w += R(260, fl(i) - 14, 1440, 14, C.plat); for (let j = 0; j < 3; j++) w += R(900 + j * 260, fl(i) - tl + 40, 200, tl - 54, mix("#FFF3D6", C.toko[(i + j) % 7], 0.22)); }
      // lantai berasap (lantai 2): kabut abu + cahaya jingga samar di ujung (tanpa api besar)
      const hz = halus(lin(T, t.lift - 0.5, t.lift + 0.6));
      w += `<rect x="${xP + 130}" y="${fl(3)}" width="${1680 - xP - 130}" height="${tl - 14}" fill="${C.apiT}" opacity="${f2(0.12 * hz)}"/><ellipse cx="1600" cy="${fl(2) - 60}" rx="160" ry="70" fill="${C.api}" opacity="${f2(0.22 * hz * (0.8 + 0.2 * Math.sin(T * 6)))}"/>`;
      w += asapKoridor(xP + 140, 1680, fl(3) + 30, fl(2) - 30, T, hz, 3);
      // poros + kabel + kabin
      const yk = fl(kab);
      w += R(xP - 130, fl(5), 260, tl * 5, "#3F4562") + `<line x1="${xP}" y1="${fl(5)}" x2="${xP}" y2="${f1(yk - 186)}" stroke="${C.logamG}" stroke-width="6"/>`;
      w += kabinLift(xP, yk - 14, 220, 170, pintu);
      if (pintu > 0) w += asapKoridor(xP - 90, xP + 100, yk - 160, yk - 40, T, halus(pintu) * 0.8, 5);
      for (let i = 0; i < 5; i++) w += R(xP + 112, fl(i) - tl + 30, 16, tl - 44, C.logamG, 'opacity=".5"');
      s += KP.kamera(svg(w), c);
      const tarik = halus(lin(T, t.kebakaran + 0.4, t.kebakaran + 1.0));
      s += KP.tebe(tebe3(T), 1480 + 0 * tarik, 1060, 300) + KP.nadia(nad3(T), 1720 - 130 * tarik * 0 + 60 * tarik, 1060, 320);
      return s + KP.efekKata(T, t.kebakaran - 0.08, "TING!", 960, 300, { warna: C.kuning, uk: 96 });
    },
    s4: (T) => { // SOLUSI: kamu bikin tangga khusus berdinding tahan api di tepi gedung
      const c = KP.jalur(T, { cx: 860, cy: 620, z: 1.12 }, [[t.jadi - 0.3, t.dinding + 1.2, { cx: 900, cy: 600, z: 0.98 }]]);
      const gb = halus(lin(T, t.jadi + 0.2, t.dinding - 0.1)), tb = halus(lin(T, t.dinding, t.dinding + 0.5)), sTg = 0.8, hT = (4 * 170 + 40) * sTg, wT = 420 * sTg, xT = 420, yB = 930;
      let w = `<rect y="930" width="1920" height="200" fill="${C.jalan}"/>` + M.gedungMal(1126, yB, 0.9, T, { lantai: 4, maks: 4, penampang: 1, ramai: 0.55, lebar: 1100 });
      w += `<defs><clipPath id="k7tg"><rect x="${xT - wT / 2 - 60}" y="${f1(yB - hT * gb - 30)}" width="${wT + 120}" height="${f1(hT * gb + 60)}"/></clipPath></defs>`;
      w += `<g clip-path="url(#k7tg)">${M.tanggaDarurat(xT, yB - 16, sTg, T, { lantai: 4, turun: 0 })}`;
      const tebal = lerp(10, 36, tb);
      for (const sx of [-1, 1]) w += R(sx < 0 ? xT - wT / 2 - tebal : xT + wT / 2, yB - hT - 16, tebal, hT + 16, "#8A8F9E") + `<g opacity="${f2(tb)}">${[0, 1, 2, 3, 4, 5, 6, 7].map((q) => R(sx < 0 ? xT - wT / 2 - tebal + 4 : xT + wT / 2 + 4, yB - hT + q * hT / 8, tebal - 8, 6, "#6E7386")).join("")}</g>`;
      w += `</g>`;
      if (gb > 0 && gb < 1) w += R(xT - wT / 2 - 40, yB - hT * gb - 24, wT + 80, 8, C.kuning, `opacity="${f2(Math.sin(Math.PI * gb))}"`);
      if (tb > 0) w += `<rect x="${f1(xT - wT / 2 - tebal - 14)}" y="${f1(yB - hT - 30)}" width="${f1(wT + 2 * tebal + 28)}" height="${f1(hT + 30)}" rx="18" fill="none" stroke="${C.kuning}" stroke-width="8" opacity="${f2(tb * (1 - lin(T, t.dinding + 1.4, t.pintunya)) * (0.6 + 0.4 * Math.sin(T * 6)))}"/>`;
      return svg(M.langitKota(1920, 1080, T, { malam: 0.7, senja: 0.4 })) + KP.kamera(svg(w) + KP.tebe(tebe4(T), 760, 1000, 300), c)
        + KP.efekKata(T, t.dinding + 0.05, "DUG!", 420, 330, { warna: C.kuning, uk: 100 });
    },
    s5: (T) => { // pintu tahan api menutup, asap tertahan di koridor; tangga tetap bersih (lihat jendela kecil pintu)
      const tutup = halus(lin(T, t.nutup - 0.1, t.nutup + 0.35)), depan = lerp(250, 960, halus(lin(T, t.pintunya - 0.2, t.asap + 0.3)));
      const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[t.pintunya - 0.2, t.asap + 1.5, { cx: 1000, cy: 540, z: 1.1 }, (x) => x]]);
      let w = R(0, 0, 1920, 1080, "#E9DCC6") + R(0, 150, 1920, 26, C.plat) + R(0, 880, 1920, 200, "#CDBEA6");
      // dinding tangga (kanan) tebal + bukaan pintu
      w += R(860, 176, 1060, 704, "#8A8F9E") + R(1000, 300, 340, 580, "#F4F1EA");
      w += `<path d="M1000 880 L1340 600" stroke="${C.tangga}" stroke-width="22"/><path d="M1000 600 L1340 380" stroke="${C.tanggaT}" stroke-width="18"/>` + M.tandaKeluar(1170, 330, 0.4, T, { nyala: 1 }) + `<rect x="1000" y="300" width="340" height="580" fill="#FFF6D0" opacity=".25"/>`;
      // daun pintu berengsel di kiri bukaan: terbuka = menyempit (perspektif), tertutup = penuh
      const lb = lerp(70, 340, tutup);
      w += `<g><rect x="1000" y="300" width="${f1(lb)}" height="580" fill="${mix("#7D8496", "#B7B9C4", tutup)}"/><rect x="${f1(1000 + lb * 0.36)}" y="350" width="${f1(lb * 0.28)}" height="120" fill="${C.kacaT}" opacity=".9"/><rect x="${f1(1000 + lb * 0.82)}" y="590" width="${f1(Math.max(6, lb * 0.08))}" height="14" fill="${C.logamG}"/></g>`;
      w += R(988, 290, 12, 590, C.logamG) + R(1340, 290, 12, 590, C.logamG) + R(988, 284, 364, 12, C.logamG);
      // asap dari kiri: berhenti di pintu; sebelum tertutup sedikit menyelinap, setelah tertutup menumpuk & menyebar ke atas/bawah
      w += asapKoridor(-100, Math.min(depan, 990) + 60, 250, 860, T, 1, 2);
      if (tutup < 1) w += asapKoridor(1000, 1000 + 160 * (1 - tutup) * lin(T, t.pintunya, t.nutup), 400, 800, T, (1 - tutup) * 0.5, 7);
      return KP.kamera(svg(w) + KP.tebe(tebe5(T), 1560, 900, 300), c) + KP.efekKata(T, t.nutup + 0.25, "BLAM!", 1170, 220, { warna: C.kuning });
    },
    s6: (T) => { // tangga darurat polos turun lantai demi lantai: tanpa eskalator, tanpa toko, cuma buat keluar
      const c = KP.jalur(T, { cx: 960, cy: 120, z: 1.0 }, [[t.nggak1 - 0.4, t.ini, { cx: 960, cy: 760, z: 1.0 }, (x) => x]]);
      const ar = halus(lin(T, t.cuma - 0.1, t.cuma + 0.4));
      let s = R(0, 0, 1920, 1080, "#C9CDD8");
      s = svg(s) + KP.kamera(svg(R(0, -500, 1920, 2000, "#D8DCE5") + M.tanggaDarurat(960, 1160, 1.4, T, { lantai: 5, turun: 1 })), c);
      const e = pop(T, t.nggak1 + 0.35), tk2 = pop(T, t.toko - 0.25);
      s += svg((e > 0 ? ikonEsk(330, 360, 1.6 * e) + silang(330, 360, 1.6, lin(T, t.nggak1 + 0.5, t.nggak1 + 0.85)) : "") + (tk2 > 0 ? ikonToko(330, 680, 1.6 * tk2) + silang(330, 680, 1.6, lin(T, t.toko - 0.1, t.toko + 0.25)) : "")
        + panahTurun(1600, 520, 1.6, T, ar));
      return s;
    },
    s7: (T) => { // koridor toko → "Ini namanya tangga darurat" → tanda keluar hijau menyala berantai sampai pintu
      const c = KP.jalur(T, { cx: 1000, cy: 560, z: 1.0 }, [[t.ini - 0.3, t.hijau + 0.6, { cx: 1900, cy: 540, z: 1.0 }, (x) => x]]);
      const tanda = [1100, 1500, 1900, 2250].map((x) => x);
      const isi = koridor(T, { tanda, nyalaTanda: (i) => halus(lin(T, t.jalannya + 0.4 + i * 0.3, t.jalannya + 0.7 + i * 0.3)), nyalaPintu: 0.4 + 0.6 * halus(lin(T, t.hijau - 0.2, t.hijau + 0.3)) })
        + M.kerumunan(200, 2000, 828, 1.15, T, { n: 6, seed: 3, jalan: 1 });
      const tx = lerp(1100, 1960, halus(lin(T, t.ini - 0.2, t.hijau + 0.4)));
      return KP.kamera(svg(isi) + KP.tebe(tebe7(T), tx, 870, 300), c);
    },
    s8: (T) => { // pengunjung lewat setiap hari tanpa melihat pintu itu — sorot kecil di pintu
      const c = KP.jalur(T, { cx: 2050, cy: 520, z: 0.8 }, [[t.anehnya - 0.4, t.mana + 0.6, { cx: 2150, cy: 560, z: 0.92 }, (x) => x]]);
      const sor = halus(lin(T, t.anehnya + 0.6, t.anehnya + 1.4));
      let isi = koridor(T, { sorot: sor, nyalaPintu: 0.5 }) + M.kerumunan(1300, 3000, 828, 1.15, T, { n: 9, seed: 12, jalan: 1 });
      isi += R(-400, -200, 3800, 1500, C.gelap, `opacity="${f2(0.38 * sor)}"`) + `<ellipse cx="2370" cy="620" rx="230" ry="300" fill="#FFF6C8" opacity="${f2(0.18 * sor)}"/>`;
      // tanda tanya di atas kepala pengunjung
      for (let i = 0; i < 3; i++) { const k = pop(T, t.mana - 1.2 + i * 0.25); if (k > 0) isi += G(1650 + i * 330, 600, 1.1 * k, `<circle cx="0" cy="0" r="30" fill="#fff"/><path d="M-10 -8 q0 -14 12 -14 q12 0 12 12 q0 8 -10 12 l0 8" stroke="${C.rangka}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="2" cy="20" r="4" fill="${C.rangka}"/>`); }
      return KP.kamera(svg(isi), c) + KP.tebe(tebe8(T), 230, 1060, 300);
    },
    s9: (T) => { // alarm → ikuti rambu & arahan petugas: antre tenang menuju pintu
      const c = KP.jalur(T, { cx: 1900, cy: 560, z: 0.95 }, [[t.jadi2 - 0.3, t.petugas + 0.9, { cx: 2050, cy: 560, z: 1.02 }, (x) => x]]);
      const maju = (d) => lerp(0, 420 * (t.satu + 0.6 - t.jadi2 + 0.2) / (t.satu - t.jadi2 + 0.2), lin(T, t.jadi2 - 0.2, t.satu + 0.6)) + d;
      let isi = koridor(T, { tanda: [1500, 1900, 2250], nyalaPintu: 1, sorot: 0.5 }) + petugas(2120, 832, 1.35, T, halus(lin(T, t.rambu || t.jadi2 + 1, t.jadi2 + 1.6)));
      for (let i = 0; i < 4; i++) isi += M.pengunjung(1420 + i * 120 + maju(0), 830, 1.15, T, { warna: i + 3, jalan: 0.6, arah: 1 });
      isi += bel(1700, 260, 0.5, T, 0.4);
      const tx = 1290 + maju(0), nx = 1150 + maju(0);
      return KP.kamera(svg(isi) + KP.nadia(nad9(T), nx, 880, 300) + KP.tebe(tebe9(T), tx, 880, 290), c);
    },
    s10: (T) => { // rahasia terakhir: toko besar ditaruh di ujung, kamu lewat toko-toko lain dulu (denah tampak atas)
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.25 }, [[t.satu - 0.9, t.toko2 + 0.3, { cx: 960, cy: 540, z: 0.98 }, (x) => x], [t.buat - 0.2, t.dulu + 0.6, { cx: 1080, cy: 520, z: 1.06 }]]);
      const isi = G(960, 540, 1, denahBesar(T, { anchor: halus(lin(T, t.toko2 + 0.2, t.toko2 + 0.8)), tAnchor: t.toko2 + 0.2, jalan: lin(T, t.buat, t.dulu + 0.2), gelap: 1 - halus(lin(T, t.satu - 0.1, t.satu + 1.0)) }));
      return svg(R(0, 0, 1920, 1080, "#2B3360")) + KP.kamera(svg(isi), c) + KP.tebe(tebe10(T), 150, 1070, 260);
    },
  };
  window.K78.sc7 = sc;

  BABF[7] = {
    judul: "Harus keluar", sorot: "keluar",
    get fase() { const A = babA(7); return [{ u: 0, label: "MASALAH" }, { u: t.jadi - 0.2 - A, label: "SOLUSI", judul: "Tangga darurat", sorot: "darurat" }, { u: t.satu - 0.2 - A, label: "SOLUSI", judul: "Toko besar di ujung", sorot: "ujung" }]; },
    get adegan() {
      const A = babA(7), a = (tg) => tg - A;
      return [
        { u: 0, f: (T) => sc.s1(T) },
        { u: a(t.alarm - 0.35), tr: "dorong", f: (T) => sc.s2(T) },
        { u: a(t.lift - 0.35), tr: "dorong", f: (T) => sc.s3(T) },
        { u: a(t.jadi - 0.3), tr: "geser", f: (T) => sc.s4(T) },
        { u: a(t.pintunya - 0.3), tr: "dorong", f: (T) => sc.s5(T) },
        { u: a(t.nggak1 - 0.3), tr: "dorong", f: (T) => sc.s6(T) },
        { u: a(t.ini - 0.3), tr: "geser", f: (T) => sc.s7(T) },
        { u: a(t.anehnya - 0.3), tr: "silang", f: (T) => sc.s8(T) },
        { u: a(t.jadi2 - 0.3), tr: "dorong", f: (T) => sc.s9(T) },
        { u: a(t.satu - 0.35), tr: "dorong", f: (T) => sc.s10(T) },
      ];
    },
    get efek() {
      const A = babA(7), a = (tg) => tg - A;
      return [
        { u: a(t.alarm), sfx: "alarm", vol: 0.4 }, { u: a(t.alarm + 0.9), sfx: "alarm", vol: 0.25 },
        { u: a(t.naik), sfx: "tit", vol: 0.35 }, { u: a(t.naik + 0.8), sfx: "tit", vol: 0.3 },
        { u: a(t.kebakaran - 0.08), sfx: "ding", vol: 0.4 }, { u: a(t.dinding + 0.05), sfx: "dug", vol: 0.45 },
        { u: a(t.nutup + 0.25), sfx: "brak", vol: 0.5 }, { u: a(t.nggak1 + 0.35), sfx: "pop", vol: 0.4 }, { u: a(t.toko - 0.25), sfx: "pop", vol: 0.4 },
        { u: a(t.toko2 + 0.2), sfx: "ding", vol: 0.35 }, { u: a(t.buat), sfx: "langkah", vol: 0.3 },
      ];
    },
  };
})();
