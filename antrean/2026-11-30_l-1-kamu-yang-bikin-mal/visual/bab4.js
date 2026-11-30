/* bab4.js — MUTER CARI PARKIR → LAMPU DI SLOT (naskah.json adegan 60–80). Pemilik: Kiki (30 Nov 2026). Hanya ubah file ini.
 * Waktu peragaan = waktu kata asli lewat kt("kata", perkiraan_detik_global). adegan/fase/efek = getter (dihitung setelah BAB siap).
 * Angka di papan/otak = jumlah lampu hijau yang benar-benar tampil di adegan (parameter tampilan, bukan klaim fakta). */
(function () {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-9%) supaya layar tidak monoton/tersendat (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.045 + 0.045 * Math.sin(T * 1.1)); return v; } });
  const C = M.C, mix = M.mix;
  const nrm = (s) => s.toLowerCase().replace(/[^a-z0-9\-]/g, "");
  const kt = (kata, kira, akhir) => { let b = null; for (const k of W.kata) if (nrm(k.kata) === nrm(kata) && Math.abs(k.m - kira) < 5 && (!b || Math.abs(k.m - kira) < Math.abs(b.m - kira))) b = k; return b ? (akhir ? b.s : b.m) : kira; };
  const f1 = (v) => Math.round(v * 10) / 10;
  const oBack = (x, c = 1.6) => (x <= 0 ? 0 : x >= 1 ? 1 : 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2));
  const pop = (T, a, d = 0.35) => oBack(lin(T, a, a + d));
  const animAbs = (kunci, benih = 5) => {
    const t0 = kunci[0].t, sh = (r) => r && [r[0] - t0, r[1] - t0];
    const A = tebeAnimasi(kunci.map((k) => ({ ...k, t: k.t - t0, bicara: sh(k.bicara), jalan: sh(k.jalan) })), { benih });
    return (T) => A(Math.max(0, T - t0));
  };
  const tP = (x, y, h, vx, vy) => [x - (h * 400) / 520 / 2 + (vx * h) / 520, y - (h * 500) / 520 + (vy * h) / 520];

  const t = {
    tapi: kt("Tapi", 235.76), mobil0: kt("mobil.", 237.68), kamu: kt("Kamu", 238.64), pik: kt("Pik", 239.84), lapangan: kt("lapangan", 241.6),
    mobilA: kt("Mobil", 242.88), antre: kt("antre", 243.28), raya: kt("raya.", 244.24), klakson: kt("Klakson", 244.8),
    jadi: kt("Jadi", 246.8), gedung: kt("gedung", 247.68), bertingkat: kt("bertingkat,", 248.32), bawah: kt("bawah", 249.68),
    beres: kt("Beres?", 250.64), belum: kt("Belum.", 251.44), sekarang: kt("Sekarang", 252.4), muter: kt("muter-muter", 253.12), kosong: kt("kosong.", 254.16),
    b1: kt("Besmen", 254.96), penuh1: kt("penuh.", 255.84), b2: kt("Besmen", 256.48), penuh2: kt("penuh.", 257.36), bensin: kt("Bensin", 258.08), setengah: kt("setengah.", 258.72),
    kamu2: kt("Kamu", 259.6), tiga: kt("tiga", 260.24), sama: kt("sama", 261.68),
    jadi2: kt("Jadi", 262.88), atas: kt("atas", 263.44), lampu: kt("lampu", 264.88), kecil: kt("kecil.", 265.12, 1),
    hijau: kt("Hijau", 265.92), merah: kt("Merah", 267.6), mobil: kt("mobil.", 269.12),
    pasti: kt("Pasti", 269.95), pegawai: kt("pegawai", 271.15), satu2: kt("satu-satu!", 272.51, 1), kasihan: kt("Kasihan", 273.66), ribuan: kt("Ribuan", 275.26), dipencetin: kt("dipencetin", 276.43),
    yang: kt("Yang", 277.98), sensor: kt("sensor", 278.78), nempel: kt("nempel", 279.66),
    dia: kt("Dia", 281.5), nembak: kt("nembak", 281.7), kedengeran: kt("kedengeran", 282.62), bunyinya: kt("Bunyinya", 283.82), mantul: kt("mantul", 284.3), atap: kt("atap", 285.2),
    lampunya: kt("Lampunya", 286.14), merah2: kt("merah.", 287.3),
    semua: kt("Semua", 287.98), lapor: kt("lapor", 288.78), otak: kt("otak,", 289.5), ngitung: kt("ngitung", 290.18),
    angkanya: kt("Angkanya", 291.66), papan: kt("papan", 292.58), masuk: kt("masuk.", 293.46),
    ini: kt("Ini", 294.22), sistem: kt("sistem", 295.02), tapi2: kt("Tapi", 296.86), nyasar: kt("nyasar.", 299.7),
    mal: kt("Mal", 300.7), pusing: kt("pusing?", 303.14), aku: kt("Aku", 303.98), lupa: kt("lupa", 304.7), berapa: kt("berapa...", 305.9), dua: kt("Dua", 306.66),
    oke: kt("Oke,", 308.06), tapi3: kt("Tapi", 309.58), hal: kt("hal", 310.54),
  };

  // ===== aset lokal =====
  function mobilAtas(x, y, rot, warna, s = 1, o = {}) { // tampak atas
    let i = `<rect x="-66" y="-34" width="132" height="68" rx="20" fill="${C.bayang}" transform="translate(4 6)"/><rect x="-66" y="-34" width="132" height="68" rx="20" fill="${warna}"/>`;
    i += `<rect x="10" y="-27" width="26" height="54" rx="8" fill="${C.kacaT}" opacity=".85"/><rect x="-46" y="-25" width="20" height="50" rx="7" fill="${C.kacaT}" opacity=".6"/>`;
    if (o.tebe) i += `<circle cx="-4" cy="0" r="22" fill="#4A2E1A"/><path d="M-10 -6 q-4 -18 10 -18 q12 0 8 12 q-3 6 -8 8" fill="none" stroke="#4A2E1A" stroke-width="7" stroke-linecap="round"/>`;
    if (o.lampu) i += `<path d="M66 -24 l140 -30 l0 50z M66 24 l140 -6 l0 50z" fill="#FFF2C6" opacity="${(0.3 * o.lampu).toFixed(2)}"/>`;
    return `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(rot)}) scale(${s})">${i}</g>`;
  }
  // satu lantai parkir tampak samping. o: {n, sw, tl, isi(j), lampu(j) 0..1, merah(j) 0..1, sensor 0..1, label, mobilS}
  function deck(x, y, s, T, o) {
    const n = o.n, sw = o.sw || 240, tl = o.tl || 320, Wd = n * sw, L = -Wd / 2;
    let g = `<rect x="${L - 30}" y="${-tl}" width="${Wd + 60}" height="${tl}" fill="${o.dinding || "#4C5470"}"/>`;
    for (let j = 0; j <= n; j += 2) g += `<rect x="${L + j * sw - 14}" y="${-tl}" width="28" height="${tl}" fill="#3E4560"/>`;
    if (o.label) g += `<text x="${L + 40}" y="${-tl + 90}" font-family="Poppins" font-weight="700" font-size="58" fill="${C.kuning}" opacity=".9">${o.label}</text>`;
    g += `<rect x="${L - 40}" y="0" width="${Wd + 80}" height="22" fill="${C.plat}"/><rect x="${L - 40}" y="${-tl - 22}" width="${Wd + 80}" height="24" fill="${C.plat}"/>`;
    for (let j = 0; j <= n; j++) g += `<rect x="${L + j * sw - 3}" y="-4" width="6" height="6" fill="${C.marka}"/>`;
    for (let j = 0; j < n; j++) {
      const cx = L + (j + 0.5) * sw;
      if (o.isi && o.isi(j)) g += M.mobil(cx, -8, o.mobilS || 1, T, { warna: C.toko[(j * 3 + (o.benih || 0)) % C.toko.length] });
      const lp = o.lampu ? o.lampu(j) : 0;
      if (lp > 0.01) {
        const m = o.merah ? o.merah(j) : (o.isi && o.isi(j) ? 1 : 0), w = mix(C.hijau, C.merah, m), sor = o.sorot ? o.sorot(j) : 0;
        const sc = oBack(cl(lp));
        g += `<g transform="translate(${f1(cx)} ${-tl}) scale(${sc.toFixed(3)})" opacity="${cl(lp * 2).toFixed(2)}"><rect x="-3" y="0" width="6" height="22" fill="${C.rangka}"/><path d="M-40 42 L-110 ${tl - 10} L110 ${tl - 10} L40 42Z" fill="${w}" opacity="${(0.07 + 0.08 * sor).toFixed(3)}"/>`
          + `<circle cx="0" cy="36" r="${f1(30 + 14 * sor)}" fill="${w}" opacity="${(0.25 + 0.2 * sor).toFixed(2)}"/><circle cx="0" cy="36" r="14" fill="${w}"/><circle cx="-4" cy="32" r="5" fill="#fff" opacity=".7"/></g>`;
      }
      if ((o.sensor || 0) > 0.01) g += `<g opacity="${cl(o.sensor).toFixed(2)}" transform="translate(${f1(cx + 44)} ${-tl + 4})"><rect x="-18" y="0" width="36" height="20" rx="5" fill="${C.logamT}"/><circle cx="-8" cy="12" r="5" fill="${C.rangka}"/><circle cx="8" cy="12" r="5" fill="${C.rangka}"/></g>`;
    }
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">${g}</g>`;
  }
  // mobil terbuka (convertible) berisi Tebe: kembalikan HTML (lapis belakang + Tebe + bodi depan). (x,y) = tanah, arah ±1
  function mobilTebe(x, y, s, T, p, o = {}) {
    const ar = o.arah === -1 ? -1 : 1, warna = o.warna || C.teal, putar = o.putar || 0, lp = o.lampu || 0;
    const h = 175 * s, tx = x - 14 * s * ar, ty = y + 4 * s;
    const blk = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f1(ar * s * 100) / 100} ${s})"><ellipse cx="0" cy="2" rx="120" ry="10" fill="${C.bayang}"/><rect x="-84" y="-104" width="22" height="50" rx="8" fill="${mix(warna, "#000", 0.35)}"/></g>`;
    let d = `<path d="M-118 -14 Q-120 -74 -84 -76 L70 -76 Q112 -72 120 -40 L122 -14Z" fill="${warna}"/><rect x="-118" y="-30" width="240" height="10" fill="${mix(warna, "#000", 0.2)}"/>`;
    d += `<path d="M44 -76 L74 -128 L82 -126 L58 -76Z" fill="${C.kacaT}" opacity=".7"/><circle cx="114" cy="-52" r="8" fill="${mix("#FFF2C6", "#fff", lp)}"/>` + (lp > 0 ? `<path d="M118 -52 l190 -36 l0 72z" fill="#FFF2C6" opacity="${(0.3 * lp).toFixed(2)}"/>` : "");
    d += `<rect x="-122" y="-58" width="10" height="14" rx="3" fill="${C.merah}"/>`;
    for (const rx of [-72, 74]) d += `<circle cx="${rx}" cy="-14" r="24" fill="${C.karet}"/><circle cx="${rx}" cy="-14" r="11" fill="${C.logam}"/><line x1="${rx}" y1="-14" x2="${f1(rx + Math.cos(putar) * 11)}" y2="${f1(-14 + Math.sin(putar) * 11)}" stroke="${C.logamG}" stroke-width="4"/>`;
    const dep = `<g transform="translate(${f1(x)} ${f1(y)}) scale(${f1(ar * s * 100) / 100} ${s})">${d}</g>`;
    return svg(blk) + KP.tebe(p, tx, ty, h, { cermin: ar === -1 }) + svg(dep);
  }
  function tangga(x, y, h, s = 1) { // tangga lipat
    let g = `<path d="M-40 0 L-14 ${-h} M40 0 L14 ${-h}" stroke="${C.logamT}" stroke-width="12" stroke-linecap="round"/>`;
    for (let i = 1; i < 6; i++) { const k = i / 6, w = lerp(40, 14, k); g += `<rect x="${-w}" y="${f1(-h * k - 4)}" width="${f1(w * 2)}" height="8" fill="${C.logam}"/>`; }
    return `<g transform="translate(${f1(x)} ${f1(y)}) scale(${s})">${g}</g>`;
  }
  function gelombang(x, y, T, k, jarak, arah = 1, warna = "#FFFFFF", n = 4, kec = 1) { // busur bunyi (arah 1 = ke bawah)
    if (k <= 0.01) return ""; let o = "";
    for (let i = 0; i < n; i++) {
      const u = (T * kec + i / n) % 1, r = 20 + u * jarak, lb = 30 + u * 70;
      o += `<path d="M${f1(x - lb)} ${f1(y + arah * (r - lb * 0.35))} Q${f1(x)} ${f1(y + arah * (r + lb * 0.35))} ${f1(x + lb)} ${f1(y + arah * (r - lb * 0.35))}" fill="none" stroke="${warna}" stroke-width="7" stroke-linecap="round" opacity="${(k * Math.sin(Math.PI * u) * 0.9).toFixed(2)}"/>`;
    }
    return o;
  }
  function kartuTanya(T, a, b, html) {
    const k = pop(T, a, 0.5), op = cl(lin(T, a, a + 0.2)) * (1 - lin(T, b - 0.3, b));
    if (op <= 0.001) return "";
    return `<div style="position:absolute;left:150px;top:230px;width:980px;opacity:${op.toFixed(3)};transform:scale(${(0.8 + 0.2 * k).toFixed(3)}) rotate(${f1(-2 + 2 * k)}deg);transform-origin:20% 50%">
<div style="background:#FFF8EC;border-radius:40px;padding:44px 54px 40px;box-shadow:0 18px 40px rgba(0,0,0,.35);font:700 66px/1.18 Poppins;color:#232846;letter-spacing:-1px">${html}</div>
<svg width="120" height="70" style="position:absolute;right:120px;bottom:-60px"><path d="M0 0 L120 0 L100 70Z" fill="#FFF8EC"/></svg></div>`;
  }
  function kartuNama(T, a, teks, o = {}) {
    const k = pop(T, a, 0.45), op = cl(lin(T, a, a + 0.18));
    if (op <= 0.001) return "";
    return `<div style="position:absolute;left:0;width:1920px;top:${o.y ?? 160}px;text-align:center;opacity:${op.toFixed(3)}"><span style="display:inline-block;transform:scale(${(0.7 + 0.3 * k).toFixed(3)});font:800 ${o.uk || 92}px/1.1 Poppins;letter-spacing:-1px;color:#fff;background:${o.warna || C.teal};border-radius:28px;padding:10px 46px 4px;box-shadow:0 12px 30px rgba(0,0,0,.3)">${teks}</span></div>`;
  }
  const stempel = (T, a, x, y, uk = 1) => { const k = pop(T, a, 0.3); if (k <= 0) return ""; return `<g transform="translate(${x} ${y}) scale(${(uk * (1.4 - 0.4 * k)).toFixed(3)}) rotate(-8)" opacity="${cl(k * 2).toFixed(2)}"><circle r="70" fill="${C.merah}" opacity=".2"/><path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="${C.merah}" stroke-width="22" stroke-linecap="round"/></g>`; };

  // ===== ADEGAN =====
  // P1 pengunjung datang bawa mobil
  function p1(T) {
    const c = KP.jalur(T, { cx: 900, cy: 560, z: 1.12 }, [[t.tapi - 0.8, t.kamu, { cx: 980, cy: 540, z: 1.0 }, (x) => x]]);
    let s = M.langitKota(1920, 1080, T, { senja: 0.85, malam: 0.25 }) + `<path d="M-300 820 Q300 700 900 830 L2300 830 L2300 1200 L-300 1200Z" fill="#4E5A7E"/>`;
    s += M.gedungMal(1440, 840, 0.62, T, { lantai: 5, maks: 5, penampang: 0, ramai: 0.4 }) + `<rect x="-300" y="880" width="2600" height="120" fill="${C.jalan}"/>` + [0, 1, 2, 3, 4, 5, 6].map((i) => `<rect x="${i * 300 - 200}" y="936" width="140" height="8" fill="${C.marka}" opacity=".6"/>`).join("");
    for (let i = 0; i < 6; i++) { const x = -260 + (T - t.tapi + 1.2) * 260 - i * 250; if (x < -300 || x > 1200) continue; s += M.mobil(Math.min(x, 1060 - i * 230), 930, 0.95, T, { warna: C.toko[(i * 2) % 7], lampu: 1, putar: x / 22 }); }
    return KP.kamera(svg(s), c);
  }
  // P2 tampak atas: mal raksasa, parkir mungil, antre sampai jalan raya
  function p2(T) {
    const c = KP.jalur(T, { cx: 760, cy: 480, z: 1.05 }, [[t.kamu - 0.3, t.pik + 0.6, { cx: 820, cy: 500, z: 0.95 }, (x) => x], [t.lapangan - 0.3, t.lapangan + 0.8, { cx: 1500, cy: 660, z: 1.55 }], [t.lapangan + 0.75, t.raya + 0.4, { cx: 620, cy: 760, z: 0.6 }], [t.klakson, t.jadi, { cx: 700, cy: 800, z: 0.68 }, (x) => x]]);
    let s = `<rect x="-2600" y="-600" width="6000" height="2400" fill="#7E9A72"/>`;
    for (let i = 0; i < 30; i++) s += `<circle cx="${(i * 397) % 5000 - 2400}" cy="${(i * 211) % 400 + 1080}" r="${40 + (i % 3) * 16}" fill="#5F7F57"/>`;
    s += `<rect x="-2600" y="890" width="6000" height="130" fill="${C.jalan}"/>` + Array.from({ length: 30 }, (_, i) => `<rect x="${i * 200 - 2600}" y="951" width="110" height="8" fill="${C.marka}" opacity=".6"/>`).join("");
    s += `<rect x="220" y="140" width="1060" height="680" rx="16" fill="${C.bayang}" transform="translate(14 18)"/><rect x="220" y="140" width="1060" height="680" rx="16" fill="${C.dinding2}"/><rect x="250" y="170" width="1000" height="620" rx="10" fill="${C.dinding}"/>`;
    for (let i = 0; i < 4; i++) for (let j = 0; j < 3; j++) s += `<rect x="${310 + i * 230}" y="${220 + j * 190}" width="160" height="110" rx="10" fill="${C.kaca}" opacity=".85"/><rect x="${320 + i * 230}" y="${230 + j * 190}" width="60" height="90" fill="${C.kacaT}" opacity=".5"/>`;
    // lapangan parkir mungil (penuh)
    s += `<rect x="1340" y="520" width="380" height="320" rx="8" fill="#5A6078"/><rect x="1500" y="840" width="70" height="60" fill="#5A6078"/>`;
    for (let r = 0; r < 2; r++) for (let j = 0; j < 5; j++) { const x = 1376 + j * 72, y = r ? 780 : 580; s += `<rect x="${x - 34}" y="${y - 60}" width="4" height="120" fill="${C.marka}"/>` + mobilAtas(x, y, 90, C.toko[(r * 5 + j) % 7], 0.5); }
    // antrean mobil dari pintu parkir sampai jalan raya
    const N = 20;
    for (let i = 0; i < N; i++) {
      const target = 1440 - i * 170, ts = t.mobilA - 1.0 + i * 0.16, x = Math.min(target, target - 2400 + 2600 * (T - ts));
      if (x < -2600) continue;
      s += mobilAtas(x, 930, 0, C.toko[(i * 3 + 1) % 7], 0.95, { lampu: 1 });
      const tb = t.klakson + (i % 5) * 0.27 + Math.floor(i / 5) * 0.11, kb = lin(T, tb, tb + 0.15) * (1 - lin(T, tb + 0.7, tb + 0.9));
      if (i % 2 === 0 && kb > 0) s += `<g transform="translate(${f1(x)} ${f1(860 - kb * 20)}) scale(${(0.6 + 0.4 * kb).toFixed(2)})" opacity="${kb.toFixed(2)}"><path d="M-70 -50 h140 a20 20 0 0 1 20 20 v40 a20 20 0 0 1 -20 20 h-90 l-20 26 l-4 -26 h-26 a20 20 0 0 1 -20 -20 v-40 a20 20 0 0 1 20 -20z" fill="#FFFFFF"/><text x="0" y="12" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="${C.merahG}">TIN!</text></g>`;
    }
    return KP.kamera(svg(s), c) + KP.efekKata(T, t.klakson, "TIN! TIN!", 960, 300, { warna: C.kuning, uk: 120 });
  }
  // P3 gedung parkir bertingkat + bawah tanah
  const tebeP3 = animAbs([{ t: t.jadi - 0.3, pose: "menarikTuas" }, { t: t.gedung + 0.3, pose: "menjelaskan" }, { t: t.bawah, pose: "kaget", loncat: true }, { t: t.bawah + 0.8, pose: "bangga" }], 3);
  function p3(T) {
    const c = KP.jalur(T, { cx: 960, cy: 440, z: 1.1 }, [[t.jadi, t.bertingkat + 0.4, { cx: 980, cy: 420, z: 0.98 }], [t.bawah - 0.4, t.beres, { cx: 980, cy: 600, z: 0.95 }]]);
    const G = 640, S = 0.72, isi = (j) => (j * 5 + 3) % 4 !== 0;
    let s = M.langitKota(1920, 1080, T, { senja: 0.4 }) + `<rect x="-800" y="${G}" width="3600" height="1200" fill="#7A5E4C"/>`;
    for (let i = 0; i < 40; i++) s += `<circle cx="${(i * 233) % 3400 - 700}" cy="${G + 40 + (i * 97) % 700}" r="${8 + (i % 4) * 5}" fill="#6A5040"/>`;
    s += `<rect x="-800" y="${G - 14}" width="3600" height="16" fill="${C.jalanB}"/>`;
    // gali: lubang basement terbuka
    const gali = halus(lin(T, t.bawah - 0.4, t.bawah + 0.5));
    if (gali > 0) s += `<rect x="${1080 - 520}" y="${G}" width="1040" height="${f1(520 * gali)}" fill="#2E3550"/>`;
    for (let i = 0; i < 2; i++) { const k = halus(lin(T, t.bawah + i * 0.35, t.bawah + 0.6 + i * 0.35)); if (k > 0) s += `<g opacity="${k.toFixed(2)}">${deck(1080, G + (i + 1) * 0.72 * 344 * 1, S, T, { n: 6, isi, lampu: () => 0, label: "B" + (i + 1), benih: i * 2 + 4 })}</g>`; }
    for (let i = 0; i < 3; i++) { const k = halus(lin(T, t.gedung + i * 0.35, t.gedung + 0.5 + i * 0.35)); if (k <= 0) continue; s += `<g transform="translate(0 ${G}) scale(1 ${k.toFixed(3)}) translate(0 ${-G})">${deck(1080, G - i * 0.72 * 344, S, T, { n: 6, isi, lampu: () => 0, benih: i * 3 })}</g>`; }
    // ramp
    const rk = halus(lin(T, t.bertingkat, t.bertingkat + 0.6));
    if (rk > 0) s += `<path d="M${1080 + 540} ${G} L${1080 + 760} ${G - 240} M${1080 + 540} ${G} L${1080 + 760} ${G + 240}" stroke="${C.plat}" stroke-width="26" stroke-linecap="round" opacity="${rk.toFixed(2)}"/>`;
    return KP.kamera(svg(s) + KP.tebe(tebeP3(T), 300, G, 300), c);
  }
  // P4 tampak atas basement: muter-muter, coretan jalur
  const tebeP4 = animAbs([{ t: t.beres - 0.3, pose: "bangga" }, { t: t.belum, pose: "kaget", loncat: true }, { t: t.sekarang + 0.2, pose: "bingung" }], 6);
  const CORET = (() => { const r = []; let s = 7; const a = () => (s = (s * 9301 + 49297) % 233280) / 233280; let x = 1700, y = 980; for (let i = 0; i < 22; i++) { r.push([x, y]); x = 700 + a() * 1000; y = 220 + (i % 2 ? a() * 250 + 620 : a() * 250 + 140); } return r; })();
  function p4(T) {
    const c = KP.jalur(T, { cx: 1100, cy: 540, z: 0.95 }, [[t.beres, t.kosong + 0.5, { cx: 1150, cy: 540, z: 1.05 }, (x) => x]]);
    let s = `<rect x="-400" y="-300" width="2800" height="1700" fill="#3C4260"/>`;
    for (const yy of [260, 540, 820]) for (let j = 0; j < 14; j++) { const x = 560 + j * 100; s += `<rect x="${x - 48}" y="${yy - 70}" width="4" height="140" fill="${C.marka}" opacity=".7"/>` + mobilAtas(x, yy, 90, C.toko[(j * 3 + yy) % 7], 0.6); }
    for (const x of [540, 1960]) s += `<rect x="${x - 20}" y="150" width="40" height="780" fill="#2C3150"/>`;
    // coretan jalur (digambar sepanjang waktu)
    const k = lin(T, t.sekarang - 0.2, t.kosong + 0.6);
    let d = "M" + CORET.map((p) => p.join(" ")).join(" L"), pj = 9000;
    s += `<path d="${d}" fill="none" stroke="${C.kuning}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${pj}" stroke-dashoffset="${f1(pj * (1 - k))}" opacity=".9"/>`;
    // mobil mengikuti ujung coretan
    const seg = k * (CORET.length - 1), i0 = Math.min(CORET.length - 2, Math.floor(seg)), fr = seg - i0, A = CORET[i0], B = CORET[i0 + 1];
    if (k > 0) s += mobilAtas(lerp(A[0], B[0], fr), lerp(A[1], B[1], fr), (Math.atan2(B[1] - A[1], B[0] - A[0]) * 180) / Math.PI, C.teal, 0.8, { tebe: 1 });
    return KP.kamera(svg(s), c) + KP.tebe(tebeP4(T), 260, 1040, 400);
  }
  // P5 turun B1 → B2, semua penuh, bensin tinggal setengah
  const tebeP5 = animAbs([{ t: t.b1 - 0.4, pose: "penasaran" }, { t: t.penuh1, pose: "kaget" }, { t: t.b2, pose: "curiga" }, { t: t.penuh2, pose: "kaget" }, { t: t.bensin, pose: "sedih" }], 8);
  function p5(T) {
    const Y1 = 420, Y2 = 860, isi = () => true;
    // jalur mobil: B1 kiri → kanan, ramp turun, B2 kanan → kiri
    const a = t.b1 - 0.4, b = t.b2 - 0.5, c2 = t.b2 + 0.2, d = t.setengah + 0.8;
    let x, y, ar = 1;
    if (T < b) { x = lerp(-200, 1700, halus(lin(T, a, b)) * 0.6 + lin(T, a, b) * 0.4); y = Y1; }
    else if (T < c2) { const k = halus(lin(T, b, c2)); x = lerp(1700, 2000, Math.sin(k * Math.PI / 2)); y = lerp(Y1, Y2, k); ar = k > 0.5 ? -1 : 1; }
    else { x = lerp(2000, 200, halus(lin(T, c2, d))); y = Y2; ar = -1; }
    const cam = { cx: Math.min(1700, Math.max(560, x)), cy: y - 200, z: 1.2 };
    let s = `<rect x="-800" y="-400" width="3600" height="1800" fill="#2C3150"/>`;
    s += deck(900, Y1, 1, T, { n: 8, isi, label: "B1", benih: 1 }) + deck(900, Y2, 1, T, { n: 8, isi, label: "B2", benih: 4 });
    s += `<path d="M1900 ${Y1} Q2050 ${(Y1 + Y2) / 2} 1950 ${Y2}" fill="none" stroke="${C.plat}" stroke-width="30"/>`;
    s += stempel(T, t.penuh1, 1250, Y1 - 160) + stempel(T, t.penuh1 + 0.12, 650, Y1 - 160, 0.8) + stempel(T, t.penuh2, 1300, Y2 - 160) + stempel(T, t.penuh2 + 0.12, 700, Y2 - 160, 0.8);
    const html = svg(s) + mobilTebe(x, y + 6, 1.05, T, tebeP5(T), { arah: ar, putar: x / 26, lampu: 1 });
    // HUD bensin
    const jarum = lerp(-70, -10, 0) + lerp(0, -0, 0), ang = lerp(70, 0, halus(lin(T, t.bensin, t.setengah + 0.3))), hud = lin(T, t.bensin - 0.4, t.bensin);
    const g = hud > 0 ? svg(`<g transform="translate(1600 330)" opacity="${hud.toFixed(2)}"><path d="M-120 0 A120 120 0 0 1 120 0Z" fill="#1E2340" opacity=".85"/><path d="M-100 0 A100 100 0 0 1 100 0" fill="none" stroke="${C.merah}" stroke-width="14" stroke-dasharray="40 400"/><path d="M-100 0 A100 100 0 0 1 100 0" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="4 26" opacity=".6"/>`
      + `<path d="M-14 -40 h22 v34 h-22z M8 -32 l10 6 v20" fill="none" stroke="#FFFFFF" stroke-width="5" opacity=".8"/><line x1="0" y1="0" x2="0" y2="-92" stroke="${C.kuning}" stroke-width="9" stroke-linecap="round" transform="rotate(${f1(ang)})"/><circle r="12" fill="${C.kuning}"/></g>`) : "";
    return KP.kamera(html, cam) + g;
  }
  // P6 muter tiga kali lewat mobil pink yang sama
  const tebeP6 = animAbs([{ t: t.kamu2 - 0.3, pose: "curiga" }, { t: t.sama, pose: "bingung" }], 10);
  function p6(T) {
    const c = KP.jalur(T, { cx: 980, cy: 540, z: 1.0 }, [[t.kamu2 - 0.3, t.jadi2, { cx: 1000, cy: 540, z: 1.08 }, (x) => x]]);
    const lup = lin(T, t.kamu2 - 0.2, t.jadi2 - 0.2) * 3, pos = (u) => { const a = u * Math.PI * 2 - Math.PI / 2, cs = Math.cos(a), sn = Math.sin(a); return [1000 + 520 * Math.sign(cs) * Math.pow(Math.abs(cs), 0.5), 540 + 330 * Math.sign(sn) * Math.pow(Math.abs(sn), 0.5)]; };
    let s = `<rect x="-400" y="-300" width="2800" height="1700" fill="#3C4260"/><rect x="620" y="330" width="760" height="420" rx="30" fill="#2C3150"/>`;
    for (let j = 0; j < 8; j++) s += mobilAtas(690 + j * 88, 420, 90, j === 4 ? "#F27AB0" : C.toko[(j * 2) % 7], 0.55) + mobilAtas(690 + j * 88, 660, 90, C.toko[(j * 3 + 1) % 7], 0.55);
    // tangan melambai dari mobil pink
    const lw = Math.sin(T * 12) * 18;
    s += `<g transform="translate(1042 470) rotate(${f1(lw)})"><rect x="-6" y="0" width="12" height="34" rx="6" fill="${C.kulit[1]}"/><circle cx="0" cy="38" r="12" fill="${C.kulit[1]}"/></g>`;
    for (let i = 0; i < 4; i++) s += `<rect x="-200" y="${120 + i * 900}" width="2400" height="0" fill="none"/>`;
    const [x, y] = pos(lup % 1), [x2, y2] = pos((lup + 0.01) % 1);
    s += mobilAtas(x, y, (Math.atan2(y2 - y, x2 - x) * 180) / Math.PI, C.teal, 0.85, { tebe: 1, lampu: 1 });
    // hitungan lewat (melewati mobil pink di atas tengah)
    const n = Math.min(3, Math.floor(lup + 0.48) + (lup > 0.02 ? 0 : 0));
    const lbl = n >= 1 ? `<div style="position:absolute;left:1560px;top:250px;font:800 120px Poppins;color:${C.kuning};-webkit-text-stroke:12px #1E1E1E;paint-order:stroke fill;transform:scale(${(1 + 0.25 * (1 - lin((lup + 0.48) % 1, 0, 0.15))).toFixed(3)})">${n}×</div>` : "";
    const kd = Math.sin(T * 40) * 2 * lin(T, t.sama - 0.4, t.sama);
    return KP.kamera(svg(s), c) + lbl + `<div style="position:absolute;inset:0;transform:translateX(${f1(kd)}px)">${KP.tebe(tebeP6(T), 250, 1050, 380)}</div>`;
  }
  // P7–P8 pasang lampu, hijau/merah, Nadia & pegawai khayalan, sensor
  const ISI7 = [1, 0, 1, 1, 0, 1, 0], N7 = 7, SW7 = 250, Y7 = 900, TL7 = 520;
  const xSlot = (j) => 960 + (j - (N7 - 1) / 2) * SW7;
  const tebeP7 = animAbs([{ t: t.jadi2 - 0.3, pose: "semangat" }, { t: t.kecil + 0.4, pose: "sorak", loncat: true }, { t: t.hijau, pose: "menjelaskan" }, { t: t.pasti, pose: "bingung" }, { t: t.ribuan, pose: "tertawa" }, { t: t.yang, pose: "menjelaskan", tanda: "!" }], 4);
  const nadP8 = KP.nadiaAnimasi([{ t: t.pasti - 0.5, ekspresi: "yakin", bicara: [t.pasti, t.satu2 + 1.0] }, { t: t.satu2 + 0.4, ekspresi: "katanya" }, { t: t.dipencetin + 0.2, ekspresi: "kaget" }, { t: t.sensor + 0.2, ekspresi: "paham" }]);
  function p7(T) {
    const pasang = (j) => t.atas - 0.2 + (N7 - 1 - j) * 0.32, lampu = (j) => lin(T, pasang(j), pasang(j) + 0.3);
    const parkir = halus(lin(T, t.merah + 0.3, t.mobil - 0.1)), isi = (j) => ISI7[j] || (j === 4 && parkir >= 1), merah = (j) => (ISI7[j] ? 1 : j === 4 ? lin(T, t.mobil, t.mobil + 0.25) : 0);
    const sorot = (j) => { const g = lin(T, t.hijau, t.hijau + 0.3) * (1 - lin(T, t.merah, t.merah + 0.3)), r = lin(T, t.merah, t.merah + 0.3) * (1 - lin(T, t.pasti - 0.5, t.pasti)); return (ISI7[j] ? r : g) * (0.6 + 0.4 * Math.sin(T * 7)); };
    const sens = lin(T, t.yang + 0.2, t.sensor), z = halus(lin(T, t.yang, t.sensor + 0.2));
    const c = KP.jalur(T, { cx: 980, cy: 600, z: 1.0 }, [[t.jadi2 - 0.3, t.kecil + 0.3, { cx: 960, cy: 580, z: 1.04 }, (x) => x], [t.pasti - 0.4, t.yang, { cx: 1060, cy: 600, z: 1.0 }], [t.yang, t.sensor + 0.3, { cx: xSlot(2) + 50, cy: Y7 - TL7 + 40, z: 2.6 }], [t.nempel, t.dia, { cx: xSlot(2) + 40, cy: Y7 - TL7 + 60, z: 2.3 }, (x) => x]]);
    let s = `<rect x="-600" y="-400" width="3200" height="1900" fill="#2C3150"/>` + deck(960, Y7, 1, T, { n: N7, sw: SW7, tl: TL7, isi, lampu, merah, sorot, sensor: lin(T, t.yang - 0.2, t.yang + 0.3), benih: 2 });
    // mobil yang parkir (kanan → slot 4)
    if (parkir > 0 && parkir < 1) s += M.mobil(lerp(2300, xSlot(4), parkir), Y7 - 8, 1, T, { warna: C.toko[(4 * 3 + 2) % 7], lampu: 1, putar: -parkir * 40, arah: -1 });
    // sorot sensor
    if (sens > 0) s += `<circle cx="${xSlot(2) + 44}" cy="${Y7 - TL7 + 14}" r="${f1(30 + 6 * Math.sin(T * 6))}" fill="none" stroke="${C.kuning}" stroke-width="5" opacity="${sens.toFixed(2)}"/>`;
    // Tebe di tangga bergeser dari kanan ke kiri memasang lampu
    const kT = halus(lin(T, t.jadi2 - 0.1, t.kecil + 0.1)), xT = lerp(xSlot(N7 - 1) + 60, xSlot(0) - 60, kT), turun = halus(lin(T, t.kecil + 0.3, t.hijau)), tgOp = 1 - lin(T, t.kecil + 0.4, t.hijau);
    const xTb = lerp(xT, 120, turun), yTb = lerp(Y7 - 250, Y7, turun);
    const tg = tgOp > 0 ? `<g opacity="${tgOp.toFixed(2)}">${tangga(xT, Y7, 260)}</g>` : "";
    let html = svg(s + tg) + KP.tebe(tebeP7(T), xTb, yTb, 300);
    return KP.kamera(html, c);
  }
  function gelembungPikir(T) {
    const a = t.pasti + 0.05, b = t.yang + 0.1, k = halus(lin(T, a, a + 0.5)), op = cl(lin(T, a, a + 0.2)) * (1 - lin(T, b - 0.25, b));
    if (op <= 0.001) return "";
    const lebar = lerp(1, 0.55, halus(lin(T, t.ribuan - 0.2, t.ribuan + 0.8))); // zoom out: deret slot tak berujung
    const runK = lin(T, a + 0.3, t.dipencetin), jatuh = halus(lin(T, t.dipencetin, t.dipencetin + 0.35));
    const sx = (j) => j * 200;
    let isi = `<rect x="-2000" y="-400" width="4000" height="800" fill="#3C4260"/>`;
    for (let j = -12; j < 12; j++) isi += `<rect x="${sx(j) - 4}" y="-140" width="8" height="30" fill="${C.rangka}"/><circle cx="${sx(j)}" cy="-100" r="16" fill="${(j + 40) % 3 === 0 ? C.merah : C.hijau}"/><rect x="${sx(j) - 96}" y="150" width="6" height="10" fill="${C.marka}"/>`;
    isi += `<rect x="-2000" y="160" width="4000" height="20" fill="${C.plat}"/>`;
    // pegawai berlari bawa tangga, memencet tiap lampu
    const px = lerp(-300, 300, runK) + (jatuh > 0 ? 40 * jatuh : 0), lompat = jatuh > 0 ? 0 : Math.abs(Math.sin(T * 9)) * 18;
    isi += `<g transform="translate(${f1(px)} ${f1(160 - lompat)}) rotate(${f1(jatuh * -88)})">${M.pengunjung(0, 0, 1.25, T, { warna: 6, jalan: 1 - jatuh })}<g transform="rotate(${f1(-20 + jatuh * 40)})">${tangga(46, 0, 200, 0.7)}</g></g>`;
    if (jatuh > 0) isi += `<g opacity="${jatuh.toFixed(2)}">${[0, 1, 2].map((i) => `<circle cx="${f1(px - 60 + i * 26)}" cy="${f1(90 - ((T * 0.8 + i / 3) % 1) * 60)}" r="9" fill="#fff" opacity=".7"/>`).join("")}</g>`;
    return `<div style="position:absolute;left:0;top:0;opacity:${op.toFixed(3)};transform:scale(${(0.5 + 0.5 * k).toFixed(3)});transform-origin:1320px 620px">${svg(
      `<defs><clipPath id="b4pikir"><ellipse cx="760" cy="400" rx="560" ry="290"/></clipPath></defs><ellipse cx="760" cy="400" rx="580" ry="310" fill="#FFFFFF"/>`
      + `<g clip-path="url(#b4pikir)"><g transform="translate(760 400) scale(${lebar.toFixed(3)})">${isi}</g></g><circle cx="1230" cy="660" r="36" fill="#fff"/><circle cx="1300" cy="720" r="22" fill="#fff"/>`)}</div>`;
  }
  function p7plus(T) {
    const dn = KP.masuk(T, t.pasti - 0.5, t.dia - 0.1, { dari: "kanan", jarak: 600 });
    return p7(T) + gelembungPikir(T) + tokoh(KP.nadia(nadP8(T), 1560, 1070, 620), dn) + KP.efekKata(T, t.dipencetin + 0.05, "GUBRAK!", 760, 300, { warna: C.kuning });
  }
  // P9 sensor nembak bunyi → mantul atap mobil → lampu merah
  const tebeP9 = animAbs([{ t: t.dia - 0.3, pose: "bingung" }, { t: t.bunyinya - 0.4, pose: "kaget", jalan: [t.bunyinya - 0.4, t.bunyinya + 0.4] }, { t: t.mantul + 0.4, pose: "menjelaskan" }, { t: t.merah2, pose: "sorak", tanda: "!" }], 5);
  function p9(T) {
    const c = KP.jalur(T, { cx: 960, cy: 520, z: 1.06 }, [[t.dia - 0.3, t.semua, { cx: 960, cy: 540, z: 1.0 }, (x) => x]]);
    const Yc = 150, Yf = 960, sx = 960, masuk = halus(lin(T, t.bunyinya - 0.3, t.mantul + 0.35)), mx = lerp(2400, sx, masuk), atapY = Yf - 84 * 2;
    const ada = masuk > 0.95, jarak = ada ? atapY - Yc - 60 : Yf - Yc - 120, merah = lin(T, t.merah2 - 0.05, t.merah2 + 0.2), w = mix(C.hijau, C.merah, merah);
    let s = `<rect x="-600" y="-400" width="3200" height="1900" fill="#363D5E"/><rect x="-600" y="${Yc - 60}" width="3200" height="60" fill="${C.plat}"/><rect x="-600" y="${Yf}" width="3200" height="200" fill="#4A5170"/><rect x="-600" y="${Yf}" width="3200" height="14" fill="${C.platG}"/>`;
    s += `<rect x="${sx - 330}" y="${Yf - 4}" width="12" height="8" fill="${C.marka}"/><rect x="${sx + 318}" y="${Yf - 4}" width="12" height="8" fill="${C.marka}"/>`;
    // lampu & sensor besar
    s += `<path d="M${sx + 150} ${Yc + 60} L${sx + 60} ${Yf} L${sx + 340} ${Yf} L${sx + 210} ${Yc + 60}Z" fill="${w}" opacity=".08"/><rect x="${sx + 172}" y="${Yc}" width="16" height="30" fill="${C.rangka}"/><circle cx="${sx + 180}" cy="${Yc + 56}" r="60" fill="${w}" opacity=".25"/><circle cx="${sx + 180}" cy="${Yc + 56}" r="30" fill="${w}"/><circle cx="${sx + 170}" cy="${Yc + 46}" r="9" fill="#fff" opacity=".7"/>`;
    s += `<rect x="${sx - 60}" y="${Yc}" width="120" height="54" rx="12" fill="${C.logamT}"/><circle cx="${sx - 26}" cy="${Yc + 30}" r="16" fill="${C.rangka}"/><circle cx="${sx + 26}" cy="${Yc + 30}" r="16" fill="${C.rangka}"/>`;
    const nb = lin(T, t.nembak - 0.2, t.nembak + 0.1);
    s += gelombang(sx, Yc + 60, T, nb * (ada ? 0.9 : 1), jarak, 1, "#FFFFFF", 4, 0.9);
    if (ada) s += gelombang(sx, atapY - 10, T + 0.5, lin(T, t.mantul - 0.1, t.mantul + 0.2), jarak, -1, C.kuning, 4, 0.9);
    if (masuk > 0) s += M.mobil(mx, Yf - 8, 2, T, { warna: C.toko[1], lampu: 1, putar: -mx / 40, arah: -1, rem: masuk > 0.9 ? 1 : 0 });
    const xT = lerp(sx - 60, sx - 640, halus(lin(T, t.bunyinya - 0.4, t.bunyinya + 0.4)));
    const titik = lin(T, t.kedengeran - 0.1, t.kedengeran + 0.2) * (1 - lin(T, t.bunyinya - 0.3, t.bunyinya));
    const [hx, hy] = tP(xT, Yf, 420, 340, 60);
    const dots = titik > 0 ? svg(`<g opacity="${titik.toFixed(2)}"><ellipse cx="${f1(hx + 60)}" cy="${f1(hy - 40)}" rx="90" ry="56" fill="#fff"/>${[0, 1, 2].map((i) => `<circle cx="${f1(hx + 30 + i * 30)}" cy="${f1(hy - 40)}" r="9" fill="${C.rangka}" opacity="${(0.4 + 0.6 * ((Math.floor(T * 4) + i) % 3 === 0)).toFixed(2)}"/>`).join("")}</g>`) : "";
    return KP.kamera(svg(s) + KP.tebe(tebeP9(T), xT, Yf, 420) + dots, c) + KP.efekKata(T, t.merah2, "TING!", 1300, 330, { warna: C.merah, uk: 100 });
  }
  // P10 semua sensor lapor ke satu otak yang ngitung sisa slot
  const ISA = [1, 1, 0, 1, 1, 1, 0, 1], ISB = [1, 0, 1, 1, 1, 1, 1, 0];
  const SISA = ISA.filter((v) => !v).length + ISB.filter((v) => !v).length;
  function p10(T) {
    const c = KP.jalur(T, { cx: 1060, cy: 560, z: 1.12 }, [[t.semua - 0.3, t.angkanya, { cx: 900, cy: 560, z: 0.92 }, (x) => x]]);
    const Ya = 470, Yb = 900, S = 0.78, garis = lin(T, t.semua, t.lapor + 0.6), hit = Math.round(SISA * lin(T, t.ngitung, t.ngitung + 0.8));
    let s = `<rect x="-600" y="-400" width="3200" height="1900" fill="#2C3150"/>` + deck(1100, Ya, S, T, { n: 8, isi: (j) => ISA[j], lampu: () => 1, sensor: 1, benih: 3 }) + deck(1100, Yb, S, T, { n: 8, isi: (j) => ISB[j], lampu: () => 1, sensor: 1, benih: 5 });
    const x0 = 1100 - 4 * 240 * S, pj = 1700;
    for (const [Y, k] of [[Ya, 0], [Yb, 1]]) {
      const yy = Y - 320 * S - 8, d = `M${x0 + 8 * 240 * S} ${yy} L${x0 - 120} ${yy} L${x0 - 120} ${Y - 60} L250 ${Y - 60} L250 680`;
      s += `<path d="${d}" fill="none" stroke="${C.kuning}" stroke-width="7" stroke-dasharray="${pj}" stroke-dashoffset="${f1(pj * (1 - cl(garis * 1.2 - k * 0.2)))}" opacity=".85"/>`;
      if (garis > 0.5) s += `<path d="${d}" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="6 30" stroke-dashoffset="${f1(-T * 140)}" opacity="${(lin(garis, 0.5, 1) * 0.9).toFixed(2)}"/>`;
    }
    const ok = pop(T, t.otak - 0.4, 0.4);
    s += `<g transform="translate(250 680) scale(${ok.toFixed(3)})"><rect x="-120" y="-90" width="240" height="180" rx="26" fill="${C.logam}"/><rect x="-96" y="-66" width="192" height="100" rx="12" fill="#14202A"/>`
      + `<text x="0" y="10" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="74" fill="${C.hijau}">${hit}</text><circle cx="-80" cy="60" r="9" fill="${C.hijau}" opacity="${(0.5 + 0.5 * Math.sin(T * 8)).toFixed(2)}"/><circle cx="-54" cy="60" r="9" fill="${C.kuning}"/></g>`;
    return KP.kamera(svg(s), c);
  }
  // P11 papan sisa slot di pintu masuk
  const tebeP11 = animAbs([{ t: t.papan - 0.3, pose: "bangga" }, { t: t.masuk, pose: "semangat" }], 11);
  function p11(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.08 }, [[t.angkanya - 0.3, t.ini, { cx: 1020, cy: 540, z: 1.0 }, (x) => x]]);
    const lewat = [t.angkanya + 0.2, t.angkanya + 0.75, t.papan + 0.1], n = SISA + 3 - lewat.filter((x) => T > x).length;
    let s = M.langitKota(1920, 1080, T, { senja: 0.3, malam: 0.6 }) + `<rect x="-400" y="900" width="2800" height="300" fill="${C.jalan}"/>`;
    s += `<path d="M900 300 L2400 300 L2400 900 L900 900Z" fill="#3E4566"/><path d="M1000 900 L2400 900 L2400 1000 L1000 1000Z" fill="#2C3150"/><rect x="880" y="260" width="1500" height="60" fill="${C.plat}"/><path d="M1000 900 L1500 560 L2400 560" fill="none" stroke="${C.plat}" stroke-width="20" opacity=".4"/>`;
    // palang pintu
    const naik = Math.max(...lewat.map((x) => Math.sin(Math.PI * lin(T, x - 0.35, x + 0.35))), Math.sin(Math.PI * lin(T, t.masuk - 0.3, t.masuk + 0.9)));
    s += `<rect x="860" y="760" width="40" height="140" fill="${C.kuning}"/><g transform="rotate(${f1(-80 * naik)} 880 780)"><rect x="880" y="770" width="330" height="20" rx="10" fill="#FFFFFF"/><rect x="940" y="770" width="40" height="20" fill="${C.merah}"/><rect x="1060" y="770" width="40" height="20" fill="${C.merah}"/></g>`;
    lewat.forEach((x, i) => { const k = lin(T, x - 0.6, x + 0.6); if (k > 0 && k < 1) s += M.mobil(lerp(-100, 1600, k), 930, 1.1, T, { warna: C.toko[(i * 2 + 1) % 7], lampu: 1, putar: k * 60 }); });
    s += M.papanSisa(560, 700, 2.0, T, { sisa: n });
    s += `<circle cx="512" cy="580" r="${f1(110 * lin((T - lewat.filter((x) => T > x).slice(-1)[0] || 0) * 0 + 1, 0, 1))}" fill="none"/>`;
    const tk = halus(lin(T, t.papan + 0.3, t.ini + 0.3)), tx = lerp(-250, 1250, tk);
    return KP.kamera(svg(s) + (tk > 0 ? mobilTebe(tx, 940, 1.15, T, tebeP11(T), { putar: tx / 28, lampu: 1 }) : ""), c);
  }
  // P12 nama asli: sistem pemandu parkir
  const DATANG = () => t.ini + 1.3;
  function p12(T) {
    const c = KP.jalur(T, { cx: 960, cy: 600, z: 1.08 }, [[t.ini - 0.3, t.tapi2, { cx: 960, cy: 580, z: 0.96 }, (x) => x]]);
    const S = 0.95, X = 1010, Y = 960, sampai = T >= DATANG(), isiF = (i, j) => (i === 0 && j === 5 ? sampai : (i * 5 + j * 3) % 3 !== 0);
    const sisa = [0, 1, 2].reduce((a, i) => a + [0, 1, 2, 3, 4, 5, 6, 7].filter((j) => !isiF(i, j)).length, 0);
    let s = M.langitKota(1920, 1080, T, { senja: 0.3, malam: 0.5 }) + M.gedungParkir(X, Y, S, T, { lantai: 3, slot: 8, isi: isiF, sorot: sampai ? null : [0, 5], sisa });
    if (!sampai) { const [sx] = M.slotXY(0, 5, S, {}), k = halus(lin(T, t.ini, DATANG())); s += M.mobil(lerp(X + 1100, X + sx, k), Y - 4 * S, 0.82 * S, T, { warna: C.toko[5], lampu: 1, putar: -k * 50, arah: -1 }); }
    return KP.kamera(svg(s), c) + kartuNama(T, t.sistem - 0.1, "PEMANDU PARKIR", { y: 150 });
  }
  // P13 tetap nyasar: keluar lift, rambu menunjuk ke segala arah
  const tebeP13 = animAbs([{ t: t.tapi2 - 0.3, pose: "netral", jalan: [t.tapi2 + 0.3, t.tapi2 + 1.3] }, { t: t.tapi2 + 1.4, pose: "bingung" }, { t: t.nyasar, pose: "kaget" }], 13);
  function p13(T) {
    const pusing = lin(T, t.nyasar - 0.6, t.nyasar + 0.4), c = { cx: 960, cy: 560, z: 1.0 + 0.06 * lin(T, t.tapi2, t.mal), r: Math.sin(T * 1.6) * 2.5 * pusing };
    let s = `<rect x="-400" y="-300" width="2800" height="1700" fill="#3A4163"/><rect x="-400" y="820" width="2800" height="500" fill="#4A5170"/>`;
    for (let i = 0; i < 9; i++) { const x = -200 + i * 300; s += `<rect x="${x}" y="200" width="70" height="640" fill="#4E567A"/><rect x="${x}" y="420" width="70" height="40" fill="${C.kuning}" opacity=".7"/>`; }
    for (let i = 0; i < 12; i++) s += `<rect x="${i * 200 - 300}" y="${860 + (i % 2) * 90}" width="120" height="10" fill="${C.marka}" opacity=".4"/>`;
    // lift
    const buka = halus(lin(T, t.tapi2 - 0.1, t.tapi2 + 0.4));
    s += `<rect x="760" y="300" width="400" height="530" fill="#262B45"/><rect x="${f1(760 - buka * 190)}" y="300" width="200" height="530" fill="${C.logam}"/><rect x="${f1(960 + buka * 190)}" y="300" width="200" height="530" fill="${C.logam}"/><rect x="740" y="270" width="440" height="34" fill="${C.logamG}"/>`;
    // rambu panah berputar ke arah berbeda
    [[260, 240, 1.3], [620, 160, -0.9], [1330, 170, 1.1], [1650, 260, -1.5], [400, 560, 0.7], [1520, 560, -1.2]].forEach(([x, y, v], i) => {
      const a = i * 70 + T * 60 * v * (0.3 + pusing);
      s += `<g transform="translate(${x} ${y})"><rect x="-6" y="-200" width="12" height="160" fill="${C.rangka}"/><rect x="-80" y="-50" width="160" height="100" rx="16" fill="${C.hijauG}"/><g transform="rotate(${f1(a)})"><path d="M-40 -10 h40 v-22 l40 32 l-40 32 v-22 h-40z" fill="#fff"/></g></g>`;
    });
    const k = halus(lin(T, t.tapi2 + 0.3, t.tapi2 + 1.3));
    return KP.kamera(svg(s) + KP.tebe(tebeP13(T), 960, lerp(820, 960, k), lerp(330, 460, k)), c) + KP.efekKata(T, t.nyasar, "NYASAR!", 1350, 330, { warna: C.kuning });
  }
  // P14 pertanyaan obrolan
  const tebeP14 = animAbs([{ t: t.mal - 0.4, pose: "penasaran", bicara: [t.mal, t.pusing + 0.4] }, { t: t.pusing - 0.2, pose: "angkatBahu" }], 14);
  function p14(T) {
    const c = KP.jalur(T, { cx: 960, cy: 560, z: 1.0 }, [[t.mal - 0.4, t.aku, { cx: 990, cy: 540, z: 1.06 }, (x) => x]]);
    let s = `<rect x="-300" y="-300" width="2600" height="1700" fill="#2E3A6C"/>`;
    for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) s += `<rect x="${i * 360 - 120}" y="${j * 300 - 60}" width="300" height="230" rx="20" fill="#36437A"/>`;
    s += `<path d="M-200 470 L2200 470 M420 -300 L420 1400 M1500 -300 L1500 1400" stroke="${C.kuning}" stroke-width="10" stroke-dasharray="30 30" stroke-dashoffset="${f1(-T * 50)}" opacity=".35"/>`;
    s += `<text x="1520" y="520" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="520" fill="#FFFFFF" opacity=".06">?</text>`;
    const x = 1500, y = 1040, h = 620, p = tebeP14(T), [kx, ky] = tP(x, y, h, p.tanganN[0], p.tanganN[1]);
    const kunci = `<g transform="translate(${f1(kx)} ${f1(ky - 20)}) rotate(-20)"><rect x="-26" y="-60" width="52" height="70" rx="20" fill="#2A2E40"/><circle cx="0" cy="-30" r="8" fill="${C.merah}"/><rect x="-6" y="6" width="12" height="60" fill="${C.logam}"/><rect x="6" y="40" width="14" height="8" fill="${C.logam}"/></g>`;
    return KP.kamera(svg(s) + KP.tebe(p, x, y, h) + svg(kunci), c)
      + kartuTanya(T, t.mal - 0.1, 1e9, `Mal mana di kotamu yang parkirnya <span style="background:${C.kuning};border-radius:16px;padding:0 14px">paling bikin pusing?</span>`);
  }
  // P15 lupa parkir di lantai berapa (dua kali)
  const tebeP15 = animAbs([{ t: t.aku - 0.3, pose: "menjelaskan", bicara: [t.aku, t.dua + 1.0] }, { t: t.lupa, pose: "berpikir" }, { t: t.berapa, pose: "bingung" }, { t: t.dua - 0.1, pose: "angkatBahu" }], 15);
  function p15(T) {
    const c = KP.jalur(T, { cx: 560, cy: 300, z: 1.45 }, [[t.lupa - 0.2, t.berapa, { cx: 1000, cy: 680, z: 0.86 }], [t.dua - 0.3, t.oke, { cx: 760, cy: 420, z: 1.15 }, (x) => x]]);
    const S = 0.66, Ys = [400, 720, 1040], isi = (j) => (j * 7 + 2) % 3 !== 0;
    let s = `<rect x="-600" y="-400" width="3200" height="1900" fill="#2C3150"/>` + Ys.map((Y, i) => deck(1000, Y, S, T, { n: 8, isi: (j) => (i === 2 && j === 6 ? false : isi(j + i)), label: "B" + (i + 1), benih: i * 2 })).join("");
    const fl = lin(T, t.lupa + 0.4, t.lupa + 0.6) * (0.5 + 0.5 * Math.sign(Math.sin(T * 14)));
    const [cx6] = [1000 + (6.5 - 4) * 240 * S];
    s += M.mobil(cx6, Ys[2] - 8 * S, S, T, { warna: C.teal, lampu: fl, rem: fl });
    if (fl > 0) s += `<circle cx="${f1(cx6)}" cy="${Ys[2] - 40}" r="120" fill="${C.kuning}" opacity="${(0.18 * fl).toFixed(2)}"/>`;
    const dk = pop(T, t.dua, 0.4);
    const dua = dk > 0 ? `<g transform="translate(560 120) scale(${dk.toFixed(3)})"><circle r="70" fill="${C.kuning}"/><text x="0" y="26" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="76" fill="#1E1E1E">2×</text></g>` : "";
    return KP.kamera(svg(s) + KP.tebe(tebeP15(T), 430, Ys[0], 250) + svg(dua), c) + KP.efekKata(T, t.lupa + 0.45, "BIP! BIP!", 1500, 760, { warna: C.kuning, uk: 90 });
  }
  // P16 kamera naik dari basement ke warung makan lantai tiga: ada api kecil
  function p16(T) {
    const c = KP.jalur(T, { cx: 960, cy: 1000, z: 1.5 }, [[t.oke - 0.2, t.hal + 0.3, { cx: 1260, cy: 560, z: 1.9 }]]);
    const G = 940, S = 1.0, y2 = G - 2 * 150 * S;
    let s = M.langitKota(1920, 1080, T, { senja: 0.5 }) + `<rect x="-1000" y="${G}" width="4000" height="1000" fill="#5B4C43"/>` + M.gedungMal(960, G, S, T, { lantai: 5, maks: 5, bawah: 1, penampang: 1, ramai: 0.6 });
    s += M.mobil(500, G + 150, 0.7, T, { warna: C.teal }) + M.mobil(800, G + 150, 0.7, T, { warna: C.toko[2] });
    const ak = lin(T, t.hal - 0.4, t.hal + 0.4);
    s += `<rect x="1250" y="${y2 - 60}" width="160" height="56" rx="6" fill="${C.logamG}"/><rect x="1270" y="${y2 - 76}" width="60" height="14" rx="4" fill="${C.rangka}"/>` + M.api(1300, y2 - 76, 0.32 * ak, T, { k: ak });
    if (ak > 0) s += `<circle cx="1300" cy="${y2 - 110}" r="${f1(60 + 10 * Math.sin(T * 9))}" fill="${C.api}" opacity="${(0.18 * ak).toFixed(2)}"/>`;
    return KP.kamera(svg(s), c);
  }

  BABF[4] = {
    judul: "Muter cari parkir", sorot: "parkir",
    get fase() {
      const A = babA(4);
      return [{ u: 0, label: "MASALAH" }, { u: t.jadi - A, label: "SOLUSI", judul: "Parkir bertingkat", sorot: "bertingkat" }, { u: t.beres - A, label: "MASALAH", judul: "Slot kosong di mana?", sorot: "kosong" },
        { u: t.jadi2 - A, label: "SOLUSI", judul: "Lampu di slot", sorot: "Lampu" }, { u: t.sistem - 0.1 - A, label: "SOLUSI", judul: "Pemandu parkir", sorot: "Pemandu" }];
    },
    get adegan() {
      const A = babA(4), m = (x) => x - A;
      return [
        { u: 0, f: (T) => p1(T) },
        { u: m(t.kamu - 0.2), tr: "dorong", d: 0.45, f: (T) => p2(T) },
        { u: m(t.jadi - 0.25), tr: "dorong", d: 0.5, f: (T) => p3(T) },
        { u: m(t.beres - 0.12), tr: "dorong", d: 0.4, f: (T) => p4(T) },
        { u: m(t.b1 - 0.18), tr: "dorong", d: 0.4, f: (T) => p5(T) },
        { u: m(t.kamu2 - 0.15), tr: "dorong", d: 0.4, f: (T) => p6(T) },
        { u: m(t.jadi2 - 0.2), tr: "dorong", d: 0.45, f: (T) => p7plus(T) },
        { u: m(t.dia - 0.2), tr: "dorong", d: 0.4, f: (T) => p9(T) },
        { u: m(t.semua - 0.16), tr: "dorong", d: 0.4, f: (T) => p10(T) },
        { u: m(t.angkanya - 0.2), tr: "geser", d: 0.5, f: (T) => p11(T) },
        { u: m(t.ini - 0.2), tr: "dorong", d: 0.45, f: (T) => p12(T) },
        { u: m(t.tapi2 - 0.2), tr: "dorong", d: 0.45, f: (T) => p13(T) },
        { u: m(t.mal - 0.25), tr: "dorong", d: 0.45, f: (T) => p14(T) },
        { u: m(t.aku - 0.2), tr: "dorong", d: 0.45, f: (T) => p15(T) },
        { u: m(t.oke - 0.25), tr: "dorong", d: 0.5, f: (T) => p16(T) },
      ];
    },
    get efek() {
      const A = babA(4);
      return [{ u: t.klakson - A, sfx: "tuut", vol: 0.3 }, { u: t.penuh1 - A, sfx: "tok", vol: 0.35 }, { u: t.dipencetin + 0.05 - A, sfx: "brak", vol: 0.4 },
        { u: t.merah2 - A, sfx: "ding", vol: 0.4 }, { u: t.sistem - 0.1 - A, sfx: "pop", vol: 0.45 }, { u: t.lupa + 0.45 - A, sfx: "bip", vol: 0.4 }];
    },
  };
})();
