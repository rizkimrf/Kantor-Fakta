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
    try { if (!D || !D.mulut) return 0; let a = 0, b = 0; for (let j = -4; j <= 4; j++) { const q = Math.exp(-j * j / 6.5), m = nilai(D.mulut, t + j / 30); b += q; if (m && m.s == id) a += (m.a || 0) * q; } return cl(a / b * 1.2); } catch (e) { return 0; } };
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
    else { const l = w * (.62 + .2 * Math.max(0, s) - .08 * v), h = 15 + 40 * v, M = p => { p.moveTo(-l / 2, -s * 10); p.bezierCurveTo(-l * .3, -14 - 6 * v, l * .3, -14 - 6 * v, l / 2, -s * 10); p.bezierCurveTo(l * .52, h * .75, l * .22, h, 0, h); p.bezierCurveTo(-l * .22, h, -l * .52, h * .75, -l / 2, -s * 10); };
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
    if (o.plester !== 0) di(x, 122 * (o.plester || 1) + hd[0], 118 + hd[1], -.38 * (o.plester || 1), 1, () => { isi(x, p => p.roundRect(-34, -13, 68, 26, 12), '#f6d9a8', 5, '#a06b45'); isi(x, p => p.rect(-12, -10, 24, 20), '#e9bd84'); for (const q of [-24, 24]) for (const w of [-4, 5]) isi(x, p => p.arc(q, w, 2, 0, TAU), '#b98a5c'); });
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
    mulut(x, hd[0], 158 + hd[1], 100, v, e.senyum, { garis: o.melati ? '#c4283a' : '#83403a' });
    // garis rambut depan: disisir ke belakang
    const RB = p => { p.moveTo(-206, 20); p.bezierCurveTo(-240, -150, -150, -262, 0, -262); p.bezierCurveTo(150, -262, 240, -150, 206, 20); p.bezierCurveTo(196, -60, 160, -128, 96, -152); p.bezierCurveTo(40, -170, 14, -158, 0, -140); p.bezierCurveTo(-14, -158, -40, -170, -96, -152); p.bezierCurveTo(-160, -128, -196, -60, -206, 20); };
    isi(x, RB, grad(x, [0, -262, 0, 20], [0, '#fbf7f2'], [.6, U2], [1, U3]), 8); klip(x, RB, () => { x.globalAlpha = .7; for (const a of [-1, 1]) for (const [q, y] of [[30, -150], [74, -150], [116, -128], [152, -92], [178, -46]]) garis(x, U3, 5, a * q, y, a * (q * .9 + 10), y - 60, a * q * .45, -262); x.globalAlpha = 1; });
    if (o.melati) { for (let i = 0; i < 9; i++) { const q = -2.5 + i * .29, X = 60 + Math.cos(q) * 104, Y = -262 + Math.sin(q) * 78; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 11, Y + Math.sin(k * 1.256) * 11, 9, 7, k * 1.256, 0, TAU), '#fffdf2', 3, '#b9ab8c'); isi(x, p => p.arc(X, Y, 5, 0, TAU), '#f4d06a'); } for (let i = 0; i < 6; i++) isi(x, p => p.ellipse(-196 + sm(t, 1.2) * 2, 60 + i * 30, 13, 11, 0, 0, TAU), '#fffdf2', 4, '#b9ab8c'); }
    if (o.air) { for (const a of [-1, 1]) { const f = ((t * .5 + (a > 0 ? .45 : 0)) % 1); isi(x, p => p.ellipse(a * 90, 90 + 100 * f, 8, 13, 0, 0, TAU), `rgba(200,232,255,${.95 * (1 - f)})`); } }
    x.restore();
  }
  R.kepalaNenek = kepalaNenek;

  // ---------- badan (duduk/berdiri, dari dada ke bawah), titik (0,0) = pangkal leher ----------
  const bintang = (x, cx, cy, r, w) => isi(x, p => { for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, q = i % 2 ? r * .45 : r; p[i ? 'lineTo' : 'moveTo'](cx + Math.cos(a) * q, cy + Math.sin(a) * q); } p.closePath(); }, w);
  function badanRara(x, t, o = {}) {
    const nf = Math.sin(t * 1.7) * 3, w1 = '#f4bf45', w2 = '#d8932c';
    if (o.kaki) for (const q of [-1, 1]) { isi(x, p => p.ellipse(q * 74, 838, 62, 30, 0, 0, TAU), KULIT.rara[1], 8); isi(x, p => { p.moveTo(q * 70 - 58, 420); p.lineTo(q * 70 - 50, 812); p.quadraticCurveTo(q * 70, 834, q * 70 + 50, 812); p.lineTo(q * 70 + 58, 420); }, grad(x, [0, 440, 0, 820], [0, '#d8932c'], [1, '#b87420']), 9); }
    isi(x, p => p.rect(-34, -34, 68, 60), KULIT.rara[1], 8);
    const B = p => { p.moveTo(-118, 34); p.bezierCurveTo(-80, 2, -46, -6, -34, -4); p.quadraticCurveTo(0, 26, 34, -4); p.bezierCurveTo(46, -6, 80, 2, 118, 34); p.bezierCurveTo(146, 160 + nf, 150, 320, 152, 470); p.lineTo(-152, 470); p.bezierCurveTo(-150, 320, -146, 160 + nf, -118, 34); };
    isi(x, B, grad(x, [0, 0, 0, 470], [0, w1], [1, w2]), 9);
    klip(x, B, () => { const r = rnd(12); for (let i = 0; i < 16; i++) bintang(x, -140 + r() * 280, 60 + r() * 400, 13 + 6 * r(), '#fff2c4'); garis(x, '#b8741f', 6, 0, 26, 0, 470); for (const y of [90, 190, 290, 390]) isi(x, p => p.arc(0, y, 9, 0, TAU), '#fff2dc', 4, '#8a5419'); });
    for (const a of [-1, 1]) isi(x, p => { p.moveTo(a * 8, 22); p.quadraticCurveTo(a * 44, 60, a * 74, 36); p.quadraticCurveTo(a * 60, 4, a * 34, -8); }, '#ffe0a0', 7);
  }
  R.badanRara = badanRara;
  function badanNenek(x, t, o = {}) {
    const nf = Math.sin(t * 1.4 + 1) * 3, c1 = o.pengantin ? '#f3e6cf' : o.duka ? '#57506b' : '#8f4a5a', c2 = o.pengantin ? '#cdb489' : o.duka ? '#322c46' : '#5f2c40';
    isi(x, p => p.rect(-40, -40, 80, 70), KULIT.nenek[1], 8); garis(x, KULIT.nenek[2], 5, -20, -10, 0, 4, 20, -10);
    const B = p => { p.moveTo(-160, 48); p.bezierCurveTo(-110, 6, -60, -8, -42, -8); p.lineTo(0, 120); p.lineTo(42, -8); p.bezierCurveTo(60, -8, 110, 6, 160, 48); p.bezierCurveTo(196, 180 + nf, 196, 340, 200, 520); p.lineTo(-200, 520); p.bezierCurveTo(-196, 340, -196, 180 + nf, -160, 48); };
    isi(x, p => { p.moveTo(-44, -10); p.lineTo(0, 130); p.lineTo(44, -10); }, KULIT.nenek[0]);
    isi(x, B, grad(x, [0, 0, 0, 520], [0, c1], [1, c2]), 9);
    klip(x, B, () => { const r = rnd(31); for (let i = 0; i < 26; i++) { const X = -190 + r() * 380, Y = 40 + r() * 460, c = o.pengantin ? '#e6c878' : o.duka ? '#8d86a8' : '#d98a78'; x.globalAlpha = .75; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 10, Y + Math.sin(k * 1.256) * 10, 7, 5, k * 1.256, 0, TAU), c); isi(x, p => p.arc(X, Y, 5, 0, TAU), '#f6d98a'); x.globalAlpha = 1; }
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
    x.fillStyle = grad(x, [0, 1296, 0, 1700], [0, '#6ea79f'], [1, '#2f5f66']); x.fillRect(0, 1296, W, H); garis(x, G, 9, 0, 1298, W, 1298); x.save(); x.globalAlpha = .5; for (let i = 0; i < 9; i++) garis(x, '#dcecd2', 9, -40 + i * 158, 1300, -70 + i * 158, H); x.restore();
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
    if (m > .01) { x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = `rgba(94,124,180,${.82 * m})`; x.fillRect(0, 0, W, H); x.restore();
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
    const x = ctx(el), lt = t - s.a, am = Math.exp(-lt * .35), g = Math.sin(lt * 12) * am, gx = Math.cos(lt * 12) * am; kamera(x, 1.5 + .02 * lt, 400, 830, () => { dinding(x, t); jendela(x, t, 90, 250, 300, 380); di(x, 400 + gx * 5, 1096 + g * 5, 0, 1.1, () => badanNenek(x, t)); nenek(x, t, s, 400 + gx * 8, 806 + g * 8, 1.1, { eks: 'tawa', lihat: [.2, -.1], miring: .08 + gx * .012, v: .5 + .16 * Math.sin(lt * 12 + .8) }); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1100, 800] });
  });
  adegan('r6_jatuh', (el, t, s) => {    // sepotong kuku jatuh, memantul, lalu ditarik masuk ke kolong
    const x = ctx(el), lt = t - s.a, d = s.jatuh || .55, tk = lt - d, y = tk < 0 ? 1330 - 1100 * (1 - Math.pow(cl(lt / d), 2)) : 1330 - 120 * Math.max(0, Math.sin(Math.min(1, tk / .32) * Math.PI)) * (tk < .32 ? 1 : 0) - 44 * (tk > .32 && tk < .56 ? Math.sin((tk - .32) / .24 * Math.PI) : 0), X = 470 + 150 * cl(tk / .8), ta = s.ambil || 1.75, h = eo((lt - ta) / .35), b = eio((lt - ta - .42) / .6);
    kamera(x, 1.16 + .03 * lt, 600, 1150, () => { x.fillStyle = '#120a14'; x.fillRect(0, 0, W, H); x.fillStyle = grad(x, [0, 930, 0, 1700], [0, '#24141a'], [.3, '#8a5433'], [1, '#cf9058']); x.fillRect(0, 930, W, 1110); for (let i = 0; i < 9; i++) { const q = -500 + i * 275; garis(x, 'rgba(50,24,20,.55)', 7, 600 + q * .5, 930, q * 1.35 - 60, 2040); }
      const hx = 640, hy = 1010 + 330 * h - 420 * b; if (h > 0) { lengan(x, [hx, hy - 420, hx + 10, hy - 260, hx, hy - 100], 96, '#6d8285'); di(x, hx, hy, 3.1, 1.02, () => tangan(x, t, { K: KULIT.pucat, kuku: [PINK, PINK, PINK, PINK, 0], sisi: -1, tanpa: [4], tekuk: .05 + .35 * cl((lt - ta - .3) / .15) })); }
      const px = b > 0 ? hx - 10 : X, py = b > 0 ? hy + 210 : y; isi(x, p => p.ellipse(px, (b > 0 ? hy + 220 : 1350), 40, 10, 0, 0, TAU), 'rgba(40,16,16,.45)'); potongKuku(x, px, py, tk < 0 ? lt * 11 : .3 + 6 * (1 - cl(tk / .6)), 1.5);
      x.fillStyle = grad(x, [0, 640, 0, 1060], [0, 'rgba(12,7,16,1)'], [.5, 'rgba(12,7,16,.95)'], [1, 'rgba(12,7,16,0)']); x.fillRect(0, 0, W, 1060); isi(x, p => p.rect(-20, 520, W + 40, 120), grad(x, [0, 520, 0, 640], [0, '#a8683e'], [1, '#5f3421']), 10); garis(x, 'rgba(255,214,160,.5)', 7, 0, 538, W, 538); x.fillStyle = '#5b9891'; x.fillRect(0, 0, W, 516); klip(x, p => p.rect(0, 0, W, 514), () => { x.globalAlpha = .6; for (let i = 0; i < 9; i++) garis(x, '#dcecd2', 10, -40 + i * 158, 0, -60 + i * 158, 520); x.globalAlpha = 1; }); garis(x, G, 10, 0, 518, W, 518); if (tk < 0) potongKuku(x, px, py, lt * 11, 1.5); }); cahayaAkhir(x, t, { lampu: 1, pusat: [560, 1500], vinyet: .5 });
  });
  adegan('r6_raba', (el, t, s) => {     // dari atas: lampu padam; Nenek meraba bantal Rara yang kosong; dua tangan pucat naik dari tepi kasur
    const x = ctx(el), lt = t - s.a, pd = s.padam || 1.5, L = lt < pd ? 1 - .4 * Math.pow(Math.sin(cl((lt - pd + .75) / .75) * Math.PI), 2) : 1 - eio((lt - pd) / .3), rb = s.raba || pd + .7, g = eio((lt - rb) / 1.3), mk = s.muncul || rb + .9, m = eo((lt - mk) / 1.1);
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
  adegan('r6_genggam', (el, t, s) => {  // hening: jari-jari pucat menutup di tangan Nenek
    const x = ctx(el), lt = t - s.a, k = eo((lt - .12) / .5); kamera(x, 1.62 + .09 * lt, 690, 1080, () => { kasurAtas(x, t); selimut(x, t); lengan(x, [250, 1180, 390, 1110, 520, 1092], 104, '#8f4a5a'); di(x, 622, 1092, 1.55, 1.06, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', buka: .6 + .5 * k }));
      for (const [Y, sd] of [[1012, 1], [1180, -1]]) { lengan(x, [1290, Y + 20, 1030, Y + 8, 900 - 34 * k, Y], 86, '#7d9294'); di(x, 812 - 40 * k, Y + sd * 12 * k, -1.52 + sd * .12 * k, .98, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: sd, tekuk: .04 + .44 * k })); } }); cahayaAkhir(x, t, { lampu: 0, bulan: [600, 820, 1000], vinyet: .32 });
  });
  adegan('r6_pintu', (el, t, s) => {    // pintu terbuka: Rara membawa lilin
    const x = ctx(el), lt = t - s.a, b = eo((lt + .12) / .5), f = N.kedip(t, 5); kamera(x, 1.12 + .035 * lt, 600, 900, () => { x.fillStyle = '#20424c'; x.fillRect(0, 0, W, H); x.globalAlpha = .3; for (let i = 0; i < 13; i++) garis(x, '#5c8a88', 5, 40 + i * 100, 0, 40 + i * 100, 1500); x.globalAlpha = 1; isi(x, p => p.rect(210, 150, 780, 1900), '#120b12', 0); N.cahaya(x, 600, 980, 700, '255,170,80', .55 * f * b);
      di(x, 600, 1150, 0, 1.18, () => badanRara(x, t, { kaki: 1 })); rara(x, t, s, 600, 880, 1.2, { eks: 'heran', lihat: [0, .05], miring: .04 });
      lengan(x, [470, 1290, 440, 1420, 560, 1400], 84, '#f4bf45'); isi(x, p => p.ellipse(612, 1392, 92, 26, 0, 0, TAU), '#d8dfe0', 8); isi(x, p => p.rect(588, 1250, 48, 134), '#f6ecd2', 7); di(x, 540, 1404, .9, .62, () => tangan(x, t, { K: KULIT.rara, kuku: 0, tekuk: .5 })); N.cahaya(x, 612, 1196, 260, '255,200,110', .9 * f); isi(x, p => { const w = 20 + 2 * Math.sin(t * 9); p.moveTo(612, 1130 - 8 * f); p.bezierCurveTo(612 + w + 8, 1186, 612 + w, 1240, 612, 1246); p.bezierCurveTo(612 - w, 1240, 612 - w - 8, 1186, 612 + sm(t, 6) * 5, 1130 - 8 * f); }, '#ffd36a', 5, '#c8641e'); isi(x, p => p.ellipse(612, 1218, 9, 20, 0, 0, TAU), '#fff6d8');
      const dx = -700 * b; isi(x, p => p.rect(210 + dx, 150, 780, 1900), grad(x, [210 + dx, 0, 990 + dx, 0], [0, '#6d4028'], [1, '#8f5836']), 12); x.strokeStyle = G; x.lineWidth = 34; x.strokeRect(205, 140, 790, 2000); x.strokeStyle = '#8f5836'; x.lineWidth = 20; x.strokeRect(205, 140, 790, 2000); }); N.cahaya(x, 600, 1010, 620, '255,176,92', .34 * f * b); cahayaAkhir(x, t, { lampu: .8, pusat: [612, 1080], vinyet: .5 });
  });
  adegan('r6_akhir', (el, t, s) => {    // cahaya lilin sampai ke ranjang: dua tangan pucat menggenggam tangan Nenek; puncak kepala muncul di tepi kasur
    const x = ctx(el), lt = t - s.a, L = .5 * eo(lt / .5), k = eio((lt - .55) / 1); kamera(x, 1.18 + .05 * lt, 600, 930, () => { kasurAtas(x, t); nenek(x, t, s, 330, 700, 1.04, { eks: 'takut', lihat: [.1 + .85 * k, -.2 + .75 * k], miring: .06, tahan: 1 }); if (k > 0) kepalaGelap(x, 1230 - 440 * k, 800 - 60 * k, 1.05, t, { rot: -1.25 + .95 * k, muka: 1 }); selimut(x, t);
      lengan(x, [300, 1160, 390, 1090, 540, 1090], 100, '#8f4a5a'); di(x, 640, 1092, 1.55, 1, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', buka: .8 })); for (const [Y, sd] of [[1020, 1], [1176, -1]]) { lengan(x, [1290, Y + 20, 1020, Y + 8, 880, Y], 86, '#7d9294'); di(x, 792, Y, -1.52 + sd * .1, .94, () => tangan(x, t, { K: KULIT.pucat, kuku: PINK, sisi: sd, tekuk: .42 })); } }); cahayaAkhir(x, t, { lampu: L, pusat: [980, 1250], bulan: [420, 700, 1000], vinyet: .35 });
  });

  // ================= K05 · DIPANGGIL DARI DAPUR =================
  const TBL = { 'r5': 1 };
  function bayangPalsu(x, t, X, Y, k, a, o = {}) {   // bayangan "Rara" di dinding: rambut panjang terurai, lengan & jari terlalu panjang (tidak cocok dengan badannya)
    const w = '#0c1522', b = document.createElement('canvas'); b.width = W; b.height = 1300; const q = b.getContext('2d'); q.lineJoin = q.lineCap = 'round';
    di(q, X, Y, .03 + sm(t, .8) * .01, k, () => { isi(q, p => { p.moveTo(-206, 760); p.bezierCurveTo(-216, 420, -196, 60, -128, -86); p.bezierCurveTo(-70, -186, 70, -186, 128, -86); p.bezierCurveTo(196, 60, 216, 420, 206, 760); }, w); for (let i = 0; i < 9; i++) { const X1 = -196 + i * 49; isi(q, p => { p.moveTo(X1 - 26, 740); p.lineTo(X1 + sm(t + i, .9) * 8, 830 + 60 * Math.abs(Math.sin(i * 2.1))); p.lineTo(X1 + 26, 740); }, w); } });
    if (o.tangan) { const [tx, ty] = o.tangan, u = o.ulur == null ? 1 : o.ulur, bx = X - 120 * k, by = Y + 330 * k, hx = bx + (tx - bx) * u, hy = by + (ty - by) * u + 5 * sm(t, .9); q.strokeStyle = w; q.lineWidth = 44 * k; q.beginPath(); q.moveTo(bx, by); q.quadraticCurveTo((bx + hx) / 2 + 40, Math.min(by, hy) - 90 * k, hx, hy); q.stroke(); isi(q, p => p.ellipse(hx - 14 * k, hy + 8 * k, 56 * k, 44 * k, -.5, 0, TAU), w);
      const cakar = (ax, ay, g, l, lk, w0) => { const A = [], B2 = []; let X1 = ax, Y1 = ay; for (let i = 0; i <= 12; i++) { const u2 = i / 12, a2 = g - lk * Math.pow(u2, 1.25), w1 = w0 * (1 - .8 * u2) * (1 + .14 * Math.exp(-Math.pow((u2 - .42) / .09, 2))); A.push([X1 - Math.sin(a2) * w1, Y1 + Math.cos(a2) * w1]); B2.unshift([X1 + Math.sin(a2) * w1, Y1 - Math.cos(a2) * w1]); X1 += Math.cos(a2) * l / 12; Y1 += Math.sin(a2) * l / 12; } isi(q, p => { [...A, ...B2].forEach((v, i) => i ? p.lineTo(v[0], v[1]) : p.moveTo(v[0], v[1])); }, w); };
      const bk = o.buka || 1; [[-44, -30, 3.42, 250, 1.35], [-50, -8, 3.18, 285, 1.3], [-46, 16, 2.92, 275, 1.2], [-34, 36, 2.62, 235, 1.05], [2, 44, 2.0, 150, .5]].forEach(([a2, b2, g, l, lk], i) => cakar(hx + a2 * k, hy + b2 * k, g + .06 * sm(t + i * .7, 1.1), l * k * bk, lk, (i == 4 ? 17 : 16) * k)); }
    x.save(); x.globalAlpha = a; x.drawImage(b, 0, 0); x.restore();
  }
  adegan('r5_pesan', (el, t, s) => {   // HOOK: "Rara" berpesan; bayangannya di dinding tidak seperti Rara
    const x = ctx(el), lt = t - s.a, z = 1.03 + .022 * lt, k = eio((lt - (s.lirik || 3)) / .35), u = .8 + .2 * eio(lt / 2.6); kamera(x, z, 600, 960, () => { dinding(x, t); isi(x, p => p.rect(960, 1010, 280, 300), '#8a5230', 9); lampu(x, t, 1070, 1010, 1); bayangPalsu(x, t, 700, 372, 1.12, .66, { tangan: [330, 300], ulur: u, buka: .7 + .3 * u });
      di(x, 372, 1010, 0, 1.04, () => badanNenek(x, t)); di(x, 812, 1070, 0, 1.06, () => badanRara(x, t)); nenek(x, t, s, 372, 756, 1.02, { eks: 'heran', lihat: [.85, .3], miring: .05 }); rara(x, t, s, 812, 830, 1.06, { eks: 'tenang', lihat: [-.85 + .85 * k, .1], miring: -.03, plester: -1, e: { senyum: 0 } });
      seprai(x, t, 1240); lengan(x, [905, 1160, 760, 1290, 610, 1196], 78, '#f4bf45'); di(x, 540, 1180, -1.35, .8, () => tangan(x, t, { K: KULIT.rara, kuku: PINK, sisi: -1, tekuk: .25 })); lengan(x, [230, 1120, 210, 1300, 330, 1270], 92, '#8f4a5a'); di(x, 386, 1262, 1.45, .8, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', tekuk: .2 })); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1010, 860], vinyet: .3 });
  });
  adegan('r5_bukan', (el, t, s) => {   // "Soalnya itu bukan Rara." — jari bayangan terbuka di dinding; senyum tipis di akhir
    const x = ctx(el), lt = t - s.a, z = 1.5 + .03 * lt, m = s.senyum6 || 99, k = eio((lt - m) / .5), u = s.senyum6 ? eio((lt - .2) / 1.5) : .25; kamera(x, z, 712, 850, () => { dinding(x, t); isi(x, p => p.rect(960, 1010, 280, 300), '#8a5230', 9); lampu(x, t, 1070, 1010, 1); bayangPalsu(x, t, 770, 540, .96, .6, { tangan: [600 - 30 * u, 470 - 14 * u], ulur: .86 + .14 * u, buka: .62 + .3 * u }); di(x, 800, 1118, 0, 1.08, () => badanRara(x, t)); rara(x, t, s, 800, 862, 1.12, { eks: 'bisik', lihat: [-.1, .02], miring: -.07 - .05 * k, plester: -1, e: { senyum: -.05 + .75 * k } }); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1100, 760], vinyet: .32 });
  });
  function berdua(x, t, s, o) {   // dari atas: Nenek memeluk "Rara"
    kasurAtas(x, t, { karet: 0 }); rara(x, t, s, 742, 742, .96, { eks: 'tidur', miring: -.12, plester: -1, v: 0, ...o.rara }); nenek(x, t, s, 330, 680, 1.02, { eks: 'tidur', miring: .1, v: 0, ...o.nenek }); selimut(x, t); lengan(x, [170, 1170, 330, 1068, 560, 1086], 104, '#8f4a5a'); di(x, 664, 1090, 1.5, 1, () => tangan(x, t, { K: KULIT.nenek, sisi: -1, keriput: 1, kuku: '#f0c9a8', tekuk: .12 + (o.remas || 0) }));
  }
  adegan('r5_peluk', (el, t, s) => { const x = ctx(el), lt = t - s.a, b = s.bangun == null ? 99 : s.bangun; kamera(x, 1.05 + .03 * lt, 560, 930, () => berdua(x, t, s, { nenek: lt > b ? { eks: 'heran', lihat: [.1, -.75], tahan: lt < b + .4, e: { buka: 1.14 * eo((lt - b) / .18) } } : {} })); cahayaAkhir(x, t, { lampu: 0, bulan: [500, 760, 1050], vinyet: .3 }); });
  adegan('r5_diam', (el, t, s) => {   // Nenek diam ketakutan; mata "Rara" di pelukannya terbuka dan tersenyum
    const x = ctx(el), lt = t - s.a, m = s.melek == null ? 99 : s.melek, k = eo((lt - m) / .22), g = eio((lt - m + .5) / 1); kamera(x, 1.28 + .22 * g, 520 + 130 * g, 860 - 20 * g, () => berdua(x, t, s, { remas: .12 * Math.sin(lt * 3), nenek: { eks: 'cemas', lihat: [-.2, -.85], tahan: 1 }, rara: lt > m ? { eks: 'manis', lihat: [0, .05], tahan: 1, e: { buka: 1.2 * k, senyum: 1.15 * k } } : {} })); cahayaAkhir(x, t, { lampu: 0, bulan: [600, 720, 1050], vinyet: .3 });
  });
  function pintuDapur(x, t, o = {}) {   // pintu kayu tertutup, celah gelap di bawah; o.gy = getar
    x.fillStyle = '#2a5a62'; x.fillRect(0, 0, W, H); x.save(); x.globalAlpha = .16; for (let i = 0; i < 13; i++) for (let j = 0; j < 15; j++) { const X = 50 + i * 96 + (j % 2) * 48, Y = 60 + j * 104; isi(x, p => { p.moveTo(X, Y - 26); p.quadraticCurveTo(X + 22, Y, X, Y + 26); p.quadraticCurveTo(X - 22, Y, X, Y - 26); }, '#bfe0c8'); } x.restore();
    x.fillStyle = grad(x, [0, 1500, 0, 2040], [0, '#6a4230'], [1, '#a87048']); x.fillRect(0, 1500, W, 560); for (let i = 0; i < 9; i++) { const q = -500 + i * 275; garis(x, 'rgba(50,24,20,.5)', 7, 600 + q * .7, 1500, q * 1.5 - 60, 2040); }
    isi(x, p => p.rect(230, 170, 740, 1330), '#07050b'); di(x, o.gy || 0, 0, 0, 1, () => { isi(x, p => p.rect(244, 184, 712, 1274), grad(x, [244, 0, 956, 0], [0, '#7d4a2e'], [.5, '#a3663f'], [1, '#7a4629']), 9); for (const [a, b, c, d] of [[300, 250, 270, 500], [630, 250, 270, 500], [300, 820, 270, 560], [630, 820, 270, 560]]) { isi(x, p => p.roundRect(a, b, c, d, 14), 'rgba(60,28,20,.35)', 7); isi(x, p => p.roundRect(a + 22, b + 22, c - 44, d - 44, 10), '#a96b43', 5, '#5a3020'); } isi(x, p => p.roundRect(872, 740, 56, 150, 24), '#b07a2c', 8); garis(x, '#4a2a1c', 10, 900, 850, 900, 868); di(x, 900, 786, (o.putar || 0) * .62, 1, () => { isi(x, p => p.roundRect(-150, -19, 168, 38, 19), grad(x, [0, -19, 0, 19], [0, '#ffe7a8'], [1, '#c08a34']), 8); isi(x, p => p.arc(0, 0, 25, 0, TAU), '#e0ac50', 7); }); });
    x.strokeStyle = G; x.lineWidth = 46; x.strokeRect(222, 150, 756, 1352); x.strokeStyle = '#8f5836'; x.lineWidth = 30; x.strokeRect(222, 150, 756, 1352); isi(x, p => p.rect(200, 1494, 800, 22), '#07050b');
  }
  adegan('r5_lorong', (el, t, s) => {  // pintu dapur dari jauh, gagangnya bergerak
    const x = ctx(el), lt = t - s.a; kamera(x, .92 + .16 * eio(lt / 3.4) + .02 * lt, 600 + 90 * eio(lt / 3.4), 880 - 30 * eio(lt / 3.4), () => { x.fillStyle = '#16343c'; x.fillRect(-400, -400, 2000, 2900); const g1 = q => { const h = (lt - q) / .9; return h > 0 && h < 1 ? Math.pow(Math.sin(h * Math.PI), 2) : 0; }, P1 = cl(g1(s.g1 || .7) + g1((s.g1 || .7) + 1.15)); pintuDapur(x, t, { putar: -P1, gy: 4 * P1 * Math.sin(lt * 18) }); for (const a of [-1, 1]) isi(x, p => { p.moveTo(600 + a * 620, -200); p.lineTo(600 + a * 1100, -200); p.lineTo(600 + a * 1100, 2300); p.lineTo(600 + a * 620, 2300); }, '#123039', 10); }); cahayaAkhir(x, t, { lampu: .12, bulan: [600, 820, 1100], vinyet: .38 });
  });
  adegan('r5_celah', (el, t, s) => {   // jari-jari kecil berkulit hangat keluar dari celah gelap di bawah pintu; p.lepas = saat jarinya masuk lagi
    const x = ctx(el), lt = t - s.a, q = s.lepas == null ? 99 : s.lepas, k = s.sudah ? 1 : eo((lt - .1) / .7), m = eio((lt - q) / .85), fj = s.fajar == null ? 0 : eio((lt - s.fajar) / 1.6), gy = 4 * Math.sin(lt * 19) * Math.exp(-(lt % .9) * 3) * (q < 90 ? .3 : 1);
    kamera(x, 1.72 + .03 * lt, 600, 1340, () => { pintuDapur(x, t, { gy }); for (const [X, sd] of [[470, 1], [735, -1]]) klip(x, p => p.rect(0, 1498, W, 600), () => di(x, X, 1430 + 96 * k - 330 * m, Math.PI + sd * .06, .92, () => tangan(x, t, { K: KULIT.rara, kuku: PINK, sisi: sd, tekuk: [.2, .1 + .14 * Math.max(0, Math.sin(lt * 5 + 1)), .1 + .14 * Math.max(0, Math.sin(lt * 5)), .1 + .14 * Math.max(0, Math.sin(lt * 5 - 1)), .1 + .14 * Math.max(0, Math.sin(lt * 5 - 2))] })));
      isi(x, p => p.rect(200, 1486, 800, 22), '#07050b'); if (s.basah) for (const [X, Y, r2] of [[560, 1600, 26], [604, 1640, 17], [668, 1590, 21]]) isi(x, p => p.ellipse(X, Y, r2 * 1.5, r2 * .7, 0, 0, TAU), 'rgba(40,20,22,.5)'); }); cahayaAkhir(x, t, { lampu: .62 * fj, pusat: [260, 900], bulan: [600, 1000, 900], vinyet: .34 }); if (fj > 0) { x.save(); x.globalCompositeOperation = 'soft-light'; x.fillStyle = grad(x, [0, 700, W, 1500], [0, `rgba(255,190,120,${.75 * fj})`], [.6, `rgba(255,150,110,${.25 * fj})`], [1, 'rgba(255,150,110,0)']); x.fillRect(0, 0, W, H); x.restore(); }
  });
  function dapur(x, t, o = {}) {       // dapur subuh dari dalam: pintu di tengah belakang
    x.fillStyle = grad(x, [0, 0, 0, 1240], [0, '#d9a26a'], [1, '#e9bd84']); x.fillRect(0, 0, W, 1240); x.save(); x.globalAlpha = .28; for (let j = 0; j < 9; j++) for (let i = 0; i < 10; i++) { x.strokeStyle = '#8a5230'; x.lineWidth = 4; x.strokeRect(i * 126 + (j % 2) * 63 - 60, 640 + j * 68, 126, 68); } x.restore();
    x.fillStyle = grad(x, [0, 1240, 0, 2040], [0, '#8a5a3e'], [1, '#c4885a']); x.fillRect(0, 1240, W, 800); for (let i = 0; i < 10; i++) { const q = -600 + i * 260; garis(x, 'rgba(60,30,22,.4)', 7, 600 + q * .55, 1240, q * 1.5 - 60, 2040); } for (const Y of [1300, 1390, 1520, 1710]) garis(x, 'rgba(60,30,22,.4)', 7, 0, Y, W, Y);
    const bk = o.buka || 0; isi(x, p => p.rect(390, 260, 420, 990), '#17303c', 0); if (bk > 0) { klip(x, p => p.rect(390, 260, 420, 990), () => { x.fillStyle = grad(x, [0, 260, 0, 1250], [0, '#7fb0c4'], [1, '#3d6f7d']); x.fillRect(390, 260, 420, 990); (o.isi || (() => 0))(x); }); }
    const lb = 420 * (1 - .82 * bk); isi(x, p => p.rect(390, 260, lb, 990), grad(x, [390, 0, 390 + lb, 0], [0, '#7d4a2e'], [1, '#a3663f']), 9); if (bk < .5) isi(x, p => p.arc(390 + lb - 44, 780, 20, 0, TAU), '#d9a23f', 6); x.strokeStyle = G; x.lineWidth = 34; x.strokeRect(382, 246, 436, 1006); x.strokeStyle = '#8f5836'; x.lineWidth = 20; x.strokeRect(382, 246, 436, 1006);
    isi(x, p => p.rect(-20, 330, 330, 26), '#8a5230', 8); for (const [X, c, h] of [[40, '#d5505a', 96], [130, '#4d8a87', 120], [222, '#e0a63c', 86]]) isi(x, p => p.roundRect(X, 330 - h, 74, h, 12), c, 7); isi(x, p => p.rect(890, 860, 330, 400), '#6d8f86', 9); isi(x, p => p.rect(880, 836, 350, 34), '#d8c9a8', 8); isi(x, p => { p.moveTo(930, 830); p.quadraticCurveTo(930, 700, 1040, 700); p.quadraticCurveTo(1150, 700, 1150, 830); }, '#8b97a0', 8); isi(x, p => p.arc(1040, 690, 16, 0, TAU), '#3a3034', 6);
  }
  adegan('r5_subuh', (el, t, s) => {   // Nenek membuka pintu dapur; tepung berserakan
    const x = ctx(el), lt = t - s.a, b = eo((lt - (s.buka5 || .8)) / .7); kamera(x, 1.02 + .03 * lt, 600, 960, () => { dapur(x, t, { buka: b, isi: () => { di(x, 610, 930, 0, .82, () => badanNenek(x, t)); nenek(x, t, s, 610, 700, .82, { eks: 'cemas', lihat: [0, .8 * b] }); } }); isi(x, p => { p.moveTo(250, 1500); p.bezierCurveTo(420, 1440, 760, 1440, 960, 1510); p.bezierCurveTo(1010, 1610, 800, 1720, 560, 1700); p.bezierCurveTo(330, 1690, 200, 1600, 250, 1500); }, 'rgba(255,250,238,.88)'); di(x, 930, 1470, 1.2, 1, () => { isi(x, p => p.roundRect(-80, -110, 160, 220, 22), '#e8d9b8', 8); isi(x, p => p.rect(-60, -40, 120, 70), '#c9574c', 5); }); x.save(); x.globalAlpha = .55; for (const [a, b2, c] of [[420, 1540, 300], [430, 1600, 260]]) for (let i = 0; i < 7; i++) garis(x, '#8a5a3e', 9, a + i * c / 7, b2, a + i * c / 7 + 22, b2 + 22); x.restore(); }); x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = pusar(x, [600, 760, 160, 1150], [0, 'rgba(255,236,214,.2)'], [1, 'rgba(104,122,168,.78)']); x.fillRect(0, 0, W, H); x.restore(); cahayaAkhir(x, t, { lampu: .75, pusat: [600, 700], vinyet: .3 });
  });
  adegan('r5_tepung', (el, t, s) => {  // tulisan jari di tepung + karet merah + bekas tangan kecil
    const x = ctx(el), lt = t - s.a, k2 = s.baris2 == null ? 1.6 : s.baris2; kamera(x, .98 + .075 * eio(lt / 7.5), 600, 900, () => { x.fillStyle = '#9a6544'; x.fillRect(0, 0, W, H); for (let i = 0; i < 7; i++) { garis(x, 'rgba(60,30,22,.5)', 8, i * 210 - 20, 0, i * 210 - 20, H); garis(x, 'rgba(60,30,22,.5)', 8, 0, i * 330, W, i * 330); }
      isi(x, p => { p.moveTo(70, 420); p.bezierCurveTo(300, 250, 860, 240, 1120, 430); p.bezierCurveTo(1200, 720, 1180, 1120, 1080, 1300); p.bezierCurveTo(840, 1430, 340, 1420, 120, 1290); p.bezierCurveTo(10, 1040, 0, 640, 70, 420); }, '#fff9ea', 0); const r = rnd(19); for (let i = 0; i < 90; i++) isi(x, p => p.arc(30 + r() * 1140, 250 + r() * 1230, 3 + 9 * r() * r(), 0, TAU), 'rgba(255,249,234,.9)');
      x.save(); x.textAlign = 'center'; x.lineJoin = 'round'; const tulis = (q, Y, u, w, a) => { x.globalAlpha = a; x.font = `800 ${u}px P, Poppins, sans-serif`; { const m = x.measureText(q).width + 7 * q.length; if (m > 850) { u *= 850 / m; x.font = `800 ${u}px P, Poppins, sans-serif`; } } [...q].reduce((X, c, i) => { const m = x.measureText(c).width; x.save(); x.translate(X + m / 2, Y + Math.sin(i * 2.3) * 9); x.rotate(Math.sin(i * 1.7) * .05); x.strokeStyle = 'rgba(120,80,56,.35)'; x.lineWidth = 16; x.strokeText(c, 3, 5); x.fillStyle = w; x.fillText(c, 0, 0); x.restore(); return X + m + 7; }, 600 - (x.measureText(q).width + 7 * (q.length - 1)) / 2); x.globalAlpha = 1; };
      tulis('YANG DI KAMAR', 650, 118, '#8a5638', 1); tulis('BUKAN RARA', 850, 170, '#7a1f22', 1); x.restore();
      for (const [X, Y, r2, sd] of [[300, 1130, -.3, -1], [520, 1190, .1, 1]]) di(x, X, Y, r2, 1, () => { x.scale(sd, 1); x.globalAlpha = .7; const w = '#c79f7c'; isi(x, p => p.roundRect(-46, -38, 92, 88, 34), w); x.strokeStyle = w; x.lineCap = 'round'; for (const [a, b, c, d, u] of [[-34, -34, -46, -96, 23], [-11, -40, -15, -116, 24], [13, -40, 16, -110, 24], [35, -32, 46, -86, 21], [-40, 16, -92, -16, 25]]) garis(x, w, u, a, b, c, d); x.globalAlpha = 1; }); isi(x, p => p.ellipse(860, 1130, 62, 40, .4, 0, TAU), null, 34, '#7d1722'); isi(x, p => p.ellipse(860, 1130, 62, 40, .4, 0, TAU), null, 21, '#e0404b');
      const y5 = 735 + 1500 * eio((lt - k2 + .3) / .75); if (y5 < H) { x.fillStyle = grad(x, [0, y5 - 40, 0, y5 + 40], [0, 'rgba(34,18,26,0)'], [1, 'rgba(34,18,26,.95)']); x.fillRect(-100, y5 - 40, W + 200, H + 200); } }); cahayaAkhir(x, t, { lampu: .85, pusat: [600, 700], vinyet: .4 });
  });
  adegan('r5_akhir', (el, t, s) => {   // Nenek membeku; "Rara" sudah di belakangnya, tersenyum
    const x = ctx(el), lt = t - s.a, k = eio(lt / 1.8), g = eio((lt - .5) / .6); kamera(x, 1.1 + .05 * lt, 640, 930, () => { x.fillStyle = grad(x, [0, 0, 0, H], [0, '#4d8f98'], [1, '#2a5a66']); x.fillRect(0, 0, W, H); isi(x, p => p.rect(560, 170, 560, 1900), '#173540', 0); x.strokeStyle = G; x.lineWidth = 40; x.strokeRect(550, 160, 580, 2000); x.strokeStyle = '#8f5836'; x.lineWidth = 24; x.strokeRect(550, 160, 580, 2000);
      di(x, 846, 1030 + 6 * k, 0, .92 + .1 * k, () => badanRara(x, t, { kaki: 1 })); rara(x, t, s, 846, 800 - 14 * k, .95 + .11 * k, { eks: 'manis', lihat: [-.25, .05], miring: -.13, plester: -1, tahan: 1 });
      di(x, 330, 1330, 0, 1.34, () => badanNenek(x, t)); nenek(x, t, s, 330, 960, 1.3, { eks: 'takut', lihat: [.95 * g, -.15 * g], miring: -.05, tahan: 1 }); }); cahayaAkhir(x, t, { lampu: .7, pusat: [820, 760], vinyet: .4 });
  });

  // ================= K07 · CERMIN DITUTUP KAIN =================
  const CM = { x: 250, y: 250, w: 620, h: 1010 };
  const bingkaiC = p => { p.moveTo(CM.x, CM.y + CM.h); p.lineTo(CM.x, CM.y + 200); p.bezierCurveTo(CM.x, CM.y + 40, CM.x + 150, CM.y, CM.x + CM.w / 2, CM.y); p.bezierCurveTo(CM.x + CM.w - 150, CM.y, CM.x + CM.w, CM.y + 40, CM.x + CM.w, CM.y + 200); p.lineTo(CM.x + CM.w, CM.y + CM.h); p.closePath(); };
  let _kb = null;
  function kakekBayang(x, t, X, Y, k, a, gerak = 1) {   // bayangan Kakek berpeci menyisir di balik kain: SATU siluet utuh (kanvas sendiri), lengan bersiku
    if (!_kb) { _kb = document.createElement('canvas'); _kb.width = 1200; _kb.height = 1500; } const q = _kb.getContext('2d'); q.clearRect(0, 0, 1200, 1500); q.lineJoin = q.lineCap = 'round'; const w = '#3a1d22', m = Math.sin(t * 2.2 * gerak), n = Math.cos(t * 2.2 * gerak);
    di(q, X, Y, sm(t, .7) * .015, k, () => { isi(q, p => { p.moveTo(-262, 620); p.bezierCurveTo(-256, 330, -170, 262, -58, 226); p.lineTo(-52, 140); p.lineTo(52, 140); p.lineTo(58, 226); p.bezierCurveTo(170, 262, 256, 330, 262, 620); }, w); isi(q, p => { p.moveTo(-112, 0); p.bezierCurveTo(-118, 110, -66, 184, 0, 186); p.bezierCurveTo(66, 184, 118, 110, 112, 0); p.closePath(); }, w); isi(q, p => { p.moveTo(-122, 14); p.lineTo(-108, -146); p.quadraticCurveTo(0, -166, 108, -146); p.lineTo(122, 14); }, w); for (const d of [-1, 1]) isi(q, p => p.ellipse(d * 116, 52, 22, 36, 0, 0, TAU), w);
      const hx = 176 + 14 * n, hy = 26 + 62 * m, sx = 352 + 8 * n, sy = 268 + 26 * m; for (const [A, B, C, D2, l1, l2] of [[196, 330, sx, sy, 84, 58], [sx, sy, hx, hy, 58, 42]]) { const g = Math.atan2(D2 - B, C - A) + Math.PI / 2, c = Math.cos(g), u = Math.sin(g); isi(q, p => { p.moveTo(A + c * l1 / 2, B + u * l1 / 2); p.lineTo(C + c * l2 / 2, D2 + u * l2 / 2); p.lineTo(C - c * l2 / 2, D2 - u * l2 / 2); p.lineTo(A - c * l1 / 2, B - u * l1 / 2); }, w); } isi(q, p => p.arc(sx, sy, 31, 0, TAU), w); isi(q, p => p.arc(196, 330, 42, 0, TAU), w); isi(q, p => p.ellipse(hx - 4, hy - 8, 40, 36, .4, 0, TAU), w);
      di(q, hx - 40, hy - 26, -.42, 1, () => { isi(q, p => p.roundRect(-92, -15, 128, 22, 8), w); for (let i = 0; i < 10; i++) isi(q, p => p.rect(-88 + i * 12, 2, 5, 32), w); }); });
    x.save(); x.globalAlpha = a; x.drawImage(_kb, 0, 0); x.restore();
  }
  function kain7r(x, t, o = {}) {      // kain putih kekuningan menutup cermin; buka 0..1 = tersibak ke kanan
    const b = o.buka || 0, X0 = CM.x - 26 + (CM.w + 10) * .74 * b, X1 = CM.x + CM.w + 26, K = p => { p.moveTo(X0 + 30 * b, CM.y - 26); p.bezierCurveTo(X0 + 170, CM.y - 74, X1 - 170, CM.y - 74, X1, CM.y + 34); for (let i = 0; i <= 6; i++) { const q = i / 6; p.lineTo(X1 + Math.sin(t * .9 + q * 3) * 5 + 8 * q, CM.y + 34 + q * (CM.h + 10)); } for (let i = 0; i <= 8; i++) { const q = i / 8, X = X1 + 8 - (X1 - X0) * q; p.quadraticCurveTo(X + (X1 - X0) / 16, CM.y + CM.h + 74 + Math.sin(i * 2 + t) * 7, X, CM.y + CM.h + 44); } p.closePath(); };
    isi(x, K, grad(x, [X0, 0, X1, 0], [0, '#f4e8cf'], [.5, '#fff6e2'], [1, '#d9c7a4']), 9); klip(x, K, () => { if (o.cahaya) { x.fillStyle = pusar(x, [560, 760, 40, 520], [0, `rgba(255,196,104,${.62 * o.cahaya})`], [1, 'rgba(255,196,104,0)']); x.fillRect(0, 0, W, H); } if (o.isi) o.isi(x); x.globalAlpha = .32; for (let i = 0; i < 9; i++) { const X = X0 + (X1 - X0) * (i + .5) / 9; garis(x, i % 2 ? '#a88c62' : '#fffaf0', i % 2 ? 16 : 12, X, CM.y - 40, X + 26 * Math.sin(i + t * .5), CM.y + 520, X - 10, CM.y + CM.h + 60); } x.globalAlpha = 1; });
  }
  function kamar7r(x, t, o = {}) { dinding(x, t); for (const [X, w] of [[1010, 150]]) foto(x, X, 420, w, 185, .02, () => fotoKakek(x)); isi(x, p => p.rect(-20, 1500, W + 40, 600), grad(x, [0, 1500, 0, 2040], [0, '#7a4a32'], [1, '#a66d46'])); x.fillStyle = grad(x, [0, 1300, 0, 1500], [0, '#5a3322'], [1, '#7a4a32']); x.fillRect(0, 1296, W, 210); garis(x, G, 9, 0, 1300, W, 1300);
    isi(x, p => { p.moveTo(CM.x + 40, 1330); p.lineTo(CM.x - 20, 1470); p.lineTo(CM.x + 50, 1470); p.lineTo(CM.x + 120, 1330); }, '#6d3d25', 8); isi(x, p => { p.moveTo(CM.x + CM.w - 40, 1330); p.lineTo(CM.x + CM.w + 20, 1470); p.lineTo(CM.x + CM.w - 50, 1470); p.lineTo(CM.x + CM.w - 120, 1330); }, '#6d3d25', 8);
    isi(x, bingkaiC, null, 74); isi(x, bingkaiC, null, 58, '#a8683a'); isi(x, bingkaiC, null, 16, '#d9a05a'); isi(x, bingkaiC, '#20323e'); if (o.dalam) klip(x, bingkaiC, () => o.dalam(x)); isi(x, bingkaiC, null, 8); }
  adegan('r7_kain', (el, t, s) => {    // HOOK: di balik kain cermin ada bayangan Kakek menyisir; Rara menaruh telunjuk di bibir
    const x = ctx(el), lt = t - s.a; kamera(x, 1.02 + .025 * lt, 600, 960, () => { kamar7r(x, t); kain7r(x, t, { cahaya: 1, isi: () => kakekBayang(x, t, 520, 640, 1.08, .62) }); di(x, 860, 1400, 0, 1.18, () => badanRara(x, t)); rara(x, t, s, 860, 1120, 1.12, { eks: 'bisik', lihat: [-.1, 0], miring: -.05 }); lengan(x, [742, 1500, 640, 1470, 590, 1360], 84, '#f4bf45'); di(x, 566, 1290, -.42 + .05 * Math.sin(lt * 4), .8, () => tangan(x, t, { K: KULIT.rara, kuku: PINK, sisi: 1, tekuk: [.6, -.2, .95, 1, 1], jempol: .7 })); }); cahayaAkhir(x, t, { lampu: 1, pusat: [540, 760], vinyet: .4 });
  });
  adegan('r7_diam', (el, t, s) => {    // Nenek (berduka) terdiam
    const x = ctx(el), lt = t - s.a; kamera(x, 1.56 + .03 * lt, 400, 800, () => { dinding(x, t); jendela(x, t, 60, 250, 260, 380); di(x, 400, 1090, 0, 1.1, () => badanNenek(x, t, { duka: 1 })); nenek(x, t, s, 400, 800, 1.1, { eks: s.gemetar ? 'cemas' : 'sedih', lihat: [.7, .1], miring: .05 + (s.gemetar ? Math.sin(t * 13) * .008 : 0), air: 1 }); }); cahayaAkhir(x, t, { lampu: .85, pusat: [1000, 760], vinyet: .4 });
  });
  adegan('r7_foto', (el, t, s) => {    // foto Kakek berkalung melati, dua lilin
    const x = ctx(el), lt = t - s.a; kamera(x, 1.05 + .05 * lt, 600, 860, () => { dinding(x, t); isi(x, p => p.rect(-20, 1290, W + 40, 800), grad(x, [0, 1290, 0, 1700], [0, '#a8683e'], [1, '#5f3421']), 10); di(x, 600, 830, 0, 1, () => { isi(x, p => p.rect(-270, -350, 540, 700), '#7b4a2a', 11); isi(x, p => p.rect(-226, -306, 452, 612), grad(x, [0, -300, 0, 300], [0, '#f0dfba'], [1, '#d8bf90']), 7); klip(x, p => p.rect(-226, -306, 452, 612), () => { x.scale(3.1, 3.1); fotoKakek(x); }); });
      for (let i = 0; i < 25; i++) { const q = i / 24, X = 330 + 540 * q, Y = 520 + 420 * Math.sin(q * Math.PI) + sm(t + i, .6) * 2; for (let k = 0; k < 5; k++) isi(x, p => p.ellipse(X + Math.cos(k * 1.256) * 13, Y + Math.sin(k * 1.256) * 13, 11, 8, k * 1.256, 0, TAU), '#fffdf2', 3, '#b9ab8c'); isi(x, p => p.arc(X, Y, 6, 0, TAU), '#f4d06a'); }
      for (const X of [190, 1010]) { isi(x, p => p.rect(X - 26, 1090, 52, 200), '#f6ecd2', 8); const f = N.kedip(t, X); N.cahaya(x, X, 1040, 250, '255,200,110', .85 * f); isi(x, p => { p.moveTo(X, 970 - 8 * f); p.bezierCurveTo(X + 30, 1026, X + 22, 1080, X, 1086); p.bezierCurveTo(X - 22, 1080, X - 30, 1026, X + sm(t + X, 6) * 5, 970 - 8 * f); }, '#ffd36a', 5, '#c8641e'); } }); cahayaAkhir(x, t, { lampu: 1, pusat: [600, 900], vinyet: .45 });
  });
  adegan('r7_bahu', (el, t, s) => {    // Rara mengangkat bahu, dua telapak terbuka, santai
    const x = ctx(el), lt = t - s.a, b = eo(lt / .4) * (1 - eio((lt - (s.turun || 1.25)) / .5)), n = .06 * Math.sin(lt * 5) * b; kamera(x, 1.3 + .035 * lt, 780, 930, () => { dinding(x, t); isi(x, p => p.rect(960, 1010, 280, 300), '#8a5230', 9); lampu(x, t, 1070, 1010, 1); foto(x, 400, 430, 190, 235, -.02, () => fotoKakek(x)); di(x, 780, 1118 - 26 * b, 0, 1.08, () => badanRara(x, t)); rara(x, t, s, 780, 862 + 6 * b, 1.12, { eks: 'heran', lihat: [-.5 + .5 * eio((lt - 1.2) / .4), -.1], miring: .1 * b, e: { senyum: .25 } });
      for (const d of [-1, 1]) { const Y = 1640 - 350 * b, X = 780 + d * (176 + 70 * b); lengan(x, [780 + d * 108, 1190 - 20 * b, 780 + d * (188 + 22 * b), 1420 - 40 * b, X, Y], 78, '#f4bf45'); di(x, X + d * 8, Y - 30 * b, d * (.75 * b + n), .6, () => tangan(x, t, { K: KULIT.rara, kuku: PINK, sisi: -d, buka: .3 * b, tekuk: .1 })); } seprai(x, t, 1500); }); cahayaAkhir(x, t, { lampu: 1, pusat: [1100, 760], vinyet: .32 });
  });
  adegan('r7_malam', (el, t, s) => {   // malam: bayangan menyisir di balik kain; Nenek mendengar dari depan
    const x = ctx(el), lt = t - s.a; kamera(x, 1.04 + .03 * lt, 620, 960, () => { kamar7r(x, t); kain7r(x, t, { cahaya: .7, isi: () => kakekBayang(x, t, 560, 640, 1.08, .6, .8) }); di(x, 330, 1500, 0, 1.2, () => badanNenek(x, t, { duka: 1 })); nenek(x, t, s, 330, 1190, 1.14, { eks: 'cemas', lihat: [.8, -.6], miring: .1 }); }); cahayaAkhir(x, t, { lampu: .22, bulan: [420, 760, 1000], pusat: [560, 760], vinyet: .35 });
  });
  adegan('r7_sisir', (el, t, s) => { const x = ctx(el), lt = t - s.a; kamera(x, 1.95 + .06 * lt, 640, 700, () => { kamar7r(x, t); kain7r(x, t, { cahaya: .8, isi: () => kakekBayang(x, t, 560, 640, 1.08, .66, .8) }); }); cahayaAkhir(x, t, { lampu: s.lampu == null ? .3 : s.lampu, bulan: [500, 760, 1000], pusat: [600, 900], vinyet: .4 }); });
  const ruangPantul = (x, t) => { x.fillStyle = grad(x, [0, CM.y, 0, CM.y + CM.h], [0, '#3f7f7c'], [1, '#2a5a5e']); x.fillRect(CM.x, CM.y, CM.w, CM.h); isi(x, p => p.rect(CM.x + 60, CM.y + 150, 190, 250), '#1c3a62', 9); garis(x, '#8a5230', 14, CM.x + 155, CM.y + 150, CM.x + 155, CM.y + 400); isi(x, p => p.rect(CM.x, CM.y + 740, CM.w, 300), '#5a3322', 8); };
  adegan('r7_buka', (el, t, s) => {    // tangan Nenek menyibak kain: kosong
    const x = ctx(el), lt = t - s.a, b = .12 + .7 * eio((lt - (s.sibak || .5)) / 1.1); kamera(x, 1.25 + .03 * lt, 560, 860, () => { kamar7r(x, t, { dalam: () => ruangPantul(x, t) }); kain7r(x, t, { buka: b, cahaya: .12 }); const hx = CM.x + (CM.w + 10) * .74 * b + 14; lengan(x, [120, 1700, 160, 1240, hx - 60, 960], 108, '#4b445e'); di(x, hx - 6, 880, .5, 1.02, () => tangan(x, t, { K: KULIT.nenek, sisi: 1, keriput: 1, kuku: '#f0c9a8', tekuk: [.3, .5, .55, .6, .6] })); }); cahayaAkhir(x, t, { lampu: .3, bulan: [500, 760, 1000], pusat: [560, 860], vinyet: .35 });
  });
  function nenekBelakang(x, t, X, Y, k) { di(x, X, Y, sm(t, .8) * .01, k, () => { isi(x, p => { p.moveTo(-330, 620); p.bezierCurveTo(-310, 380, -210, 290, -76, 262); p.lineTo(76, 262); p.bezierCurveTo(210, 290, 310, 380, 330, 620); }, grad(x, [0, 260, 0, 620], [0, '#57506b'], [1, '#2c273e']), 10); isi(x, p => p.rect(-52, 180, 104, 110), KULIT.nenek[2], 8); isi(x, p => p.ellipse(0, 40, 196, 214, 0, 0, TAU), grad(x, [0, -170, 0, 250], [0, '#d9d1cc'], [1, '#8f8587']), 10); for (let i = 0; i < 9; i++) garis(x, '#8f8587', 6, -170 + i * 42, 150 - Math.abs(i - 4) * 14, -100 + i * 26, 20, -20 + i * 5, -40); isi(x, p => p.ellipse(0, -60, 108, 92, 0, 0, TAU), pusar(x, [-24, -90, 10, 124], [0, '#f1ece6'], [1, '#a49a9b']), 9); for (const q of [-50, 0, 50]) garis(x, '#8f8587', 6, q - 26, -120, q + 26, -60, q - 18, -2); garis(x, '#7a4a26', 13, 84, -150, -40, 20); isi(x, p => p.arc(90, -158, 15, 0, TAU), '#d79a3b', 6); }); }
  R.nenekBelakang = nenekBelakang;
  function pantulPengantin(x, t, s, o = {}) { ruangPantul(x, t); if (o.kakek) { x.save(); x.globalAlpha = o.kakek; di(x, 742, 690, .04, 1.22, () => { isi(x, p => { p.moveTo(-190, 420); p.bezierCurveTo(-180, 170, -110, 120, -40, 104); p.lineTo(40, 104); p.bezierCurveTo(110, 120, 180, 170, 190, 420); }, '#20202c', 8); isi(x, p => { p.moveTo(-26, 108); p.lineTo(0, 150); p.lineTo(26, 108); }, '#efe9dc', 6); for (const a of [-1, 1]) isi(x, p => p.ellipse(a * 98, 10, 17, 28, 0, 0, TAU), '#b8a08a', 7);
      isi(x, p => p.ellipse(0, 0, 96, 112, 0, 0, TAU), grad(x, [0, -110, 0, 112], [0, '#d8c3ab'], [1, '#b8a08a']), 8); isi(x, p => { p.moveTo(-100, -34); p.lineTo(-88, -140); p.lineTo(88, -140); p.lineTo(100, -34); p.quadraticCurveTo(0, -56, -100, -34); }, '#26222e', 8);
      for (const a of [-1, 1]) { garis(x, '#4a3430', 7, a * 38 - 20, 8, a * 38, -10, a * 38 + 20, 8); garis(x, '#cfc6bd', 9, a * 38 - 22, -22, a * 38, -32, a * 38 + 22, -22); garis(x, '#a48a74', 5, a * 66, 14, a * 78, 18, a * 86, 14); } garis(x, '#a48a74', 6, -12, 24, 0, 32, 12, 24); garis(x, '#e9e3da', 17, -36, 52, 0, 38, 36, 52); garis(x, '#8a4a44', 6, -26, 68, 0, 84, 26, 68); }); x.restore(); }
    const nx = 540 - 96 * (o.kakek ? 1 : 0); di(x, nx, 1080, 0, 1.02, () => badanNenek(x, t, { pengantin: 1 })); nenek(x, t, s, nx, 800, 1, { eks: o.kakek ? 'senyum' : 'tenang', lihat: [0, 0], melati: 1, tahan: 1, v: 0 }); 
    if (o.kakek) { x.save(); x.globalAlpha = o.kakek; di(x, 722, 1150, -1.12, .62, () => tangan(x, t, { K: ['#d8c3ab', '#bfa891', '#9c8470'], sisi: 1, kuku: '#c9d6d2', keriput: 1, tekuk: .12 })); x.restore(); } x.fillStyle = grad(x, [CM.x, CM.y, CM.x + CM.w, CM.y + CM.h], [0, 'rgba(255,255,255,.16)'], [.3, 'rgba(255,255,255,.02)'], [.5, 'rgba(255,255,255,.1)'], [.6, 'rgba(255,255,255,0)']); x.fillRect(CM.x, CM.y, CM.w, CM.h); }
  adegan('r7_pantul', (el, t, s) => {  // pantulannya memakai kebaya pengantin
    const x = ctx(el), lt = t - s.a, z = s.dekat ? 1.42 : 1.12; kamera(x, z + .035 * lt, 560, s.dekat ? 850 : 900, () => { kamar7r(x, t, { dalam: () => pantulPengantin(x, t, s) }); if (!s.dekat) nenekBelakang(x, t, 300, 1330, 1); }); cahayaAkhir(x, t, { lampu: .42, bulan: [540, 760, 900], pusat: [560, 860], vinyet: .35 });
  });
  adegan('r7_rapi', (el, t, s) => {    // Rara di ambang pintu, tersenyum
    const x = ctx(el), lt = t - s.a; kamera(x, 1.3 + .04 * lt, 600, 900, () => { x.fillStyle = '#2a5a62'; x.fillRect(0, 0, W, H); isi(x, p => p.rect(210, 150, 780, 1900), grad(x, [0, 150, 0, 1900], [0, '#3a6676'], [.6, '#24475a'], [1, '#1a3342']), 0); jendela(x, t, 300, 330, 190, 250); x.strokeStyle = G; x.lineWidth = 34; x.strokeRect(205, 140, 790, 2000); x.strokeStyle = '#8f5836'; x.lineWidth = 20; x.strokeRect(205, 140, 790, 2000); di(x, 600, 1150, 0, 1.18, () => badanRara(x, t, { kaki: 1 })); rara(x, t, s, 600, 880, 1.2, { eks: 'senyum', lihat: [-.3, 0], miring: .07 }); }); cahayaAkhir(x, t, { lampu: .75, pusat: [600, 900], vinyet: .42 });
  });
  adegan('r7_akhir', (el, t, s) => {   // Kakek muncul di belakang pantulan Nenek; tangannya di bahu
    const x = ctx(el), lt = t - s.a, k = eio((lt - .15) / 1.1); kamera(x, 1.34 + .06 * lt, 575, 860, () => { kamar7r(x, t, { dalam: () => pantulPengantin(x, t, s, { kakek: .02 + .98 * k }) }); }); cahayaAkhir(x, t, { lampu: .45, bulan: [540, 760, 900], pusat: [560, 860], vinyet: .35 });
  });
})();
