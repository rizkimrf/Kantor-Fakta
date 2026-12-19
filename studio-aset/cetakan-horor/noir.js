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
    for (const s of [-1, 1]) { const gm = x.createRadialGradient(s * 72, -30, 6, s * 72, -30, 78); gm.addColorStop(0, 'rgba(0,0,0,1)'); gm.addColorStop(.62, 'rgba(0,0,0,.97)'); gm.addColorStop(1, 'rgba(30,40,40,0)');
      x.fillStyle = gm; x.beginPath(); x.ellipse(s * 72, -30, 78, 66, s * .18, 0, 7); x.fill();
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
})();
