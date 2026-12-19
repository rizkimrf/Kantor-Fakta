/* NOIR SILUET UPGRADE (Kiki & Ken, 19 Des 2026 — Keputusan Bos 19 Des, skill kentongan-inti §FORMAT 19 DES)
   Adegan kasus digambar di <canvas> per frame: siluet, mata pantul, satu sumber cahaya hangat (dingin saat gaib datang),
   kabut berlapis yang bergerak, partikel debu, butir film, vinyet berat, hujan jatuh lurus ke bawah,
   makhluk proporsi salah & tidak pernah utuh, TANPA wajah kartun.
   Pemakaian: nama adegan di linimasa = kunci NOIR (mis. "kasus01_dermaga"). Mesin (cetakan.html) memanggil
   NOIR[nama](el, t, s, u) dan tidak memberi filter/tirai dingin noir lama pada adegan ini (sudah di-grade sendiri).
   Menambah kasus baru: tulis painter baru di bawah memakai alat N.* (langit, air, kabut, hujan, mata, sosok, ...). */
(function () {
  const W = 1200, H = 2040;               // .cam = layar + 60 px tiap sisi
  const N = {};
  // ---------- acak berbenih ----------
  function rnd(seed) { let s = seed % 2147483647; if (s <= 0) s += 2147483646; return () => (s = s * 16807 % 2147483647) / 2147483647; }
  N.rnd = rnd;
  const cl = x => Math.max(0, Math.min(1, x)), eo = x => 1 - Math.pow(1 - cl(x), 3), eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  const sm = (t, f) => Math.sin(t * f) * .6 + Math.sin(t * f * 1.7 + 1.3) * .4;
  N.cl = cl; N.eo = eo; N.eio = eio; N.sm = sm;
  // ---------- tekstur sekali buat ----------
  function kanvas(w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
  // kabut: gumpalan lembut acak, bisa disambung mendatar (tile 1200 lebar)
  function buatKabut(seed, n, rmin, rmax, w, h) {
    const c = kanvas(w, h), x = c.getContext('2d'), r = rnd(seed);
    for (let i = 0; i < n; i++) {
      const px = r() * w, py = h * (.2 + .6 * r()), rr = rmin + (rmax - rmin) * r(), a = .05 + .09 * r();
      for (const dx of [-w, 0, w]) {
        const g = x.createRadialGradient(px + dx, py, 0, px + dx, py, rr);
        g.addColorStop(0, `rgba(255,255,255,${a})`); g.addColorStop(1, 'rgba(255,255,255,0)');
        x.fillStyle = g; x.beginPath(); x.ellipse(px + dx, py, rr, rr * .45, 0, 0, 7); x.fill();
      }
    }
    return c;
  }
  const KABUT = [buatKabut(11, 70, 120, 320, 1200, 700), buatKabut(23, 50, 200, 460, 1200, 700), buatKabut(37, 90, 60, 180, 1200, 700)];
  const BUTIR = (() => { const c = kanvas(400, 400), x = c.getContext('2d'), im = x.createImageData(400, 400), r = rnd(97);
    for (let i = 0; i < im.data.length; i += 4) { const v = r() * 255; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; }
    x.putImageData(im, 0, 0); return c; })();
  const HUJAN = (() => { const r = rnd(5), a = []; for (let i = 0; i < 170; i++) a.push([r() * W, r() * H, 40 + r() * 70, .5 + r() * .5, 1 + r() * 1.6]); return a; })();
  const DEBU = (() => { const r = rnd(8), a = []; for (let i = 0; i < 70; i++) a.push([r() * W, r() * H, 1 + r() * 2.6, r() * 6, .3 + r() * .7]); return a; })();

  // ---------- alat gambar ----------
  N.langit = (x, atas, bawah, y0 = 0, y1 = H) => { const g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, atas); g.addColorStop(1, bawah); x.fillStyle = g; x.fillRect(0, y0, W, y1 - y0); };
  N.kabut = (x, t, y, h, alpha, warna = '160,200,205', laju = 18, lapis = [0, 1, 2]) => {
    x.save(); for (const i of lapis) {
      const k = KABUT[i], v = laju * (1 + i * .55) * (i % 2 ? -1 : 1), off = ((t * v) % 1200 + 1200) % 1200;
      x.globalAlpha = alpha * (i == 1 ? .8 : 1); x.globalCompositeOperation = 'screen';
      // warnai: gambar tekstur putih lalu kalikan dengan warna lewat filter sederhana (pakai shadow-free tint)
      x.filter = `opacity(1)`; x.drawImage(k, -off, y + Math.sin(t * .3 + i) * 12, 1200, h); x.drawImage(k, 1200 - off, y + Math.sin(t * .3 + i) * 12, 1200, h);
    } x.restore();
    // tint warna kabut
    x.save(); x.globalCompositeOperation = 'multiply'; x.fillStyle = `rgb(${warna})`; x.globalAlpha = .0; x.fillRect(0, y, W, h); x.restore();
  };
  N.hujan = (x, t, alpha = .22, laju = 1500) => {
    x.save(); x.strokeStyle = 'rgba(190,220,228,1)'; x.lineCap = 'round';
    for (const [hx, hy, len, a, lw] of HUJAN) {
      const yy = ((hy + t * laju * (.8 + a * .4)) % (H + 200)) - 100;
      x.globalAlpha = alpha * a; x.lineWidth = lw; x.beginPath(); x.moveTo(hx, yy); x.lineTo(hx, yy + len); x.stroke();   // jatuh lurus ke bawah
    } x.restore();
  };
  N.debu = (x, t, alpha = .5, warna = '255,214,160', turun = 14) => {
    x.save(); for (const [dx, dy, r, f, a] of DEBU) {
      const yy = ((dy + t * turun * a) % H), xx = dx + Math.sin(t * .5 + f) * 18;
      x.globalAlpha = alpha * a * (.5 + .5 * Math.sin(t * 1.3 + f)); x.fillStyle = `rgb(${warna})`; x.beginPath(); x.arc(xx, yy, r, 0, 7); x.fill();
    } x.restore();
  };
  N.butir = (x, t, alpha = .09) => { x.save(); x.globalAlpha = alpha; x.globalCompositeOperation = 'overlay';
    const ox = Math.floor((t * 30 * 137) % 400), oy = Math.floor((t * 30 * 251) % 400);
    for (let i = -1; i < 4; i++) for (let j = -1; j < 7; j++) x.drawImage(BUTIR, i * 400 - ox, j * 400 - oy); x.restore(); };
  N.vinyet = (x, kuat = .85, cx = W / 2, cy = H * .4) => { const g = x.createRadialGradient(cx, cy, H * .18, cx, cy, H * .72);
    g.addColorStop(0, 'rgba(2,5,7,0)'); g.addColorStop(1, `rgba(2,5,7,${kuat})`); x.fillStyle = g; x.fillRect(0, 0, W, H); };
  N.cahaya = (x, cx, cy, r, rgb, a) => { x.save(); x.globalCompositeOperation = 'screen'; const g = x.createRadialGradient(cx, cy, 0, cx, cy, r);
    g.addColorStop(0, `rgba(${rgb},${a})`); g.addColorStop(.35, `rgba(${rgb},${a * .35})`); g.addColorStop(1, `rgba(${rgb},0)`); x.fillStyle = g; x.fillRect(cx - r, cy - r, r * 2, r * 2); x.restore(); };
  N.kedip = (t, seed = 0) => .86 + .08 * Math.sin(t * 9.1 + seed) + .06 * Math.sin(t * 23.7 + seed * 2);   // kedip pelita (bukan glitch)
  // mata pantul: dua titik pucat kehijauan bercahaya
  N.mata = (x, cx, cy, jarak, r, buka = 1, miring = 0, rgb = '214,236,200') => {
    if (buka <= .01) return; x.save(); x.translate(cx, cy); x.rotate(miring);
    for (const s of [-1, 1]) {
      N.cahaya(x, s * jarak / 2, 0, r * 7, rgb, .32 * buka);
      x.fillStyle = `rgba(${rgb},${.95 * buka})`; x.beginPath(); x.ellipse(s * jarak / 2, 0, r, r * .55 * buka + .5, s * .12, 0, 7); x.fill();
      x.fillStyle = `rgba(10,14,10,${.9 * buka})`; x.beginPath(); x.ellipse(s * jarak / 2, 0, r * .18, r * .5 * buka, 0, 0, 7); x.fill();   // pupil celah
    } x.restore();
  };
  // makhluk: terlalu tinggi, kurus, lengan sampai lutut, kepala miring; hanya siluet (+ tepi cahaya tipis)
  N.makhluk = (x, kx, ky, tinggi, miring, t, opsi = {}) => {
    const s = tinggi / 1000; x.save(); x.translate(kx, ky); x.scale(s, s);
    x.fillStyle = opsi.warna || '#020405';
    const lng = Math.sin(t * .7) * 6;
    x.beginPath();
    // kaki panjang
    x.moveTo(-34, 0); x.lineTo(-22, -430); x.lineTo(22, -430); x.lineTo(36, 0); x.lineTo(18, 0); x.lineTo(4, -380); x.lineTo(-10, 0); x.closePath(); x.fill();
    // badan sempit memanjang
    x.beginPath(); x.moveTo(-40, -420); x.bezierCurveTo(-58, -560, -52, -720, -30, -800); x.lineTo(30, -800); x.bezierCurveTo(54, -720, 58, -560, 40, -420); x.closePath(); x.fill();
    // lengan sangat panjang, jari panjang menjuntai
    for (const k of [-1, 1]) {
      x.beginPath(); x.moveTo(k * 30, -790); x.quadraticCurveTo(k * 92, -600 + lng, k * 84, -290 + lng * k); x.lineTo(k * 70, -290 + lng * k); x.quadraticCurveTo(k * 70, -600, k * 18, -770); x.closePath(); x.fill();
      x.lineWidth = 6; x.strokeStyle = x.fillStyle; x.lineCap = 'round';
      for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(k * (72 + j * 4), -292 + lng * k); x.quadraticCurveTo(k * (76 + j * 7), -230 + lng * k, k * (68 + j * 9), -170 + j * 8 + lng * k); x.stroke(); }
    }
    // leher panjang + kepala miring
    x.save(); x.translate(0, -800); x.rotate(miring);
    x.beginPath(); x.moveTo(-12, 0); x.lineTo(-10, -120); x.lineTo(10, -120); x.lineTo(12, 0); x.fill();
    x.beginPath(); x.ellipse(0, -175, 44, 64, 0, 0, 7); x.fill();
    // rambut panjang tipis menjuntai
    x.globalAlpha = .9; x.lineWidth = 3; x.strokeStyle = x.fillStyle;
    for (let j = 0; j < 9; j++) { const hx = -40 + j * 10; x.beginPath(); x.moveTo(hx, -200); x.quadraticCurveTo(hx + Math.sin(t * .9 + j) * 8, -80, hx + Math.sin(t * .6 + j) * 14, 40 + (j % 3) * 30); x.stroke(); }
    x.globalAlpha = 1;
    if (opsi.mata !== false) N.mata(x, 0, -180, opsi.mataJarak || 36, opsi.mataR || 6.5, opsi.buka == null ? 1 : opsi.buka, 0);
    x.restore();
    if (opsi.tepi) { x.globalCompositeOperation = 'source-atop'; x.fillStyle = `rgba(${opsi.tepi},.18)`; x.fillRect(-120, -1100, 60, 1100); }
    x.restore();
  };
  // gadis berkerudung (siluet, dari belakang/samping), tanpa wajah
  N.gadis = (x, cx, cy, s, opsi = {}) => {
    x.save(); x.translate(cx, cy); x.scale(s, s); x.fillStyle = opsi.warna || '#030607';
    x.beginPath(); x.moveTo(-150, 0); x.bezierCurveTo(-150, -150, -120, -230, -70, -260); x.bezierCurveTo(-110, -330, -100, -450, 0, -470);
    x.bezierCurveTo(100, -450, 110, -330, 70, -260); x.bezierCurveTo(120, -230, 150, -150, 150, 0); x.closePath(); x.fill();
    if (opsi.tepi) { x.strokeStyle = `rgba(${opsi.tepi},.55)`; x.lineWidth = 5; x.beginPath(); x.moveTo(opsi.sisi * 4 || 4, -468);
      x.bezierCurveTo(opsi.sisi * 100 || 100, -450, opsi.sisi * 110 || 110, -330, opsi.sisi * 70 || 70, -260); x.stroke(); }
    x.restore();
  };
  // anak kecil (siluet) — dipakai untuk Udin asli & untuk "Udin" palsu
  N.anak = (x, cx, cy, s, opsi = {}) => {
    x.save(); x.translate(cx, cy); x.scale(s, s); x.fillStyle = opsi.warna || '#030607';
    x.beginPath(); x.moveTo(-95, 0); x.bezierCurveTo(-100, -110, -80, -170, -40, -185); x.lineTo(40, -185); x.bezierCurveTo(80, -170, 100, -110, 95, 0); x.closePath(); x.fill();
    x.beginPath(); x.ellipse(0, -238, 54, 60, 0, 0, 7); x.fill();
    if (opsi.tepi) { x.strokeStyle = `rgba(${opsi.tepi},.5)`; x.lineWidth = 4; x.beginPath(); x.ellipse(0, -238, 54, 60, 0, -1.5, .2); x.stroke(); }
    x.restore();
  };
  // rumah lanting (rumah apung): siluet + jendela hangat
  N.lanting = (x, lx, ly, s, terang, t) => {
    x.save(); x.translate(lx, ly); x.scale(s, s);
    // rakit kayu
    x.fillStyle = '#05090a'; x.fillRect(-40, 0, 680, 46);
    // dinding papan
    x.fillStyle = '#0a1416'; x.fillRect(0, -300, 600, 300);
    x.strokeStyle = 'rgba(0,0,0,.6)'; x.lineWidth = 3; for (let i = 1; i < 12; i++) { x.beginPath(); x.moveTo(i * 50, -300); x.lineTo(i * 50, 0); x.stroke(); }
    // atap seng pelana
    x.fillStyle = '#060c0d'; x.beginPath(); x.moveTo(-50, -290); x.lineTo(300, -470); x.lineTo(650, -290); x.closePath(); x.fill();
    // jendela/warung terbuka hangat
    if (terang > 0) {
      const g = x.createLinearGradient(0, -250, 0, -60); g.addColorStop(0, `rgba(255,170,80,${.95 * terang})`); g.addColorStop(1, `rgba(150,70,20,${.9 * terang})`);
      x.fillStyle = g; x.fillRect(150, -250, 300, 190);
    } else { x.fillStyle = '#081012'; x.fillRect(150, -250, 300, 190); }
    x.restore();
  };
  N.pantulan = (x, cx, y0, lebar, panjang, rgb, a, t) => {   // pantulan cahaya bergoyang di air
    x.save(); x.globalCompositeOperation = 'screen';
    for (let i = 0; i < 26; i++) { const yy = y0 + i * panjang / 26, w = lebar * (1 - i / 30) * (.7 + .3 * Math.sin(t * 2 + i * 1.7));
      x.fillStyle = `rgba(${rgb},${a * (1 - i / 26)})`; x.fillRect(cx - w / 2 + Math.sin(t * 1.6 + i) * 10, yy, w, panjang / 40); }
    x.restore();
  };
  N.air = (x, y0, t, gelap = '#03080a', atas = '#0b1c20') => { N.langit(x, atas, gelap, y0, H);
    x.save(); x.strokeStyle = 'rgba(150,190,195,.07)'; x.lineWidth = 2;
    for (let i = 0; i < 40; i++) { const yy = y0 + Math.pow(i / 40, 1.6) * (H - y0); x.beginPath();
      for (let k = 0; k <= 12; k++) x.lineTo(k * 100, yy + Math.sin(k * 1.3 + t * 1.2 + i) * (2 + i * .2)); x.stroke(); } x.restore(); };
  N.riakLingkar = (x, cx, cy, r, a, sy = .32) => { x.save(); x.strokeStyle = `rgba(170,210,215,${a})`; x.lineWidth = 3; x.beginPath(); x.ellipse(cx, cy, r, r * sy, 0, 0, 7); x.stroke(); x.restore(); };
  N.teks = (x, s, cx, cy, ukuran, a = 1) => { x.save(); x.globalAlpha = a; x.font = `700 ${ukuran}px P, Poppins, sans-serif`; x.textAlign = 'center'; x.fillStyle = 'rgba(235,228,214,.9)'; x.fillText(s, cx, cy); x.restore(); };
  window.NOIRALAT = N;

  // ---------- adegan: daftar & pembuatan div ----------
  const NOIR = {};
  function adegan(nama, painter) {
    NOIR[nama] = painter;
    const v = document.getElementById('v'); if (!v) return;
    const d = document.createElement('div'); d.className = 'L'; d.id = 'S_' + nama;
    d.innerHTML = `<div class=cam><canvas width=${W} height=${H} style="position:absolute;left:0;top:0;width:${W}px;height:${H}px"></canvas></div>`;
    d.style.background = '#030607';
    v.insertBefore(d, document.getElementById('padam'));
  }
  function ctx(el) { const c = el.querySelector('canvas'); return c.getContext('2d'); }
  window.NOIR = NOIR; window.NOIR_ADEGAN = adegan; window.NOIR_CTX = ctx;

  // ================= KASUS 01 · JANGAN BERSIUL (Martapura) =================
  const HOR = 830;   // garis air
  function sungaiMalam(x, t, hor = HOR, bulan = null) {
    N.langit(x, '#0a181c', '#183238', 0, hor);
    if (bulan) { N.cahaya(x, bulan[0], bulan[1], bulan[2] * 3.2, '150,195,200', .5);
      x.fillStyle = 'rgba(215,232,228,.78)'; x.beginPath(); x.arc(bulan[0], bulan[1], bulan[2], 0, 7); x.fill(); }
    N.kabut(x, t, hor - 520, 560, .6, '', 14, [1]);                                // kabut jauh terang (latar siluet)
    x.fillStyle = '#050c0d'; x.beginPath(); x.moveTo(0, hor); const r = rnd(4);
    for (let i = 0; i <= 24; i++) x.lineTo(i * 50, hor - 50 - r() * 90 - (i % 5 == 0 ? 70 : 0)); x.lineTo(W, hor); x.closePath(); x.fill();
    N.air(x, hor, t, '#03080a', '#10262b');
  }
  function dermagaJauh(x, ox, oy) { x.fillStyle = '#020506'; x.fillRect(ox - 260, oy - 10, 330, 16); for (const px of [-240, -150, -60, 40]) x.fillRect(ox + px, oy, 12, 70); }

  adegan('kasus01_dermaga', (el, t, s, u) => {      // HOOK: makhluk terlalu tinggi di dermaga, berlatar bulan berkabut (siluet jelas), mata pantul; riak menuju lanting
    const x = ctx(el), lt = t - s.a, hor = 1400, kx = 800, ky = hor + 6;
    sungaiMalam(x, t, hor, [kx + 10, 900, 170]);
    dermagaJauh(x, kx + 130, ky);
    N.makhluk(x, kx, ky, 700, .45 + .07 * Math.sin(t * .6), t, { buka: .8 + .2 * Math.abs(Math.sin(t * .8)), mataR: 13, mataJarak: 44 });
    x.save(); x.globalAlpha = .3; x.translate(0, 2 * ky); x.scale(1, -1); N.makhluk(x, kx + Math.sin(t * 2) * 6, ky, 700, .45, t, { mata: false, warna: '#000' }); x.restore();
    const terang = N.kedip(t);
    N.lanting(x, 20, 1640, .7, terang, t);
    N.cahaya(x, 230, 1520, 330, '255,170,80', .32 * terang);
    N.pantulan(x, 230, 1680, 220, 340, '255,160,70', .22 * terang, t);
    for (let i = 0; i < 6; i++) { const p = ((lt * .35 + i / 6) % 1); N.riakLingkar(x, kx - 40 - p * 360, hor + 30 + p * 200, 30 + p * 110, .38 * (1 - p)); }
    N.kabut(x, t, 1050, 520, .35, '', 22, [0, 2]);
    N.hujan(x, t, .2);
    N.vinyet(x, .8, 700, 1000); N.butir(x, t);
  });

  adegan('kasus01_lanting', (el, t, s, u) => {      // lanting dari air, gadis berkerudung di balik meja warung
    const x = ctx(el); N.langit(x, '#061012', '#0c1d21', 0, 1300);
    N.kabut(x, t, 200, 700, .3, '', 10, [1]);
    const terang = N.kedip(t, 1);
    x.save(); x.translate(600, 1000); x.scale(1.75, 1.75); x.translate(-300, 0); N.lanting(x, 0, 0, 1, terang, t);
    // isi warung: rak & toples siluet
    x.fillStyle = 'rgba(40,20,8,.85)'; for (let i = 0; i < 5; i++) x.fillRect(165 + i * 56, -240, 34, 50);
    x.fillRect(150, -170, 300, 8);
    N.gadis(x, 300, -60, .36, { tepi: '255,190,120', sisi: 1 });
    // pelita di meja
    x.fillStyle = '#100804'; x.fillRect(395, -92, 20, 30); x.restore();
    N.cahaya(x, 600 + 1.75 * 105, 1000 - 1.75 * 100, 260, '255,190,110', .55 * terang);
    N.air(x, 1300, t); N.pantulan(x, 600, 1320, 520, 700, '255,160,70', .2 * terang, t);
    N.kabut(x, t, 1000, 600, .28, '', 24, [0]);
    N.hujan(x, t, .14); N.vinyet(x, .88); N.butir(x, t);
  });

  adegan('kasus01_receh', (el, t, s, u) => {        // anak dari belakang menghitung receh di kaleng
    const x = ctx(el); N.langit(x, '#0a0705', '#050404');
    const terang = N.kedip(t, 2); N.cahaya(x, 330, 520, 900, '255,165,80', .42 * terang);
    // dinding papan samar
    x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 4; for (let i = 0; i < 14; i++) { x.beginPath(); x.moveTo(i * 90, 0); x.lineTo(i * 90, 1300); x.stroke(); }
    // meja
    x.fillStyle = '#0c0806'; x.fillRect(0, 1060, W, 400);
    // kaleng + koin berkilau
    x.fillStyle = '#2a1a0e'; x.fillRect(640, 880, 190, 190); x.fillStyle = 'rgba(255,200,120,.35)'; x.fillRect(640, 880, 22, 190);
    const r = rnd(9); for (let i = 0; i < 9; i++) { const cx = 500 + r() * 420, cy = 1080 + r() * 60, k = .5 + .5 * Math.sin(t * 3 + i);
      x.fillStyle = `rgba(255,${190 + 40 * k},120,${.5 + .4 * k})`; x.beginPath(); x.ellipse(cx, cy, 26, 10, 0, 0, 7); x.fill(); }
    // koin jatuh ke kaleng (berulang)
    const p = (t * .8) % 1; x.fillStyle = 'rgba(255,215,140,.9)'; x.beginPath(); x.ellipse(735, 760 + eio(p) * 140, 22, 9 + 6 * Math.sin(p * 9), 0, 0, 7); x.fill();
    // anak dari belakang, sarung di bahu
    N.anak(x, 470, 1400, 2.6, { tepi: '255,170,90' }); x.strokeStyle = 'rgba(255,170,90,.35)'; x.lineWidth = 6; x.beginPath(); x.arc(470, 1400 - 245 * 2.6, 62 * 2.6, -1.9, -.6); x.stroke();
    N.debu(x, t, .45); N.vinyet(x, .92, 520, 900); N.butir(x, t);
  });

  adegan('kasus01_seberang', (el, t, s, u) => {     // seberang sungai: kabut tebal, dua mata muncul rendah dekat air
    const x = ctx(el), lt = t - s.a;
    sungaiMalam(x, t, HOR, [420, 420, 110]); N.kabut(x, t, 520, 600, .6, '', 12, [0, 1, 2]);
    const buka = cl((lt - .8) / .5) * (1 - cl((lt - 4.2) / .3));
    N.mata(x, 640, HOR - 18, 46, 7, buka, .25);
    N.cahaya(x, 640, HOR - 18, 160, '200,230,200', .12 * buka);
    N.kabut(x, t, 700, 500, .42, '', 20, [2]);
    N.hujan(x, t, .15); N.vinyet(x, .92, 640, 820); N.butir(x, t);
  });

  adegan('kasus01_pelita', (el, t, s, u) => {       // tangan tua & pelita; api membungkuk seperti dihembus
    const x = ctx(el); N.langit(x, '#080604', '#030303');
    const hembus = Math.max(0, Math.sin(t * 1.6)) ** 3;
    const fx = 600, fy = 700, terang = N.kedip(t, 3) * (1 - .3 * hembus);
    N.cahaya(x, fx, fy, 760, '255,160,70', .55 * terang);
    // pelita kaleng
    x.fillStyle = '#1a0f07'; x.beginPath(); x.moveTo(500, 980); x.lineTo(700, 980); x.lineTo(670, 820); x.lineTo(530, 820); x.closePath(); x.fill();
    x.fillStyle = '#0d0703'; x.fillRect(588, 760, 24, 70);
    // api
    x.save(); x.translate(fx, fy + 70); x.rotate(-.5 * hembus); const g = x.createRadialGradient(0, -40, 4, 0, -40, 70);
    g.addColorStop(0, 'rgba(255,245,210,1)'); g.addColorStop(.5, 'rgba(255,170,60,.95)'); g.addColorStop(1, 'rgba(255,120,30,0)');
    x.fillStyle = g; x.beginPath(); x.moveTo(0, 0); x.bezierCurveTo(-34, -30, -10, -90, 0, -130 * (1 - .3 * hembus)); x.bezierCurveTo(12, -90, 34, -30, 0, 0); x.fill(); x.restore();
    // tangan tua keriput (siluet + tepi hangat)
    x.fillStyle = '#060403'; x.beginPath(); x.moveTo(0, 1180); x.bezierCurveTo(260, 1120, 420, 1060, 500, 990); x.lineTo(520, 940);
    x.bezierCurveTo(470, 930, 440, 950, 400, 960); x.lineTo(0, 1010); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(255,170,90,.5)'; x.lineWidth = 4; x.beginPath(); x.moveTo(140, 1040); x.bezierCurveTo(300, 1000, 420, 960, 515, 945); x.stroke();
    x.strokeStyle = 'rgba(255,170,90,.18)'; x.lineWidth = 2; for (let i = 0; i < 7; i++) { x.beginPath(); x.moveTo(230 + i * 34, 1040 - i * 6); x.quadraticCurveTo(245 + i * 34, 1060 - i * 6, 238 + i * 34, 1080 - i * 7); x.stroke(); }
    N.debu(x, t, .5, '255,200,140', 8); N.vinyet(x, .93, fx, fy); N.butir(x, t);
  });

  function interiorDingin(x, t, terang) {
    N.langit(x, '#0d1b1f', '#05090b');
    N.cahaya(x, 640, 760, 760, '110,160,175', .42);   // dinding belakang kena bulan → siluet terbaca di layar HP
    // jendela celah: cahaya bulan dingin
    x.save(); x.globalCompositeOperation = 'screen'; const g = x.createLinearGradient(820, 300, 520, 1500);
    g.addColorStop(0, 'rgba(120,170,190,.32)'); g.addColorStop(1, 'rgba(120,170,190,0)'); x.fillStyle = g;
    x.beginPath(); x.moveTo(860, 300); x.lineTo(960, 300); x.lineTo(760, 1600); x.lineTo(420, 1600); x.closePath(); x.fill(); x.restore();
    x.fillStyle = 'rgba(150,200,215,.25)'; x.fillRect(860, 300, 100, 260);
    // lantai papan
    x.strokeStyle = 'rgba(120,170,185,.06)'; x.lineWidth = 3; for (let i = 0; i < 16; i++) { x.beginPath(); x.moveTo(600 + (i - 8) * 30, 1000); x.lineTo(600 + (i - 8) * 160, H); x.stroke(); }
    // meja warung siluet
    x.fillStyle = '#020405'; x.fillRect(0, 760, 420, 260);
  }

  adegan('kasus01_padam', (el, t, s, u) => {        // pelita ditiup → hangat jadi dingin; dua siluet berpelukan
    const x = ctx(el), lt = t - s.a, mati = cl((lt - .35) / .5);
    interiorDingin(x, t);
    const terang = (1 - mati) * N.kedip(t, 4);
    if (terang > .01) { x.save(); x.globalAlpha = terang; N.langit(x, 'rgba(60,30,10,.9)', 'rgba(20,10,5,.9)'); x.restore(); N.cahaya(x, 300, 820, 900, '255,160,70', .6 * terang); }
    // asap dari sumbu
    if (mati > 0) { x.save(); x.strokeStyle = `rgba(200,210,215,${.25 * (1 - cl((lt - 1.5) / 2))})`; x.lineWidth = 5;
      x.beginPath(); for (let i = 0; i < 30; i++) x.lineTo(300 + Math.sin(i * .5 + t * 2) * (8 + i * 1.2), 800 - i * 18 * cl(lt)); x.stroke(); x.restore(); }
    x.fillStyle = '#0d0703'; x.fillRect(288, 800, 24, 50);
    // Salma memeluk "adiknya"
    N.gadis(x, 640, 1500, 1.6, { tepi: mati > .5 ? '140,190,205' : '255,180,110', sisi: 1 });
    N.anak(x, 560, 1480, 1.6, { tepi: '140,190,205' });
    N.debu(x, t, .3, '170,210,220', 10); N.vinyet(x, .9, 620, 1000); N.butir(x, t);
  });

  adegan('kasus01_riak', (el, t, s, u) => {         // sesuatu berjalan di atas air: riak langkah mendekat tanpa tubuh
    const x = ctx(el), lt = t - s.a;
    N.langit(x, '#081518', '#030708', 0, H); N.air(x, 300, t, '#020506', '#0b1b1f');
    N.cahaya(x, 600, 200, 700, '120,170,180', .18);
    for (let k = 0; k < 7; k++) { const t0 = k * .62, d = lt - t0; if (d < 0) continue;
      const cx = 600 + (k % 2 ? 70 : -70), cy = 520 + k * 150;
      for (let j = 0; j < 3; j++) { const r = (d - j * .25) * 170; if (r > 0) N.riakLingkar(x, cx, cy, r, .45 * Math.max(0, 1 - r / 420), .34); } }
    N.kabut(x, t, 260, 700, .45, '', 26, [0, 1]);
    N.hujan(x, t, .12); N.vinyet(x, .9, 600, 900); N.butir(x, t);
  });

  function selimut(x, cx, cy, s, t) {
    const nap = Math.sin(t * 1.4) * 4; x.save(); x.translate(cx, cy); x.scale(s, s);
    x.beginPath(); x.moveTo(-190, 50); x.bezierCurveTo(-200, -20, -140, -70 - nap, -60, -62 - nap); x.bezierCurveTo(0, -95 - nap, 80, -60 - nap, 120, -66);
    x.bezierCurveTo(175, -60, 200, 0, 195, 50); x.closePath();
    const g = x.createLinearGradient(0, -90, 0, 50); g.addColorStop(0, '#2c4a50'); g.addColorStop(1, '#0a1416'); x.fillStyle = g; x.fill();
    x.save(); x.clip(); x.lineWidth = 9; for (let i = 0; i < 6; i++) { x.strokeStyle = i % 2 ? 'rgba(120,60,50,.35)' : 'rgba(160,200,205,.18)';
      x.beginPath(); x.moveTo(-200, -80 + i * 24); x.bezierCurveTo(-60, -60 + i * 24 - nap, 60, -90 + i * 24, 200, -70 + i * 24); x.stroke(); } x.restore();
    x.fillStyle = '#0a1214'; x.beginPath(); x.ellipse(-205, 10, 48, 44, 0, 0, 7); x.fill();
    x.strokeStyle = 'rgba(160,200,210,.35)'; x.lineWidth = 3; x.beginPath(); x.ellipse(-205, 10, 48, 44, 0, 3.6, 5.4); x.stroke();
    x.restore();
  }
  adegan('kasus01_dalam', (el, t, s, u) => {        // DETAIL JANGGAL: bidikan lebar dalam warung; di pojok kanan bawah ada anak tidur berselimut sarung
    const x = ctx(el); interiorDingin(x, t);
    // Salma & "adik" di tengah
    N.gadis(x, 470, 1340, 1.05, { tepi: '140,190,205', sisi: 1 }); N.anak(x, 420, 1330, 1.05, { tepi: '140,190,205' });
    selimut(x, 900, 1020, .85, t);   // pojok: Udin asli tidur berselimut sarung — tidak pernah ditunjuk
    N.debu(x, t, .3, '170,210,220', 8); N.vinyet(x, .85, 650, 1000); N.butir(x, t);
  });

  adegan('kasus01_atap', (el, t, s, u) => {         // atap seng dari bawah, penyok bergerak, debu jatuh
    const x = ctx(el), lt = t - s.a; N.langit(x, '#05090a', '#020304');
    const px = 250 + eio(lt / 3) * 700;
    for (let i = 0; i < 22; i++) { const y = 120 + i * 58; const g = x.createLinearGradient(0, y, 0, y + 58);
      g.addColorStop(0, 'rgba(120,160,170,.16)'); g.addColorStop(.5, 'rgba(10,16,18,.9)'); g.addColorStop(1, 'rgba(80,110,120,.1)'); x.fillStyle = g; x.fillRect(0, y, W, 58); }
    // usuk kayu
    x.fillStyle = '#020303'; x.fillRect(0, 500, W, 50); x.fillRect(0, 1000, W, 50);
    // penyok: bayangan bulat yang bergerak (sesuatu merayap)
    for (let k = 0; k < 4; k++) { const qx = px - k * 120, a = .55 - k * .12; if (a <= 0) continue;
      x.save(); x.globalAlpha = a; const g = x.createRadialGradient(qx, 760, 0, qx, 760, 150); g.addColorStop(0, 'rgba(0,0,0,.95)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; x.fillRect(qx - 150, 610, 300, 300); x.restore(); }
    N.cahaya(x, px + 40, 760, 220, '120,170,180', .12);
    N.debu(x, t + 3, .8, '190,210,215', 160);
    N.vinyet(x, .9, px, 760); N.butir(x, t);
  });

  adegan('kasus01_tangan', (el, t, s, u) => {       // tangan Salma menutup mulut "adiknya"
    const x = ctx(el); N.langit(x, '#10222a', '#04080a');
    N.cahaya(x, 700, 600, 900, '120,170,185', .4);
    const gem = Math.sin(t * 31) * 3;
    // kepala anak (siluet) besar
    x.fillStyle = '#020405'; x.beginPath(); x.ellipse(560, 860, 300, 340, 0, 0, 7); x.fill();
    x.strokeStyle = 'rgba(140,190,205,.4)'; x.lineWidth = 6; x.beginPath(); x.ellipse(560, 860, 300, 340, 0, -1.4, -.2); x.stroke();
    x.save(); x.translate(gem, 0);
    for (let j = 0; j < 4; j++) { const y = 930 + j * 62; x.fillStyle = '#1a2a2f'; x.beginPath(); x.moveTo(1200, y + 140); x.bezierCurveTo(900, y + 60, 640, y + 10, 420 - j * 12, y);
      x.quadraticCurveTo(380 - j * 12, y + 26, 420 - j * 12, y + 52); x.bezierCurveTo(640, y + 64, 900, y + 120, 1200, y + 200); x.closePath(); x.fill();
      x.strokeStyle = 'rgba(170,215,225,.6)'; x.lineWidth = 4; x.beginPath(); x.moveTo(1100, y + 110); x.bezierCurveTo(900, y + 60, 640, y + 10, 420 - j * 12, y); x.stroke(); }
    x.restore();
    N.debu(x, t, .25, '170,210,220', 8); N.vinyet(x, .93, 600, 950); N.butir(x, t);
  });

  adegan('kasus01_telinga', (el, t, s, u) => {      // telinga Salma; jari-jari terlalu panjang muncul dari gelap di sebelahnya
    const x = ctx(el), lt = t - s.a; N.langit(x, '#10222a', '#04080a');
    N.cahaya(x, 420, 700, 800, '120,170,185', .45);
    N.gadis(x, 900, 1700, 2.6, { tepi: '150,200,215', sisi: -1 });
    const maju = eio(lt / 2.6) * 220;
    x.save(); x.fillStyle = '#000'; x.strokeStyle = '#000'; x.lineCap = 'round';
    for (let j = 0; j < 4; j++) { x.lineWidth = 16 - j * 2; x.beginPath(); x.moveTo(-40, 620 + j * 70); x.quadraticCurveTo(160 + maju * .6, 560 + j * 60, 260 + maju + j * 14, 640 + j * 48 + Math.sin(t * 2 + j) * 8); x.stroke(); }
    x.strokeStyle = 'rgba(140,190,205,.22)'; x.lineWidth = 2;
    for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(60, 600 + j * 66); x.quadraticCurveTo(170 + maju * .6, 552 + j * 60, 258 + maju + j * 14, 632 + j * 48 + Math.sin(t * 2 + j) * 8); x.stroke(); }
    x.restore();
    // napas dingin
    N.kabut(x, t, 520, 400, .18, '', 8, [2]);
    N.vinyet(x, .9, 700, 800); N.butir(x, t);
  });

  adegan('kasus01_mata', (el, t, s, u) => {         // HANTAMAN: di atas tangan Salma, mata yang bukan mata anak, kepala miring salah
    const x = ctx(el), lt = t - s.a; N.langit(x, '#0c1a1f', '#020405'); N.cahaya(x, 600, 700, 900, '110,160,175', .35);
    x.save(); x.translate(600, 820); x.rotate(.42);
    x.fillStyle = '#010203'; x.beginPath(); x.ellipse(0, 0, 330, 430, 0, 0, 7); x.fill();
    x.strokeStyle = 'rgba(150,200,215,.3)'; x.lineWidth = 5; x.beginPath(); x.ellipse(0, 0, 330, 430, 0, -1.2, .1); x.stroke();
    N.mata(x, 0, -60, 250, 30, cl(lt / .12), 0); x.restore();
    // tangan Salma di bawah
    x.fillStyle = '#05090b'; x.beginPath(); x.moveTo(1200, 1180); x.bezierCurveTo(900, 1120, 650, 1060, 380, 1010); x.lineTo(380, 1160); x.bezierCurveTo(700, 1260, 950, 1330, 1200, 1360); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(150,200,215,.5)'; x.lineWidth = 5; x.beginPath(); x.moveTo(1200, 1180); x.bezierCurveTo(900, 1120, 650, 1060, 380, 1010); x.stroke();
    N.vinyet(x, .8, 600, 800); N.butir(x, t, .12);
  });

  adegan('kasus01_pojok', (el, t, s, u) => {        // Udin asli tidur di pojok, berselimut sarung, cahaya bulan
    const x = ctx(el); interiorDingin(x, t);
    selimut(x, 660, 960, 2.0, t);
    N.cahaya(x, 640, 1000, 500, '140,190,205', .14);
    N.debu(x, t, .35, '170,210,220', 8); N.vinyet(x, .9, 640, 1000); N.butir(x, t);
  });

  adegan('kasus01_peluk', (el, t, s, u) => {        // Salma dari belakang memeluk sosok yang terlalu panjang; leher menekuk salah arah
    const x = ctx(el), lt = t - s.a; interiorDingin(x, t);
    const tekuk = eio(lt / 3.5);
    // sosok di pelukan: badan memanjang ke atas melewati bahu Salma
    x.save(); x.fillStyle = '#010203'; x.translate(600, 1250);
    x.beginPath(); x.moveTo(-90, 0); x.bezierCurveTo(-100, -200, -60, -420, -20, -520 - 60 * tekuk); x.lineTo(30, -520 - 60 * tekuk); x.bezierCurveTo(60, -420, 100, -200, 90, 0); x.closePath(); x.fill();
    x.translate(0, -540 - 60 * tekuk); x.rotate(Math.PI * (.15 + .55 * tekuk));
    x.beginPath(); x.moveTo(-14, 0); x.lineTo(-10, -140); x.lineTo(10, -140); x.lineTo(14, 0); x.fill();
    x.beginPath(); x.ellipse(0, -190, 58, 76, 0, 0, 7); x.fill();
    N.mata(x, 0, -195, 50, 13, cl((lt - .6) / .4), Math.PI); x.restore();
    // jari panjang di punggung Salma
    x.strokeStyle = '#010203'; x.lineCap = 'round'; for (let j = 0; j < 4; j++) { x.lineWidth = 12; x.beginPath(); x.moveTo(470 + j * 26, 1160); x.quadraticCurveTo(430 + j * 30, 1300, 470 + j * 36, 1420 + j * 10); x.stroke(); }
    N.gadis(x, 600, 1900, 2.0, { tepi: '150,200,215', sisi: 1 });
    N.debu(x, t, .3, '170,210,220', 8); N.vinyet(x, .9, 600, 900); N.butir(x, t);
  });

  adegan('kasus01_akhir', (el, t, s, u) => {        // penutup: kentongan bambu tergantung, 3 ketukan, "101,3" kecil
    const x = ctx(el); N.langit(x, '#040809', '#010203');
    N.kabut(x, t, 500, 700, .3, '', 10, [0, 1]);
    let r = Math.sin(t * 1.2) * .03, dx = 0; ((typeof D !== 'undefined' && D.ev && D.ev.ketuks) || []).forEach(k0 => { for (let j = 0; j < 3; j++) { const d = t - (k0 + j * .42); if (d >= 0) { const e = Math.exp(-d / .12); r += .06 * e; dx += 10 * e; } } });
    N.cahaya(x, 600, 640, 380, '255,170,90', .18);
    x.save(); x.translate(600 + dx, 300); x.rotate(r);
    x.strokeStyle = '#1a120a'; x.lineWidth = 5; x.beginPath(); x.moveTo(0, 0); x.lineTo(0, 200); x.stroke();
    x.fillStyle = '#0a0705'; x.beginPath(); x.roundRect ? x.roundRect(-60, 200, 120, 520, 50) : x.rect(-60, 200, 120, 520); x.fill();
    x.fillStyle = '#000'; x.fillRect(-10, 300, 20, 320);
    x.strokeStyle = 'rgba(255,180,100,.35)'; x.lineWidth = 4; x.beginPath(); x.moveTo(-58, 260); x.lineTo(-58, 680); x.stroke(); x.restore();
    N.teks(x, '101,3', 600, 1040, 54, .8);
    N.vinyet(x, .9, 600, 700); N.butir(x, t);
  });
})();
