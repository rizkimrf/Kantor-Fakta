/* RUMAH NENEK (Kiki & Ken, 24 Des 2026) — gaya baru sesudah riset 489 Shorts (laporan/2026-12-24/riset-lengkap.md):
   wajah tokoh terlihat jelas (mata besar, kedip, mulut ikut suara), kamar berlampu hangat, malam biru yang tetap terbaca di HP.
   Tokoh rancangan sendiri: RARA (cucu 8 th, kuncir air mancur karet merah, piyama kuning bintang, kuku merah muda) dan NENEK (konde putih, kebaya, anting).
   Kanvas 1200x2040 (layar = 60 px dari tiap tepi). Teks bawah ada di y ±1170-1330: jangan taruh wajah/benda penting di sana. */
(function () {
  const N = window.NOIRALAT, adegan = window.NOIR_ADEGAN, ctx = window.NOIR_CTX, W = 1200, H = 2040, TAU = Math.PI * 2;
  const { cl, eo, eio, sm, rnd } = N;
  const G = '#2a171b';                                  // garis tepi
  const R = {}; window.RUMAH = R;
  // ---------- alat dasar ----------
  const isi = (x, f, warna, garis = 0, wg = G) => { x.beginPath(); f(x); if (warna) { x.fillStyle = warna; x.fill(); } if (garis) { x.strokeStyle = wg; x.lineWidth = garis; x.lineJoin = 'round'; x.lineCap = 'round'; x.stroke(); } };
  const klip = (x, f, g) => { x.save(); x.beginPath(); f(x); x.clip(); g(x); x.restore(); };
  const grad = (x, a, ...s) => { const g = x.createLinearGradient(...a); s.forEach(([o, c]) => g.addColorStop(o, c)); return g; };
  const pusar = (x, a, ...s) => { const g = x.createRadialGradient(a[0], a[1], a[2], a[0], a[1], a[3]); s.forEach(([o, c]) => g.addColorStop(o, c)); return g; };   // [cx, cy, r0, r1]
  const garis = (x, w, lw, ...p) => { x.beginPath(); x.moveTo(p[0], p[1]); if (p.length == 6) x.quadraticCurveTo(p[2], p[3], p[4], p[5]); else if (p.length == 8) x.bezierCurveTo(p[2], p[3], p[4], p[5], p[6], p[7]); else x.lineTo(p[2], p[3]); x.strokeStyle = w; x.lineWidth = lw; x.lineCap = 'round'; x.stroke(); };
  const di = (x, X, Y, r, s, f) => { x.save(); x.translate(X, Y); x.rotate(r); if (Array.isArray(s)) x.scale(s[0], s[1]); else x.scale(s, s); f(x); x.restore(); };
  R.isi = isi; R.klip = klip; R.grad = grad; R.pusar = pusar; R.garis = garis; R.di = di;
  // suara: siapa bicara & seberapa keras (dihaluskan 5 bingkai supaya mulut tidak bergetar)
  R.suara = (id, t, s) => { if (s && s.bicara != null) return s.bicara == id || s.bicara == 1 ? .35 + .35 * Math.sin(t * 11) + .2 * Math.sin(t * 17.3) : 0;
    try { if (!D || !D.mulut) return 0; let a = 0; for (let j = -2; j <= 2; j++) { const m = nilai(D.mulut, t + j / 30); if (m && m.s == id) a += (m.a || 0) / 5; } return cl(a * 1.15); } catch (e) { return 0; } };
  const kedip = (t, f = 0, p = 3.3) => { const h = ((t + f) % p + p) % p; return h < .26 ? Math.abs(1 - h / .13) : 1; };   // 8 bingkai: tidak terbaca patah
  R.kedip = kedip;

  // ---------- wajah: mata, alis, mulut ----------
  // o: lihat [x,y] -1..1 · buka 0..1.3 · iris 0..1 (ukuran) · kilau · kulit (kelopak)
  function mata(x, cx, cy, rx, ry, o) {
    const b = Math.max(0, Math.min(1.3, o.buka)), [lx, ly] = o.lihat; x.save(); x.translate(cx, cy);
    isi(x, p => p.ellipse(0, 0, rx + 3, ry + 3, 0, 0, TAU), o.kelopak);
    const hy = Math.max(2, ry * Math.min(1.12, b)), S = p => p.ellipse(0, ry * (1 - Math.min(1, b)) * .55, rx, hy, 0, 0, TAU);
    if (b > .08) {
      isi(x, S, o.putih || '#fffaf2');
      klip(x, S, () => {
        const ix = lx * rx * .36, iy = ly * ry * .32 + ry * .02, r = rx * .66 * (o.iris || 1);
        isi(x, p => p.arc(ix, iy, r, 0, TAU), pusar(x, [ix, iy + r * .3, r * .1, r], [0, o.warna || '#9a5a2c'], [.75, o.warna2 || '#5a2f18'], [1, '#2b140c']));
        isi(x, p => p.arc(ix, iy, r * (o.pupil || .5), 0, TAU), '#120808');
        if (o.kilau !== 0) { isi(x, p => p.ellipse(ix - r * .32, iy - r * .4, r * .27, r * .32, -.4, 0, TAU), 'rgba(255,255,255,.96)'); isi(x, p => p.arc(ix + r * .36, iy + r * .38, r * .13, 0, TAU), 'rgba(255,255,255,.7)'); }
        x.fillStyle = grad(x, [0, -ry, 0, ry * .3], [0, 'rgba(70,40,60,.42)'], [1, 'rgba(70,40,60,0)']); x.fillRect(-rx, -ry * 1.2, rx * 2, ry * 1.5);
      });
    }
    // garis kelopak: atas tebal, bawah tipis; saat terpejam jadi satu lengkung
    const ty = ry * (1 - Math.min(1, b)) * .55;
    x.strokeStyle = G; x.lineCap = 'round'; x.lineWidth = o.tebal || 10; x.beginPath(); if (b > .08) x.ellipse(0, ty, rx, hy, 0, Math.PI * 1.04, Math.PI * 1.96); else if (o.buka < -.5) { x.moveTo(-rx, 14); x.quadraticCurveTo(0, -ry * .95, rx, 14); } else { x.moveTo(-rx, ty - 4); x.quadraticCurveTo(0, ty + ry * .3, rx, ty - 4); } x.stroke();
    if (b > .08) { x.lineWidth = 4; x.globalAlpha = .55; x.beginPath(); x.ellipse(0, ty, rx, hy, 0, .25, Math.PI - .25); x.stroke(); x.globalAlpha = 1; }
    if (o.bulu) for (const [a, l] of o.bulu) { const ex = Math.cos(a) * rx, ey = ty + Math.sin(a) * hy; garis(x, G, 6, ex, ey, ex + Math.cos(a) * l, ey + Math.sin(a) * l - l * .3); }
    x.restore();
  }
  // v 0..1 bukaan (suara) · senyum -1..1 · lebar
  function mulut(x, cx, cy, w, v, senyum, o = {}) {
    x.save(); x.translate(cx, cy); const s = senyum;
    if (v < .1) { x.lineCap = 'round'; garis(x, o.garis || '#7a2f35', 8, -w / 2, -s * 13, 0, s * 24, w / 2, -s * 13);
      if (s > .3) { garis(x, o.garis || '#7a2f35', 5, -w / 2 - 6, -s * 13 - 8, -w / 2 + 2, -s * 13 + 5); garis(x, o.garis || '#7a2f35', 5, w / 2 + 6, -s * 13 - 8, w / 2 - 2, -s * 13 + 5); } }
    else { const l = w * (.62 + .2 * Math.max(0, s) - .1 * v), h = 16 + 62 * v, M = p => { p.moveTo(-l / 2, -s * 10); p.bezierCurveTo(-l * .3, -14 - 6 * v, l * .3, -14 - 6 * v, l / 2, -s * 10); p.bezierCurveTo(l * .52, h * .75, l * .22, h, 0, h); p.bezierCurveTo(-l * .22, h, -l * .52, h * .75, -l / 2, -s * 10); };
      isi(x, M, '#571420'); klip(x, M, () => { isi(x, p => p.ellipse(0, h * 1.02, l * .36, h * .5, 0, 0, TAU), '#e0707a'); if (o.gigi !== 0) isi(x, p => p.rect(-l * .36, -22, l * .72, 22 + 8 * Math.min(1, v * 1.5)), '#fff6ea'); }); isi(x, M, null, 7, o.garis || '#6a2229'); }
    x.restore();
  }
  const KULIT = { rara: ['#f2b98c', '#e29f72', '#c47c55'], nenek: ['#dfa57c', '#cb8c63', '#a96c49'], pucat: ['#cfd8d3', '#a9b8b6', '#7d9092'] };
  R.KULIT = KULIT;

  // ---------- RARA ----------
  // eks: tenang | cemas | takut | senyum | manis (palsu) | tidur | heran
  const EKS = {   // alis [naik, miring]: miring + = ujung dalam naik (cemas), - = ujung dalam turun (jahat)
    tenang: { alis: [0, 0], buka: 1, iris: 1, senyum: .25 }, senyum: { alis: [-6, .05], buka: .92, iris: 1.04, senyum: .75 }, cemas: { alis: [-10, .24], buka: 1.06, iris: .92, senyum: -.35 },
    takut: { alis: [-20, .3], buka: 1.26, iris: .7, pupil: .42, senyum: -.55 }, heran: { alis: [-18, .06], buka: 1.14, iris: .92, senyum: 0 }, tidur: { alis: [2, .05], buka: 0, iris: 1, senyum: .2 },
    manis: { alis: [-2, -.1], buka: 1.2, iris: .66, pupil: .82, kilau: 0, senyum: 1.15 }, sedih: { alis: [-12, .34], buka: .86, iris: 1.02, senyum: -.6 }, bisik: { alis: [-8, .14], buka: 1.02, iris: .98, senyum: -.05 },
    sayang: { alis: [-4, .12], buka: .72, iris: 1.05, senyum: .7 }, tawa: { alis: [-10, .06], buka: -1, iris: 1, senyum: 1 }, beku: { alis: [-16, .16], buka: 1.3, iris: .6, pupil: .4, senyum: .1 },
  };
  R.EKS = EKS;
  function rambutRara(x, t, o) {   // bagian belakang + kuncir air mancur
    const h1 = o.gelap ? '#1d1417' : '#2f1d1c', h2 = o.gelap ? '#33262b' : '#5b3a30', ay = sm(t, 1.9) * 5 + (o.goyang || 0);
    isi(x, p => { p.moveTo(-206, 60); p.bezierCurveTo(-262, -120, -186, -272, 0, -276); p.bezierCurveTo(186, -272, 262, -120, 206, 60); p.bezierCurveTo(214, 150, 176, 196, 128, 190); p.lineTo(-128, 190); p.bezierCurveTo(-176, 196, -214, 150, -206, 60); }, grad(x, [0, -280, 0, 200], [0, h2], [.55, h1], [1, h1]), 9);
    // kuncir: lima helai tebal melengkung keluar
    for (const [dx, dy, l, w] of [[-118, -70, 1, 40], [112, -78, 1, 40], [-66, -122, 1, 44], [62, -126, 1, 44], [0, -138, 1, 46]]) {
      isi(x, p => { p.moveTo(-w * .32, -262); p.bezierCurveTo(-w * .3 + dx * .3, -300 + dy * .5, dx * .8 - w * .5 + ay, -292 + dy, dx * 1.2 + ay * 1.6, -262 + dy * .72); p.bezierCurveTo(dx * .9 + w * .4 + ay, -300 + dy * .75, w * .4 + dx * .35, -290 + dy * .3, w * .32, -262); }, grad(x, [0, -262 + dy, 0, -262], [0, h2], [1, h1]), 7);
    }
    isi(x, p => p.roundRect(-34, -290, 68, 34, 16), '#d5343f', 7); garis(x, 'rgba(255,190,180,.8)', 5, -20, -280, 14, -282);
  }
  R.rambutRara = rambutRara;
  function kepalaRara(x, t, o = {}) {
    const e = { ...EKS[o.eks || 'tenang'], ...(o.e || {}) }, K = o.pucat ? KULIT.pucat : KULIT.rara, v = o.v || 0, lh = o.lihat || [0, 0], bk = e.buka <= 0 ? e.buka : e.buka * (o.tahan ? 1 : kedip(t, o.fase || .7)), hd = [lh[0] * 9, lh[1] * 7];
    x.save(); x.rotate((o.miring || 0) + sm(t, 1.1) * .012); x.translate(0, -v * 7);
    rambutRara(x, t, o);
    // telinga
    for (const a of [-1, 1]) { isi(x, p => p.ellipse(a * 192, 34, 34, 46, a * .15, 0, TAU), K[1], 8); garis(x, K[2], 5, a * 186, 14, a * 208, 30, a * 190, 52); }
    // muka
    const F = p => { p.moveTo(-190, -40); p.bezierCurveTo(-204, 70, -168, 176, -74, 208); p.bezierCurveTo(-30, 222, 30, 222, 74, 208); p.bezierCurveTo(168, 176, 204, 70, 190, -40); p.bezierCurveTo(176, -170, 90, -210, 0, -210); p.bezierCurveTo(-90, -210, -176, -170, -190, -40); };
    isi(x, F, grad(x, [0, -200, 0, 220], [0, K[1]], [.45, K[0]], [1, K[1]]), 9);
    klip(x, F, () => { x.save(); x.translate(hd[0], hd[1]);
      for (const a of [-1, 1]) { x.fillStyle = pusar(x, [a * 118, 108, 0, 66], [0, o.pucat ? 'rgba(90,120,130,.35)' : 'rgba(232,96,84,.42)'], [1, 'rgba(232,96,84,0)']); x.fillRect(a * 118 - 70, 40, 140, 140); }
      isi(x, p => p.ellipse(-2, 96, 16, 10, 0, 0, TAU), 'rgba(255,225,190,.35)'); garis(x, K[2], 7, -13, 96, 0, 108, 14, 95);
      x.restore();
      // bayangan poni
      isi(x, p => { p.moveTo(-210, -60); p.quadraticCurveTo(0, 26, 210, -60); p.lineTo(210, -230); p.lineTo(-210, -230); }, 'rgba(120,52,46,.26)'); });
    // plester pipi (ciri khas)
    if (o.plester !== 0) di(x, 122 + hd[0], 118 + hd[1], -.38, 1, () => { isi(x, p => p.roundRect(-34, -13, 68, 26, 12), '#f6d9a8', 5, '#a06b45'); isi(x, p => p.rect(-12, -10, 24, 20), '#e9bd84'); for (const q of [-24, 24]) for (const w of [-4, 5]) isi(x, p => p.arc(q, w, 2, 0, TAU), '#b98a5c'); });
    // mata
    for (const a of [-1, 1]) mata(x, a * 84 + hd[0], 30 + hd[1], 54, 60, { lihat: lh, buka: bk, iris: e.iris, pupil: e.pupil || .5, kilau: e.kilau, kelopak: K[1], putih: o.pucat ? '#e9efe6' : '#fffaf2', warna: o.pucat ? '#5b6b66' : '#8a4c28', warna2: o.pucat ? '#2c3836' : '#4c2614', bulu: a < 0 ? [[Math.PI * 1.1, 17], [Math.PI * 1.2, 15]] : [[-.1 * Math.PI, 17], [-.2 * Math.PI, 15]] });
    // alis
    for (const a of [-1, 1]) di(x, a * 86 + hd[0], -58 + e.alis[0] + hd[1] * .8 - v * 3, a * (-.06 + e.alis[1]), 1, () => isi(x, p => { p.moveTo(-40, 6); p.quadraticCurveTo(0, -15, 42, 2); p.quadraticCurveTo(0, -1, -40, 6); }, '#3a2220', 7, '#3a2220'));
    // mulut
    mulut(x, hd[0] * 1.1, 150 + hd[1], 92 * (e.senyum > 1 ? 1.35 : 1), v, e.senyum);
    // poni: helai besar
    const PO = p => { p.moveTo(-204, 10); p.bezierCurveTo(-232, -150, -150, -262, 0, -262); p.bezierCurveTo(150, -262, 232, -150, 204, 10); p.bezierCurveTo(190, -34, 176, -74, 160, -100); p.bezierCurveTo(150, -64, 138, -48, 120, -34); p.bezierCurveTo(112, -76, 96, -100, 78, -116); p.bezierCurveTo(66, -72, 44, -48, 16, -36); p.bezierCurveTo(18, -74, 6, -100, -8, -118); p.bezierCurveTo(-28, -76, -52, -52, -84, -36); p.bezierCurveTo(-80, -72, -88, -96, -98, -112); p.bezierCurveTo(-126, -84, -148, -56, -166, -22); p.bezierCurveTo(-176, -40, -190, -20, -204, 10); };
    isi(x, PO, grad(x, [0, -262, 0, 0], [0, o.gelap ? '#3a2c31' : '#6a4436'], [.5, o.gelap ? '#231a1e' : '#3f2621'], [1, o.gelap ? '#191114' : '#2c1a19']), 8);
    klip(x, PO, () => { x.globalAlpha = .5; for (const [a, b, c, d, e2, f2] of [[-120, -210, -160, -140, -168, -60], [-50, -236, -70, -160, -92, -70], [40, -238, 44, -160, 30, -70], [120, -212, 150, -150, 146, -70]]) garis(x, o.gelap ? '#5b4a50' : '#96664c', 6, a, b, c, d, e2, f2); x.globalAlpha = 1; });
    if (o.air) { const k = cl(o.air); for (const a of [-1, 1]) { isi(x, p => p.ellipse(a * 84, 84, 30, 9 * k, 0, 0, TAU), 'rgba(190,226,255,.85)'); const f = ((t * .6 + (a > 0 ? .4 : 0)) % 1); isi(x, p => p.ellipse(a * 92, 96 + 90 * f, 8, 13, 0, 0, TAU), `rgba(200,232,255,${.9 * (1 - f)})`); } }
    x.restore();
  }
  R.kepalaRara = kepalaRara;

  // ---------- NENEK ----------
  function kepalaNenek(x, t, o = {}) {
    const e = { ...EKS[o.eks || 'tenang'], ...(o.e || {}) }, K = KULIT.nenek, v = o.v || 0, lh = o.lihat || [0, 0], bk = e.buka <= 0 ? e.buka : e.buka * .9 * (o.tahan ? 1 : kedip(t, o.fase || 1.9, 3.7)), hd = [lh[0] * 9, lh[1] * 7], U1 = '#f1ece6', U2 = '#c9c0bd', U3 = '#8f8587';
    x.save(); x.rotate((o.miring || 0) + sm(t + 2, .9) * .012); x.translate(0, -v * 6);
    // konde di belakang atas
    isi(x, p => p.ellipse(60, -262, 104, 78, .12, 0, TAU), pusar(x, [40, -290, 10, 120], [0, U1], [.7, U2], [1, U3]), 9); for (const q of [0, 1, 2]) garis(x, U3, 5, -10 + q * 34, -318 + q * 6, 40 + q * 34, -272, 4 + q * 40, -214); garis(x, '#7a4a26', 12, 116, -330, 26, -196); isi(x, p => p.arc(122, -338, 15, 0, TAU), '#d79a3b', 6);
    // rambut belakang
    isi(x, p => { p.moveTo(-204, 40); p.bezierCurveTo(-236, -140, -150, -256, 0, -258); p.bezierCurveTo(150, -256, 236, -140, 204, 40); p.lineTo(170, 90); p.lineTo(-170, 90); }, grad(x, [0, -260, 0, 90], [0, U1], [.6, U2], [1, U3]), 9);
    for (const a of [-1, 1]) { isi(x, p => p.ellipse(a * 192, 44, 36, 54, a * .12, 0, TAU), K[1], 8); garis(x, K[2], 6, a * 184, 20, a * 210, 40, a * 190, 68); isi(x, p => p.arc(a * 198, 106, 11, 0, TAU), '#f0b84a', 5); }
    const F = p => { p.moveTo(-186, -60); p.bezierCurveTo(-198, 40, -196, 118, -160, 164); p.bezierCurveTo(-130, 206, -70, 238, 0, 238); p.bezierCurveTo(70, 238, 130, 206, 160, 164); p.bezierCurveTo(196, 118, 198, 40, 186, -60); p.bezierCurveTo(166, -176, 80, -206, 0, -206); p.bezierCurveTo(-80, -206, -166, -176, -186, -60); };
    isi(x, F, grad(x, [0, -200, 0, 240], [0, K[0]], [.55, K[0]], [1, K[1]]), 9);
    klip(x, F, () => { x.save(); x.translate(hd[0], hd[1]);
      for (const a of [-1, 1]) { x.fillStyle = pusar(x, [a * 112, 104, 0, 70], [0, 'rgba(214,92,74,.36)'], [1, 'rgba(214,92,74,0)']); x.fillRect(a * 112 - 74, 30, 148, 148); }
      x.globalAlpha = .75; const kr = '#a7653f';
      for (const a of [-1, 1]) { garis(x, kr, 5, a * 150, 6, a * 172, 2, a * 184, -12); garis(x, kr, 5, a * 150, 24, a * 172, 28, a * 186, 24); garis(x, kr, 4, a * 148, 40, a * 166, 50, a * 178, 54);
        garis(x, kr, 6, a * 40, 104, a * 82, 132, a * 78, 176); garis(x, kr, 5, a * 50, 82, a * 84, 96, a * 118, 82); garis(x, kr, 4, a * 56, 96, a * 86, 110, a * 112, 98); }
      for (const [y, w] of [[-132, 78], [-110, 96]]) garis(x, kr, 5, -w, y + 5, 0, y - 9, w, y + 5); garis(x, kr, 5, -22, 206, 0, 212, 22, 206);
      x.globalAlpha = 1; isi(x, p => p.ellipse(0, 88, 34, 22, 0, 0, TAU), 'rgba(255,214,176,.35)'); garis(x, K[2], 8, -26, 92, -16, 108, 0, 104); garis(x, K[2], 8, 0, 104, 16, 108, 26, 92); garis(x, K[2], 5, -12, 20, -18, 60, -24, 82);
      x.restore(); });
    for (const a of [-1, 1]) mata(x, a * 82 + hd[0], 28 + hd[1], 47, 47, { lihat: lh, buka: bk, iris: e.iris, pupil: e.pupil || .5, kilau: e.kilau, kelopak: K[1], warna: '#7a4a2c', warna2: '#432414', tebal: 9 });
    x.save(); x.globalAlpha = .8; for (const a of [-1, 1]) garis(x, '#a7653f', 5, a * 82 - 44 + hd[0], -22 + hd[1], a * 82 + hd[0], -40 + hd[1], a * 82 + 44 + hd[0], -22 + hd[1]); x.restore();
    for (const a of [-1, 1]) di(x, a * 84 + hd[0], -62 + e.alis[0] + hd[1] * .8 - v * 3, a * (-.04 + e.alis[1]), 1, () => isi(x, p => { p.moveTo(-42, 8); p.quadraticCurveTo(0, -18, 44, 4); p.quadraticCurveTo(0, 0, -42, 8); }, '#d9d1cc', 8, '#b5aaa7'));
    mulut(x, hd[0], 158 + hd[1], 100, v, e.senyum, { garis: '#83403a' });
    // garis rambut depan: disisir ke belakang
    const RB = p => { p.moveTo(-206, 20); p.bezierCurveTo(-240, -150, -150, -262, 0, -262); p.bezierCurveTo(150, -262, 240, -150, 206, 20); p.bezierCurveTo(196, -60, 160, -128, 96, -152); p.bezierCurveTo(40, -170, 14, -158, 0, -140); p.bezierCurveTo(-14, -158, -40, -170, -96, -152); p.bezierCurveTo(-160, -128, -196, -60, -206, 20); };
    isi(x, RB, grad(x, [0, -262, 0, 20], [0, '#fbf7f2'], [.6, U2], [1, U3]), 8); klip(x, RB, () => { x.globalAlpha = .7; for (const a of [-1, 1]) for (const [q, y] of [[30, -150], [74, -150], [116, -128], [152, -92], [178, -46]]) garis(x, U3, 5, a * q, y, a * (q * .9 + 10), y - 60, a * q * .45, -262); x.globalAlpha = 1; });
    if (o.air) { for (const a of [-1, 1]) { const f = ((t * .5 + (a > 0 ? .45 : 0)) % 1); isi(x, p => p.ellipse(a * 90, 90 + 100 * f, 8, 13, 0, 0, TAU), `rgba(200,232,255,${.95 * (1 - f)})`); } }
    x.restore();
  }
  R.kepalaNenek = kepalaNenek;

  // ---------- badan (duduk/berdiri, dari dada ke bawah), titik (0,0) = pangkal leher ----------
  const bintang = (x, cx, cy, r, w) => isi(x, p => { for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .45 : r; p[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } p.closePath(); }, w);
  function badanRara(x, t, o = {}) {
    const nf = Math.sin(t * 1.7) * 3, w1 = '#f4bf45', w2 = '#d8932c';
    isi(x, p => p.rect(-34, -34, 68, 60), KULIT.rara[1], 8);
    const B = p => { p.moveTo(-118, 34); p.bezierCurveTo(-80, 2, -46, -6, -34, -4); p.quadraticCurveTo(0, 26, 34, -4); p.bezierCurveTo(46, -6, 80, 2, 118, 34); p.bezierCurveTo(146, 160 + nf, 150, 320, 152, 470); p.lineTo(-152, 470); p.bezierCurveTo(-150, 320, -146, 160 + nf, -118, 34); };
    isi(x, B, grad(x, [0, 0, 0, 470], [0, w1], [1, w2]), 9);
    klip(x, B, () => { const r = rnd(12); for (let i = 0; i < 16; i++) bintang(x, -140 + r() * 280, 60 + r() * 400, 13 + 6 * r(), '#fff2c4'); garis(x, '#b8741f', 6, 0, 26, 0, 470); for (const y of [90, 190, 290, 390]) isi(x, p => p.arc(0, y, 9, 0, TAU), '#fff2dc', 4, '#8a5419'); });
    for (const a of [-1, 1]) isi(x, p => { p.moveTo(a * 8, 22); p.quadraticCurveTo(a * 44, 60, a * 74, 36); p.quadraticCurveTo(a * 60, 4, a * 34, -8); }, '#ffe0a0', 7);
  }
  R.badanRara = badanRara;
  function badanNenek(x, t, o = {}) {
    const nf = Math.sin(t * 1.4 + 1) * 3, c1 = o.pengantin ? '#f3e6cf' : '#8f4a5a', c2 = o.pengantin ? '#cdb489' : '#5f2c40';
    isi(x, p => p.rect(-40, -40, 80, 70), KULIT.nenek[1], 8); garis(x, KULIT.nenek[2], 5, -20, -10, 0, 4, 20, -10);
    const B = p => { p.moveTo(-160, 48); p.bezierCurveTo(-110, 6, -60, -8, -42, -8); p.lineTo(0, 120); p.lineTo(42, -8); p.bezierCurveTo(60, -8, 110, 6, 160, 48); p.bezierCurveTo(196, 180 + nf, 196, 340, 200, 520); p.lineTo(-200, 520); p.bezierCurveTo(-196, 340, -196, 180 + nf, -160, 48); };
    isi(x, p => { p.moveTo(-44, -10); p.lineTo(0, 130); p.lineTo(44, -10); }, KULIT.nenek[0]);
    isi(x, B, grad(x, [0, 0, 0, 520], [0, c1], [1, c2]), 9);
    klip(x, B, () => { const r = rnd(31); for (let i = 0; i < 26; i++) { const X = -190 + r() * 380, Y = 40 + r() * 460, c = o.pengantin ? '#e6c878' : '#d98a78'; x.globalAlpha = .75; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 10, Y + Math.sin(k * 1.256) * 10, 7, 5, k * 1.256, 0, TAU), c); isi(x, p => p.arc(X, Y, 5, 0, TAU), '#f6d98a'); x.globalAlpha = 1; }
      for (const a of [-1, 1]) garis(x, o.pengantin ? '#e6c878' : '#d9a05a', 10, a * 44, -10, 0, 128); garis(x, o.pengantin ? '#e6c878' : '#d9a05a', 9, 0, 128, 0, 520); });
    if (o.pengantin) { for (let i = 0; i < 3; i++) { x.strokeStyle = '#ffffff'; x.lineWidth = 13; x.setLineDash([2, 17]); x.lineCap = 'round'; x.beginPath(); x.moveTo(-96, 30); x.quadraticCurveTo(0, 230 + i * 74, 96, 30); x.stroke(); x.setLineDash([]); } }
  }
  R.badanNenek = badanNenek;
  // lengan: lengkung dari bahu ke tangan (baju + pergelangan)
  function lengan(x, p, lb, w1, garisW = G) { const B = q => { q.moveTo(p[0], p[1]); q.quadraticCurveTo(p[2], p[3], p[4], p[5]); }; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); B(x); x.strokeStyle = garisW; x.lineWidth = lb + 17; x.stroke(); x.beginPath(); B(x); x.strokeStyle = w1; x.lineWidth = lb; x.stroke(); }
  R.lengan = lengan;

  // ---------- tangan ----------
  // jari: kapsul dari pangkal (x0,y0) ke arah sudut a; kuku di ujung
  function jari(x, x0, y0, a, len, w, K, o = {}) {
    x.save(); x.translate(x0, y0); x.rotate(a); const tk = o.tekuk || 0, L = len * (1 - .62 * tk);
    const B = p => { p.moveTo(-w * .5, 0); p.bezierCurveTo(-w * .54, -L * .5, -w * .46, -L * .86, -w * .34, -L); p.quadraticCurveTo(0, -L - w * .42, w * .34, -L); p.bezierCurveTo(w * .46, -L * .86, w * .54, -L * .5, w * .5, 0); };
    isi(x, B, grad(x, [-w * .5, 0, w * .5, 0], [0, K[1]], [.4, K[0]], [1, K[2]]), o.garis || 7);
    x.globalAlpha = .6; for (const q of (o.ruas || [.4, .68])) { garis(x, K[2], 4, -w * .24, -L * q, 0, -L * q - 5, w * .24, -L * q); if (o.keriput) garis(x, K[2], 3, -w * .2, -L * q - 11, 0, -L * q - 16, w * .2, -L * q - 11); } x.globalAlpha = 1;
    if (o.kuku) { const kh = w * .62, ky = -L - w * .06; isi(x, p => p.roundRect(-w * .27, ky, w * .54, kh, [w * .27, w * .27, w * .14, w * .14]), o.kuku, 4, o.gk || 'rgba(110,40,60,.85)'); isi(x, p => p.ellipse(-w * .08, ky + kh * .32, w * .06, kh * .2, .2, 0, TAU), 'rgba(255,255,255,.65)'); }
    x.restore();
  }
  R.jari = jari;
  const PINK = '#ff86ad'; R.PINK = PINK;
  // tangan punggung menghadap kamera, jari ke atas (−y). sisi 1 = kanan (jempol di kiri), −1 = kiri. n = jumlah jari yang ada
  function tangan(x, t, o = {}) {
    const K = o.K || KULIT.rara, s = o.sisi || 1, tk = o.tekuk || 0, w = o.w || 46, ku = o.kuku, dz = [[-78, -84, -.2, 128], [-28, -104, -.06, 150], [24, -102, .05, 142], [72, -80, .2, 112]], tp = i => Array.isArray(tk) ? tk[i] : tk;
    x.save(); x.scale(s, 1);
    if (o.lengan) lengan(x, [0, 260, 0, 150, 0, 76], o.lengan[1] || 104, o.lengan[0]);
    isi(x, p => { p.moveTo(-60, 110); p.bezierCurveTo(-112, 50, -112, -50, -98, -92); p.bezierCurveTo(-40, -124, 40, -124, 94, -86); p.bezierCurveTo(104, -30, 92, 60, 58, 110); }, grad(x, [-100, 0, 100, 0], [0, K[1]], [.4, K[0]], [1, K[2]]), 8);
    for (let i = 0; i < 4; i++) if (!o.tanpa || !o.tanpa.includes(i + 1)) jari(x, dz[i][0], dz[i][1] + 14, dz[i][2] + (o.buka || 0) * (i - 1.5) * .12, dz[i][3] * (o.panjang || 1), w, K, { kuku: Array.isArray(ku) ? ku[i + 1] : ku, tekuk: tp(i + 1), keriput: o.keriput, gk: o.gk });
    if (!o.tanpa || !o.tanpa.includes(0)) jari(x, -88, 26, -.95 + (o.jempol || 0), 112 * (o.panjang || 1), w * 1.08, K, { kuku: Array.isArray(ku) ? ku[0] : ku, tekuk: tp(0), ruas: [.55], keriput: o.keriput, gk: o.gk });
    if (o.keriput) { x.globalAlpha = .4; garis(x, K[2], 5, -50, -70, -44, 0, -30, 70); garis(x, K[2], 5, 6, -80, 6, 0, 4, 80); garis(x, K[2], 5, 56, -62, 48, 0, 34, 70); x.globalAlpha = 1; }
    x.restore();
  }
  R.tangan = tangan;
  const DZ = [[-88, 26, -.95, 112], [-78, -70, -.2, 128], [-28, -90, -.06, 150], [24, -88, .05, 142], [72, -66, .2, 112]];
  // posisi ujung jari i (0 jempol .. 4 kelingking) untuk tangan yang digambar di (X,Y) dengan putaran r, skala k
  function ujungJari(X, Y, r, k, i, o = {}) { const [a, b, g, l] = DZ[i], q = i ? g + (o.buka || 0) * (i - 2.5) * .12 : g + (o.jempol || 0), px = (a + Math.sin(q) * l) * (o.sisi || 1), py = b - Math.cos(q) * l; return [X + k * (px * Math.cos(r) - py * Math.sin(r)), Y + k * (px * Math.sin(r) + py * Math.cos(r))]; }
  R.ujungJari = ujungJari;

  // ---------- kamar ----------
  // o: lampu 0..1 (lampu meja) · malam 0..1 (biru) · kamera dipakai pemanggil (translate/scale)
  function dinding(x, t, o = {}) {
    const L = o.lampu == null ? 1 : o.lampu; x.fillStyle = grad(x, [0, 0, 0, 1300], [0, '#2f6a66'], [1, '#3f857b']); x.fillRect(0, 0, W, 1300);
    x.save(); x.globalAlpha = .16; for (let i = 0; i < 13; i++) for (let j = 0; j < 12; j++) { const X = 50 + i * 96 + (j % 2) * 48, Y = 60 + j * 104; isi(x, p => { p.moveTo(X, Y - 26); p.quadraticCurveTo(X + 22, Y, X, Y + 26); p.quadraticCurveTo(X - 22, Y, X, Y - 26); }, '#bfe0c8'); } x.restore();
    // papan bawah
    x.fillStyle = grad(x, [0, 1120, 0, 1300], [0, '#7a4a30'], [1, '#5a3322']); x.fillRect(0, 1120, W, 180); garis(x, G, 9, 0, 1120, W, 1120); garis(x, '#a96f48', 8, 0, 1134, W, 1134); for (let i = 0; i < 9; i++) garis(x, 'rgba(42,23,27,.55)', 6, 60 + i * 140, 1140, 60 + i * 140, 1300);
  }
  R.dinding = dinding;
  function jendela(x, t, X, Y, w, h) {
    isi(x, p => p.rect(X, Y, w, h), grad(x, [0, Y, 0, Y + h], [0, '#16305c'], [1, '#2f5f8f']), 0); klip(x, p => p.rect(X, Y, w, h), () => { N.cahaya(x, X + w * .66, Y + h * .26, 190, '220,235,255', .7); isi(x, p => p.arc(X + w * .66, Y + h * .26, 46, 0, TAU), '#f6f3df'); isi(x, p => p.arc(X + w * .66 - 12, Y + h * .26 - 8, 9, 0, TAU), '#dcd7bd');
      for (let i = 0; i < 9; i++) { const r = rnd(i * 91 + 7); isi(x, p => p.arc(X + r() * w, Y + r() * h * .7, 2 + 2 * r(), 0, TAU), `rgba(255,255,255,${.4 + .5 * Math.abs(Math.sin(t * .9 + i))})`); }
      for (const [a, l] of [[-.5, 150], [-.15, 190], [.25, 170], [.6, 130]]) garis(x, '#0f2436', 22, X + w * .1, Y + h + 20, X + w * .1 + Math.sin(a) * l * .7, Y + h - l * .7, X + w * .1 + Math.sin(a + sm(t, .8) * .05) * l * 1.6, Y + h - l * .55); });
    x.strokeStyle = G; x.lineWidth = 34; x.strokeRect(X, Y, w, h); x.strokeStyle = '#a0643c'; x.lineWidth = 20; x.strokeRect(X, Y, w, h); garis(x, G, 24, X + w / 2, Y, X + w / 2, Y + h); garis(x, '#a0643c', 12, X + w / 2, Y, X + w / 2, Y + h); garis(x, G, 24, X, Y + h * .52, X + w, Y + h * .52); garis(x, '#a0643c', 12, X, Y + h * .52, X + w, Y + h * .52);
    isi(x, p => p.rect(X - 34, Y + h + 8, w + 68, 28), '#8a5230', 8);
  }
  R.jendela = jendela;
  function lampu(x, t, X, Y, n) {   // lampu meja, n = nyala 0..1
    isi(x, p => { p.moveTo(X - 20, Y); p.lineTo(X - 12, Y - 150); p.lineTo(X + 12, Y - 150); p.lineTo(X + 20, Y); }, '#b07a3a', 7); isi(x, p => p.ellipse(X, Y, 62, 18, 0, 0, TAU), '#8a5a28', 7);
    if (n > .02) N.cahaya(x, X, Y - 210, 620, '255,196,110', .62 * n * N.kedip(t, 3));
    isi(x, p => { p.moveTo(X - 62, Y - 300); p.lineTo(X + 62, Y - 300); p.lineTo(X + 112, Y - 138); p.lineTo(X - 112, Y - 138); p.closePath(); }, n > .02 ? grad(x, [0, Y - 300, 0, Y - 138], [0, `rgb(${200 + 55 * n},${130 + 84 * n},${70 + 74 * n})`], [1, `rgb(${215 + 40 * n},${150 + 88 * n},${90 + 92 * n})`]) : '#a8683f', 8);
    for (const q of [-.5, 0, .5]) garis(x, 'rgba(120,60,30,.45)', 5, X + q * 90, Y - 298, X + q * 170, Y - 140);
  }
  R.lampu = lampu;
  function foto(x, X, Y, w, h, r, f) { di(x, X, Y, r, 1, () => { isi(x, p => p.rect(-w / 2, -h / 2, w, h), '#7b4a2a', 9); isi(x, p => p.rect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32), '#e9d8b4', 5); klip(x, p => p.rect(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32), () => f(x)); }); }
  R.foto = foto;
  function seprai(x, t, y0, o = {}) {   // kasur dari depan: seprai garis bunga
    isi(x, p => { p.moveTo(-20, y0 + 30); p.bezierCurveTo(200, y0 - 26, 420, y0 + 8, 620, y0 - 6); p.bezierCurveTo(820, y0 - 22, 1010, y0 + 18, 1220, y0 - 4); p.lineTo(1220, H + 20); p.lineTo(-20, H + 20); }, grad(x, [0, y0, 0, y0 + 760], [0, '#7fb0a8'], [.4, '#4f8a88'], [1, '#2c5a62']), 9);
    klip(x, p => p.rect(0, y0 + 6, W, H), () => { x.globalAlpha = .55; for (let i = 0; i < 9; i++) { const X = -60 + i * 160; garis(x, '#d9ead0', 9, X, y0, X + 30, y0 + 300, X - 60, y0 + 900); garis(x, '#e8a59a', 5, X + 40, y0, X + 74, y0 + 300, X - 10, y0 + 900); } const r = rnd(44); for (let i = 0; i < 26; i++) { const X = r() * W, Y = y0 + 40 + r() * 760; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 13, Y + Math.sin(k * 1.256) * 11, 10, 7, k * 1.256, 0, TAU), '#f3c6b4'); isi(x, p => p.arc(X, Y, 6, 0, TAU), '#f6e2a0'); } x.globalAlpha = 1;
      x.globalAlpha = .28; for (const [a, b, c, d, e, f] of [[100, 60, 260, 200, 180, 460], [520, 40, 640, 210, 560, 520], [900, 50, 1010, 240, 960, 560]]) garis(x, '#173a44', 16, a, y0 + b, c, y0 + d, e, y0 + f); x.globalAlpha = 1; });
  }
  R.seprai = seprai;
  // cahaya akhir: hangat (lampu) atau malam (bulan biru). Tidak memakai vinyet berat.
  function cahayaAkhir(x, t, o = {}) {
    const L = o.lampu == null ? 1 : o.lampu, m = 1 - L, [lx, ly] = o.pusat || [900, 620];
    if (m > .01) { x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = `rgba(74,104,158,${.86 * m})`; x.fillRect(0, 0, W, H); x.restore();
      x.save(); x.globalCompositeOperation = 'screen'; const [bx, by, br] = o.bulan || [420, 700, 760]; x.fillStyle = pusar(x, [bx, by, 0, br], [0, `rgba(120,160,225,${.40 * m})`], [.6, `rgba(70,110,180,${.18 * m})`], [1, 'rgba(40,70,120,0)']); x.fillRect(0, 0, W, H); x.restore(); }
    if (L > .01) { x.save(); x.globalCompositeOperation = 'soft-light'; x.fillStyle = pusar(x, [lx, ly, 0, 1250], [0, `rgba(255,214,140,${.85 * L})`], [.5, `rgba(255,170,90,${.30 * L})`], [1, `rgba(30,18,50,${.62 * L})`]); x.fillRect(0, 0, W, H); x.restore();
      x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = pusar(x, [lx, ly, 300, 1500], [0, 'rgba(255,255,255,0)'], [1, `rgba(58,34,74,${.62 * L})`]); x.fillRect(0, 0, W, H); x.restore(); }
    N.debu(x, t, .22 + .1 * L, L > .5 ? '255,224,170' : '190,215,255', 7);
    const v = o.vinyet == null ? .42 : o.vinyet; x.fillStyle = pusar(x, [600, 900, 620, 1480], [0, 'rgba(12,8,22,0)'], [1, `rgba(12,8,22,${v})`]); x.fillRect(0, 0, W, H); N.butir(x, t, .05);
  }
  R.cahayaAkhir = cahayaAkhir;
  const kamera = (x, z, cx, cy, f) => { x.save(); x.translate(600, 960); x.scale(z, z); x.translate(-cx, -cy); f(x); x.restore(); };
  R.kamera = kamera;

  // ---------- ranjang dari samping (tokoh duduk di tepi) ----------
  function kolongGelap(x, y0) { x.fillStyle = grad(x, [0, y0, 0, H], [0, '#150b16'], [.35, '#1d1019'], [1, '#3a2119']); x.fillRect(0, y0, W, H - y0); x.save(); x.globalAlpha = .5; for (let i = 0; i < 6; i++) garis(x, '#5a3524', 5, 0, y0 + 330 + i * i * 14, W, y0 + 330 + i * i * 14); x.restore(); }
  R.kolongGelap = kolongGelap;
  function tepiRanjang(x, t, y0) {   // y0 = permukaan kasur; papan kayu di y0+150..y0+235; di bawahnya kolong
    kolongGelap(x, y0 + 200);
    isi(x, p => { p.moveTo(-20, y0 + 24); p.bezierCurveTo(260, y0 - 16, 520, y0 + 16, 760, y0 + 2); p.bezierCurveTo(940, y0 - 10, 1080, y0 + 12, 1220, y0); p.lineTo(1220, y0 + 160); p.lineTo(-20, y0 + 160); }, grad(x, [0, y0, 0, y0 + 160], [0, '#8cc0b4'], [1, '#4c8684']), 9);
    klip(x, p => p.rect(0, y0 + 10, W, 146), () => { x.globalAlpha = .6; for (let i = 0; i < 9; i++) garis(x, '#dcecd2', 9, -40 + i * 158, y0, -52 + i * 158, y0 + 170); const r = rnd(9); for (let i = 0; i < 14; i++) { const X = r() * W, Y = y0 + 30 + r() * 110; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 12, Y + Math.sin(k * 1.256) * 9, 9, 6, k * 1.256, 0, TAU), '#f5cbb8'); isi(x, p => p.arc(X, Y, 5, 0, TAU), '#f6e2a0'); } x.globalAlpha = 1; });
    isi(x, p => p.rect(-20, y0 + 150, W + 40, 74), grad(x, [0, y0 + 150, 0, y0 + 224], [0, '#a8683e'], [1, '#6d3d25']), 9); garis(x, 'rgba(255,214,160,.5)', 6, 0, y0 + 164, W, y0 + 164);
  }
  R.tepiRanjang = tepiRanjang;
  function gunting(x, a) {   // gunting kuku dari samping; a = 0 buka, 1 jepit
    for (const [q, w] of [[-1, '#c9d3d8'], [1, '#aeb9bf']]) di(x, 0, 0, q * .11 * (1 - a), 1, () => isi(x, p => { p.moveTo(-90, q * 6); p.lineTo(70, q * 4); p.quadraticCurveTo(92, q * 2, 92, q * 16); p.lineTo(-90, q * 20); p.quadraticCurveTo(-104, q * 12, -90, q * 6); }, w, 6)); isi(x, p => p.arc(-58, 0, 9, 0, TAU), '#7c888e', 5);
  }
  R.gunting = gunting;
  function potongKuku(x, X, Y, r, s) { di(x, X, Y, r, s, () => { isi(x, p => { p.moveTo(-34, 8); p.quadraticCurveTo(0, -34, 34, 8); p.quadraticCurveTo(0, -10, -34, 8); }, PINK, 5, '#7a2442'); garis(x, 'rgba(255,255,255,.8)', 4, -14, -8, 0, -16, 12, -10); }); }
  R.potongKuku = potongKuku;
  // ---------- ranjang dari atas ----------
  function kasurAtas(x, t, o = {}) {   // tepi kanan kasur x=980; di luar itu lantai gelap
    x.fillStyle = grad(x, [980, 0, 1200, 0], [0, '#1c1018'], [1, '#33201c']); x.fillRect(0, 0, W, H); for (let i = 0; i < 9; i++) garis(x, 'rgba(120,76,50,.35)', 6, 990, 120 + i * 230, 1200, 120 + i * 230);
    const B = p => p.roundRect(-60, 60, 1040, 2100, 60); isi(x, B, grad(x, [0, 0, 980, 0], [0, '#4d8a87'], [.6, '#86bdb0'], [1, '#5b9691']), 10);
    klip(x, B, () => { x.globalAlpha = .5; for (let i = 0; i < 8; i++) garis(x, '#dcecd2', 9, 40 + i * 140, 0, 30 + i * 140, H); const r = rnd(77); for (let i = 0; i < 34; i++) { const X = r() * 980, Y = r() * H; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 13, Y + Math.sin(k * 1.256) * 13, 9, 7, k * 1.256, 0, TAU), '#f5cbb8'); isi(x, p => p.arc(X, Y, 5, 0, TAU), '#f6e2a0'); } x.globalAlpha = 1; });
    const bantal = (X, Y, w, h, lekuk) => { isi(x, p => { p.moveTo(X - w * .46, Y - h * .42); p.quadraticCurveTo(X, Y - h * .56, X + w * .46, Y - h * .42); p.quadraticCurveTo(X + w * .56, Y, X + w * .46, Y + h * .42); p.quadraticCurveTo(X, Y + h * .56, X - w * .46, Y + h * .42); p.quadraticCurveTo(X - w * .56, Y, X - w * .46, Y - h * .42); }, pusar(x, [X, Y - 20, 20, w * .62], [0, '#fbf0dc'], [1, '#d3bfa6']), 9); if (lekuk) { isi(x, p => p.ellipse(X, Y, w * .3, h * .27, 0, 0, TAU), 'rgba(140,110,100,.35)'); for (const [a, b] of [[-.2, -.1], [.15, .08], [0, .2]]) garis(x, 'rgba(120,90,86,.5)', 6, X + w * a, Y + h * b, X + w * (a + .08), Y + h * (b + .06), X + w * (a + .2), Y + h * b); } };
    bantal(330, 660, 560, 400, 0); bantal(760, 690, 400, 330, 1);
    if (o.karet !== 0) { isi(x, p => p.ellipse(800, 712, 34, 22, .4, 0, TAU), null, 18, '#7d1722'); isi(x, p => p.ellipse(800, 712, 34, 22, .4, 0, TAU), null, 11, '#e0404b'); }
  }
  R.kasurAtas = kasurAtas;
  function selimut(x, t, o = {}) {
    const nf = Math.sin(t * 1.3) * 7, S = p => { p.moveTo(-60, 1050); p.bezierCurveTo(60, 960 - nf, 220, 968 - nf, 340, 1000 - nf); p.bezierCurveTo(520, 1040, 720, 1150, 990, 1120); p.lineTo(1000, 2100); p.lineTo(-60, 2100); };
    isi(x, S, grad(x, [0, 960, 0, 1700], [0, '#c0563f'], [.5, '#8f3440'], [1, '#5a2036']), 10);
    klip(x, S, () => { x.globalAlpha = .7; for (let j = 0; j < 8; j++) for (let i = 0; i < 9; i++) { const X = 20 + i * 126 + (j % 2) * 63, Y = 1110 + j * 118 + Math.sin(X * .01) * 12; for (let k = 0; k < 4; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.5708 + .785) * 20, Y + Math.sin(k * 1.5708 + .785) * 20, 17, 9, k * 1.5708 + .785, 0, TAU), '#e8b056'); isi(x, p => p.arc(X, Y, 7, 0, TAU), '#f7e0a4'); } x.globalAlpha = 1; for (const [a, b, c, d, e, f] of [[120, 1010, 200, 1200, 130, 1500], [430, 1040, 520, 1260, 440, 1620], [760, 1140, 820, 1330, 740, 1700]]) garis(x, 'rgba(60,14,34,.4)', 20, a, b, c, d, e, f); });
    x.save(); x.globalAlpha = .9; x.beginPath(); x.moveTo(-60, 1072); x.bezierCurveTo(60, 982 - nf, 220, 990 - nf, 340, 1022 - nf); x.bezierCurveTo(520, 1062, 720, 1172, 990, 1142); x.strokeStyle = '#f0c987'; x.lineWidth = 13; x.stroke(); x.restore();
  }
  R.selimut = selimut;
  // rambut hantu: puncak kepala hitam yang muncul di tepi (tidak pernah utuh)
  function kepalaGelap(x, X, Y, s, t, o = {}) { di(x, X, Y, o.rot || 0, s, () => {
    isi(x, p => { p.moveTo(-168, 250); p.bezierCurveTo(-224, 40, -160, -158, 0, -164); p.bezierCurveTo(160, -158, 224, 40, 168, 250); }, grad(x, [0, -164, 0, 250], [0, '#2a2433'], [.5, '#120e18'], [1, '#0a0810']), 9, '#05040a');
    if (o.muka) { const M = p => { p.moveTo(-84, 6); p.bezierCurveTo(-96, 90, -70, 190, 0, 206); p.bezierCurveTo(70, 190, 96, 90, 84, 6); p.bezierCurveTo(40, 40, -40, 40, -84, 6); }; isi(x, M, grad(x, [0, 0, 0, 200], [0, '#6f8788'], [1, '#a9bdbb'])); for (const a of [-1, 1]) { isi(x, p => p.ellipse(a * 40, 84, 29, 33, 0, 0, TAU), '#08060c'); isi(x, p => p.arc(a * 40 - 3, 82, 8, 0, TAU), '#fbfff2'); } }
    for (const [a, b, c, d, e, f, w] of [[-60, -140, -150, -20, -120, 220, 15], [-30, -150, -90, -10, -84, 160, 13], [0, -154, 6, -20, -8, 120, 12], [36, -150, 96, 0, 78, 170, 13], [64, -140, 156, -10, 124, 226, 15]]) garis(x, '#0d0a12', w, a, b, c, d, e + sm(t + a, 1.1) * 5, f);
    for (const [a, b, c, d, e, f] of [[-84, -110, -140, -20, -136, 80], [20, -140, 60, -60, 64, 10], [96, -110, 150, -10, 146, 90]]) garis(x, 'rgba(120,120,150,.5)', 5, a, b, c, d, e, f); }); }
  R.kepalaGelap = kepalaGelap;

  // ================= K06 · POTONG KUKU MALAM HARI =================
  const rara = (x, t, s, X, Y, k, o) => di(x, X, Y, 0, k, () => kepalaRara(x, t, { ...o, v: o.v == null ? R.suara('tamu_anak', t, s) : o.v }));
  const nenek = (x, t, s, X, Y, k, o) => di(x, X, Y, 0, k, () => kepalaNenek(x, t, { ...o, v: o.v == null ? R.suara('tamu_tua', t, s) : o.v }));
  const jariTepi = (x, t, X, y, naik, n = 4) => { klip(x, p => p.rect(0, 0, W, y + 74), () => { for (let i = 0; i < n; i++) jari(x, X + i * 58, y + 190 - naik + (i == 0 || i == 3 ? 16 : 0) + Math.sin(t * 2.6 + i * .9) * 3, (i - 1.5) * .05, 150, 50, KULIT.pucat, { kuku: PINK }); }); };
  const fotoKakek = x => { isi(x, p => p.ellipse(0, 92, 74, 58, 0, 0, TAU), '#39424f', 5); isi(x, p => { p.moveTo(-14, 44); p.lineTo(0, 74); p.lineTo(14, 44); }, '#f3ead8', 4); isi(x, p => p.ellipse(0, 0, 36, 42, 0, 0, TAU), '#c98a5c', 5); isi(x, p => { p.moveTo(-38, -14); p.lineTo(-32, -52); p.lineTo(32, -52); p.lineTo(38, -14); p.quadraticCurveTo(0, -22, -38, -14); }, '#1f1a22', 5); for (const a of [-1, 1]) isi(x, p => p.arc(a * 14, 0, 4.5, 0, TAU), G); garis(x, '#efe7de', 9, -15, 19, 0, 13, 15, 19); };
  R.fotoKakek = fotoKakek;
  function kamarDuduk(x, t, s, f) { dinding(x, t); jendela(x, t, 90, 250, 300, 380); foto(x, 600, 330, 170, 205, .03, () => fotoKakek(x)); isi(x, p => p.rect(960, 1010, 280, 300), '#8a5230', 9); lampu(x, t, 1070, 1010, 1); f(); }
  adegan('r6_potong', (el, t, s) => {   // HOOK: Nenek memotong kuku Rara; Rara melirik ke bawah; jari pucat berkuku merah muda memegang tepi ranjang
    const x = ctx(el), lt = t - s.a, z = 1.03 + .02 * lt; kamera(x, z, 600, 960, () => { kamarDuduk(x, t, s, () => {
      const jp = lt < .5 ? 1 - Math.abs(cl(lt / .22) - .5) * 2 : (((lt + .1) % 1.9) < .24 ? 1 : 0);
      di(x, 372, 1010, 0, 1.04, () => badanNenek(x, t)); di(x, 800, 1060, 0, 1.06, () => badanRara(x, t));
      nenek(x, t, s, 372, 716, 1.06, { eks: 'senyum', lihat: [.75, .75], miring: .05 }); rara(x, t, s, 806, 800, 1.1, { eks: 'cemas', lihat: [-.35 + .5 * eio((lt - 1.9) / .5) - .7 * eio((lt - 3) / .5), .95 - .7 * eio((lt - 1.9) / .5)], miring: -.05 });
      tepiRanjang(x, t, 1240);
      lengan(x, [905, 1150, 850, 1296, 742, 1238], 78, '#f4bf45'); di(x, 676, 1214, -1.34, .84, () => tangan(x, t, { K: KULIT.rara, kuku: PINK, buka: .9, sisi: -1 }));
      lengan(x, [238, 1110, 250, 1296, 372, 1266], 92, '#8f4a5a'); di(x, 548 - 6 * jp, 1140, .2 + .05 * jp, 1, () => gunting(x, jp)); di(x, 436, 1236, .78, .84, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, tekuk: [.25, .5 + .1 * jp, .62, .7, .78], kuku: '#f0c9a8' }));
      if (lt < 1.1) { const f = cl(lt / .9); potongKuku(x, 590 - 150 * f, 1090 - 250 * f + 420 * f * f, 5 * f, .85); }
      jariTepi(x, t, 180, 1390, 96 + 26 * eo(lt / 1.6));
    }); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1010, 860] });
  });
  adegan('r6_tanya', (el, t, s) => {    // Nenek: "Jari siapa?"
    const x = ctx(el), lt = t - s.a, z = 1.56 + .03 * lt; kamera(x, z, 400, 800, () => { dinding(x, t); jendela(x, t, 90, 250, 300, 380); di(x, 400, 1090, 0, 1.1, () => badanNenek(x, t)); nenek(x, t, s, 400, 800, 1.1, { eks: s.eks6 ? 'tenang' : 'heran', lihat: [.6, .25], miring: .07 }); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1100, 800] });
  });
  adegan('r6_bisik', (el, t, s) => {    // Rara berbisik, melirik ke bawah lalu ke penonton
    const x = ctx(el), lt = t - s.a, z = 1.62 + .035 * lt, k = eio((lt - (s.lirik || 1.3)) / .4); kamera(x, z, 780, 850, () => { dinding(x, t); isi(x, p => p.rect(960, 1010, 280, 300), '#8a5230', 9); lampu(x, t, 1070, 1010, 1); di(x, 780, 1118, 0, 1.08, () => badanRara(x, t)); rara(x, t, s, 780, 862, 1.12, { eks: 'bisik', lihat: [-.1 + .1 * k, .9 - .85 * k], miring: -.07 }); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1100, 760] });
  });
  adegan('r6_kolong', (el, t, s) => {   // kolong kasur: dua tangan pucat, jari kelingking kanan belum ada
    const x = ctx(el), lt = t - s.a, z = 1.02 + .05 * lt; kamera(x, z, 600, 980, () => { x.fillStyle = grad(x, [0, 500, 0, 1300], [0, '#0e0812'], [.6, '#1e111b'], [1, '#432619']); x.fillRect(0, 0, W, H);
      x.fillStyle = grad(x, [0, 1040, 0, 1800], [0, '#2a1819'], [.35, '#8a5433'], [1, '#c98a52']); x.fillRect(0, 1040, W, 1000); for (let i = 0; i < 9; i++) { const X = -500 + i * 275; garis(x, 'rgba(50,24,20,.55)', 7, 600 + (X - 0) * .5, 1040, X * 1.35 - 60, 2040); }
      for (const [X, sd, r, tp] of [[380, 1, 3.02, []], [830, -1, 3.27, [4]]]) { const dr = i => .12 + .22 * Math.max(0, Math.sin(t * 5 - i * .9 + (sd > 0 ? 0 : 2))); lengan(x, [X, 700, X, 850, X, 1010], 100, '#6d8285'); di(x, X, 1080, r, 1.12, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: sd, tanpa: tp, tekuk: [0, dr(1), dr(2), dr(3), dr(4)] })); }
      x.fillStyle = grad(x, [0, 560, 0, 1120], [0, 'rgba(12,7,16,1)'], [.55, 'rgba(12,7,16,.92)'], [1, 'rgba(12,7,16,0)']); x.fillRect(0, 0, W, 1120);
      isi(x, p => p.rect(-20, 420, W + 40, 120), grad(x, [0, 420, 0, 540], [0, '#a8683e'], [1, '#5f3421']), 10); garis(x, 'rgba(255,214,160,.5)', 7, 0, 438, W, 438); x.fillStyle = grad(x, [0, 0, 0, 420], [0, '#6aa69c'], [1, '#4c8684']); x.fillRect(0, 0, W, 416); klip(x, p => p.rect(0, 0, W, 414), () => { x.globalAlpha = .6; for (let i = 0; i < 9; i++) garis(x, '#dcecd2', 10, -40 + i * 158, 0, -60 + i * 158, 420); const r = rnd(5); for (let i = 0; i < 12; i++) { const X = r() * W, Y = r() * 400; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 15, Y + Math.sin(k * 1.256) * 15, 11, 8, k * 1.256, 0, TAU), '#f5cbb8'); } x.globalAlpha = 1; }); garis(x, G, 10, 0, 418, W, 418); }); cahayaAkhir(x, t, { lampu: 1, pusat: [620, 1500], vinyet: .5 });
  });
  adegan('r6_tawa', (el, t, s) => {     // Nenek tertawa
    const x = ctx(el), lt = t - s.a, g = Math.sin(lt * 15) * Math.exp(-lt * .5); kamera(x, 1.5 + .02 * lt, 400, 830, () => { dinding(x, t); jendela(x, t, 90, 250, 300, 380); di(x, 400, 1096 + g * 5, 0, 1.1, () => badanNenek(x, t)); nenek(x, t, s, 400, 806 + g * 9, 1.1, { eks: 'tawa', lihat: [.2, -.1], miring: .08 + g * .012, v: .42 + .2 * Math.sin(lt * 15) }); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1100, 800] });
  });
  adegan('r6_jatuh', (el, t, s) => {    // sepotong kuku jatuh, memantul, lalu ditarik masuk ke kolong
    const x = ctx(el), lt = t - s.a, d = s.jatuh || .55, tk = lt - d, y = tk < 0 ? 1330 - 1100 * (1 - Math.pow(cl(lt / d), 2)) : 1330 - 120 * Math.max(0, Math.sin(Math.min(1, tk / .32) * Math.PI)) * (tk < .32 ? 1 : 0) - 44 * (tk > .32 && tk < .56 ? Math.sin((tk - .32) / .24 * Math.PI) : 0), X = 470 + 150 * cl(tk / .8), ta = s.ambil || 1.75, h = eo((lt - ta) / .35), b = eio((lt - ta - .42) / .6);
    kamera(x, 1.16 + .03 * lt, 600, 1150, () => { x.fillStyle = '#120a14'; x.fillRect(0, 0, W, H); x.fillStyle = grad(x, [0, 930, 0, 1700], [0, '#24141a'], [.3, '#8a5433'], [1, '#cf9058']); x.fillRect(0, 930, W, 1110); for (let i = 0; i < 9; i++) { const q = -500 + i * 275; garis(x, 'rgba(50,24,20,.55)', 7, 600 + q * .5, 930, q * 1.35 - 60, 2040); }
      const hx = 640, hy = 1010 + 330 * h - 420 * b; if (h > 0) { lengan(x, [hx, hy - 420, hx + 10, hy - 260, hx, hy - 100], 96, '#6d8285'); di(x, hx, hy, 3.1, 1.02, () => tangan(x, t, { K: KULIT.pucat, kuku: [PINK, PINK, PINK, PINK, 0], sisi: -1, tanpa: [4], tekuk: .05 + .35 * cl((lt - ta - .3) / .15) })); }
      const px = b > 0 ? hx - 10 : X, py = b > 0 ? hy + 210 : y; isi(x, p => p.ellipse(px, (b > 0 ? hy + 220 : 1350), 40, 10, 0, 0, TAU), 'rgba(40,16,16,.45)'); potongKuku(x, px, py, tk < 0 ? lt * 11 : .3 + 6 * (1 - cl(tk / .6)), 1.5);
      x.fillStyle = grad(x, [0, 640, 0, 1060], [0, 'rgba(12,7,16,1)'], [.5, 'rgba(12,7,16,.95)'], [1, 'rgba(12,7,16,0)']); x.fillRect(0, 0, W, 1060); isi(x, p => p.rect(-20, 520, W + 40, 120), grad(x, [0, 520, 0, 640], [0, '#a8683e'], [1, '#5f3421']), 10); garis(x, 'rgba(255,214,160,.5)', 7, 0, 538, W, 538); x.fillStyle = '#5b9891'; x.fillRect(0, 0, W, 516); klip(x, p => p.rect(0, 0, W, 514), () => { x.globalAlpha = .6; for (let i = 0; i < 9; i++) garis(x, '#dcecd2', 10, -40 + i * 158, 0, -60 + i * 158, 520); x.globalAlpha = 1; }); garis(x, G, 10, 0, 518, W, 518); if (tk < 0) potongKuku(x, px, py, lt * 11, 1.5); }); cahayaAkhir(x, t, { lampu: 1, pusat: [560, 1500], vinyet: .5 });
  });
  adegan('r6_raba', (el, t, s) => {     // dari atas: lampu padam; Nenek meraba bantal Rara yang kosong; dua tangan pucat naik dari tepi kasur
    const x = ctx(el), lt = t - s.a, pd = s.padam || 1.5, L = lt < pd ? (lt > pd - .5 ? .75 + .25 * Math.cos((lt - pd + .5) * 25) : 1) : 1 - cl((lt - pd) / .22), rb = s.raba || pd + .7, g = eio((lt - rb) / 1.3), mk = s.muncul || rb + .9, m = eo((lt - mk) / 1.1);
    kamera(x, (s.z || 1.02) + .025 * lt, s.cx || 590, s.cy || 960, () => { kasurAtas(x, t); nenek(x, t, s, 330, 690, 1.02, { eks: lt < pd + .25 ? 'tidur' : 'tenang', lihat: [.75 * cl(g * 2), .55 * cl(g * 2)], miring: .06, tahan: lt < pd + .6 }); selimut(x, t);
      const hx = 470 + 190 * g + 26 * Math.sin(lt * 4.2) * cl(g * 3) * (1 - m), hy = 1090 + 14 * Math.sin(lt * 5.1) * cl(g * 3); if (lt > rb - .3) { lengan(x, [300, 1150, 380, 1090, hx - 110, hy + 4], 100, '#8f4a5a'); di(x, hx, hy, 1.5 + .1 * Math.sin(lt * 4.2), .98, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', tekuk: .08 + .08 * Math.sin(lt * 6) })); }
      if (m > 0) for (const [Y, sd, k] of [[1010, 1, 0], [1200, -1, .18]]) { const q = eo((lt - mk - k) / 1.1), X = 1230 - 330 * q + 8 * Math.sin(lt * 7 + k * 9); lengan(x, [1290, Y + 20, X + 230, Y + 8, X + 96, Y], 86, '#7d9294'); di(x, X, Y, -1.52, .92, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: sd, tekuk: .12 + .12 * Math.sin(lt * 7 + k * 5) })); } }); cahayaAkhir(x, t, { lampu: L, pusat: [980, 300], bulan: [380, 720, 1000], vinyet: .3 });
  });
  adegan('r6_temu', (el, t, s) => {     // "Ketemu. Kecil... dan dingin."
    const x = ctx(el), lt = t - s.a, g = eo(lt / .45); kamera(x, 1.62 + .06 * lt, 700, 1090, () => { kasurAtas(x, t); selimut(x, t); lengan(x, [1290, 1120, 1040, 1100, 900, 1092], 88, '#7d9294'); di(x, 800, 1090, -1.5, 1.02, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: 1, tekuk: .1 })); lengan(x, [250, 1180, 380, 1110, 520 + 30 * g, 1080], 104, '#8f4a5a'); di(x, 600 + 34 * g, 1062, 1.62, 1.06, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', tekuk: .1 + .28 * eo((lt - .4) / .4) })); }); cahayaAkhir(x, t, { lampu: 0, bulan: [520, 800, 1000], vinyet: .3 });
  });
  adegan('r6_wajah', (el, t, s) => {    // wajah Nenek di bantal, menenangkan "Rara"
    const x = ctx(el), lt = t - s.a, bk = s.beku || 99, d = eio((lt - bk) / .5); kamera(x, 1.72 + .03 * lt, 345, 760, () => { kasurAtas(x, t); nenek(x, t, s, 330, 700, 1.02, { eks: lt > bk ? 'beku' : s.buka6 ? 'sayang' : 'sayang', lihat: [.5 + .35 * d, .5 - .4 * d], miring: .06, tahan: lt > bk - .2 }); selimut(x, t); }); cahayaAkhir(x, t, { lampu: 0, bulan: [560, 640, 1100], vinyet: .28 });
  });
  adegan('r6_jari', (el, t, s) => {     // sepuluh jari dihitung satu-satu; p.j = waktu sentuhan (dari kata), p.mulai = jari pertama (0..9), p.genggam = saat menutup
    const x = ctx(el), lt = t - s.a, n0 = s.mulai || 0, T = [s.j1, s.j2, s.j3].map((v, i) => v == null ? .3 + i * .8 : v), gg = s.genggam == null ? 99 : s.genggam, c = eio((lt - gg) / .7); let ke = 0; T.forEach((v, i) => { if (lt >= v - .16) ke = i; });
    kamera(x, 1.12 + .02 * lt + .06 * c, 600, 900, () => { x.save(); x.translate(100, -960); selimut(x, t); x.translate(0, 940); selimut(x, 0); x.restore(); x.fillStyle = '#8f3440'; x.fillRect(1090, -40, 200, 2200);
      const PX = []; for (const [X, sd, r, k0] of [[395, -1, 3.2, 0], [778, 1, 3.08, 5]]) { lengan(x, [X, 40, X, 320, X, 560], 104, '#7d9294'); const tk = i => { const id = sd < 0 ? k0 + (4 - i) : k0 + i; const a = n0 + ke == id && lt >= T[ke] - .1 ? .12 * Math.exp(-Math.max(0, lt - T[ke]) * 5) : 0; return a + .5 * c; }; di(x, X, 680, r, 1.22, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: sd, tekuk: [tk(0), tk(1), tk(2), tk(3), tk(4)], buka: .4, jempol: .25 })); }
      const U = []; for (let i = 4; i >= 0; i--) U.push(ujungJari(395, 680, 3.2, 1.22, i, { sisi: -1, buka: .4, jempol: .25 })); for (let i = 0; i < 5; i++) U.push(ujungJari(778, 680, 3.08, 1.22, i, { sisi: 1, buka: .4, jempol: .25 })); U.sort((m, n) => m[0] - n[0]);
      const a = U[Math.min(9, n0 + ke)], b = U[Math.min(9, n0 + Math.max(0, ke - 1))], q = eio((lt - T[ke] + .16) / .22), hx = b[0] + (a[0] - b[0]) * q, hy = b[1] + (a[1] - b[1]) * q - 34 * Math.max(0, Math.sin(cl((lt - T[ke] + .16) / .26) * Math.PI)) * -1 + 120 * c;
      const ar = (hx - 600) / 600 * .28; lengan(x, [hx + 60 - 260 * ar, 1980, hx + 40 - 160 * ar, 1640, hx + 10 - 60 * ar, hy + 470], 124, '#8f4a5a'); di(x, hx + 62, hy + 300, -.04 - ar * .3, 1.16, () => tangan(x, t, { K: KULIT.nenek, sisi: 1, keriput: 1, kuku: '#f0c9a8', tekuk: [.7, -.3, .92, .97, 1], jempol: .75 })); }); cahayaAkhir(x, t, { lampu: 0, bulan: [600, 620, 1050], vinyet: .3 });
  });
  adegan('r6_pintu', (el, t, s) => {    // pintu terbuka: Rara membawa lilin
    const x = ctx(el), lt = t - s.a, b = eo((lt + .12) / .5), f = N.kedip(t, 5); kamera(x, 1.12 + .035 * lt, 600, 900, () => { x.fillStyle = '#20424c'; x.fillRect(0, 0, W, H); x.globalAlpha = .3; for (let i = 0; i < 13; i++) garis(x, '#5c8a88', 5, 40 + i * 100, 0, 40 + i * 100, 1500); x.globalAlpha = 1; isi(x, p => p.rect(210, 150, 780, 1900), '#120b12', 0); N.cahaya(x, 600, 980, 700, '255,170,80', .55 * f * b);
      di(x, 600, 1150, 0, 1.18, () => badanRara(x, t)); rara(x, t, s, 600, 880, 1.2, { eks: 'heran', lihat: [0, .05], miring: .04 });
      lengan(x, [470, 1290, 440, 1420, 560, 1400], 84, '#f4bf45'); isi(x, p => p.ellipse(612, 1392, 92, 26, 0, 0, TAU), '#d8dfe0', 8); isi(x, p => p.rect(588, 1250, 48, 134), '#f6ecd2', 7); di(x, 540, 1404, .9, .62, () => tangan(x, t, { K: KULIT.rara, kuku: 0, tekuk: .5 })); N.cahaya(x, 612, 1196, 260, '255,200,110', .9 * f); isi(x, p => { const w = 20 + 2 * Math.sin(t * 9); p.moveTo(612, 1130 - 8 * f); p.bezierCurveTo(612 + w + 8, 1186, 612 + w, 1240, 612, 1246); p.bezierCurveTo(612 - w, 1240, 612 - w - 8, 1186, 612 + sm(t, 6) * 5, 1130 - 8 * f); }, '#ffd36a', 5, '#c8641e'); isi(x, p => p.ellipse(612, 1218, 9, 20, 0, 0, TAU), '#fff6d8');
      const dx = -700 * b; isi(x, p => p.rect(210 + dx, 150, 780, 1900), grad(x, [210 + dx, 0, 990 + dx, 0], [0, '#6d4028'], [1, '#8f5836']), 12); x.strokeStyle = G; x.lineWidth = 34; x.strokeRect(205, 140, 790, 2000); x.strokeStyle = '#8f5836'; x.lineWidth = 20; x.strokeRect(205, 140, 790, 2000); }); N.cahaya(x, 600, 1010, 620, '255,176,92', .34 * f * b); cahayaAkhir(x, t, { lampu: .8, pusat: [612, 1080], vinyet: .5 });
  });
  adegan('r6_akhir', (el, t, s) => {    // cahaya lilin sampai ke ranjang: dua tangan pucat menggenggam tangan Nenek; puncak kepala muncul di tepi kasur
    const x = ctx(el), lt = t - s.a, L = .5 * eo(lt / .5), k = eio((lt - .55) / 1); kamera(x, 1.18 + .05 * lt, 600, 930, () => { kasurAtas(x, t); nenek(x, t, s, 330, 700, 1.04, { eks: 'takut', lihat: [.1 + .85 * k, -.2 + .75 * k], miring: .06, tahan: 1 }); if (k > 0) kepalaGelap(x, 1230 - 440 * k, 800 - 60 * k, 1.05, t, { rot: -1.25 + .95 * k, muka: 1 }); selimut(x, t);
      lengan(x, [300, 1160, 390, 1090, 540, 1090], 100, '#8f4a5a'); di(x, 640, 1092, 1.55, 1, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', buka: .8 })); for (const [Y, sd] of [[1020, 1], [1176, -1]]) { lengan(x, [1290, Y + 20, 1020, Y + 8, 880, Y], 86, '#7d9294'); di(x, 792, Y, -1.52 + sd * .1, .94, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: sd, tekuk: .42 })); } }); cahayaAkhir(x, t, { lampu: L, pusat: [980, 1250], bulan: [420, 700, 1000], vinyet: .35 });
  });
})();
