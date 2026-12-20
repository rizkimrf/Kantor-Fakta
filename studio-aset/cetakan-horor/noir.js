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


  // ================= KASUS 01 v2 · JANGAN BERSIUL (revisi Bos 19 Des 18.41: tempat & benda yang dikenal semua orang) =================
  // rumah kayu panggung di pinggir sungai: teras + bohlam teras + jendela kamar
  function rumah(x, rx, ry, s, terang, t, opsi = {}) {
    x.save(); x.translate(rx, ry); x.scale(s, s);
    x.fillStyle = '#030708'; for (const px of [10, 170, 330, 490]) x.fillRect(px, 0, 18, 150);            // tiang
    x.fillStyle = '#0b1517'; x.fillRect(-30, -330, 600, 330);                                               // dinding papan
    x.strokeStyle = 'rgba(0,0,0,.55)'; x.lineWidth = 3; for (let i = 1; i < 12; i++) { x.beginPath(); x.moveTo(-30 + i * 50, -330); x.lineTo(-30 + i * 50, 0); x.stroke(); }
    x.fillStyle = '#050b0c'; x.beginPath(); x.moveTo(-90, -320); x.lineTo(270, -520); x.lineTo(630, -320); x.closePath(); x.fill();   // atap seng
    x.fillStyle = '#081011'; x.fillRect(-30, -10, 600, 22);                                                 // lantai teras
    x.fillStyle = '#050a0b'; x.fillRect(330, -230, 110, 220);                                               // pintu
    // jendela kamar
    const jt = opsi.jendela == null ? terang : opsi.jendela;
    if (jt > 0) { const g = x.createLinearGradient(0, -250, 0, -110); g.addColorStop(0, `rgba(255,190,110,${.95 * jt})`); g.addColorStop(1, `rgba(190,100,40,${.9 * jt})`); x.fillStyle = g; }
    else x.fillStyle = '#071012';
    x.fillRect(40, -250, 200, 140); x.fillStyle = '#030607'; x.fillRect(136, -250, 8, 140); x.fillRect(40, -184, 200, 6);
    if (opsi.orang && jt > 0) { N.gadis(x, 95, -110, .2); N.anak(x, 195, -110, .17); }
    // bohlam teras
    x.strokeStyle = '#020405'; x.lineWidth = 3; x.beginPath(); x.moveTo(470, -330); x.lineTo(470, -280); x.stroke();
    x.restore();
    if (terang > 0) { N.cahaya(x, rx + 470 * s, ry - 270 * s, 380 * s, '255,175,90', .6 * terang); x.fillStyle = `rgba(255,236,200,${terang})`; x.beginPath(); x.arc(rx + 470 * s, ry - 270 * s, 11 * s, 0, 7); x.fill(); }
  }
  // kamar tidur: dinding papan, jendela bulan, bohlam gantung, kasur + kasur lantai di pojok (Udin asli)
  function kamar(x, t, hangat, opsi = {}) {
    N.langit(x, '#0f1e23', '#05090b');
    N.cahaya(x, 860, 700, 900, '110,160,180', .38);
    if (hangat > .01) { x.save(); x.globalAlpha = hangat; N.langit(x, '#3a2413', '#120a05'); x.restore(); }
    x.strokeStyle = 'rgba(0,0,0,.35)'; x.lineWidth = 4; for (let i = 0; i < 14; i++) { x.beginPath(); x.moveTo(i * 90, 0); x.lineTo(i * 90, 1360); x.stroke(); }
    // jendela + cahaya bulan
    x.fillStyle = `rgba(150,195,215,${.5 - .25 * hangat})`; x.fillRect(820, 420, 250, 330);
    x.fillStyle = '#030607'; x.fillRect(940, 420, 10, 330); x.fillRect(820, 580, 250, 8);
    x.fillStyle = 'rgba(20,30,34,.9)'; x.fillRect(790, 400, 40, 380); x.fillRect(1060, 400, 40, 380);   // gorden
    x.save(); x.globalCompositeOperation = 'screen'; const g = x.createLinearGradient(900, 750, 700, 1700);
    g.addColorStop(0, `rgba(120,175,200,${.28 * (1 - hangat * .6)})`); g.addColorStop(1, 'rgba(120,175,200,0)'); x.fillStyle = g;
    x.beginPath(); x.moveTo(820, 750); x.lineTo(1070, 750); x.lineTo(1150, 1700); x.lineTo(560, 1700); x.closePath(); x.fill(); x.restore();
    // lantai
    x.fillStyle = '#070d0f'; x.fillRect(0, 1360, W, H - 1360);
    x.strokeStyle = 'rgba(140,180,195,.07)'; x.lineWidth = 3; for (let i = 0; i < 16; i++) { x.beginPath(); x.moveTo(600 + (i - 8) * 40, 1360); x.lineTo(600 + (i - 8) * 170, H); x.stroke(); }
    // bohlam gantung
    const b = opsi.bohlam == null ? hangat : opsi.bohlam;
    x.strokeStyle = '#020405'; x.lineWidth = 4; x.beginPath(); x.moveTo(470, 0); x.lineTo(470, 300); x.stroke();
    x.fillStyle = b > .05 ? `rgba(255,236,200,${.3 + .7 * b})` : 'rgba(60,75,80,.8)'; x.beginPath(); x.ellipse(470, 330, 26, 32, 0, 0, 7); x.fill();
    if (b > .05) N.cahaya(x, 470, 330, 900, '255,175,90', .55 * b);
    // kasur Salma (kiri)
    x.fillStyle = '#060b0d'; x.fillRect(80, 1180, 640, 200);
    const gk = x.createLinearGradient(0, 1130, 0, 1200); gk.addColorStop(0, hangat > .3 ? '#5a4030' : '#2b4248'); gk.addColorStop(1, '#0c1416');
    x.fillStyle = gk; x.fillRect(80, 1130, 640, 70);
    x.fillStyle = hangat > .3 ? '#6d5442' : '#3a565d'; x.beginPath(); x.ellipse(170, 1128, 80, 30, 0, 0, 7); x.fill();   // bantal
    // kasur lantai di pojok kanan bawah + Udin berselimut sarung
    if (opsi.pojok !== false) { x.fillStyle = '#0c1517'; x.fillRect(760, 1520, 420, 70); selimut(x, 990, 1510, .85, t);
      if (opsi.sorotPojok) N.cahaya(x, 980, 1480, 380, '150,200,220', .3 * opsi.sorotPojok); }
  }
  function wajahPucat(x, cx, cy, k, miring, t, opsi = {}) {   // wajah pucat tanpa mata (rongga gelap dalam), rambut basah membingkai, mulut bulat bersiul — tanpa darah
    x.save(); x.translate(cx, cy); x.rotate(miring); x.scale(k, k);
    // rambut belakang (massa gelap di belakang kepala)
    x.fillStyle = '#000'; x.beginPath(); x.ellipse(0, -20, 250, 330, 0, 0, 7); x.fill();
    x.beginPath(); x.moveTo(-250, -20); x.bezierCurveTo(-300, 250, -250, 520, -170, 720); x.lineTo(170, 720); x.bezierCurveTo(250, 520, 300, 250, 250, -20); x.closePath(); x.fill();
    // wajah: pucat kehijauan, cahaya dingin dari atas kiri
    const g = x.createRadialGradient(-50, -70, 20, 0, 10, 300); g.addColorStop(0, 'rgb(214,222,214)'); g.addColorStop(.55, 'rgb(156,170,166)'); g.addColorStop(1, 'rgb(52,64,64)');
    x.fillStyle = g; x.beginPath(); x.moveTo(0, -260); x.bezierCurveTo(150, -260, 195, -120, 185, 20); x.bezierCurveTo(175, 170, 90, 270, 0, 280); x.bezierCurveTo(-90, 270, -175, 170, -185, 20); x.bezierCurveTo(-195, -120, -150, -260, 0, -260); x.fill();
    // rongga mata: hitam pekat, tepi lembut, tanpa bola mata; titik pantul kecil jauh di dalam
    const rg = opsi.rongga || 1; for (const s of [-1, 1]) { const gm = x.createRadialGradient(s * 72, -30, 6, s * 72, -30, 78 * rg); gm.addColorStop(0, 'rgba(0,0,0,1)'); gm.addColorStop(.62, 'rgba(0,0,0,.97)'); gm.addColorStop(1, 'rgba(30,40,40,0)');
      x.fillStyle = gm; x.beginPath(); x.ellipse(s * 72, -30 + (s > 0 ? 6 : 0) * (rg < 1), 78 * rg * (s > 0 ? 1 : .9), 66 * rg * (s > 0 ? .85 : 1.1), s * .18, 0, 7); x.fill();
      x.fillStyle = `rgba(220,240,205,${.6 * (opsi.pantul == null ? 1 : opsi.pantul)})`; x.beginPath(); x.arc(s * 70, -26, 4, 0, 7); x.fill(); }
    // hidung & pipi cekung (bayang lembut)
    x.fillStyle = 'rgba(30,40,40,.32)'; x.beginPath(); x.ellipse(0, 60, 16, 44, 0, 0, 7); x.fill();
    for (const s of [-1, 1]) { x.fillStyle = 'rgba(25,34,34,.3)'; x.beginPath(); x.ellipse(s * 112, 90, 38, 92, s * .22, 0, 7); x.fill(); }
    // mulut kecil bulat, bibir mengerucut (bersiul)
    x.fillStyle = 'rgba(70,82,80,.9)'; x.beginPath(); x.ellipse(0, 178, 36, 32, 0, 0, 7); x.fill();
    x.fillStyle = '#050707'; x.beginPath(); x.ellipse(0, 178, 15 + Math.sin(t * 6) * 2, 18, 0, 0, 7); x.fill();
    // rambut basah membingkai wajah (tirai kiri-kanan) + 3 helai tipis tidak beraturan
    x.fillStyle = '#000';
    x.beginPath(); x.moveTo(-250, -200); x.bezierCurveTo(-120, -300, -40, -250, -20, -200); x.bezierCurveTo(-110, -120, -150, 60, -120, 420); x.lineTo(-260, 420); x.closePath(); x.fill();
    x.beginPath(); x.moveTo(250, -200); x.bezierCurveTo(120, -300, 40, -250, 20, -200); x.bezierCurveTo(120, -110, 160, 80, 135, 420); x.lineTo(260, 420); x.closePath(); x.fill();
    x.strokeStyle = '#000'; x.lineCap = 'round';
    [[-60, -200, -20, 40, -45, 260, 4], [40, -210, 90, 0, 60, 300, 3], [-15, -220, 10, -120, -5, -60, 3]].forEach(([a, b, c, d, e, f, w]) => { x.lineWidth = w; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(c + Math.sin(t) * 3, d, e, f); x.stroke(); });
    // kilap basah di rambut
    x.strokeStyle = 'rgba(190,220,225,.22)'; x.lineWidth = 2; for (const s of [-1, 1]) for (let j = 0; j < 3; j++) { x.beginPath(); x.moveTo(s * (200 - j * 18), -150); x.quadraticCurveTo(s * (215 - j * 20), 100, s * (190 - j * 22), 380); x.stroke(); }
    x.restore();
  }

  adegan('kasus01b_hook', (el, t, s, u) => {        // HOOK: sosok terlalu tinggi berdiri di air seberang, mata menyala, riak menuju rumah yang bohlam terasnya menyala
    const x = ctx(el), lt = t - s.a, hor = 1330, kx = 820, ky = hor + 70;
    sungaiMalam(x, t, hor, [kx, 880, 170]);
    N.makhluk(x, kx, ky, 760, .45 + .07 * Math.sin(t * .6), t, { buka: .8 + .2 * Math.abs(Math.sin(t * .8)), mataR: 13, mataJarak: 44 });
    x.save(); x.globalAlpha = .3; x.translate(0, 2 * ky); x.scale(1, -1); N.makhluk(x, kx + Math.sin(t * 2) * 6, ky, 760, .45, t, { mata: false, warna: '#000' }); x.restore();
    for (let i = 0; i < 6; i++) { const p = ((lt * .35 + i / 6) % 1); N.riakLingkar(x, kx - 30 - p * 380, ky + 10 + p * 170, 34 + p * 110, .4 * (1 - p)); }
    const terang = N.kedip(t);
    rumah(x, 40, 1700, .62, terang, t, { jendela: terang * .8 });
    N.pantulan(x, 330, 1800, 200, 240, '255,160,70', .2 * terang, t);
    N.kabut(x, t, 1050, 520, .32, '', 22, [0, 2]); N.hujan(x, t, .2);
    N.vinyet(x, .8, 700, 1000); N.butir(x, t);
  });

  adegan('kasus01b_rumah', (el, t, s, u) => {       // rumah panggung di pinggir sungai, jendela kamar hangat, dua siluet di dalam
    const x = ctx(el); N.langit(x, '#061012', '#0c1d21', 0, 1400); N.kabut(x, t, 200, 700, .3, '', 10, [1]);
    const terang = N.kedip(t, 1);
    rumah(x, 170, 1300, 1.5, terang, t, { orang: true });
    N.cahaya(x, 170 + 140 * 1.5, 1300 - 180 * 1.5, 320, '255,180,100', .5 * terang);
    N.air(x, 1500, t); N.pantulan(x, 380, 1520, 360, 500, '255,160,70', .2 * terang, t);
    N.kabut(x, t, 1100, 600, .25, '', 24, [0]); N.hujan(x, t, .13); N.vinyet(x, .86); N.butir(x, t);
  });

  adegan('kasus01b_kamar', (el, t, s, u) => {       // kamar hangat: Salma duduk di kasur; Udin berbaring di kasur pojok sambil bersiul
    const x = ctx(el), terang = N.kedip(t, 2); kamar(x, t, terang, { sorotPojok: .6 });
    N.gadis(x, 360, 1180, .95, { tepi: '255,190,120', sisi: 1 });
    // napas siulan: uap tipis dari arah kepala Udin
    x.save(); x.strokeStyle = 'rgba(255,220,180,.25)'; x.lineWidth = 3; for (let j = 0; j < 3; j++) { const p = ((t * .7 + j / 3) % 1);
      x.globalAlpha = 1 - p; x.beginPath(); x.arc(760 - p * 60, 1450 - p * 120, 14 + p * 30, -1.2, 1.2); x.stroke(); } x.restore();
    N.debu(x, t, .45); N.vinyet(x, .88, 600, 1100); N.butir(x, t);
  });

  adegan('kasus01b_saklar', (el, t, s, u) => {      // saklar lampu di dinding + jari menekan; bohlam di atas berkedip
    const x = ctx(el), lt = t - s.a; N.langit(x, '#2a1a0e', '#0c0805');
    const ked = N.kedip(t, 5) * (1 - .35 * cl((lt - 3.6) / 1.5));
    N.cahaya(x, 600, 250, 900, '255,170,90', .5 * ked);
    x.fillStyle = `rgba(255,236,200,${.9 * ked})`; x.beginPath(); x.ellipse(600, 230, 46, 56, 0, 0, 7); x.fill();
    x.strokeStyle = '#100a06'; x.lineWidth = 6; x.beginPath(); x.moveTo(600, 0); x.lineTo(600, 175); x.stroke();
    x.strokeStyle = 'rgba(0,0,0,.25)'; x.lineWidth = 4; for (let i = 0; i < 14; i++) { x.beginPath(); x.moveTo(i * 90, 0); x.lineTo(i * 90, H); x.stroke(); }
    // pelat saklar putih
    x.fillStyle = '#d9d2c4'; x.fillRect(470, 760, 260, 380); x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(470, 1120, 260, 20);
    x.fillStyle = '#efe9dd'; x.fillRect(545, 840, 110, 220); x.fillStyle = '#bdb5a6'; x.fillRect(545, 950, 110, 110);
    // jari (siluet) mendekat ke tombol
    const maju = eio(lt / 3) * 120;
    x.fillStyle = '#0a0705'; x.beginPath(); x.moveTo(W, 1250); x.bezierCurveTo(1000, 1180, 900 - maju, 1080, 700 - maju, 1000); x.quadraticCurveTo(660 - maju, 1030, 700 - maju, 1060); x.bezierCurveTo(880 - maju, 1160, 1000, 1330, W, 1420); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(255,180,110,.45)'; x.lineWidth = 4; x.beginPath(); x.moveTo(W, 1250); x.bezierCurveTo(1000, 1180, 900 - maju, 1080, 700 - maju, 1000); x.stroke();
    N.debu(x, t, .5); N.vinyet(x, .85, 600, 800); N.butir(x, t);
  });

  adegan('kasus01b_gelap', (el, t, s, u) => {       // lampu padam → dingin; sosok kecil gelap naik ke kasur & memeluk Salma; DETAIL JANGGAL: Udin asli tetap tidur di pojok
    const x = ctx(el), lt = t - s.a, mati = cl((lt - .3) / .25);
    kamar(x, t, (1 - mati) * N.kedip(t, 3), { sorotPojok: .45 });
    const naik = eio((lt - .9) / 3.2);
    N.gadis(x, 360, 1180, .95, { tepi: '150,200,215', sisi: 1 });
    // sesuatu lewat cepat di luar jendela (menutup cahaya bulan) — perubahan gambar tiap <= 3 dtk
    const lw = cl((lt - 2.3) / .45); if (lw > 0 && lw < 1) { x.save(); x.beginPath(); x.rect(820, 420, 250, 330); x.clip(); N.makhluk(x, 780 + lw * 380, 1200, 900, .4, t, { mata: false, warna: '#000' }); x.restore(); }
    if (lt > .7) N.anak(x, 720 - naik * 300, 1420 - naik * 280, .75 + .1 * naik, { warna: '#010203' });
    N.debu(x, t, .3, '170,210,220', 8); N.vinyet(x, .86, 600, 1100); N.butir(x, t);
  });

  adegan('kasus01b_naik', (el, t, s, u) => {       // lebih dekat: dalam gelap, sosok kecil merangkak naik ke kasur & memeluk Salma (Udin asli tetap di pojok)
    const x = ctx(el), lt = t - s.a, naik = eio(lt / 2.2);
    x.save(); x.translate(560, 1150); x.scale(1.6, 1.6); x.translate(-560, -1150);
    kamar(x, t, 0, { sorotPojok: .45 });
    N.gadis(x, 360, 1180, .95, { tepi: '150,200,215', sisi: 1 });
    N.anak(x, 640 - naik * 220, 1400 - naik * 210, .78 + .08 * naik, { warna: '#010203', tepi: '120,170,190' });
    x.restore();
    N.debu(x, t, .3, '170,210,220', 8); N.vinyet(x, .86, 560, 1100); N.butir(x, t);
  });

  adegan('kasus01b_dingin', (el, t, s, u) => {      // dari belakang: Salma memeluk "adiknya"; rambut & bahu basah, air menetes ke seprai
    const x = ctx(el); kamar(x, t, 0, { pojok: false });
    x.save(); x.translate(600, 1150); x.scale(2.6, 2.6); x.translate(-600, -1150);
    // kepala & bahu anak (siluet) dengan tepi cahaya bulan basah
    N.anak(x, 640, 1190, 1.0, { tepi: '190,225,235', warna: '#010203' });
    // lengan Salma melingkar di punggung anak
    x.fillStyle = '#1b2c31'; x.beginPath(); x.moveTo(480, 1080); x.bezierCurveTo(560, 1050, 700, 1060, 760, 1100); x.lineTo(755, 1125); x.bezierCurveTo(700, 1090, 560, 1085, 485, 1112); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(170,215,225,.6)'; x.lineWidth = 2; x.beginPath(); x.moveTo(480, 1080); x.bezierCurveTo(560, 1050, 700, 1060, 760, 1100); x.stroke();
    x.restore();
    // tetes air dari rambut & bahu jatuh ke seprai
    x.fillStyle = '#20363c'; x.fillRect(0, 1240, W, 400);
    for (let j = 0; j < 7; j++) { const p = ((t * .85 + j / 7) % 1), dx = 420 + j * 60;
      x.fillStyle = `rgba(205,235,245,${.85 * (1 - p * .4)})`; x.beginPath(); x.ellipse(dx, 1000 + p * 260, 6, 12, 0, 0, 7); x.fill();
      N.riakLingkar(x, dx, 1262, 8 + p * 28, .45 * (1 - p), .3); }
    x.fillStyle = 'rgba(8,16,20,.55)'; x.beginPath(); x.ellipse(640, 1300, 300, 44, 0, 0, 7); x.fill();   // noda basah melebar
    N.debu(x, t, .25, '170,210,220', 8); N.vinyet(x, .88, 600, 1000); N.butir(x, t);
  });

  adegan('kasus01b_tangan', (el, t, s, u) => {      // samping: Salma (kerudung) menutup mulut sosok kecil dengan telapak tangan; jendela bulan di belakang
    const x = ctx(el); kamar(x, t, 0, { pojok: false });
    const gem = Math.sin(t * 31) * 2.5;
    x.save(); x.translate(600, 1100); x.scale(2.3, 2.3); x.translate(-600, -1100);
    N.gadis(x, 470, 1260, .95, { tepi: '160,205,220', sisi: 1 });
    N.anak(x, 700, 1250, .8, { tepi: '160,205,220', warna: '#010203' });
    // telapak tangan Salma menutup mulut (jari bertepi cahaya, gemetar)
    x.translate(gem, 0); x.fillStyle = '#16262b';
    x.beginPath(); x.moveTo(560, 1130); x.bezierCurveTo(610, 1095, 660, 1050, 700, 1045); x.lineTo(735, 1050); x.lineTo(735, 1078); x.bezierCurveTo(690, 1080, 650, 1110, 600, 1150); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(180,220,230,.7)'; x.lineWidth = 2; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(690, 1047 + j * 8); x.lineTo(736, 1050 + j * 8); x.stroke(); }
    x.restore();
    N.debu(x, t, .25, '170,210,220', 8); N.vinyet(x, .88, 650, 950); N.butir(x, t);
  });

  adegan('kasus01b_teras', (el, t, s, u) => {       // teras papan kena bulan: jejak kaki basah terlalu panjang & sempit muncul satu per satu menuju pintu
    const x = ctx(el), lt = t - s.a; N.langit(x, '#0d1c21', '#05090b');
    // pintu di atas
    x.fillStyle = '#04080a'; x.fillRect(420, 200, 360, 640); x.strokeStyle = 'rgba(150,190,205,.25)'; x.lineWidth = 4; x.strokeRect(420, 200, 360, 640);
    x.fillStyle = 'rgba(255,170,90,.0)';
    // papan teras perspektif
    x.fillStyle = '#122429'; x.beginPath(); x.moveTo(380, 840); x.lineTo(820, 840); x.lineTo(1300, H); x.lineTo(-100, H); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(0,0,0,.5)'; x.lineWidth = 3; for (let i = 0; i < 14; i++) { const yy = 840 + Math.pow(i / 14, 1.7) * (H - 840); x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy); x.stroke(); }
    N.cahaya(x, 700, 1200, 800, '130,180,200', .25);
    // jejak: 6 langkah dari bawah ke pintu, muncul bergiliran (selaras "satu... dua... tiga")
    for (let k = 0; k < 6; k++) { const muncul = cl((lt - .3 - k * .75) / .25); if (muncul <= 0) continue;
      const p = 1 - k / 6, yy = 930 + Math.pow(p, 1.4) * 760, sk = .4 + .7 * p, xx = 600 + (k % 2 ? 60 : -60) * sk;
      x.save(); x.translate(xx, yy); x.scale(sk, sk); x.globalAlpha = muncul;
      x.fillStyle = 'rgba(4,10,12,.92)'; x.beginPath(); x.ellipse(0, 0, 30, 120, 0, 0, 7); x.fill();
      for (let j = 0; j < 4; j++) { x.beginPath(); x.ellipse(-24 + j * 16, -150 - (j % 2) * 10, 6, 26, 0, 0, 7); x.fill(); }
      x.strokeStyle = 'rgba(190,225,235,.35)'; x.lineWidth = 3; x.beginPath(); x.ellipse(0, 0, 32, 122, 0, -1.3, .6); x.stroke(); x.restore(); }
    N.kabut(x, t, 1400, 500, .2, '', 12, [2]); N.vinyet(x, .9, 600, 1000); N.butir(x, t);
  });

  adegan('kasus01b_wajah', (el, t, s, u) => {       // HANTAMAN: wajah pucat tanpa mata naik di balik tangan Salma, dorong cepat; tenggelam ke gelap <= 1,4 dtk
    const x = ctx(el), lt = t - s.a; N.langit(x, '#08141a', '#010203'); N.cahaya(x, 600, 640, 760, '120,170,185', .32);
    const k = .95 + .4 * eo(lt / .5), gt = Math.sin(t * 37) * 4 * (1 - cl(lt / .8));
    wajahPucat(x, 600 + gt, 700 + 140 * (1 - eo(lt / .35)), k, .28, t);
    // telapak tangan Salma di dagu (bawah mulut), jari bergeser
    x.fillStyle = '#0a1316'; x.beginPath(); x.moveTo(1200, 1080); x.bezierCurveTo(950, 1040, 760, 1010, 470, 1030); x.quadraticCurveTo(430, 1060, 470, 1090); x.bezierCurveTo(760, 1100, 950, 1160, 1200, 1220); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(150,200,215,.55)'; x.lineWidth = 4; x.beginPath(); x.moveTo(1200, 1080); x.bezierCurveTo(950, 1040, 760, 1010, 470, 1030); x.stroke();
    const hilang = cl((lt - 1.25) / .2); if (hilang > 0) { x.fillStyle = `rgba(1,2,3,${.97 * hilang})`; x.fillRect(0, 0, W, H); }
    const kilat = 1 - cl(lt / .15); if (kilat > 0) { x.fillStyle = `rgba(200,225,230,${.3 * kilat})`; x.fillRect(0, 0, W, H); }
    N.vinyet(x, .75, 600, 760); N.butir(x, t, .1);
  });

  adegan('kasus01b_twist', (el, t, s, u) => {       // TWIST: Salma memeluk sosok kurus panjang; kepalanya (wajah pucat tanpa mata) di bahu Salma, kaki panjang menjuntai ke lantai; Udin asli tidur di pojok
    const x = ctx(el), lt = t - s.a; kamar(x, t, 0, { sorotPojok: .5 + .5 * cl((lt - 2.2) / .6) });
    const tk = eio(lt / 2.5);
    // kaki & badan sosok: dari pelukan, menjuntai lewat tepi kasur sampai lantai (terlalu panjang)
    x.fillStyle = '#000'; x.strokeStyle = '#000'; x.lineCap = 'round';
    x.lineWidth = 34; x.beginPath(); x.moveTo(440, 1080); x.bezierCurveTo(560, 1130, 700, 1170, 740, 1240); x.stroke();
    x.lineWidth = 20; x.beginPath(); x.moveTo(720, 1220); x.quadraticCurveTo(770, 1330, 760, 1560); x.stroke();
    x.beginPath(); x.moveTo(700, 1200); x.quadraticCurveTo(840, 1300, 860, 1540); x.stroke();
    x.lineWidth = 8; for (const fx of [760, 860]) { x.beginPath(); x.moveTo(fx, 1560); x.lineTo(fx + 50, 1580); x.stroke(); }
    N.gadis(x, 360, 1180, .95, { tepi: '150,200,215', sisi: 1 });
    // lengan panjang melingkari punggung Salma, jari panjang
    x.lineWidth = 12; x.beginPath(); x.moveTo(470, 880); x.quadraticCurveTo(300, 860, 250, 980); x.stroke();
    x.lineWidth = 6; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(252, 975); x.quadraticCurveTo(230 + j * 6, 1040, 250 + j * 16, 1110 + j * 10); x.stroke(); }
    // kepala di bahu Salma, menoleh ke kamera pelan, miring salah
    wajahPucat(x, 480, 770, .42, -.3 - .3 * tk, t, { pantul: .9 });
    N.debu(x, t, .3, '170,210,220', 8); N.vinyet(x, .84, 600, 1100); N.butir(x, t);
  });

  adegan('kasus01b_pojok', (el, t, s, u) => {       // Udin asli: masih tidur di kasur pojok, berselimut sarung, kena cahaya bulan
    const x = ctx(el); kamar(x, t, 0, { pojok: false });
    x.save(); x.translate(600, 1100); x.scale(2.1, 2.1); x.translate(-990, -1510); x.fillStyle = '#0c1517'; x.fillRect(760, 1520, 420, 70); selimut(x, 990, 1510, .85, t); x.restore();
    N.cahaya(x, 560, 1050, 520, '150,200,220', .3);
    N.debu(x, t, .35, '170,210,220', 8); N.vinyet(x, .88, 600, 1100); N.butir(x, t);
  });

  adegan('kasus01b_pintu', (el, t, s, u) => {      // dari dalam: pintu kamar tertutup; celah bawah pintu kena cahaya bulan; bayangan dua kaki berhenti di balik pintu, bergeser tiap langkah
    const x = ctx(el), lt = t - s.a; N.langit(x, '#0b171b', '#030607');
    x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 4; for (let i = 0; i < 14; i++) { x.beginPath(); x.moveTo(i * 90, 0); x.lineTo(i * 90, 1300); x.stroke(); }
    x.fillStyle = '#22363d'; x.fillRect(330, 160, 540, 1100); N.cahaya(x, 600, 900, 600, '140,185,205', .25); x.strokeStyle = 'rgba(140,185,200,.25)'; x.lineWidth = 5; x.strokeRect(330, 160, 540, 1100);
    x.fillStyle = '#c9c2b4'; x.beginPath(); x.arc(800, 760, 18, 0, 7); x.fill();                                   // gagang pintu
    const g = x.createLinearGradient(0, 1262, 0, 1300); g.addColorStop(0, 'rgba(170,215,230,.95)'); g.addColorStop(1, 'rgba(170,215,230,0)');
    x.fillStyle = g; x.fillRect(330, 1250, 540, 56); x.save(); x.globalCompositeOperation = 'screen'; N.cahaya(x, 600, 1300, 420, '150,200,220', .35); x.restore();
    x.fillStyle = '#081013'; x.fillRect(0, 1300, W, H - 1300);
    // bayangan kaki: muncul & bergeser mendekat tiap ±0,9 dtk (satu... dua... tiga)
    const langkah = Math.min(3, Math.floor(lt / .9) + 1), ge = eio((lt % .9) / .3);
    const pos = [[420, 500], [470, 560], [540, 640]][langkah - 1];
    x.fillStyle = '#000'; for (const [i, fx] of pos.entries()) { const w = 46 + langkah * 6; x.fillRect(fx + (i ? 30 : 0) - w / 2 + (1 - ge) * -20, 1250, w + langkah * 18, 56); }
    if (langkah == 3) { const gg = cl((lt - 2.0) / .25); x.save(); x.translate(800, 760); x.rotate(-.5 * gg * (1 + .15 * Math.sin(t * 20))); x.fillStyle = '#e0d8c8'; x.fillRect(-6, -6, 70, 14); x.restore(); }   // gagang pintu mulai diputar
    x.fillStyle = 'rgba(0,0,0,.6)'; x.beginPath(); x.ellipse(600, 1340, 260, 30, 0, 0, 7); x.fill();
    N.debu(x, t, .25, '170,210,220', 8); N.vinyet(x, .88, 600, 1100); N.butir(x, t);
  });

  adegan('kasus01_akhir', (el, t, s, u) => {        // penutup: kentongan bambu tergantung, 3 ketukan, "101,3" kecil
    const x = ctx(el); N.langit(x, '#040809', '#010203');
    N.kabut(x, t, 500, 700, .3, '', 10, [0, 1]);
    let r = Math.sin(t * 1.2) * .03, dx = 0; ((typeof D !== 'undefined' && D.ev && D.ev.ketuks) || []).forEach(k0 => { for (let j = 0; j < 3; j++) { const d = t - (k0 + j * .42); if (d >= 0) { const e = d < .07 ? d / .07 : Math.exp(-(d - .07) / .12); r += .06 * e; dx += 10 * e; } } });
    N.cahaya(x, 600, 640, 380, '255,170,90', .18);
    x.save(); x.translate(600 + dx, 300); x.rotate(r);
    x.strokeStyle = '#1a120a'; x.lineWidth = 5; x.beginPath(); x.moveTo(0, 0); x.lineTo(0, 200); x.stroke();
    x.fillStyle = '#0a0705'; x.beginPath(); x.roundRect ? x.roundRect(-60, 200, 120, 520, 50) : x.rect(-60, 200, 120, 520); x.fill();
    x.fillStyle = '#000'; x.fillRect(-10, 300, 20, 320);
    x.strokeStyle = 'rgba(255,180,100,.35)'; x.lineWidth = 4; x.beginPath(); x.moveTo(-58, 260); x.lineTo(-58, 680); x.stroke(); x.restore();
    N.teks(x, '101,3', 600, 1040, 54, .8);
    N.vinyet(x, .9, 600, 700); N.butir(x, t);
  });

  // ================= KASUS 02 · BEL KAMAR 7 (Purworejo) — pilot P2, Bos 19 Des =================
  // Perbaikan dari review P1: tokoh tidak lagi bentuk polos — perawat (Sinta) punya profil wajah, jilbab berlipat, kerah seragam,
  // lengan & tangan, tepi cahaya hangat/dingin; makhluk bergaun pasien dengan kulit pucat, rambut basah, jari panjang.
  const VX = 600, VY = 900, FL = 700, LW = 1.5, LF = 1.25, LC = -1.35, ZE = 3.4;
  const P2 = (X, Y, z) => [VX + X * FL / z, VY + Y * FL / z];
  function poli(x, pts, isi) { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); if (isi) { x.fillStyle = isi; x.fill(); } }
  const TABUNG = [0.75, 1.2, 1.75, 2.4, 3.1];
  const PINTU2 = [{ z1: 2.5, z2: 3.0, s: -1, no: 8 }, { z1: 2.5, z2: 3.0, s: 1, no: 9 }, { z1: 1.45, z2: 2.0, s: -1, no: 10 }, { z1: 1.45, z2: 2.0, s: 1, no: 11 }];
  const kedipNeon = (t, i) => { const v = Math.sin(t * 37 + i * 3.1) * Math.sin(t * 5.3 + i); return v > .93 ? .35 : 1; };   // neon tua: sesekali meredup, bukan glitch
  function merahKedip(t, f = 1.6) { return .55 + .45 * Math.max(0, Math.sin(t * Math.PI * f)); }
  // makhluk bergaun pasien: terlalu tinggi, kulit pucat, gaun pucat, rambut basah menutup wajah, lengan sampai di bawah lutut
  N.pasien = (x, kx, ky, tinggi, miring, t, o = {}) => {
    const s = tinggi / 1000; x.save(); x.translate(kx, ky); x.scale(s * (o.balik ? -1 : 1), s);
    const kulit = o.kulit || 'rgb(150,164,160)', gelapKulit = 'rgb(70,82,80)';
    // kaki kurus pucat
    for (const k of [-1, 1]) { const g = x.createLinearGradient(k * 30, -380, k * 30, 0); g.addColorStop(0, gelapKulit); g.addColorStop(1, kulit);
      x.fillStyle = g; x.beginPath(); x.moveTo(k * 14, -380); x.lineTo(k * 40, -380); x.lineTo(k * 34, -20); x.lineTo(k * 46, 0); x.lineTo(k * 16, 0); x.lineTo(k * 20, -20); x.closePath(); x.fill(); }
    x.save(); x.translate(0, -380); x.rotate(o.condong || 0); x.translate(0, 380);
    // gaun pasien: pucat kebiruan, lipatan, ujung tak rata
    const gg = x.createLinearGradient(-90, -800, 90, -380); gg.addColorStop(0, o.gaun || 'rgb(168,186,190)'); gg.addColorStop(1, 'rgb(74,90,96)');
    x.fillStyle = gg; x.beginPath(); x.moveTo(-52, -800); x.lineTo(52, -800); x.bezierCurveTo(70, -640, 92, -500, 98, -370);
    for (let i = 0; i <= 8; i++) x.lineTo(98 - i * 24.5, -370 + (i % 2 ? 16 : 0) + Math.sin(t * 1.3 + i) * 4); x.bezierCurveTo(-92, -500, -70, -640, -52, -800); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(30,40,44,.45)'; x.lineWidth = 4; for (const fx of [-50, -18, 20, 52]) { x.beginPath(); x.moveTo(fx * .6, -780); x.quadraticCurveTo(fx * .9 + Math.sin(t + fx) * 4, -560, fx * 1.4, -380); x.stroke(); }
    x.strokeStyle = 'rgba(40,52,56,.6)'; x.lineWidth = 3; x.beginPath(); x.moveTo(-40, -800); x.lineTo(0, -760); x.lineTo(40, -800); x.stroke();   // kerah gaun
    // lengan sangat panjang + jari
    const ay = Math.sin(t * .7) * 6, ta = o.tangan || [[-1, 0], [1, 0]];
    for (const [k, angkat] of ta) {
      const ex = k * (96 + angkat * 60), ey = -230 - angkat * 260 + ay;
      x.strokeStyle = kulit; x.lineCap = 'round'; x.lineWidth = 20; x.beginPath(); x.moveTo(k * 50, -780); x.quadraticCurveTo(k * (110 + angkat * 40), -560 - angkat * 120, ex, ey); x.stroke();
      x.strokeStyle = 'rgba(40,50,50,.5)'; x.lineWidth = 6; x.beginPath(); x.moveTo(k * 56, -770); x.quadraticCurveTo(k * (116 + angkat * 40), -560 - angkat * 120, ex + k * 6, ey); x.stroke();
      x.strokeStyle = kulit; x.lineWidth = 6; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(ex, ey); x.quadraticCurveTo(ex + k * (6 + j * 6), ey + 50, ex + k * (j * 10 - 10), ey + 105 + j * 6); x.stroke(); }
    }
    // leher panjang + kepala miring + rambut basah
    x.save(); x.translate(0, -800); x.rotate(miring);
    x.fillStyle = kulit; x.fillRect(-12, -110, 24, 112);
    x.fillStyle = '#000'; x.beginPath(); x.ellipse(0, -165, 50, 66, 0, 0, 7); x.fill();
    // sisi wajah pucat terlihat sebagian (satu rongga mata gelap) di antara rambut
    x.fillStyle = kulit; x.beginPath(); x.ellipse(14, -150, 26, 48, .05, 0, 7); x.fill();
    x.fillStyle = '#000'; x.beginPath(); x.ellipse(18, -166, 11, 9, 0, 0, 7); x.fill();
    x.fillStyle = 'rgba(0,0,0,.8)'; x.beginPath(); x.ellipse(16, -118, 8, 10, 0, 0, 7); x.fill();
    x.fillStyle = '#000'; x.beginPath(); x.moveTo(-50, -190); x.bezierCurveTo(-10, -240, 30, -230, 46, -190); x.bezierCurveTo(10, -200, -4, -150, -6, -60); x.lineTo(-56, -40); x.closePath(); x.fill();
    x.strokeStyle = '#000'; x.lineCap = 'round';
    for (let j = 0; j < 12; j++) { const hx = -48 + j * 8.5; x.lineWidth = 3 + (j % 3); x.beginPath(); x.moveTo(hx, -200); x.quadraticCurveTo(hx + Math.sin(t * .8 + j) * 6, -60, hx * 1.2 + Math.sin(t * .5 + j) * 10, 80 + (j % 4) * 50); x.stroke(); }
    x.strokeStyle = 'rgba(190,220,225,.25)'; x.lineWidth = 2; for (const hx of [-40, -10, 30]) { x.beginPath(); x.moveTo(hx, -190); x.quadraticCurveTo(hx + 4, -40, hx * 1.2, 90); x.stroke(); }
    x.restore(); x.restore();
    x.restore();
  };
  // Sinta (perawat berjilbab) — profil menghadap kanan (arah 1) atau kiri (-1); duduk; wajah profil, kerah, lengan ke meja
  function perawat(x, cx, cy, s, o = {}) {
    const tepi = o.tepi || '255,190,120', a = o.arah || 1, nap = Math.sin((o.t || 0) * 1.6) * 3 * (o.napas == null ? 1 : o.napas);
    x.save(); x.translate(cx, cy); x.scale(s * a, s);
    // badan + seragam (lengan panjang), bahu turun naik pelan
    const gb = x.createLinearGradient(-160, -420, 160, 0); gb.addColorStop(0, '#0c1416'); gb.addColorStop(1, '#1d2b2e');
    x.fillStyle = gb; x.beginPath(); x.moveTo(-170, 0); x.bezierCurveTo(-175, -200, -150, -360 - nap, -60, -400 - nap); x.lineTo(70, -400 - nap); x.bezierCurveTo(150, -370 - nap, 160, -220, 150, 0); x.closePath(); x.fill();
    // lengan ke depan (ke meja)
    x.fillStyle = '#152124'; x.beginPath(); x.moveTo(60, -330 - nap); x.bezierCurveTo(140, -300, 210, -190, 300, -150); x.lineTo(310, -112); x.bezierCurveTo(200, -140, 110, -200, 40, -250); x.closePath(); x.fill();
    x.fillStyle = 'rgb(120,86,64)'; x.beginPath(); x.ellipse(318, -134, 30, 20, .2, 0, 7); x.fill();                       // tangan
    // jilbab: menutup kepala & jatuh ke bahu, lipatan
    x.fillStyle = '#0a1113'; x.beginPath(); x.moveTo(-120, -300 - nap); x.bezierCurveTo(-140, -420, -110, -560, -10, -580); x.bezierCurveTo(70, -590, 110, -540, 112, -470);
    x.lineTo(96, -380); x.bezierCurveTo(110, -340, 90, -310, 40, -300 - nap); x.closePath(); x.fill();
    // wajah profil (dahi–hidung–bibir–dagu) di dalam bukaan jilbab
    x.fillStyle = o.kulit || 'rgb(96,70,54)'; x.beginPath(); x.moveTo(62, -540); x.bezierCurveTo(92, -530, 100, -505, 100, -488); x.lineTo(122, -458); x.lineTo(104, -448);
    x.quadraticCurveTo(110, -436, 104, -428); x.quadraticCurveTo(110, -418, 100, -406); x.quadraticCurveTo(92, -384, 64, -386); x.bezierCurveTo(48, -420, 46, -500, 62, -540); x.fill();
    x.strokeStyle = `rgba(${tepi},.85)`; x.lineWidth = 4; x.beginPath(); x.moveTo(62, -540); x.bezierCurveTo(92, -530, 100, -505, 100, -488); x.lineTo(122, -458); x.lineTo(104, -448);
    x.quadraticCurveTo(110, -436, 104, -428); x.quadraticCurveTo(110, -418, 100, -406); x.quadraticCurveTo(92, -384, 64, -386); x.stroke();
    x.strokeStyle = 'rgba(0,0,0,.7)'; x.lineWidth = 3; x.beginPath(); x.moveTo(78, o.melotot ? -500 : -497); x.lineTo(94, o.melotot ? -501 : -495); x.stroke();   // kelopak mata
    if (o.melotot) { x.fillStyle = 'rgba(230,230,220,.8)'; x.beginPath(); x.arc(88, -497, 3, 0, 7); x.fill(); }
    // lipatan jilbab + tepi cahaya
    x.strokeStyle = 'rgba(0,0,0,.5)'; x.lineWidth = 3; for (const k of [0, 1, 2]) { x.beginPath(); x.moveTo(-60 + k * 30, -560); x.quadraticCurveTo(-90 + k * 30, -420, -70 + k * 40, -310); x.stroke(); }
    x.strokeStyle = `rgba(${tepi},.6)`; x.lineWidth = 5; x.beginPath(); x.moveTo(-10, -580); x.bezierCurveTo(70, -590, 110, -540, 112, -470); x.stroke();
    x.beginPath(); x.moveTo(70, -400 - nap); x.bezierCurveTo(150, -370 - nap, 160, -220, 150, 0); x.strokeStyle = `rgba(${tepi},.35)`; x.stroke();
    // kerah seragam + papan nama kecil
    x.strokeStyle = 'rgba(200,210,205,.35)'; x.lineWidth = 4; x.beginPath(); x.moveTo(20, -300); x.lineTo(70, -250); x.stroke();
    if (!o.tanpaNama) { x.fillStyle = 'rgba(210,215,205,.35)'; x.fillRect(80, -230, 44, 14); }
    x.restore();
  }
  // Sinta dari belakang (jilbab + bahu), tepi cahaya
  function perawatBelakang(x, cx, cy, s, o = {}) {
    const tepi = o.tepi || '150,200,215', nap = Math.sin((o.t || 0) * 1.6) * 3;
    x.save(); x.translate(cx, cy); x.scale(s, s);
    x.fillStyle = '#081012'; x.beginPath(); x.moveTo(-230, 0); x.bezierCurveTo(-230, -170, -190, -290 - nap, -90, -320 - nap); x.lineTo(90, -320 - nap); x.bezierCurveTo(190, -290 - nap, 230, -170, 230, 0); x.closePath(); x.fill();
    x.fillStyle = '#0b1416'; x.beginPath(); x.moveTo(-150, -260 - nap); x.bezierCurveTo(-170, -420, -110, -540, 0, -545); x.bezierCurveTo(110, -540, 170, -420, 150, -260 - nap); x.bezierCurveTo(60, -230, -60, -230, -150, -260 - nap); x.fill();
    x.strokeStyle = 'rgba(0,0,0,.55)'; x.lineWidth = 3; for (const k of [-60, -20, 25, 65]) { x.beginPath(); x.moveTo(k * .5, -530); x.quadraticCurveTo(k * 1.4, -400, k * 1.8, -250); x.stroke(); }
    x.strokeStyle = `rgba(${tepi},.6)`; x.lineWidth = 5; x.beginPath(); x.moveTo(-150, -260); x.bezierCurveTo(-170, -420, -110, -540, 0, -545); x.bezierCurveTo(110, -540, 170, -420, 150, -260); x.stroke();
    x.strokeStyle = `rgba(${tepi},.3)`; x.beginPath(); x.moveTo(-230, 0); x.bezierCurveTo(-230, -170, -190, -290, -90, -320); x.stroke();
    x.restore();
  }
  // lorong rumah sakit (perspektif satu titik): neon di plafon, cat hijau bawah, pegangan tangan, pintu 8–11 di sisi, pintu 7 di ujung
  function lorong(x, t, o = {}) {
    const ny = o.nyala || (i => kedipNeon(t, i)), merah = o.merah || {};
    N.langit(x, '#060c0d', '#030607');
    poli(x, [P2(-LW, LC, .45), P2(LW, LC, .45), P2(LW, LC, ZE), P2(-LW, LC, ZE)], '#0c1517');
    poli(x, [P2(-LW, LF, .45), P2(LW, LF, .45), P2(LW, LF, ZE), P2(-LW, LF, ZE)], '#0d1819');
    for (const s of [-1, 1]) {
      poli(x, [P2(s * LW, LC, .45), P2(s * LW, LC, ZE), P2(s * LW, LF, ZE), P2(s * LW, LF, .45)], s < 0 ? '#16231f' : '#131f1c');
      poli(x, [P2(s * LW, .3, .45), P2(s * LW, .3, ZE), P2(s * LW, LF, ZE), P2(s * LW, LF, .45)], 'rgba(34,64,54,.7)');
      x.strokeStyle = 'rgba(150,180,170,.18)'; x.lineWidth = 3; x.beginPath(); x.moveTo(...P2(s * LW, .22, .45)); x.lineTo(...P2(s * LW, .22, ZE)); x.stroke();   // pegangan tangan
    }
    x.strokeStyle = 'rgba(120,150,150,.06)'; x.lineWidth = 2; for (let i = 0; i < 9; i++) { const zz = .5 + i * .35; x.beginPath(); x.moveTo(...P2(-LW, LF, zz)); x.lineTo(...P2(LW, LF, zz)); x.stroke(); }   // ubin lantai
    poli(x, [P2(-LW, LC, ZE), P2(LW, LC, ZE), P2(LW, LF, ZE), P2(-LW, LF, ZE)], '#111c1c');
    // pintu 7 di ujung
    const b7 = o.buka7 || 0, d0 = P2(-.48, -.85, ZE), d1 = P2(.48, LF, ZE), dw = d1[0] - d0[0], dh = d1[1] - d0[1];
    if (b7 > 0) { x.fillStyle = '#010203'; x.fillRect(d0[0], d0[1], dw, dh);
      if (o.dalam7) { N.cahaya(x, d0[0] + dw / 2, d0[1] + dh * .5, dw * 1.1, '160,205,220', .3 * o.dalam7); x.fillStyle = `rgba(90,125,135,${Math.min(.8, .35 * o.dalam7)})`; x.fillRect(d0[0], d0[1], dw, dh); x.fillStyle = `rgba(170,190,190,${.5 * o.dalam7})`; x.fillRect(d0[0] + dw * .15, d0[1] + dh * .68, dw * .7, dh * .1); x.fillStyle = `rgba(20,30,32,${o.dalam7})`; x.fillRect(d0[0] + dw * .18, d0[1] + dh * .78, 6, dh * .2); x.fillRect(d0[0] + dw * .8, d0[1] + dh * .78, 6, dh * .2); }
      x.fillStyle = '#1f2d2d'; x.fillRect(d0[0], d0[1], dw * (1 - b7) * .9 + 4, dh); }
    else { x.fillStyle = '#203030'; x.fillRect(d0[0], d0[1], dw, dh); x.strokeStyle = 'rgba(0,0,0,.6)'; x.lineWidth = 3; x.strokeRect(d0[0], d0[1], dw, dh);
      x.fillStyle = 'rgba(150,180,185,.25)'; x.fillRect(d0[0] + dw * .3, d0[1] + dh * .12, dw * .4, dh * .2);
      if (o.rantai !== false) { x.strokeStyle = 'rgba(170,175,165,.6)'; x.lineWidth = 3; x.beginPath(); x.moveTo(d0[0] + dw * .62, d0[1] + dh * .5); x.quadraticCurveTo(d0[0] + dw * .8, d0[1] + dh * .6, d0[0] + dw * .95, d0[1] + dh * .5); x.stroke(); } }
    N.teks(x, '7', d0[0] + dw / 2, d0[1] - 16, 34, .85);
    const m7 = merah[7] || 0, l7 = P2(0, -1.05, ZE);
    x.fillStyle = m7 > .05 ? `rgba(255,40,30,${.4 + .6 * m7})` : '#2a1010'; x.fillRect(l7[0] - 14, l7[1] - 7, 28, 14); if (m7 > .05) N.cahaya(x, l7[0], l7[1], 160, '255,40,30', .55 * m7);
    if (o.sosok7) o.sosok7(x, d0, dw, dh);
    if (o.jari7) { const ex = d0[0] + dw * (1 - b7) * .9 + 4; x.save(); x.translate(ex + 34, d0[1] + dh * .42); x.scale(-.42, .42); tanganPucat(x, 0, 0, 1, .15, t); x.restore(); N.cahaya(x, ex, d0[1] + dh * .45, 110, '190,210,205', .22); }
    // pintu samping 8–11
    for (const p of PINTU2) { const a = P2(p.s * LW, -.8, p.z1), b = P2(p.s * LW, -.8, p.z2), c = P2(p.s * LW, LF, p.z2), d = P2(p.s * LW, LF, p.z1);
      poli(x, [a, b, c, d], '#0b1314'); x.strokeStyle = 'rgba(120,150,150,.2)'; x.lineWidth = 3; x.stroke();
      if (o.celah11 && p.no == 11) { poli(x, [a, P2(p.s * LW, -.8, p.z1 + .12), P2(p.s * LW, LF, p.z1 + .12), d], '#000'); }
      const m = merah[p.no] || 0, lp_ = P2(p.s * (LW - .02), -1.0, (p.z1 + p.z2) / 2);
      x.fillStyle = m > .05 ? `rgba(255,40,30,${.4 + .6 * m})` : '#2a1010'; x.fillRect(lp_[0] - 10, lp_[1] - 5, 20, 10); if (m > .05) N.cahaya(x, lp_[0], lp_[1], 150 * 2 / p.z1, '255,40,30', .55 * m);
      const np = P2(p.s * LW, -.92, (p.z1 + p.z2) / 2); N.teks(x, String(p.no), np[0] - p.s * 6, np[1], 46 / p.z1, .7); }
    // neon: tabung, cahaya di dinding & genangan di lantai
    TABUNG.forEach((z, i) => { const b = ny(i); const a = P2(-.35, LC, z), c = P2(.35, LC, z);
      x.fillStyle = b > .1 ? `rgba(225,245,235,${.35 + .6 * b})` : 'rgba(40,52,52,.9)'; x.fillRect(a[0], a[1], c[0] - a[0], Math.max(4, 22 / z));
      if (b > .1) { N.cahaya(x, (a[0] + c[0]) / 2, a[1] + 10, 520 / z, '190,230,220', .42 * b); const f = P2(0, LF, z); x.save(); x.globalCompositeOperation = 'screen';
        const g = x.createRadialGradient(f[0], f[1], 0, f[0], f[1], 600 / z); g.addColorStop(0, `rgba(160,205,195,${.22 * b})`); g.addColorStop(1, 'rgba(160,205,195,0)'); x.fillStyle = g; x.beginPath(); x.ellipse(f[0], f[1], 600 / z, 150 / z, 0, 0, 7); x.fill(); x.restore(); } });
  }
  function selesaiNoir(x, t, kuat = .86, cx = 600, cy = 900, debu = true) { if (debu) N.debu(x, t, .3, '200,225,215', 6); N.vinyet(x, kuat, cx, cy); N.butir(x, t); }
  // sosok di ambang pintu 7
  const sosokPintu = (t, condong = 0) => (x, d0, dw, dh) => { x.save(); x.beginPath(); x.rect(d0[0] + dw * .1, d0[1] - dh * .3, dw * 1.3, dh * 1.4); x.clip();
    N.pasien(x, d0[0] + dw * .62, d0[1] + dh, dh * 1.18, .55 + .05 * Math.sin(t * .6), t, { condong, tangan: [[-1, .9], [1, 0]] }); x.restore(); };

  adegan('kasus02_hook', (el, t, s, u) => {        // HOOK: lorong neon, pintu kamar 7 terbuka, lampu merah berkedip, sosok bergaun pasien terlalu tinggi di ambang pintu
    const x = ctx(el), lt = t - s.a;
    x.save(); x.translate(600, 1050); x.scale(1.55, 1.55); x.translate(-600, -880);
    lorong(x, t, { buka7: .62, dalam7: 1.6, merah: { 7: merahKedip(t) }, sosok7: sosokPintu(t), jari7: false }); x.restore();
    N.kabut(x, t, 700, 600, .16, '', 8, [0, 2]); selesaiNoir(x, t, .8, 600, 880);
  });
  adegan('kasus02_meja', (el, t, s, u) => {        // meja perawat: Sinta sendirian, lampu meja hangat, panel bel, jam dinding; lorong gelap di kiri
    const x = ctx(el), terang = o2k(t); mejaPerawat(x, t, terang, {}); perawat(x, 520, 1500, 1.25, { t, tepi: '255,190,120' });
    selesaiNoir(x, t, .86, 700, 1100);
  });
  function o2k(t) { return .9 + .1 * Math.sin(t * 7.3) * Math.sin(t * 2.1); }
  function jamDinding(x, cx, cy, r, t, jam = 1, menit = 7) {
    x.fillStyle = 'rgba(200,205,195,.75)'; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.strokeStyle = '#111'; x.lineWidth = r * .08; x.stroke();
    x.strokeStyle = '#222'; x.lineWidth = 2; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; x.beginPath(); x.moveTo(cx + Math.sin(a) * r * .82, cy - Math.cos(a) * r * .82); x.lineTo(cx + Math.sin(a) * r * .92, cy - Math.cos(a) * r * .92); x.stroke(); }
    const ah = (jam + menit / 60) / 12 * 6.283, am = menit / 60 * 6.283, as = Math.floor(t) / 60 * 6.283;
    x.lineCap = 'round'; x.strokeStyle = '#0a0a0a'; x.lineWidth = r * .09; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.sin(ah) * r * .5, cy - Math.cos(ah) * r * .5); x.stroke();
    x.lineWidth = r * .06; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.sin(am) * r * .78, cy - Math.cos(am) * r * .78); x.stroke();
    x.strokeStyle = '#8a1a14'; x.lineWidth = r * .025; x.beginPath(); x.moveTo(cx, cy); x.lineTo(cx + Math.sin(as) * r * .85, cy - Math.cos(as) * r * .85); x.stroke();
  }
  // panel bel pasien kecil (dilihat di meja)
  function panelKecil(x, px, py, k, t, aktif = {}) {
    x.save(); x.translate(px, py); x.scale(k, k);
    x.fillStyle = '#c9c6bb'; x.fillRect(0, 0, 300, 150); x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(0, 140, 300, 10);
    for (let i = 0; i < 12; i++) { const n = i + 1, cx = 30 + (i % 6) * 48, cy = 45 + Math.floor(i / 6) * 60, m = aktif[n] || 0;
      x.fillStyle = m > .05 ? `rgba(255,50,35,${.45 + .55 * m})` : '#5a2a26'; x.beginPath(); x.arc(cx, cy, 13, 0, 7); x.fill(); if (m > .05) N.cahaya(x, cx, cy, 80, '255,50,35', .6 * m); }
    x.restore();
  }
  function mejaPerawat(x, t, terang, o = {}) {
    N.langit(x, '#141d1c', '#070b0b');
    // dinding belakang + papan pengumuman + jam
    x.fillStyle = 'rgba(34,62,52,.55)'; x.fillRect(0, 1000, W, 400);
    x.fillStyle = '#0d1414'; x.fillRect(640, 420, 360, 260); x.fillStyle = 'rgba(200,200,190,.12)'; for (let i = 0; i < 5; i++) x.fillRect(670 + (i % 3) * 105, 450 + Math.floor(i / 3) * 110, 80, 90);
    jamDinding(x, 300, 520, 95, t, 1, o.menit || 7);
    // lorong gelap di kiri (bukaan)
    x.fillStyle = '#020405'; x.fillRect(0, 640, 210, 760); const f = (o.jauh || 0); if (f) N.cahaya(x, 105, 900, 200, '190,230,220', .25 * f);
    // meja konter
    x.fillStyle = '#1a2222'; x.fillRect(0, 1400, W, 70); x.fillStyle = '#0b1010'; x.fillRect(0, 1470, W, H - 1470);
    // lampu meja (leher angsa) + cahaya hangat
    x.strokeStyle = '#090c0c'; x.lineWidth = 12; x.beginPath(); x.moveTo(1010, 1400); x.quadraticCurveTo(1060, 1200, 930, 1130); x.stroke();
    x.fillStyle = '#0a0d0d'; x.beginPath(); x.moveTo(880, 1100); x.lineTo(990, 1120); x.lineTo(960, 1190); x.lineTo(860, 1170); x.closePath(); x.fill();
    const hangat = terang * (o.dingin ? 1 - o.dingin : 1);
    if (hangat > .02) { N.cahaya(x, 910, 1200, 700, '255,175,95', .55 * hangat); x.save(); x.globalCompositeOperation = 'screen'; x.fillStyle = `rgba(255,190,120,${.22 * hangat})`; x.beginPath(); x.moveTo(870, 1180); x.lineTo(960, 1195); x.lineTo(1150, 1400); x.lineTo(640, 1400); x.closePath(); x.fill(); x.restore(); }
    if (o.dingin) N.cahaya(x, 910, 1200, 700, '150,200,220', .35 * o.dingin);
    // map, buku, monitor redup, panel bel
    x.fillStyle = '#26302f'; x.fillRect(660, 1350, 150, 50); x.fillStyle = '#1b2423'; x.fillRect(680, 1335, 140, 18);
    panelKecil(x, 820, 1330, .55, t, o.aktif || {});
  }
  adegan('kasus02_pintu7', (el, t, s, u) => {       // pintu kamar 7 dari depan: angka 7, jendela kecil → ranjang kosong, rantai + gembok
    const x = ctx(el), lt = t - s.a; pintuDepan(x, t, { zoom: 1 + .0 * lt });
    selesaiNoir(x, t, .84, 600, 900);
  });
  adegan('kasus02_gembok', (el, t, s, u) => {       // close: rantai & gembok di gagang pintu 7
    const x = ctx(el); x.save(); x.translate(780, 1180); x.scale(2.3, 2.3); x.translate(-780, -1180); pintuDepan(x, t, {}); x.restore();
    selesaiNoir(x, t, .86, 600, 900);
  });
  function pintuDepan(x, t, o = {}) {
    N.langit(x, '#101a1a', '#060a0a'); x.fillStyle = 'rgba(34,62,52,.6)'; x.fillRect(0, 1250, W, 500); x.fillStyle = '#0b1212'; x.fillRect(0, 1750, W, H - 1750);
    N.cahaya(x, 600, 200, 900, '190,230,220', .3 * kedipNeon(t, 2));
    x.fillStyle = '#05090a'; x.fillRect(250, 330, 700, 1430);                                     // kusen
    const g = x.createLinearGradient(270, 0, 930, 0); g.addColorStop(0, '#26393a'); g.addColorStop(1, '#162324'); x.fillStyle = g; x.fillRect(275, 350, 650, 1400);
    x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 6; x.strokeRect(330, 420, 540, 480); x.strokeRect(330, 980, 540, 680);
    // jendela kecil → ranjang kosong di dalam, cahaya dingin
    x.fillStyle = '#081011'; x.fillRect(450, 470, 300, 330); x.save(); x.beginPath(); x.rect(450, 470, 300, 330); x.clip();
    N.cahaya(x, 640, 560, 260, '150,200,215', .4); x.fillStyle = 'rgba(190,205,205,.55)'; x.fillRect(470, 690, 260, 40); x.fillStyle = 'rgba(160,175,175,.35)'; x.fillRect(470, 660, 70, 34);
    x.fillStyle = '#0a1213'; x.fillRect(480, 730, 10, 70); x.fillRect(710, 730, 10, 70); x.strokeStyle = 'rgba(150,170,170,.4)'; x.lineWidth = 4; x.beginPath(); x.moveTo(470, 640); x.lineTo(470, 730); x.stroke();
    x.restore(); x.strokeStyle = 'rgba(190,210,210,.3)'; x.lineWidth = 4; x.strokeRect(450, 470, 300, 330);
    // pelat nomor
    x.fillStyle = 'rgba(210,205,190,.85)'; x.fillRect(510, 860, 180, 100); x.save(); x.font = '700 84px P, Poppins, sans-serif'; x.textAlign = 'center'; x.fillStyle = '#121212'; x.fillText(o.no || '7', 600, 940); x.restore();
    if (o.celah) { x.fillStyle = '#000'; x.fillRect(895, 350, 30 + 40 * o.celah, 1400); x.fillStyle = '#05090a'; x.fillRect(925 + 40 * o.celah, 330, 25, 1430); }
    // gagang + rantai + gembok
    x.fillStyle = '#b9b5a8'; x.fillRect(760, 1150, 90, 22); x.fillRect(760, 1130, 18, 60);
    if (o.rantai !== false) {
    x.strokeStyle = 'rgba(175,178,170,.85)'; x.lineWidth = 9; for (let i = 0; i < 9; i++) { const yy = 1110 + i * 22; x.beginPath(); x.ellipse(i % 2 ? 790 : 812, yy, 16, 10, i % 2 ? 0 : 1.57, 0, 7); x.stroke(); }
    x.fillStyle = '#8f8a7a'; x.beginPath(); x.roundRect ? x.roundRect(760, 1310, 90, 80, 10) : x.rect(760, 1310, 90, 80); x.fill(); x.strokeStyle = '#8f8a7a'; x.lineWidth = 10; x.beginPath(); x.arc(805, 1310, 28, 3.14, 0); x.stroke();
    x.fillStyle = '#222'; x.beginPath(); x.arc(805, 1345, 8, 0, 7); x.fill(); x.fillRect(801, 1345, 8, 22); }
    // lampu merah di atas pintu
    const m = o.merah || 0; x.fillStyle = m > .05 ? `rgba(255,40,30,${.4 + .6 * m})` : '#2a1010'; x.fillRect(560, 250, 80, 36); if (m > .05) N.cahaya(x, 600, 268, 380, '255,40,30', .6 * m);
  }
  adegan('kasus02_jam', (el, t, s, u) => {          // jam dinding 01.07, jarum detik berjalan; bel mulai berbunyi
    const x = ctx(el); N.langit(x, '#121b1a', '#070b0b'); N.cahaya(x, 600, 300, 900, '190,230,220', .25);
    jamDinding(x, 600, 900, 340, t, 1, 7); x.fillStyle = 'rgba(0,0,0,.25)'; x.beginPath(); x.ellipse(620, 1270, 300, 40, 0, 0, 7); x.fill();
    selesaiNoir(x, t, .86, 600, 900);
  });
  adegan('kasus02_lampu7', (el, t, s, u) => {       // ujung lorong lebih dekat: lampu merah di atas pintu 7 berkedip, rantai masih terpasang
    const x = ctx(el); x.save(); x.translate(600, 780); x.scale(1.9, 1.9); x.translate(-600, -780);
    lorong(x, t, { merah: { 7: merahKedip(t, 2) } }); x.restore(); selesaiNoir(x, t, .86, 600, 800);
  });
  function panelBesar(x, t, aktif = {}, o = {}) {
    N.langit(x, '#1a1612', '#080706'); N.cahaya(x, 980, 300, 900, '255,175,95', .4 * (o.hangat == null ? 1 : o.hangat));
    x.fillStyle = '#100d0b'; x.fillRect(0, 1300, W, H - 1300);
    x.fillStyle = '#cfcabd'; x.fillRect(150, 340, 900, 760); x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(150, 1080, 900, 20);
    x.save(); x.font = '700 40px P, Poppins, sans-serif'; x.textAlign = 'left'; x.fillStyle = 'rgba(40,40,36,.8)'; x.fillText('PANGGILAN PASIEN', 200, 405); x.restore();
    for (let i = 0; i < 12; i++) { const n = i + 1, cx = 270 + (i % 4) * 220, cy = 530 + Math.floor(i / 4) * 210, m = aktif[n] || 0;
      x.fillStyle = '#9b968a'; x.beginPath(); x.arc(cx, cy, 66, 0, 7); x.fill();
      x.fillStyle = m > .05 ? `rgba(255,45,30,${.45 + .55 * m})` : '#5b2b26'; x.beginPath(); x.arc(cx, cy, 52, 0, 7); x.fill();
      if (m > .05) N.cahaya(x, cx, cy, 260, '255,45,30', .65 * m);
      x.save(); x.font = '700 56px P, Poppins, sans-serif'; x.textAlign = 'center'; x.fillStyle = m > .05 ? 'rgba(255,240,230,.95)' : 'rgba(30,20,18,.85)'; x.fillText(String(n), cx, cy + 20); x.restore(); }
    if (o.jari != null) { const j = o.jari, tx = 270 + 2 * 220, ty = 530 + 210, ox = 70 * (1 - j), oy = 90 * (1 - j);   // tangan (siluet hangat) dari kanan bawah, telunjuk menekan tombol 7
      x.save(); x.lineCap = 'round'; x.strokeStyle = '#0d0907'; x.lineWidth = 150; x.beginPath(); x.moveTo(1300, 1500); x.lineTo(tx + 190 + ox, ty + 230 + oy); x.stroke();
      x.lineWidth = 120; x.beginPath(); x.moveTo(tx + 200 + ox, ty + 240 + oy); x.lineTo(tx + 120 + ox, ty + 200 + oy); x.stroke();
      x.lineWidth = 46; x.beginPath(); x.moveTo(tx + 130 + ox, ty + 170 + oy); x.lineTo(tx + 18 + ox, ty + 22 + oy); x.stroke();          // telunjuk
      x.lineWidth = 40; for (const [dx, dy] of [[150, 230], [170, 268]]) { x.beginPath(); x.moveTo(tx + dx + 40 + ox, ty + dy + oy); x.lineTo(tx + dx - 30 + ox, ty + dy + 30 + oy); x.stroke(); }   // jari terlipat
      x.strokeStyle = 'rgba(255,180,110,.5)'; x.lineWidth = 5; x.beginPath(); x.moveTo(tx + 4 + ox, ty + 12 + oy); x.lineTo(tx + 112 + ox, ty + 158 + oy); x.lineTo(tx + 230 + ox, ty + 180 + oy); x.lineTo(1300, 1420); x.stroke(); x.restore(); }
  }
  adegan('kasus02_panel7', (el, t, s, u) => { const x = ctx(el); panelBesar(x, t, { 7: merahKedip(t, 2) }); selesaiNoir(x, t, .84, 600, 1000); });
  adegan('kasus02_panel8', (el, t, s, u) => { const x = ctx(el); panelBesar(x, t, { 8: merahKedip(t, 2.4) }); selesaiNoir(x, t, .84, 600, 1000); });
  adegan('kasus02_panel910', (el, t, s, u) => { const x = ctx(el), lt = t - s.a; panelBesar(x, t, lt < 1.1 ? { 9: merahKedip(t, 2.6) } : { 10: merahKedip(t, 2.8) }, { hangat: .8 }); selesaiNoir(x, t, .86, 600, 1000); });
  adegan('kasus02_panel11', (el, t, s, u) => { const x = ctx(el); panelBesar(x, t, { 11: merahKedip(t, 3.2) }, { hangat: .6 }); selesaiNoir(x, t, .88, 600, 1000); });
  adegan('kasus02_tombol', (el, t, s, u) => {       // jari menekan tombol 7 → lampu merah padam
    const x = ctx(el), lt = t - s.a, tekan = eio(lt / .9), mati = lt > .95;
    panelBesar(x, t, mati ? {} : { 7: merahKedip(t, 2) }, { jari: tekan }); selesaiNoir(x, t, .84, 600, 1000);
  });
  adegan('kasus02_belakang', (el, t, s, u) => {     // Sinta dari belakang di meja, menatap lorong panjang ke pintu 7 (masih tertutup)
    const x = ctx(el); lorong(x, t, { merah: {} });
    x.fillStyle = '#0b1010'; x.fillRect(0, 1640, W, H - 1640); x.fillStyle = '#1a2222'; x.fillRect(0, 1620, W, 30);
    N.cahaya(x, 1050, 1560, 500, '255,175,95', .35); perawatBelakang(x, 600, 1700, 1.25, { t, tepi: '255,190,120' });
    selesaiNoir(x, t, .84, 600, 1000);
  });
  adegan('kasus02_profil', (el, t, s, u) => {       // dekat: profil Sinta, lampu meja hangat, napas tertahan
    const x = ctx(el); N.langit(x, '#151b1a', '#060909'); N.cahaya(x, 1100, 1000, 900, '255,175,95', .5 * o2k(t));
    x.fillStyle = '#020405'; x.fillRect(0, 300, 260, 1500);
    perawat(x, 420, 2000, 2.6, { t, tepi: '255,190,120', melotot: (t - s.a) > 1.2 }); selesaiNoir(x, t, .86, 700, 900);
  });
  adegan('kasus02_janggal', (el, t, s, u) => {      // DETAIL JANGGAL: lorong lebar, pintu 7 yang dirantai kini terbuka sedikit, jari pucat panjang di tepinya (tidak disebut)
    const x = ctx(el); lorong(x, t, { buka7: .22, jari7: true, merah: {} }); selesaiNoir(x, t, .84, 600, 900);
  });
  adegan('kasus02_padam', (el, t, s, u) => {        // neon padam satu per satu dari ujung ke dekat kamera; lampu merah 9 & 10 menyala
    const x = ctx(el), lt = t - s.a;
    lorong(x, t, { buka7: .55, nyala: i => kedipNeon(t, i) * (1 - cl((lt - .25 - (4 - i) * .6) / .3)), merah: { 9: merahKedip(t, 2.6), 10: merahKedip(t, 2.6) } });
    selesaiNoir(x, t, .88, 600, 900);
  });
  adegan('kasus02_pintu11', (el, t, s, u) => {      // pintu kamar 11 di samping meja perawat: terbuka sedikit, celah gelap, lampu merah berkedip
    const x = ctx(el), lt = t - s.a; pintuDepan(x, t, { no: '11', rantai: false, celah: .5 + .5 * eio(lt / 1.5), merah: merahKedip(t, 3.2) });
    x.fillStyle = '#0b1010'; x.fillRect(0, 1700, W, H - 1700); x.fillStyle = '#1a2222'; x.fillRect(0, 1680, W, 30); N.cahaya(x, 1150, 1650, 400, '255,175,95', .25);
    selesaiNoir(x, t, .9, 650, 900);
  });
  adegan('kasus02_beku', (el, t, s, u) => {         // Sinta membeku; lampu meja berkedip lalu dingin; uap napas
    const x = ctx(el), lt = t - s.a, dg = cl((lt - .4) / .8);
    mejaPerawat(x, t, o2k(t) * (lt < .9 ? .7 + .3 * Math.cos(lt * 14) : 1), { dingin: dg, jauh: 0 });
    perawat(x, 520, 1500, 1.25, { t, tepi: dg > .5 ? '150,200,220' : '255,190,120', melotot: true, napas: 0 });
    x.save(); x.strokeStyle = `rgba(210,230,235,${.25 * dg})`; x.lineWidth = 4; for (let j = 0; j < 3; j++) { const p = (lt * .6 + j / 3) % 1; x.globalAlpha = 1 - p; x.beginPath(); x.arc(680 + p * 60, 900 - p * 80, 12 + p * 26, -1, 1); x.stroke(); } x.restore();
    selesaiNoir(x, t, .88, 650, 1000);
  });
  function tanganPucat(x, cx, cy, k, rot, t) {      // tangan pucat kurus, 4 jari panjang beruas, menjuntai di atas bahu
    x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(k, k);
    const kul = 'rgb(142,156,150)', bay = 'rgba(30,40,38,.6)';
    const gp = x.createLinearGradient(-150, 0, 20, 0); gp.addColorStop(0, 'rgba(60,72,70,0)'); gp.addColorStop(.5, 'rgb(96,110,106)'); gp.addColorStop(1, kul); x.fillStyle = gp; x.beginPath(); x.moveTo(-150, -22); x.quadraticCurveTo(-60, -50, 10, -36); x.lineTo(18, 26); x.quadraticCurveTo(-60, 24, -150, 14); x.closePath(); x.fill();   // pergelangan & punggung tangan
    x.lineCap = 'round';
    [[-10, 1.0], [8, 1.12], [24, 1.05], [38, .85]].forEach(([dy, p], j) => { const L = 150 * p, a = .9 + j * .08 + Math.sin(t * 1.5 + j) * .03;
      const x1 = 10 + Math.cos(-.2) * L * .45, y1 = dy + 10 + Math.sin(-.2) * L * .45, x2 = x1 + Math.cos(a) * L * .55, y2 = y1 + Math.sin(a) * L * .55;
      x.strokeStyle = kul; x.lineWidth = 15 - j; x.beginPath(); x.moveTo(5, dy); x.lineTo(x1, y1); x.lineTo(x2, y2); x.stroke();
      x.fillStyle = bay; x.beginPath(); x.arc(x1, y1, 6, 0, 7); x.fill(); x.fillStyle = 'rgba(70,80,76,.9)'; x.beginPath(); x.ellipse(x2, y2, 6, 4, a, 0, 7); x.fill(); });
    x.strokeStyle = bay; x.lineWidth = 3; for (let j = 0; j < 3; j++) { x.beginPath(); x.moveTo(-120 + j * 30, -40); x.lineTo(-10 + j * 6, -10 + j * 10); x.stroke(); }
    x.restore();
  }
  adegan('kasus02_wajah', (el, t, s, u) => {        // HANTAMAN: dari balik bahu Sinta muncul wajah pucat tanpa mata (separuh dalam gelap, rambut basah melintang), tangan pucat di bahunya
    const x = ctx(el), lt = t - s.a; N.langit(x, '#0b1315', '#020405'); N.cahaya(x, 380, 520, 700, '150,200,215', .3);
    const muncul = eo(lt / .18); x.save(); x.translate(400 + 320 * (1 - muncul), 900); x.scale(1 + .1 * eo(lt / .5), 1 + .1 * eo(lt / .5)); x.translate(-400, -900);
    wajahPucat(x, 400, 860, .95, -.38, t, { pantul: 0, rongga: .7 });
    x.save(); x.translate(400, 860); x.rotate(-.38); x.scale(.95, .95); const gv = x.createRadialGradient(-40, -120, 40, 0, 40, 300); gv.addColorStop(0, 'rgba(10,20,22,0)'); gv.addColorStop(1, 'rgba(10,20,22,.55)'); x.fillStyle = gv; x.beginPath(); x.ellipse(0, 10, 200, 285, 0, 0, 7); x.fill(); x.restore();
    x.save(); x.translate(400, 860); x.rotate(-.38); x.scale(.95, .95);
    x.fillStyle = 'rgb(58,70,68)'; x.beginPath(); x.ellipse(0, 182, 40, 54, 0, 0, 7); x.fill(); x.fillStyle = '#020303'; x.beginPath(); x.ellipse(0, 188, 26, 44, 0, 0, 7); x.fill();   // mulut menganga
    const gs = x.createLinearGradient(-60, 0, 220, 0); gs.addColorStop(0, 'rgba(2,4,5,0)'); gs.addColorStop(1, 'rgba(2,4,5,.92)'); x.fillStyle = gs; x.fillRect(-60, -300, 300, 620);   // separuh kanan tenggelam gelap
    x.strokeStyle = '#000'; x.lineCap = 'round'; [[-120, -240, -40, 40, -70, 330, 9], [-30, -250, 30, -60, 10, 300, 6], [60, -250, 20, 0, 90, 320, 7]].forEach(([a, b, c, d, e, f, w]) => { x.lineWidth = w; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(c + Math.sin(t * .8) * 4, d, e, f); x.stroke(); });
    x.restore(); x.restore();
    perawat(x, 690, 2000, 2.25, { t, tepi: '150,200,220', melotot: true, napas: 0, kulit: 'rgb(84,70,62)' });
    tanganPucat(x, 560, 1360, 1.5, -.15, t);
    x.save(); x.strokeStyle = 'rgba(210,230,235,.22)'; x.lineWidth = 4; for (let j = 0; j < 3; j++) { const p = (lt * .8 + j / 3) % 1; x.globalAlpha = 1 - p; x.beginPath(); x.arc(560 + p * 120, 1060 + p * 40, 14 + p * 30, -1, 1); x.stroke(); } x.restore();
    selesaiNoir(x, t, .8, 480, 900, false);
  });
  adegan('kasus02_pintu7buka', (el, t, s, u) => {   // lorong: pintu 7 terbuka lebar, kosong, ranjang terlihat, rantai tergantung
    const x = ctx(el); x.save(); x.translate(600, 800); x.scale(1.5, 1.5); x.translate(-600, -800);
    lorong(x, t, { buka7: 1, dalam7: 1.7, rantai: false, nyala: i => (i >= 3 ? kedipNeon(t, i) * .7 : 0) }); x.restore(); selesaiNoir(x, t, .88, 600, 800);
  });
  adegan('kasus02_twist', (el, t, s, u) => {        // TWIST: Sinta di meja, makhluk bergaun pasien membungkuk dari belakang; jauh di ujung lorong kamar 7 terbuka & kosong
    const x = ctx(el), lt = t - s.a; mejaPerawat(x, t, .5, { dingin: 1, jauh: 1 });
    N.cahaya(x, 520, 560, 700, '150,200,215', .28);
    N.pasien(x, 470, 1640, 1450, .3 + .03 * Math.sin(t * .7), t, { condong: .22, tangan: [[-1, .15], [1, .35]] });
    x.fillStyle = '#1a2222'; x.fillRect(0, 1400, W, 70); x.fillStyle = '#0b1010'; x.fillRect(0, 1470, W, H - 1470); panelKecil(x, 820, 1330, .55, t, {});
    perawat(x, 600, 1520, 1.25, { t, tepi: '150,200,220', melotot: true, napas: 0 });
    tanganPucat(x, 520, 1150, .8, .25, t);
    selesaiNoir(x, t, .84, 550, 1000, false);
  });

  // ================= KASUS 03 · MENYAPU SETELAH MAGRIB (Makassar) — pilot P3, Bos 19 Des =================
  // Tempat & benda yang dikenal semua orang: ruang tamu berlantai keramik, pintu depan, teras gelap, sapu, lorong, pintu kamar.
  // Satu cahaya hangat (bohlam ruang tamu) yang dingin saat gaib datang; debu = partikel pucat; jejak kaki debu panjang tanpa alas.
  const LT3 = 1250;                                              // garis lantai dinding belakang ruang tamu
  const DEBU3 = '214,204,182';
  function jejak3(x, px, py, sk, kiri, a, rot = 0) {             // jejak kaki debu: panjang, sempit, tanpa alas, 5 jari panjang
    if (a <= .01) return; x.save(); x.translate(px, py); x.rotate(rot + (kiri ? -.08 : .08)); x.scale(sk * (kiri ? -1 : 1), sk * .5); x.globalAlpha = a;
    x.fillStyle = `rgba(${DEBU3},.55)`; x.beginPath(); x.moveTo(0, 60); x.bezierCurveTo(30, 58, 34, 10, 26, -40); x.bezierCurveTo(22, -90, 36, -130, 30, -160);
    x.bezierCurveTo(22, -190, -20, -190, -26, -160); x.bezierCurveTo(-30, -120, -18, -90, -22, -40); x.bezierCurveTo(-28, 10, -28, 58, 0, 60); x.fill();
    x.fillStyle = `rgba(${DEBU3},.45)`; [[-22, -200, 8, 20], [-9, -212, 7, 22], [4, -214, 7, 22], [16, -208, 6, 19], [27, -196, 5, 15]].forEach(([a1, b1, r1, r2]) => { x.beginPath(); x.ellipse(a1, b1, r1, r2, 0, 0, 7); x.fill(); });
    x.globalAlpha = a * .35; x.fillStyle = `rgba(${DEBU3},1)`; for (let j = 0; j < 14; j++) { const r = rnd(j * 7 + Math.floor(px)); x.fillRect(-40 + r() * 80, -220 + r() * 290, 3, 3); }
    x.restore();
  }
  // posisi jejak di lantai ruang tamu: dari ambang pintu (y LT3) ke arah kamera, selang-seling
  const JEJAK3 = (() => { const a = []; for (let k = 0; k < 7; k++) { const y = LT3 + 30 + Math.pow(k / 6, 1.35) * 640; a.push([600 + (k % 2 ? 46 : -46) * (1 + k * .28) + k * 14, y, .42 + k * .17, k % 2 == 0]); } return a; })();
  function sapuIjuk(x, cx, cy, k, rot, t, o = {}) {              // sapu: gagang lurus + kepala serat lebar (dikenal semua orang)
    x.save(); x.translate(cx, cy); x.rotate(rot); x.scale(k, k);
    x.strokeStyle = o.gagang || '#2a1d12'; x.lineWidth = 16; x.lineCap = 'round'; x.beginPath(); x.moveTo(0, -620); x.lineTo(0, 0); x.stroke();
    x.strokeStyle = `rgba(${o.tepi || '255,190,120'},.35)`; x.lineWidth = 4; x.beginPath(); x.moveTo(-7, -610); x.lineTo(-7, -10); x.stroke();
    x.fillStyle = '#3a2a1a'; x.fillRect(-46, -12, 92, 34);                                     // ikatan
    const g = x.createLinearGradient(0, 20, 0, 240); g.addColorStop(0, '#2b1f14'); g.addColorStop(1, '#120c07'); x.fillStyle = g;
    x.beginPath(); x.moveTo(-46, 20); x.lineTo(46, 20); x.lineTo(120, 240); x.lineTo(-120, 240); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(80,60,40,.6)'; x.lineWidth = 2; for (let j = 0; j < 18; j++) { const f = j / 17; x.beginPath(); x.moveTo(-40 + 80 * f, 24); x.lineTo(-118 + 236 * f + Math.sin(t * 3 + j) * 3, 238); x.stroke(); }
    x.restore();
  }
  function awanDebu(x, cx, cy, r, a, t, seed = 1, rgb = DEBU3) {  // kepulan debu lembut
    if (a <= .01) return; const rr = rnd(seed); x.save(); x.globalCompositeOperation = 'screen';
    for (let j = 0; j < 9; j++) { const dx = (rr() - .5) * r * 1.6, dy = (rr() - .5) * r * .7, q = r * (.35 + rr() * .5);
      const g = x.createRadialGradient(cx + dx, cy + dy, 0, cx + dx, cy + dy, q); g.addColorStop(0, `rgba(${rgb},${.28 * a})`); g.addColorStop(1, `rgba(${rgb},0)`); x.fillStyle = g; x.fillRect(cx + dx - q, cy + dy - q, q * 2, q * 2); }
    x.globalAlpha = a; x.fillStyle = `rgba(${rgb},.8)`; for (let j = 0; j < 30; j++) { const px = cx + (rr() - .5) * r * 2, py = cy + (rr() - .5) * r + Math.sin(t * 1.2 + j) * 8; x.fillRect(px, py, 2.5, 2.5); }
    x.restore();
  }
  // ruang tamu dari dalam, menghadap pintu depan yang terbuka ke teras gelap
  function ruangTamu(x, t, o = {}) {
    const hangat = o.hangat == null ? N.kedip(t, 7) : o.hangat, dingin = o.dingin || 0;
    N.langit(x, '#101a1c', '#0a1113', 0, LT3);
    if (hangat > .01) { x.save(); x.globalAlpha = hangat * (1 - dingin); N.langit(x, '#3b2615', '#1c120a', 0, LT3); x.restore(); }
    // lantai keramik perspektif
    const gl = x.createLinearGradient(0, LT3, 0, H); gl.addColorStop(0, hangat > .3 && !dingin ? '#2a2018' : '#141d1e'); gl.addColorStop(1, '#070b0c'); x.fillStyle = gl; x.fillRect(0, LT3, W, H - LT3);
    x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 3; for (let i = 0; i < 9; i++) { const yy = LT3 + Math.pow(i / 8, 1.6) * (H - LT3); x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy); x.stroke(); }
    for (let i = -8; i <= 8; i++) { x.beginPath(); x.moveTo(600 + i * 80, LT3); x.lineTo(600 + i * 300, H); x.stroke(); }
    // jendela kanan bergorden + jam dinding kiri
    x.fillStyle = '#0a1517'; x.fillRect(900, 620, 210, 330); N.cahaya(x, 1005, 760, 220, '120,170,190', .25); x.fillStyle = 'rgba(30,24,18,.95)'; x.fillRect(880, 600, 70, 380); x.fillRect(1070, 600, 70, 380);
    jamDinding(x, 150, 900, 60, t, 7, o.menit == null ? 12 : o.menit);
    // pintu: bukaan ke teras gelap
    const D0 = [420, 640, 780, LT3]; x.fillStyle = '#04080a'; x.fillRect(D0[0], D0[1], D0[2] - D0[0], D0[3] - D0[1]);
    x.save(); x.beginPath(); x.rect(D0[0], D0[1], D0[2] - D0[0], D0[3] - D0[1]); x.clip();
    N.langit(x, '#152a30', '#04090b', D0[1], D0[3]); N.cahaya(x, 640, 760, 380, '140,190,205', .45);
    N.kabut(x, t, 700, 520, .45, '', 10, [1]);
    x.fillStyle = '#020506'; for (let i = 0; i < 9; i++) x.fillRect(400 + i * 48, 980, 10, 200); x.fillRect(400, 990, 420, 10);   // pagar teras
    x.fillStyle = '#071012'; x.fillRect(D0[0], 1170, 360, 80);                                     // lantai teras
    if (o.teras) o.teras(x, D0);
    x.restore();
    // daun pintu terbuka ke dalam (kiri) + kusen
    x.fillStyle = '#20150c'; x.beginPath(); x.moveTo(420, 640); x.lineTo(285, 600); x.lineTo(285, 1300); x.lineTo(420, LT3); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(0,0,0,.5)'; x.lineWidth = 4; x.strokeRect(310, 680, 80, 240); x.strokeRect(310, 980, 80, 230);
    x.strokeStyle = `rgba(255,180,110,${.3 * hangat * (1 - dingin)})`; x.lineWidth = 5; x.beginPath(); x.moveTo(285, 600); x.lineTo(285, 1300); x.stroke();
    x.fillStyle = '#0c0a08'; x.fillRect(404, 620, 16, LT3 - 620); x.fillRect(780, 620, 16, LT3 - 620); x.fillRect(404, 620, 392, 20);
    x.fillStyle = '#2b2620'; x.fillRect(404, LT3 - 6, 392, 14);                                    // ambang
    // sofa kiri (siluet) + meja kecil kanan
    x.fillStyle = '#0a0907'; x.beginPath(); x.moveTo(-20, 1120); x.lineTo(230, 1150); x.lineTo(240, 1420); x.lineTo(-20, 1460); x.closePath(); x.fill();
    x.fillStyle = '#0d0b09'; x.fillRect(-20, 1300, 270, 70);
    x.fillStyle = '#0a0907'; x.fillRect(930, 1260, 230, 30); x.fillRect(950, 1290, 14, 150); x.fillRect(1120, 1290, 14, 150);
    // bohlam gantung kanan atas
    const b = hangat * (1 - dingin);
    x.strokeStyle = '#020405'; x.lineWidth = 4; x.beginPath(); x.moveTo(860, 0); x.lineTo(860, 250); x.stroke();
    x.fillStyle = b > .05 ? `rgba(255,236,200,${.3 + .7 * b})` : 'rgba(70,85,90,.8)'; x.beginPath(); x.ellipse(860, 280, 26, 32, 0, 0, 7); x.fill();
    if (b > .05) { N.cahaya(x, 860, 280, 950, '255,175,90', .55 * b); x.save(); x.globalCompositeOperation = 'screen'; const g = x.createRadialGradient(700, 1500, 0, 700, 1500, 700); g.addColorStop(0, `rgba(255,180,110,${.18 * b})`); g.addColorStop(1, 'rgba(255,180,110,0)'); x.fillStyle = g; x.fillRect(0, LT3, W, H - LT3); x.restore(); }
    if (dingin > .01) N.cahaya(x, 860, 280, 900, '150,200,220', .3 * dingin);
    // tumpukan debu di ambang
    if (o.tumpuk) { x.fillStyle = `rgba(${DEBU3},${.5 * o.tumpuk})`; x.beginPath(); x.ellipse(o.tumpukX || 600, LT3 + 6, 70, 16, 0, 0, 7); x.fill(); }
    // jejak kaki: daftar [indeks, alpha]
    (o.jejak || []).forEach(([k, a]) => { const j = JEJAK3[k]; if (j) jejak3(x, j[0], j[1], j[2], j[3], a); });
  }
  // sosok di teras: terlalu tinggi, kepala menunduk miring, rambut sangat panjang menjuntai sampai lutut
  function sosokTeras(x, kx, ky, tinggi, t, o = {}) {
    const s = tinggi / 1000, miring = o.miring == null ? .5 + .05 * Math.sin(t * .6) : o.miring;
    N.makhluk(x, kx, ky, tinggi, miring, t, { buka: o.buka == null ? .85 + .15 * Math.abs(Math.sin(t * .8)) : o.buka, mataR: 12, mataJarak: 42, warna: '#010304' });
    // titik kepala di dunia: leher (kx, ky-800s) diputar 'miring'
    const hx0 = kx + Math.sin(miring) * 175 * s, hy0 = ky - 800 * s - Math.cos(miring) * 175 * s;
    x.save(); x.strokeStyle = '#010304'; x.lineCap = 'round';
    for (let j = 0; j < 22; j++) { const f = j / 21, ox = (f - .5) * 100 * s, L = (520 + (j % 5) * 50) * s, sw = Math.sin(t * .7 + j) * 10 * s;
      x.lineWidth = (3 + (j % 3) * 1.6) * s * 2; x.beginPath(); x.moveTo(hx0 + ox * .6, hy0 - 40 * s); x.bezierCurveTo(hx0 + ox * 1.4, hy0 + 60 * s, hx0 + ox * 1.6 + sw, hy0 + L * .6, hx0 + ox * 1.9 + sw * 1.6, hy0 + L); x.stroke(); }
    x.strokeStyle = 'rgba(160,200,210,.25)'; x.lineWidth = 2; for (const f of [.2, .5, .8]) { const ox = (f - .5) * 100 * s; x.beginPath(); x.moveTo(hx0 + ox * .6, hy0 - 30 * s); x.bezierCurveTo(hx0 + ox * 1.4, hy0 + 60 * s, hx0 + ox * 1.6, hy0 + 300 * s, hx0 + ox * 1.9, hy0 + 480 * s); x.stroke(); }
    if (o.wajah) { x.save(); x.beginPath(); x.rect(hx0 - 30 * s, hy0 - 40 * s, 60 * s, 140 * s); x.clip(); wajahPucat(x, hx0 + 4 * s, hy0 + 10 * s, .2 * s, miring * .6, t, { pantul: 1, rongga: .8 }); x.restore();
      N.mata(x, hx0 - 6 * s, hy0 - 4 * s, 30 * s, 8 * s, .9, miring * .6); }
    x.restore();
  }
  // Rina dari belakang berjilbab memegang sapu di tangan kanan
  function rinaBelakang(x, cx, cy, k, t, o = {}) {
    perawatBelakang(x, cx, cy, k, { t, tepi: o.tepi || '255,190,120' });
    if (o.sapu !== false) sapuIjuk(x, cx + 230 * k, cy + 120 * k, .75 * k, .18 + (o.ayun || 0), t, { tepi: o.tepi });
  }
  // makhluk merangkak: punggung melengkung, empat tungkai panjang bersiku tinggi, kepala rendah, rambut terurai di lantai
  function merangkak(x, cx, cy, k, t, o = {}) {   // makhluk merangkak menghadap kamera: kepala rendah di depan, rambut terurai di lantai, lengan panjang bersiku tinggi
    x.save(); x.translate(cx, cy); x.scale(k, k);
    const kul = 'rgb(150,164,158)', ger = Math.sin(t * 1.4) * 8;
    x.lineCap = 'round'; x.lineJoin = 'round';
    // punggung gelap melengkung di belakang kepala (tepi cahaya dingin)
    x.fillStyle = '#05090a'; x.beginPath(); x.moveTo(-230, -40); x.bezierCurveTo(-200, -330, 200, -330, 230, -40); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(150,195,210,.35)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-200, -120); x.bezierCurveTo(-150, -300, 150, -300, 200, -120); x.stroke();
    // lengan panjang: siku menjulang di kiri-kanan, telapak di lantai depan
    for (const sd of [-1, 1]) { const ex = sd * 250, ey = -250 + sd * ger;   // lengan atas tebal gelap → lengan bawah pucat meruncing
      x.fillStyle = '#0a1113'; x.beginPath(); x.moveTo(sd * 120, -200); x.quadraticCurveTo(sd * 190, -300, ex + sd * 20, ey - 20); x.lineTo(ex - sd * 20, ey + 30); x.quadraticCurveTo(sd * 170, -190, sd * 150, -110); x.closePath(); x.fill();
      const gl = x.createLinearGradient(ex, ey, sd * 300, 60); gl.addColorStop(0, 'rgb(60,72,70)'); gl.addColorStop(1, kul); x.fillStyle = gl;
      x.beginPath(); x.moveTo(ex + sd * 20, ey - 20); x.quadraticCurveTo(sd * 300, -120, sd * 312, 60); x.lineTo(sd * 288, 60); x.quadraticCurveTo(sd * 262, -100, ex - sd * 20, ey + 30); x.closePath(); x.fill();
      x.strokeStyle = 'rgba(150,195,210,.35)'; x.lineWidth = 3; x.beginPath(); x.moveTo(ex + sd * 20, ey - 20); x.quadraticCurveTo(sd * 300, -120, sd * 312, 60); x.stroke();
      x.strokeStyle = kul; x.lineWidth = 7; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(sd * 300, 60); x.lineTo(sd * (250 + j * 34), 120 + (j % 2) * 8); x.stroke(); } }
    // rambut terurai di lantai ke depan
    rambutLantai(x, 0, -60, 520, 300, t, 0, 1);
    // kepala rendah: wajah pucat setengah tertutup rambut
    if (o.wajah !== false) { x.save(); x.beginPath(); x.ellipse(0, -60, 95, 125, 0, 0, 7); x.clip(); wajahPucat(x, 0, -50, .42, o.miring == null ? .35 : o.miring, t, { pantul: .8, rongga: .75 }); x.restore(); }
    else { x.fillStyle = '#000'; x.beginPath(); x.ellipse(0, -70, 100, 120, 0, 0, 7); x.fill(); }   // kepala tertunduk: hanya rambut terlihat
    x.strokeStyle = '#000'; x.lineWidth = 7; for (const hx of [-60, -30, 40, 70]) { x.beginPath(); x.moveTo(hx, -180); x.quadraticCurveTo(hx * 1.2, -60, hx * 1.4, 40); x.stroke(); }
    x.restore();
  }
  function rambutLantai(x, cx, cy, lebar, panjang, t, ayun = 0, a = 1) {   // rambut sangat panjang terseret di lantai, bergerak seperti menyapu
    x.save(); x.globalAlpha = a; x.strokeStyle = '#000'; x.lineCap = 'round';
    for (let j = 0; j < 40; j++) { const f = j / 39, ox = (f - .5) * lebar, sw = Math.sin(t * 2.2 + ayun) * 60 * (.4 + f * .6);
      x.lineWidth = 3 + (j % 4) * 2; x.beginPath(); x.moveTo(cx + ox * .3, cy); x.bezierCurveTo(cx + ox * .7, cy + panjang * .3, cx + ox + sw * .5, cy + panjang * .6, cx + ox * 1.3 + sw, cy + panjang + (j % 5) * 14); x.stroke(); }
    x.strokeStyle = 'rgba(170,200,205,.18)'; x.lineWidth = 2; for (let j = 0; j < 6; j++) { const f = j / 5, ox = (f - .5) * lebar; x.beginPath(); x.moveTo(cx + ox * .3, cy); x.quadraticCurveTo(cx + ox * .8, cy + panjang * .5, cx + ox * 1.3 + Math.sin(t * 2.2 + ayun) * 60 * f, cy + panjang); x.stroke(); }
    x.restore();
  }

  adegan('kasus03_hook', (el, t, s, u) => {        // HOOK: pintu depan terbuka ke teras gelap; sosok terlalu tinggi berambut panjang di teras; jejak kaki debu masuk melewati ambang
    const x = ctx(el), lt = t - s.a;
    ruangTamu(x, t, { hangat: .55 * N.kedip(t, 7), dingin: .35, tumpuk: 1, jejak: [[0, 1], [1, 1], [2, .9], [3, cl((lt - 1.2) / .5)], [4, cl((lt - 2.6) / .5)]],
      teras: () => { N.cahaya(x, 610, 820, 260, '170,215,225', .35); sosokTeras(x, 620, 1240, 500, t, { wajah: true }); } });
    awanDebu(x, 600, LT3 - 10, 120, .7, t, 3); N.debu(x, t, .5, DEBU3, -10);
    N.kabut(x, t, 1300, 500, .12, '', 8, [2]); selesaiNoir(x, t, .78, 600, 900, false);
  });
  adegan('kasus03_rumah', (el, t, s, u) => {       // rumah satu lantai di gang Makassar malam: bohlam teras, jendela hangat, kabel listrik
    const x = ctx(el); N.langit(x, '#0b1619', '#050a0b', 0, 1500); N.kabut(x, t, 200, 700, .3, '', 8, [1]);
    x.strokeStyle = 'rgba(0,0,0,.8)'; x.lineWidth = 3; for (const yy of [300, 340]) { x.beginPath(); x.moveTo(0, yy); x.quadraticCurveTo(600, yy + 80, W, yy - 20); x.stroke(); }
    x.fillStyle = '#060b0c'; x.fillRect(0, 700, 160, 900); x.fillRect(1040, 650, 160, 950);                     // rumah tetangga
    x.fillStyle = '#0d1618'; x.fillRect(170, 760, 860, 700);                                                    // dinding rumah
    x.fillStyle = '#070d0e'; x.beginPath(); x.moveTo(120, 780); x.lineTo(600, 560); x.lineTo(1080, 780); x.closePath(); x.fill();   // atap
    const ked = N.kedip(t, 4);
    const g = x.createLinearGradient(0, 940, 0, 1160); g.addColorStop(0, `rgba(255,190,110,${.9 * ked})`); g.addColorStop(1, `rgba(170,90,35,${.85 * ked})`); x.fillStyle = g; x.fillRect(240, 940, 260, 220);
    x.fillStyle = '#030607'; x.fillRect(366, 940, 8, 220); x.fillRect(240, 1046, 260, 6);
    N.gadis(x, 420, 1160, .32, {});                                                                             // Rina di balik jendela
    x.fillStyle = '#050a0b'; x.fillRect(640, 900, 220, 420); x.fillStyle = '#0b1416'; x.fillRect(560, 1320, 470, 40);   // pintu + lantai teras
    N.cahaya(x, 750, 860, 420, '255,175,90', .55 * ked); x.fillStyle = `rgba(255,236,200,${ked})`; x.beginPath(); x.arc(750, 860, 12, 0, 7); x.fill();
    x.fillStyle = '#08100f'; x.fillRect(0, 1460, W, H - 1460); x.strokeStyle = 'rgba(140,180,190,.08)'; x.lineWidth = 3; for (let i = 0; i < 10; i++) { x.beginPath(); x.moveTo(600 + (i - 5) * 60, 1460); x.lineTo(600 + (i - 5) * 260, H); x.stroke(); }
    N.debu(x, t, .35); selesaiNoir(x, t, .84, 600, 1000, false);
  });
  adegan('kasus03_ruang', (el, t, s, u) => {       // Rina sendirian di ruang tamu hangat, dari belakang, menghadap pintu yang tertutup separuh
    const x = ctx(el); ruangTamu(x, t, { hangat: N.kedip(t, 7) });
    perawatBelakang(x, 560, 2000, 1.6, { t, tepi: '255,190,120' }); selesaiNoir(x, t, .84, 600, 1000);
  });
  adegan('kasus03_nenek', (el, t, s, u) => {       // Nenek bermukena putih dari belakang keluar pintu ke gelap, langkah pelan
    const x = ctx(el), lt = t - s.a, maju = .05 + .95 * eo(lt / 4.2);   // mulai cepat: frame sesudah potong keras tidak terbaca frame dobel
    ruangTamu(x, t, { hangat: N.kedip(t, 7), teras: () => {} });
    x.save(); const sk = 1.15 - .45 * maju, nx = 600, ny = 1520 - 300 * maju; x.translate(nx, ny); x.scale(sk, sk);
    const gm = x.createLinearGradient(0, -520, 0, 0); gm.addColorStop(0, 'rgb(196,192,180)'); gm.addColorStop(1, 'rgb(96,92,84)'); x.fillStyle = gm;
    x.beginPath(); x.moveTo(-170, 0); x.bezierCurveTo(-180, -200, -150, -330, -90, -380); x.bezierCurveTo(-120, -470, -80, -540, 0, -545); x.bezierCurveTo(80, -540, 120, -470, 90, -380); x.bezierCurveTo(150, -330, 180, -200, 170, 0); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(60,56,50,.5)'; x.lineWidth = 4; for (const k of [-90, -40, 20, 80]) { x.beginPath(); x.moveTo(k * .4, -500); x.quadraticCurveTo(k * 1.1, -260, k * 1.6, 0); x.stroke(); }
    x.strokeStyle = 'rgba(255,200,140,.45)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-170, 0); x.bezierCurveTo(-180, -200, -150, -330, -90, -380); x.stroke();
    x.restore(); selesaiNoir(x, t, .84, 600, 1000);
  });
  adegan('kasus03_sapu', (el, t, s, u) => {        // close: sapu bersandar di pojok dinding, bohlam hangat; jam magrib di latar
    const x = ctx(el); N.langit(x, '#2c1c10', '#0c0805'); N.cahaya(x, 900, 300, 900, '255,170,90', .5 * N.kedip(t, 7));
    x.strokeStyle = 'rgba(0,0,0,.3)'; x.lineWidth = 5; x.beginPath(); x.moveTo(760, 0); x.lineTo(760, 1500); x.stroke();     // pojok dinding
    x.fillStyle = '#120c07'; x.fillRect(0, 1500, W, H - 1500); x.fillStyle = 'rgba(255,180,110,.08)'; x.fillRect(0, 1500, W, 6);
    x.fillStyle = 'rgba(0,0,0,.4)'; x.beginPath(); x.ellipse(640, 1510, 220, 26, 0, 0, 7); x.fill();
    sapuIjuk(x, 590, 1270, 1.5, -.12, t); N.debu(x, t, .55); selesaiNoir(x, t, .86, 650, 900, false);
  });
  adegan('kasus03_menyapu', (el, t, s, u) => {     // close: sapu menyapu lantai keramik, debu mengepul di cahaya bohlam
    const x = ctx(el), lt = t - s.a, ay = Math.sin(lt * 4.2), ay2 = Math.cos(lt * 4.2), sw = ay * .28 + ay2 * .1;
    N.langit(x, '#24180e', '#0b0805'); x.fillStyle = '#1a130c'; x.fillRect(0, 900, W, H - 900);
    x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 4; for (let i = 0; i < 6; i++) { const yy = 900 + Math.pow(i / 5, 1.5) * 1140; x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy); x.stroke(); }
    for (let i = -6; i <= 6; i++) { x.beginPath(); x.moveTo(600 + i * 120, 900); x.lineTo(600 + i * 420, H); x.stroke(); }
    N.cahaya(x, 700, 300, 1000, '255,170,90', .5 * N.kedip(t, 7));
    awanDebu(x, 560 + ay * 160, 1640, 200, .9, t, 5); for (let j = 0; j < 5; j++) awanDebu(x, 300 + j * 140, 1720, 70, .4, t, 11 + j);
    sapuIjuk(x, 600 + ay * 170, 1440 + ay2 * 70, 1.6, sw, t); selesaiNoir(x, t, .86, 600, 1100, false);
  });
  adegan('kasus03_buang', (el, t, s, u) => {       // debu didorong melewati ambang keluar pintu; gelap teras menelannya
    const x = ctx(el), lt = t - s.a, d = eio(lt / 1.6);
    x.save(); x.translate(600, 1250); x.scale(1.7, 1.7); x.translate(-600, -1180);
    ruangTamu(x, t, { hangat: N.kedip(t, 7), tumpuk: 1 - d, tumpukX: 600 });
    x.restore();
    awanDebu(x, 600, 1150 - d * 160, 160 + d * 120, 1 - d * .6, t, 9);
    sapuIjuk(x, 700 - d * 120, 1560 - d * 120, 1.5, -.5, t); selesaiNoir(x, t, .86, 600, 1000, false);
  });
  adegan('kasus03_teras', (el, t, s, u) => {       // teras gelap dari ambang: debu melayang ke gelap, sepi, pagar, cahaya bulan tipis
    const x = ctx(el), lt = t - s.a; N.langit(x, '#0c1a1e', '#020405'); N.cahaya(x, 600, 500, 700, '130,180,200', .35);
    N.kabut(x, t, 300, 700, .5, '', 9, [0, 1]);
    x.fillStyle = '#020506'; for (let i = 0; i < 14; i++) x.fillRect(60 + i * 80, 700, 16, 420); x.fillRect(40, 720, 1120, 16); x.fillRect(40, 900, 1120, 12);
    x.fillStyle = '#081113'; x.fillRect(0, 1120, W, H - 1120); x.strokeStyle = 'rgba(140,180,190,.08)'; x.lineWidth = 3; for (let i = 0; i < 8; i++) { const yy = 1120 + Math.pow(i / 7, 1.5) * 900; x.beginPath(); x.moveTo(0, yy); x.lineTo(W, yy); x.stroke(); }
    for (let j = 0; j < 5; j++) awanDebu(x, 380 + j * 110, 1380 - lt * 70 - j * 30, 70, .35 * (1 - cl(lt / 3)) + .12, t, 13 + j, '200,215,215');
    N.debu(x, t, .5, '200,215,215', -18); selesaiNoir(x, t, .9, 600, 900, false);
  });
  adegan('kasus03_balik', (el, t, s, u) => {       // lantai yang baru disapu: lapisan debu tipis merayap masuk lagi dari pintu
    const x = ctx(el), lt = t - s.a, m = eio(lt / 2.6);
    ruangTamu(x, t, { hangat: N.kedip(t, 7) * (1 - .25 * m) });
    x.save(); x.globalCompositeOperation = 'screen'; const g = x.createLinearGradient(0, LT3, 0, LT3 + 820 * m + 1); g.addColorStop(0, `rgba(${DEBU3},.32)`); g.addColorStop(1, `rgba(${DEBU3},0)`); x.fillStyle = g;
    x.beginPath(); x.moveTo(420, LT3); x.lineTo(780, LT3); x.lineTo(780 + 500 * m, LT3 + 820 * m); x.lineTo(420 - 500 * m, LT3 + 820 * m); x.closePath(); x.fill(); x.restore();
    for (let j = 0; j < 4; j++) awanDebu(x, 600 + (j - 1.5) * 120 * m, LT3 + 60 + 500 * m * (j / 4 + .25), 90, .5 * m, t, 21 + j);
    perawatBelakang(x, 980, 2080, 1.2, { t, tepi: '255,190,120' }); sapuIjuk(x, 760, 2020, .9, .25, t);
    selesaiNoir(x, t, .86, 600, 1000);
  });
  adegan('kasus03_jejak', (el, t, s, u) => {       // jejak kaki debu muncul satu per satu dari ambang ke arah kamera
    const x = ctx(el), lt = t - s.a;
    ruangTamu(x, t, { hangat: N.kedip(t, 7) * .85, dingin: .2, jejak: JEJAK3.map((_, k) => [k, cl((lt - .25 - k * .5) / .2)]) });
    selesaiNoir(x, t, .86, 600, 1100);
  });
  adegan('kasus03_jejakpintu', (el, t, s, u) => {  // rendah di lantai: barisan jejak panjang mengarah dari pintu yang terbuka (gelap teras) masuk ke dalam
    const x = ctx(el); x.save(); x.translate(600, 1500); x.scale(1.45, 1.45); x.translate(-600, -1400);
    ruangTamu(x, t, { hangat: N.kedip(t, 7) * .8, dingin: .3, jejak: JEJAK3.map((_, k) => [k, 1]) }); x.restore();
    selesaiNoir(x, t, .86, 600, 1100);
  });
  adegan('kasus03_cepat', (el, t, s, u) => {       // menyapu lebih cepat, sapu bergetar, bohlam berkedip
    const x = ctx(el), lt = t - s.a, ay = Math.sin(lt * 9), ay2 = Math.cos(lt * 9), sw = ay * .36 + ay2 * .12;
    N.langit(x, '#21160c', '#0a0705'); x.fillStyle = '#18110b'; x.fillRect(0, 900, W, H - 900);
    x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 4; for (let i = -6; i <= 6; i++) { x.beginPath(); x.moveTo(600 + i * 120, 900); x.lineTo(600 + i * 420, H); x.stroke(); }
    const ked = .8 + .2 * Math.cos(t * 11) * Math.cos(t * 3.1); N.cahaya(x, 700, 300, 1000, '255,170,90', .5 * ked);
    for (let k = 0; k < 4; k++) jejak3(x, 300 + k * 180, 1250 + (k % 2) * 160, 1.1, k % 2 == 0, .7 * (1 - cl((lt - k * .3) / .5)));
    awanDebu(x, 560 + ay * 200, 1600 + ay2 * 60, 260, 1, t, 31); sapuIjuk(x, 600 + ay * 220, 1420 + ay2 * 110, 1.6, sw, t); selesaiNoir(x, t, .86, 600, 1100, false);
  });
  adegan('kasus03_janggal', (el, t, s, u) => {     // DETAIL JANGGAL: debu dilempar ke teras gelap; rendah di gelap teras: dua mata pucat & ujung jari panjang di tepi lantai (tidak disebut)
    const x = ctx(el), lt = t - s.a;
    x.save(); x.translate(600, 1150); x.scale(1.5, 1.5); x.translate(-600, -1000);
    ruangTamu(x, t, { hangat: N.kedip(t, 7) * .8, dingin: .3, teras: () => { N.mata(x, 590, 1192, 40, 7, cl((lt - .3) / .3), .2);
      x.save(); x.translate(520, 1212); x.scale(-.3, .3); tanganPucat(x, 0, 0, 1, -.2, t); x.restore(); } }); x.restore();
    awanDebu(x, 600, 1180 - eo(lt / 1.2) * 120, 200, 1 - cl(lt / 1.6) * .7, t, 37); selesaiNoir(x, t, .86, 600, 1000, false);
  });
  // lorong rumah: dari ruang tamu menuju pintu kamar Rina di ujung
  function lorongRumah(x, t, o = {}) {
    const hangat = o.hangat == null ? .5 : o.hangat;
    N.langit(x, '#0d1517', '#060a0b');
    x.fillStyle = '#121b1d'; x.beginPath(); x.moveTo(0, 0); x.lineTo(430, 520); x.lineTo(430, 1180); x.lineTo(0, H); x.closePath(); x.fill();
    x.fillStyle = '#0f1719'; x.beginPath(); x.moveTo(W, 0); x.lineTo(770, 520); x.lineTo(770, 1180); x.lineTo(W, H); x.closePath(); x.fill();
    if (hangat > .01) { x.save(); x.globalCompositeOperation = 'screen'; x.fillStyle = `rgba(150,90,40,${.25 * hangat})`; x.fillRect(0, 0, W, H); x.restore(); }
    x.fillStyle = '#0b1112'; x.beginPath(); x.moveTo(430, 1180); x.lineTo(770, 1180); x.lineTo(W, H); x.lineTo(0, H); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 3; for (let i = 0; i < 9; i++) { const f = Math.pow(i / 8, 1.6), yy = 1180 + f * (H - 1180); x.beginPath(); x.moveTo(430 - 430 * f, yy); x.lineTo(770 + 430 * f, yy); x.stroke(); }
    // pintu kamar di ujung
    x.fillStyle = '#05090a'; x.fillRect(470, 600, 260, 580);
    const cel = o.celah || 0; x.fillStyle = '#2a1d12'; x.fillRect(478, 608, 244 - 120 * cel, 572);
    x.strokeStyle = 'rgba(0,0,0,.5)'; x.lineWidth = 3; x.strokeRect(500, 640, 200 - 120 * cel, 200); x.strokeRect(500, 880, 200 - 120 * cel, 260);
    x.fillStyle = '#b9ae98'; x.beginPath(); x.arc(700 - 120 * cel, 900, 9, 0, 7); x.fill();
    const gc = x.createLinearGradient(0, 1172, 0, 1186); gc.addColorStop(0, 'rgba(150,200,215,.7)'); gc.addColorStop(1, 'rgba(150,200,215,0)'); x.fillStyle = gc; x.fillRect(478, 1170, 244, 16);
    N.cahaya(x, 600, 300, 700, '255,175,90', .35 * hangat);
    // jejak dari bawah ke pintu kamar
    if (o.jejak) for (let k = 0; k < 8; k++) { const f = 1 - k / 7, yy = 1200 + Math.pow(f, 1.3) * 760, sk = .38 + f * 1.0; jejak3(x, 600 + (k % 2 ? 40 : -40) * sk, yy, sk, k % 2 == 0, cl((o.jejak - (7 - k) * .35) / .2)); }
  }
  adegan('kasus03_lorong', (el, t, s, u) => {      // jejak lebih banyak, kini sepanjang lorong sampai pintu kamar Rina
    const x = ctx(el), lt = t - s.a; lorongRumah(x, t, { hangat: .45 * N.kedip(t, 6), jejak: lt + .4 }); selesaiNoir(x, t, .86, 600, 900);
  });
  adegan('kasus03_pintukamar', (el, t, s, u) => {  // lebih dekat: jejak terakhir berhenti tepat di depan pintu kamar yang tertutup
    const x = ctx(el); x.save(); x.translate(600, 1000); x.scale(1.7, 1.7); x.translate(-600, -950); lorongRumah(x, t, { hangat: .35 * N.kedip(t, 6), jejak: 9 }); x.restore();
    selesaiNoir(x, t, .88, 600, 900);
  });
  adegan('kasus03_celah', (el, t, s, u) => {       // pintu kamar terbuka sedikit; di celah gelap bayangan bergerak kiri-kanan seirama menyapu
    const x = ctx(el), lt = t - s.a, zz = 1.9 + .12 * lt, cel = .4 + .12 * cl(lt / 3); x.save(); x.translate(600, 950); x.scale(zz, zz); x.translate(-600, -900);
    lorongRumah(x, t, { hangat: .25, celah: cel }); x.restore();
    const cx0 = 600 + zz * (722 - 120 * cel - 600), cw = zz * 120 * cel - 10;
    x.save(); x.beginPath(); x.rect(cx0, 0, cw, H); x.clip(); x.fillStyle = '#010203'; x.fillRect(cx0, 0, cw, H);
    N.cahaya(x, cx0 + cw / 2, 1300, 260, '120,170,190', .25);
    const sw = Math.sin(lt * 4.2), sw2 = Math.cos(lt * 4.2); N.cahaya(x, cx0 + cw / 2, 1480, 200 + 40 * sw2, '120,170,190', .25 + .1 * sw2); x.fillStyle = 'rgba(0,0,0,.95)'; x.beginPath(); x.ellipse(cx0 + cw / 2 + sw * 60, 1480 + sw2 * 20, 120, 40, 0, 0, 7); x.fill();
    x.strokeStyle = 'rgba(0,0,0,.95)'; x.lineWidth = 5; for (let j = 0; j < 12; j++) { x.beginPath(); x.moveTo(cx0 + cw / 2 + sw * 40 - 30 + j * 5, 900); x.quadraticCurveTo(cx0 + cw / 2 + sw * 70, 1250, cx0 + cw / 2 + sw * 90 + (j - 6) * 10, 1480); x.stroke(); }
    x.restore(); selesaiNoir(x, t, .88, 600, 1000);
  });
  adegan('kasus03_tangan', (el, t, s, u) => {      // close: tangan Rina menggenggam gagang sapu, gemetar; kepala sapu diam di lantai
    const x = ctx(el), lt = t - s.a, gm = Math.sin(t * 29) * 3 + Math.cos(t * 23) * 2; x.save(); const zt = 1 + .05 * lt; x.translate(600, 900); x.scale(zt, zt); x.translate(-600, -900); N.langit(x, '#151c1d', '#060909'); N.cahaya(x, 900, 400, 900, '255,175,95', .35);
    x.fillStyle = '#0a0e0f'; x.fillRect(0, 1700, W, H - 1700);
    x.save(); x.translate(gm, 0); sapuIjuk(x, 560, 1720, 2.3, -.05, t);
    const sx = 560 + .05 * 1000, sy = 720;                                                        // titik genggam di gagang
    x.fillStyle = '#0d1416'; x.beginPath(); x.moveTo(1260, 520); x.lineTo(sx + 150, 610); x.lineTo(sx + 150, 860); x.lineTo(1260, 980); x.closePath(); x.fill();   // lengan baju
    x.strokeStyle = 'rgba(255,190,120,.3)'; x.lineWidth = 4; x.beginPath(); x.moveTo(1260, 520); x.lineTo(sx + 150, 610); x.stroke();
    const kul = '#140e0a'; x.fillStyle = kul; x.beginPath(); x.roundRect ? x.roundRect(sx - 20, 620, 190, 230, 60) : x.rect(sx - 20, 620, 190, 230); x.fill();   // punggung tangan
    for (let j = 0; j < 4; j++) { x.fillStyle = j % 2 ? '#1c140e' : '#18110c'; x.beginPath(); x.roundRect ? x.roundRect(sx - 70, 630 + j * 54, 120, 50, 24) : x.rect(sx - 70, 630 + j * 54, 120, 50); x.fill();
      x.strokeStyle = 'rgba(255,180,110,.35)'; x.lineWidth = 3; x.beginPath(); x.moveTo(sx - 30, 632 + j * 54); x.lineTo(sx - 30, 676 + j * 54); x.stroke(); }
    x.fillStyle = '#120c08'; x.beginPath(); x.ellipse(sx + 40, 610, 70, 26, -.5, 0, 7); x.fill(); x.strokeStyle = 'rgba(255,180,110,.45)'; x.lineWidth = 4; x.beginPath(); x.ellipse(sx + 40, 610, 70, 26, -.5, 3.4, 5.6); x.stroke();   // ibu jari
    x.strokeStyle = 'rgba(255,190,120,.6)'; x.lineWidth = 5; x.beginPath(); x.moveTo(sx - 70, 640); x.lineTo(sx - 70, 830); x.stroke(); x.beginPath(); x.moveTo(sx - 20, 620); x.lineTo(sx + 160, 620); x.stroke();
    x.restore(); x.restore(); selesaiNoir(x, t, .88, 650, 800, false);
  });
  adegan('kasus03_wajah', (el, t, s, u) => {       // HANTAMAN: di lantai kamar, wajah pucat tanpa mata naik dari bawah, kepala miring, rambut terurai di lantai; dorong cepat; tenggelam <= 1,5 dtk
    const x = ctx(el), lt = t - s.a; N.langit(x, '#0a1517', '#010203'); N.cahaya(x, 600, 900, 800, '130,180,200', .3);
    x.fillStyle = '#0a1214'; x.fillRect(0, 1250, W, H - 1250);
    rambutLantai(x, 600, 1180, 900, 700, t, 0, 1);
    const k = .9 + .35 * eo(lt / .45), naik = 1 - eo(lt / .3), gt = Math.sin(t * 37) * 4 * (1 - cl(lt / .8));
    wajahPucat(x, 600 + gt, 960 + 260 * naik, k, .42, t, { pantul: .5, rongga: .72 });
    x.save(); x.translate(600, 960 + 260 * naik); x.rotate(.42); x.scale(k, k);
    x.fillStyle = 'rgb(58,70,68)'; x.beginPath(); x.ellipse(0, 182, 40, 52, 0, 0, 7); x.fill(); x.fillStyle = '#020303'; x.beginPath(); x.ellipse(0, 188, 26, 42, 0, 0, 7); x.fill();   // mulut menganga
    const gs = x.createLinearGradient(-200, 0, 80, 0); gs.addColorStop(0, 'rgba(2,4,5,.9)'); gs.addColorStop(1, 'rgba(2,4,5,0)'); x.fillStyle = gs; x.fillRect(-260, -300, 340, 620);   // separuh kiri tenggelam gelap
    x.restore();
    { const gv = x.createLinearGradient(330, 0, 640, 0); gv.addColorStop(0, 'rgba(1,3,4,.95)'); gv.addColorStop(1, 'rgba(1,3,4,0)'); x.fillStyle = gv; x.fillRect(0, 600, 640, 800); }
    tanganPucat(x, 260, 1480, 1.6, -.5, t); x.save(); x.translate(940, 1500); x.scale(-1, 1); tanganPucat(x, 0, 0, 1.5, -.5, t); x.restore();
    const hilang = cl((lt - 1.3) / .2); if (hilang > 0) { x.fillStyle = `rgba(1,2,3,${.96 * hilang})`; x.fillRect(0, 0, W, H); }
    selesaiNoir(x, t, .78, 600, 1000, false);
  });
  adegan('kasus03_rambut', (el, t, s, u) => {      // lantai kamar dari dekat: sosok merangkak menghadap kamera, rambut panjangnya terseret di lantai bergerak kiri-kanan seperti sapu
    const x = ctx(el), lt = t - s.a; kamar(x, t, 0, { pojok: false, bohlam: 0 });
    N.cahaya(x, 600, 1300, 700, '130,180,200', .3);
    merangkak(x, 600 + Math.sin(lt * 2.2) * 12, 1420 + 30 * eo(lt / 2), 1.45, t, { wajah: false });
    N.debu(x, t, .3, '170,210,220', 8); selesaiNoir(x, t, .86, 600, 1200, false);
  });
  adegan('kasus03_rina', (el, t, s, u) => {        // profil Rina membeku di ambang kamar, cahaya dingin, napas tertahan
    const x = ctx(el), lt = t - s.a; N.langit(x, '#101a1c', '#050809'); N.cahaya(x, 300, 900, 900, '150,200,220', .35);
    x.fillStyle = '#020405'; x.fillRect(900, 200, 320, 1700);
    perawat(x, 380, 2000, 2.5, { t, tepi: '150,200,220', melotot: true, napas: 0, tanpaNama: true });
    x.save(); x.strokeStyle = 'rgba(210,230,235,.22)'; x.lineWidth = 4; for (let j = 0; j < 3; j++) { const p = (lt * .6 + j / 3) % 1; x.globalAlpha = 1 - p; x.beginPath(); x.arc(720 + p * 80, 820 - p * 60, 14 + p * 30, -1, 1); x.stroke(); } x.restore();
    selesaiNoir(x, t, .86, 500, 900);
  });
  adegan('kasus03_twist', (el, t, s, u) => {       // TWIST: Rina dari belakang di ambang kamar memegang sapu; lantai di belakangnya penuh jejak dari pintu depan; di dalam kamar sosok merangkak, rambut terurai — memudar saat dilema
    const x = ctx(el), lt = t - s.a, pudar = 0;
    kamar(x, t, 0, { pojok: false, bohlam: 0 });
    for (let k = 0; k < 9; k++) jejak3(x, 300 + (k % 3) * 300 + (k % 2) * 40, 1420 + Math.floor(k / 3) * 190, .9 + Math.floor(k / 3) * .25, k % 2 == 0, .75);
    N.cahaya(x, 760, 1250, 500, '130,180,200', .3);
    x.save(); x.globalAlpha = 1 - pudar; merangkak(x, 770, 1300, .85, t, { wajah: false }); x.restore();
    rinaBelakang(x, 260, 2160, 1.2, t, { tepi: '150,200,220' });
    selesaiNoir(x, t, .84, 600, 1100, false);
  });
  adegan('kasus03_dilema', (el, t, s, u) => {      // dari ambang kamar menatap lorong ke pintu depan yang terbuka; teras gelap di ujung; jejak di lantai
    const x = ctx(el), lt = t - s.a; lorongRumah(x, t, { hangat: .15, jejak: lt * 1.6 + .2 });
    x.fillStyle = '#020405'; x.fillRect(470, 600, 260, 580); N.cahaya(x, 600, 820, 260, '130,180,200', .3 + .1 * Math.sin(lt * 2.1)); x.fillStyle = '#04090b'; x.fillRect(500, 900, 200, 280);
    selesaiNoir(x, t, .88, 600, 900);
  });

})();
