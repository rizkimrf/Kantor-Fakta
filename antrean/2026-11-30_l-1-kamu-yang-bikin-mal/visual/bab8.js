/* bab8.js — PENUTUP "KOTA KECIL" (naskah.json adegan 128 ekor, 129–137). Pemilik: Kiki (30 Nov 2026). Hanya ubah file ini.
 * Memakai window.K78 dari bab7.js (denah toko besar bersambung tanpa potong di batas bab). Waktu = detik global dari waktu kata.
 * 20 dtk terakhir (≥ DURASI−20): kanan bawah (x > 1150, y > 620) DIKOSONGKAN untuk end screen YouTube. Gempa: rumah bergoyang, tanpa korban/runtuh. */
(function () {
  // kamera "napas": dorong pelan terus-menerus (hanya zoom-in 0-9%) supaya layar tidak monoton/tersendat (cek_mulus)
  const KP = Object.assign({}, window.KP, { jalur: (T, a, s) => { const v = window.KP.jalur(T, a, s); v.z = (v.z ?? 1) * (1.07 + 0.04 * Math.sin(T * 1.3) + 0.025 * Math.sin(T * 2.1 + 1)); return v; } });
  const C = M.C, mix = M.mix, { tk, pop, R, G, denahBesar, f1, f2 } = window.K78;
  const t = {
    persis: tk("Persis", 494, 494.45), mal: tk("Mal", 496, 496.37), coba: tk("Coba", 498.4, 498.69), dari: tk("Dari", 499.3, 499.57),
    esk: tk("Eskalator,", 503, 503.25), ac: tk("a", 504, 504.33), parkir: tk("parkir", 505.4, 505.69), spr: tk("sprinkler,", 506.6, 506.89), gen: tk("genset,", 507.6, 507.85), tangga: tk("tangga", 508.2, 508.43),
    satu: tk("Satu", 509.4, 509.65), baru: tk("baru.", 512.4, 512.69), mal2: tk("Mal", 513.2, 513.41), kota: tk("kota", 514, 514.21), wiken: tk("wiken.", 515.8, 516.03),
    lain: tk("Lain", 516.5, 516.77), lirik: tk("lirik", 517.9, 518.09), kalau: tk("Kalau", 519.1, 519.33), kaca: tk("kaca", 519.6, 519.81), nunggu: tk("nunggu", 522.4, 522.61),
    berikut: tk("Berikutnya,", 523.4, 523.64), ambruk: tk("ambruk", 525.5, 525.73), menurut: tk("Menurutmu,", 527, 527.25), dulu: tk("dulu?", 530.3, 530.53),
  };
  const ujungA = () => (window.DURASI || 532.7) - 20; // mulai zona end screen

  // ---------- tokoh ----------
  const tebe1 = tebeAnimasi([{ t: 494, pose: "menjelaskan", bicara: [t.persis, t.mal + 1.6] }, { t: t.mal - 0.1, pose: "tertawa" }], { benih: 21 });
  const tebe2 = tebeAnimasi([{ t: 498, pose: "menjelaskan", bicara: [t.coba, t.esk - 0.4] }, { t: t.esk - 0.2, pose: "menghitung", bicara: [t.esk, t.tangga + 0.6] }, { t: t.tangga + 0.5, pose: "bangga", tanda: "!" }], { benih: 22 });
  const tebe3 = tebeAnimasi([{ t: 509, pose: "menjelaskan", bicara: [t.satu, t.baru + 0.5] }, { t: t.baru - 0.3, pose: "angkatBahu" }], { benih: 23 });
  const tebe4 = tebeAnimasi([{ t: 513, pose: "melambai", jalan: [t.mal2 - 0.3, t.wiken + 0.3], bicara: [t.mal2, t.wiken + 0.5] }], { benih: 24 });
  const tebe5 = tebeAnimasi([{ t: 516.4, pose: "menjelaskan", bicara: [t.lain, t.lirik + 0.8] }, { t: t.lirik - 0.1, pose: "berpikir" }], { benih: 25 });
  const nad5 = KP.nadiaAnimasi([{ t: 516.4, ekspresi: "senang" }, { t: t.lirik + 0.1, ekspresi: "paham" }]);
  const tebe6 = tebeAnimasi([{ t: 519, pose: "menjelaskan", bicara: [t.kalau, t.nunggu + 0.9] }, { t: t.nunggu - 0.6, pose: "bangga" }], { benih: 26 });
  const tebe7 = tebeAnimasi([{ t: 523.3, pose: "semangat", bicara: [t.berikut, t.ambruk + 1.0] }, { t: t.ambruk, pose: "kaget", loncat: true }], { benih: 27 });
  const tebe8 = tebeAnimasi([{ t: 527, pose: "berpikir", bicara: [t.menurut, t.dulu + 0.6] }, { t: t.menurut + 1.6, pose: "penasaran" }, { t: t.dulu + 0.7, pose: "penasaran" }], { benih: 28 });

  // ---------- aset lokal ----------
  const sorotKotak = (x, y, w, h, T, a) => { const k = halus(lin(T, a, a + 0.25)) * (1 - 0.65 * halus(lin(T, a + 0.9, a + 1.4))); return k <= 0.01 ? "" : `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="22" fill="none" stroke="${C.kuning}" stroke-width="12" opacity="${f2(k)}"/><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="22" fill="${C.kuning}" opacity="${f2(0.1 * k)}"/>`; };
  const tumbuh = (cx, cy, k, isi) => (k <= 0.001 ? "" : `<g transform="translate(${f1(cx)} ${f1(cy)}) scale(${f2(Math.max(0.001, k))}) translate(${f1(-cx)} ${f1(-cy)})" opacity="${f2(cl(k * 1.5))}">${isi}</g>`);
  function dunia(T, o = {}) { // mal penampang lengkap (koordinat dunia): lantai dasar y 800, basement 800–990
    const k = (a) => (o.semua ? 1 : pop(T, a, 0.45));
    let s = `<rect x="-900" y="800" width="4400" height="900" fill="#5E4E44"/><rect x="-900" y="790" width="4400" height="16" fill="${C.jalanB}"/>`;
    s += M.gedungMal(960, 800, 1, T, { lantai: 5, maks: 5, penampang: 1, bawah: 1, atap: 1, ramai: 0.75, lampu: 1 });
    s += M.lapakHujan(700, 795, 0.3, T, { basah: 0, angin: 0.3, bocor: 0, lampu: 1 });
    s += tumbuh(1350, 720, k(t.esk), M.eskalator(1180, 795, 0.5, T, { naik: 290, penampang: 1, orang: 1, laju: 1.2 }));
    s += tumbuh(960, 400, k(t.ac), M.acSentral(960, 800, 1, T, { lantai: 5, alir: 1 }));
    s += tumbuh(2150, 650, k(t.parkir), M.gedungParkir(2150, 800, 0.9, T, { lantai: 3, slot: 4, sisa: 3, isi: (i, j) => (i * 3 + j) % 3 !== 0 }));
    s += tumbuh(960, 110, k(t.spr), M.barisSprinkler(420, 1500, 112, 0.8, T, { n: 6, panas: 0 }));
    s += tumbuh(1450, 920, k(t.gen), M.genset(1450, 985, 0.5, T, { nyala: 1 }));
    s += tumbuh(60, 400, k(t.tangga), M.tanggaDarurat(60, 800, 0.88, T, { lantai: 5, turun: 1 }));
    if (!o.semua) s += sorotKotak(1150, 620, 400, 200, T, t.esk) + sorotKotak(260, -150, 1420, 1120, T, t.ac) + sorotKotak(1650, 280, 900, 540, T, t.parkir) + sorotKotak(380, 50, 1160, 100, T, t.spr) + sorotKotak(1300, 830, 300, 165, T, t.gen) + sorotKotak(-140, 0, 400, 810, T, t.tangga);
    return s;
  }
  window.K78.duniaMal = dunia;
  const ikonMasalah = [
    (x, y) => `<g transform="translate(${x} ${y})"><circle cx="-24" cy="0" r="34" fill="#9AA8C0"/><circle cx="20" cy="-10" r="40" fill="#AEBBD0"/><rect x="-56" y="0" width="110" height="34" rx="17" fill="#AEBBD0"/>${[-30, 0, 30].map((dx) => `<path d="M${dx} 50 l-8 22" stroke="${C.air}" stroke-width="7" stroke-linecap="round"/>`).join("")}</g>`,
    (x, y) => `<g transform="translate(${x} ${y})"><path d="M-60 50 h30 v-30 h30 v-30 h30 v-30 h30" stroke="${C.rangka}" stroke-width="14" fill="none" stroke-linejoin="round"/></g>`,
    (x, y) => `<g transform="translate(${x} ${y})"><circle r="34" fill="${C.kuning}"/>${[0, 1, 2, 3, 4, 5, 6, 7].map((i) => `<rect x="-5" y="-62" width="10" height="18" rx="5" fill="${C.kuning}" transform="rotate(${i * 45})"/>`).join("")}</g>`,
    (x, y) => M.mobil(x, y + 40, 0.6, 0, { warna: C.toko[0] }),
    (x, y) => M.api(x, y + 50, 0.45, 0, { k: 1 }),
    (x, y) => `<g transform="translate(${x} ${y})"><circle cx="0" cy="-6" r="36" fill="#6B6F82"/><rect x="-18" y="26" width="36" height="24" rx="6" fill="${C.logamG}"/><circle cx="-12" cy="-16" r="8" fill="#fff" opacity=".2"/></g>`,
  ];
  function rumahRangka(T, gy) { // rangka rumah sederhana (tiang, balok, atap, bata bawah) — bergoyang tanpa runtuh
    let s = `<ellipse cx="0" cy="6" rx="300" ry="16" fill="${C.bayang}"/>`;
    for (let r = 0; r < 3; r++) for (let j = 0; j < 9; j++) s += R(-260 + j * 58 + (r % 2) * 29 - 14, -34 - r * 34, 54, 30, r % 2 ? "#C9704F" : "#D9805C");
    for (const x of [-260, -90, 90, 260]) s += R(x - 12, -330, 24, 330, "#B07A4A");
    s += R(-280, -340, 560, 22, "#9A6538") + R(-280, -180, 560, 16, "#9A6538");
    s += `<path d="M-310 -330 L0 -500 L310 -330" stroke="#8A5A30" stroke-width="22" fill="none" stroke-linejoin="round"/><path d="M0 -500 L0 -340" stroke="#8A5A30" stroke-width="14"/>`;
    void gy; return s;
  }
  const bata = (x, y, r) => `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(r)})"><rect x="-70" y="-36" width="140" height="72" rx="8" fill="#D9805C"/><rect x="-70" y="-36" width="140" height="16" rx="8" fill="#E9967A"/><rect x="-70" y="22" width="140" height="14" fill="#B8603F"/></g>`;
  const bambu = (x, y, r) => `<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(r)})"><rect x="-22" y="-200" width="44" height="400" rx="20" fill="#9CC86A"/><rect x="-22" y="-200" width="14" height="400" rx="7" fill="#B8DC8A"/>${[-110, 0, 110].map((yy) => `<rect x="-26" y="${yy - 6}" width="52" height="12" rx="6" fill="#6E9A44"/>`).join("")}</g>`;

  // ---------- adegan ----------
  const sc = {
    s1: (T) => { // eskalator zig-zag tadi ↔ jalur ke toko besar: garis titik kuning yang sama → mal jago bikin kamu jalan
      const kz = halus(lin(T, t.persis - 0.1, t.persis + 1.4));
      let s = R(0, 0, 1920, 1080, "#2B3360");
      s += M.gedungMal(470, 800, 0.66, T, { lantai: 4, maks: 4, penampang: 1, ramai: 0.6, lebar: 1100 }) + M.jalurZigzag(470, 800, 0.66, T, { k: kz, lantai: 4, lebar: 1000, tinggiLantai: 150 });
      s += G(1440, 500, 0.56, denahBesar(T, { anchor: 1, jalan: 0.35 + 0.65 * kz, semuaTerang: 0 }));
      for (let i = 0; i < 10; i++) { const a = t.mal + i * 0.17, k = pop(T, a, 0.25); if (k > 0) s += G(330 + i * 140, 905 - (i % 2) * 26, k, `<ellipse cx="0" cy="0" rx="16" ry="26" fill="${C.kuning}" opacity=".9"/><circle cx="0" cy="-36" r="9" fill="${C.kuning}" opacity=".9"/>`); }
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.0 }, [[t.persis - 0.4, t.mal + 1.8, { cx: 860, cy: 520, z: 1.14 }, (x) => x]]);  // dorong pelan terus
      return KP.kamera(svg(s) + KP.tebe(tebe1(T), 960, 870, 250), c);
    },
    s2: (T) => { // dari terpal di lapak → mundur ke penampang mal lengkap, sistem menyala satu per satu
      const c = KP.jalur(T, { cx: 700, cy: 700, z: 2.4 }, [[t.dari - 0.2, t.esk - 0.2, { cx: 1190, cy: 400, z: 0.65 }]]);
      return svg(M.langitKota(1920, 1080, T, { malam: 0.85, senja: 0.3 })) + KP.kamera(svg(dunia(T)), c) + KP.tebe(tebe2(T), 150, 1065, 240);
    },
    s3: (T) => { // domino: satu masalah → satu solusi → masalah baru (baris domino di atas y 620: aman untuk end screen)
      let s = `<defs><radialGradient id="k8dg" cx=".45" cy=".4" r=".8"><stop offset="0" stop-color="#FFF4DC"/><stop offset="1" stop-color="#F2D9B0"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#k8dg)"/>`;
      s += R(0, 600, 1920, 12, "#D9BF94");
      for (let i = 0; i < 6; i++) {
        const x = 380 + i * 230, y0 = 40, a = t.satu - 0.1 + i * 0.5, jatuh = halus(lin(T, a, a + 0.35)), sudut = 62 * jatuh;
        s += `<g transform="translate(0 ${y0}) translate(${x + 35} 560) rotate(${f1(sudut)}) translate(${-x - 35} -560)"><rect x="${x - 35}" y="360" width="70" height="200" rx="10" fill="${C.rangka}"/><circle cx="${x}" cy="410" r="9" fill="${C.krem}"/><circle cx="${x}" cy="510" r="9" fill="${C.krem}"/><rect x="${x - 30}" y="457" width="60" height="6" fill="${C.krem}"/></g>`;
        const k = pop(T, a + 0.2, 0.4); if (k > 0) s += `<g transform="translate(${x} 320) scale(${f2(k)}) translate(${-x} -320)">${ikonMasalah[i](x, 320)}</g>`;
      }
      return svg(s) + KP.tebe(tebe3(T), 170, 1050, 270);
    },
    s4: (T) => { // mal = kota kecil: tiap lantai jadi jalan kecil, Tebe masuk (komposisi kiri; kanan bawah kosong)
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.0 }, [[t.mal2 - 0.3, t.wiken + 0.8, { cx: 900, cy: 520, z: 1.06 }, (x) => x]]);
      const kk = halus(lin(T, t.kota - 0.1, t.kota + 0.7)), s0 = 0.7, yb = 820, tl = 150 * s0;
      let w = `<rect x="-200" y="${yb}" width="2400" height="400" fill="${C.jalan}"/>` + M.gedungMal(620, yb, s0, T, { lantai: 5, maks: 5, penampang: 1, ramai: 0.7, lampu: 1, lebar: 1400 });
      for (let i = 0; i < 5; i++) { const y = yb - i * tl - 10, op = kk;
        w += `<g opacity="${f2(op)}">${R(150, y - 14, 940, 14, "#3A3F55")}<line x1="160" y1="${y - 7}" x2="1080" y2="${y - 7}" stroke="${C.marka}" stroke-width="2.5" stroke-dasharray="14 12"/>`;
        for (let j = 0; j < 2; j++) { const u = ((T * (0.07 + 0.02 * j) + i * 0.31 + j * 0.5) % 1); w += M.mobil(lerp(170, 1070, u), y - 8, 0.13, T, { warna: C.toko[(i + j * 3) % 7] }); }
        for (let j = 0; j < 4; j++) w += `<rect x="${230 + j * 240}" y="${y - 60}" width="3" height="46" fill="${C.rangka}"/><circle cx="${231 + j * 240}" cy="${y - 62}" r="6" fill="#FFF2C6"/><circle cx="${231 + j * 240}" cy="${y - 62}" r="18" fill="#FFF2C6" opacity=".3"/>`;
        w += `</g>`; }
      const tx = lerp(-120, 300, halus(lin(T, t.mal2 - 0.3, t.wiken + 0.3)));
      return svg(M.langitKota(1920, 1080, T, { malam: 1 })) + KP.kamera(svg(w) + KP.tebe(tebe4(T), tx, 1010, 230), c);
    },
    s5: (T) => { // naik eskalator, Tebe & Nadia melirik ke langit-langit; kamera ikut mendongak ke deret sprinkler
      const c = KP.jalur(T, { cx: 900, cy: 600, z: 1.0 }, [[t.lirik - 0.1, t.kalau + 0.3, { cx: 860, cy: 360, z: 1.05 }]]);
      const p = 0.12 + 0.42 * lin(T, t.lain - 0.4, t.kalau + 0.4), ex = 80, ey = 1000, xx = ex + 90 + p * 900, yy = ey - p * 520;
      let w = R(-300, -400, 2600, 1900, "#E9DCC6") + R(-300, 60, 2600, 60, C.plat) + R(-300, 120, 2600, 10, C.platG);
      for (let j = 0; j < 4; j++) w += R(1200 + j * 0, 0, 0, 0, "#000");
      w += M.barisSprinkler(200, 1700, 230, 0.9, T, { n: 6, panas: 0 });
      for (let j = 0; j < 7; j++) w += R(-100 + j * 300, 136, 110, 8, "#FFF6D8");
      w += M.eskalator(ex, ey, 1.0, T, { naik: 520, laju: 0.8, penampang: 0, orang: 0 });
      return KP.kamera(svg(w) + KP.nadia(nad5(T), xx + 60, yy - 6, 250) + KP.tebe(tebe5(T), xx - 70, yy + 34, 240), c);
    },
    s6: (T) => { // sudut pandang ke langit-langit: kaca kecil merah di ujung keran sprinkler, berkilau, "lagi nunggu"
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.0 }, [[t.kalau - 0.2, t.nunggu + 0.8, { cx: 930, cy: 500, z: 1.32 }, (x) => x]]);
      let w = R(-200, -200, 2400, 1500, "#EDE6DA");
      for (let i = 0; i < 9; i++) w += R(-200 + i * 300, -200, 4, 1500, "#D6CCBC");
      for (let j = 0; j < 6; j++) w += R(-200, -200 + j * 300, 2400, 4, "#D6CCBC");
      w += R(-200, 300, 2400, 40, C.logamG, 'opacity=".6"');
      w += M.sprinkler(900, 520, 1.6, T, { panas: 0.15 * halus(lin(T, t.nunggu - 0.2, t.nunggu + 0.6)) });
      const kl = pop(T, t.kaca, 0.3) * (1 - halus(lin(T, t.kaca + 0.8, t.kaca + 1.4)));
      if (kl > 0) w += `<g transform="translate(910 480) scale(${f2(kl)}) rotate(${f1(T * 40)})"><path d="M0 -60 L10 -10 L60 0 L10 10 L0 60 L-10 10 L-60 0 L-10 -10Z" fill="#fff"/></g>`;
      const gl = halus(lin(T, t.nunggu - 0.2, t.nunggu + 0.5)); if (gl > 0) w += `<circle cx="900" cy="510" r="${f1(90 + 10 * Math.sin(T * 4))}" fill="${C.merah}" opacity="${f2(0.12 * gl)}"/>`;
      // sprinkler "menunggu": bayangan tepi berdenyut pelan seperti napas (tanpa elemen baru di kanan bawah)
      const nps = 0.2 + 0.13 * Math.sin(T * 2.4);
      return KP.kamera(svg(w), c) + `<div style="position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 47% 45%, rgba(40,30,50,0) 30%, rgba(40,30,50,${nps.toFixed(3)}) 100%)"></div>` + KP.tebe(tebe6(T), 300, 1070, 430);
    },
    s7: (T) => { // teaser: rangka rumah bergoyang saat gempa (dipotong sebelum hasil, tanpa runtuh/korban)
      const gk = halus(lin(T, t.ambruk - 0.1, t.ambruk + 0.4)), dx = gk * (Math.sin(T * 38) * 7 + Math.sin(T * 23) * 4), rot = gk * 3.2 * Math.sin(T * 9);
      let s = svg(M.langitKota(1920, 1080, T, { senja: 0.35 })) ;
      let w = R(-100, 640, 2200, 600, "#8FBF6A") + R(-100, 640, 2200, 14, "#79A957");
      w += `<g transform="translate(${f1(640 + dx)} 650) rotate(${f1(rot)}) scale(.85)">${rumahRangka(T, 650)}</g>`;
      for (let i = 0; i < 3 && gk > 0; i++) w += `<path d="M${f1(300 + i * 160 + dx)} 700 q20 -10 40 0 q20 10 40 0" stroke="#5E8A3E" stroke-width="5" fill="none" opacity="${f2(gk * (0.5 + 0.5 * Math.sin(T * 12 + i)))}"/>`;
      const c = KP.jalur(T, { cx: 900, cy: 520, z: 1.0 }, [[t.berikut - 0.2, t.menurut, { cx: 820, cy: 500, z: 1.08 }, (x) => x]]);
      return s + KP.kamera(svg(w) + KP.tebe(tebe7(T), 960 + dx * 0.5, 680, 300), c) + KP.efekKata(T, t.ambruk, "DUG DUG!", 600, 330, { warna: C.kuning, uk: 100 });
    },
    s8: (T) => { // pertanyaan penutup: bata atau bambu? (kanan bawah kosong untuk end screen)
      let s = `<defs><radialGradient id="k8pt" cx=".35" cy=".55" r=".9"><stop offset="0" stop-color="#3E4A80"/><stop offset="1" stop-color="#1E2550"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#k8pt)"/>`;
      s += `<g opacity=".12">${G(1500, 560, 0.6, rumahRangka(T, 0).replace(/fill="[^"]+"/g, 'fill="#FFF4DC"').replace(/stroke="[^"]+"/g, 'stroke="#FFF4DC"'))}</g>`;
      const kb = pop(T, t.menurut + 0.3, 0.45), km = pop(T, t.menurut + 1.4, 0.45);
      if (kb > 0) s += `<g transform="translate(250 600) scale(${f2(kb)}) translate(-250 -600)">${bata(250, 600 + Math.sin(T * 2.2) * 10, -10 + Math.sin(T * 1.3) * 4)}</g>`;
      if (km > 0) s += `<g transform="translate(1010 440) scale(${f2(km)}) translate(-1010 -440)">${bambu(1010, 440 + Math.sin(T * 2 + 1) * 10, 14 + Math.sin(T * 1.1) * 3)}</g>`;
      const c = KP.jalur(T, { cx: 960, cy: 540, z: 1.0 }, [[t.menurut - 0.2, t.dulu + 1, { cx: 860, cy: 540, z: 1.2 }, (x) => x]]);
      return KP.kamera(svg(s) + KP.tebe(tebe8(T), 620, 1110, 720), c);
    },
  };
  window.K78.sc8 = sc;

  BABF[8] = {
    judul: "Kota kecil", sorot: "",
    fase: [{ u: 0, label: "SOLUSI" }],
    get adegan() {
      const A = babA(8), a = (tg) => tg - A;
      return [
        { u: 0, tr: "tanpa", f: (T) => window.K78.sc7.s10(T) },   // denah toko besar bersambung dari bab 7 (tanpa potong di tengah kalimat)
        { u: a(t.persis - 0.3), tr: "dorong", f: (T) => sc.s1(T) },
        { u: a(t.coba - 0.3), tr: "dorong", f: (T) => sc.s2(T) },
        { u: a(t.satu - 0.3), tr: "dorong", f: (T) => sc.s3(T) },
        { u: a(t.mal2 - 0.3), tr: "dorong", f: (T) => sc.s4(T) },
        { u: a(t.lain - 0.3), tr: "dorong", f: (T) => sc.s5(T) },
        { u: a(t.kalau - 0.3), tr: "silang", f: (T) => sc.s6(T) },
        { u: a(t.berikut - 0.3), tr: "geser", f: (T) => sc.s7(T) },
        { u: a(t.menurut - 0.3), tr: "dorong", f: (T) => sc.s8(T) },
      ];
    },
    get efek() {
      const A = babA(8), a = (tg) => tg - A;
      return [
        { u: a(t.mal), sfx: "langkah", vol: 0.3 }, { u: a(t.dari - 0.2), sfx: "whoosh", vol: 0.35 },
        ...[t.esk, t.ac, t.parkir, t.spr, t.gen, t.tangga].map((q) => ({ u: a(q), sfx: "pop", vol: 0.4 })),
        ...[0, 1, 2, 3, 4, 5].map((i) => ({ u: a(t.satu + 0.2 + i * 0.5), sfx: "tek", vol: 0.3 })),
        { u: a(t.ac), sfx: "desis", vol: 0.45 }, { u: a(t.kaca), sfx: "cring", vol: 0.35 }, { u: a(t.ambruk), sfx: "dug", vol: 0.45 }, { u: a(t.ambruk + 0.5), sfx: "dug", vol: 0.35 },
      ];
    },
  };
  void ujungA;
})();
