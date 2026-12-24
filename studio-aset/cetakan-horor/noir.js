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

  // ================= ALAT RUMAH (22 Des): daster, rambut terurai, kepala, profil tanpa jilbab, ranjang bayi, halaman, dapur =================
  function daster(x, cx, cy, k, t, o = {}) {        // baju rumah bermotif bunga; (cx, cy) = tengah lubang leher
    const sw = o.ayun == null ? Math.sin(t * .9) * 14 : o.ayun, isi = o.isi || 0, W2 = 215 + isi * 40;
    x.save(); x.translate(cx, cy); x.rotate(o.rot || 0); x.scale(k, k);
    const badan = () => { x.beginPath(); x.moveTo(-62, 0); x.quadraticCurveTo(-100, 4, -136, 26); x.quadraticCurveTo(-190, 80, -238 - isi * 14, 176); x.lineTo(-172 - isi * 10, 222); x.quadraticCurveTo(-140, 180, -122, 150);
      x.bezierCurveTo(-118 - isi * 26, 330, -160 - isi * 20 + sw * .4, 560, -W2 + sw, 800);
      for (let i = 0; i <= 10; i++) x.lineTo(-W2 + sw + i * W2 * .2, 800 + Math.sin(i * 1.9 + t * 1.1) * 10 + (i % 2) * 8);
      x.bezierCurveTo(160 + isi * 20 + sw * .4, 560, 118 + isi * 26, 330, 122, 150); x.quadraticCurveTo(140, 180, 172 + isi * 10, 222); x.lineTo(238 + isi * 14, 176); x.quadraticCurveTo(190, 80, 136, 26); x.quadraticCurveTo(100, 4, 62, 0); x.quadraticCurveTo(0, 74, -62, 0); x.closePath(); };
    const c = o.warna || [[176, 120, 112], [74, 48, 50]];
    // bagian belakang leher (dalam baju: gelap)
    x.fillStyle = '#050608'; x.beginPath(); x.ellipse(0, 12, 64, 26, 0, 0, 7); x.fill();
    const g = x.createLinearGradient(-200, 0, 220, 700); g.addColorStop(0, `rgb(${c[0]})`); g.addColorStop(1, `rgb(${c[1]})`);
    badan(); x.fillStyle = g; x.fill(); x.save(); badan(); x.clip();
    const r = rnd(o.seed || 41); for (let i = 0; i < 74; i++) { const fx = -260 + r() * 520 + sw * .3, fy = 20 + r() * 790, q = 9 + r() * 6; x.fillStyle = i % 3 ? `rgba(${o.bunga || '238,222,196'},.5)` : `rgba(${o.bunga2 || '226,160,90'},.45)`;
      for (let p = 0; p < 5; p++) { x.beginPath(); x.arc(fx + Math.cos(p * 1.257) * q * .8, fy + Math.sin(p * 1.257) * q * .8, q * .55, 0, 7); x.fill(); } }
    x.lineCap = 'round'; for (let i = 0; i < 9; i++) { const f = (i - 4) / 4; x.strokeStyle = `rgba(20,12,16,${.28 + (i % 2) * .16})`; x.lineWidth = 9 + (i % 3) * 7; x.beginPath(); x.moveTo(f * 70, 170 + (i % 3) * 60); x.quadraticCurveTo(f * 120, 480, f * W2 * .92 + sw, 815); x.stroke(); }
    const gs = x.createLinearGradient(-60, 0, 230, 0); gs.addColorStop(0, 'rgba(4,8,12,0)'); gs.addColorStop(1, 'rgba(4,8,12,.72)'); x.fillStyle = gs; x.fillRect(-300, 0, 620, 860);
    const gb = x.createLinearGradient(0, 420, 0, 830); gb.addColorStop(0, 'rgba(3,6,9,0)'); gb.addColorStop(1, 'rgba(3,6,9,.6)'); x.fillStyle = gb; x.fillRect(-300, 420, 620, 440);
    x.restore();
    x.strokeStyle = `rgba(${o.tepi || '170,215,225'},.5)`; x.lineWidth = 4; x.beginPath(); x.moveTo(-136, 26); x.quadraticCurveTo(-190, 80, -238 - isi * 14, 176); x.moveTo(-122, 150); x.bezierCurveTo(-118 - isi * 26, 330, -160 - isi * 20 + sw * .4, 560, -W2 + sw, 800); x.stroke();
    x.strokeStyle = 'rgba(235,220,196,.45)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-62, 0); x.quadraticCurveTo(0, 74, 62, 0); x.stroke();
    // lubang lengan gelap (kosong)
    x.fillStyle = '#040507'; for (const s of [-1, 1]) { x.save(); x.translate(s * (205 + isi * 12), 199); x.rotate(s * -.62); x.beginPath(); x.ellipse(0, 0, 40, 13, 0, 0, 7); x.fill(); x.restore(); }
    if (o.jepit) for (const s of [-1, 1]) { x.fillStyle = '#c9b58c'; x.fillRect(s * 104 - 7, -26, 14, 52); }
    x.restore();
  }
  // rambut terurai: helai meruncing jatuh ke bawah di koordinat dunia (tidak ikut miring kepala)
  function rambutUrai(x, cx, cy, lebar, panjang, t, o = {}) {
    const n = o.n || 17; x.save();
    for (let j = 0; j < n; j++) { const f = j / (n - 1) - .5, L = panjang * (.72 + .28 * Math.cos(f * 2.6) + ((j * 7) % 5) * .035), w = lebar / n * 1.9, a = Math.sin(t * .8 + j * .9) * lebar * .07;
      const y0 = cy + (o.datar ? 0 : f * f * lebar * 1.5 - lebar * .12), x0 = cx + f * lebar * .8, x1 = cx + f * lebar * 1.22 + a, y1 = cy + L;
      x.fillStyle = j % 4 == 1 ? '#0b1114' : '#030506'; x.beginPath(); x.moveTo(x0 - w * .5, y0 + 6); x.bezierCurveTo(x0 - w + f * 30, cy + L * .35, x1 - w * .7, cy + L * .65, x1, y1); x.bezierCurveTo(x1 + w * .5, cy + L * .65, x0 + w + f * 30, cy + L * .35, x0 + w * .5, y0 + 6); x.closePath(); x.fill(); }
    x.strokeStyle = `rgba(${o.kilap || '150,195,205'},.2)`; x.lineWidth = Math.max(1.5, lebar * .008); for (const f of [-.36, -.12, .2, .4]) { x.beginPath(); x.moveTo(cx + f * lebar * .8, cy + f * f * lebar * 1.5); x.quadraticCurveTo(cx + f * lebar * 1.1, cy + panjang * .4, cx + f * lebar * 1.2 + Math.sin(t * .8 + f * 9) * lebar * .06, cy + panjang * .8); x.stroke(); }
    x.restore();
  }
  // kepala berambut sangat panjang (jauh/sedang): wajah pucat setengah tertutup, mata pucat; k = 1 -> tinggi kepala ±190 px
  function kepalaUrai(x, cx, cy, k, t, o = {}) {
    const mir = o.miring || 0, pj = o.panjang || 420;
    x.save(); x.fillStyle = '#030506'; x.beginPath(); x.ellipse(cx, cy, 86 * k, 104 * k, mir, 0, 7); x.fill(); x.restore();
    if (!o.depan) rambutUrai(x, cx, cy - 20 * k, 190 * k, pj * k, t, { n: 15 });
    if (o.wajah !== false) { x.save(); x.translate(cx, cy + 8 * k); x.rotate(mir); x.scale(k, k);
      const g = x.createRadialGradient(-14, -24, 6, 0, 10, 100); g.addColorStop(0, 'rgb(206,216,208)'); g.addColorStop(.6, 'rgb(132,148,144)'); g.addColorStop(1, 'rgb(40,50,52)'); x.fillStyle = g; x.beginPath(); x.ellipse(0, 6, 52, 78, 0, 0, 7); x.fill();
      for (const s of [-1, 1]) { const q = x.createRadialGradient(s * 21, -10, 2, s * 21, -10, 21); q.addColorStop(0, '#000'); q.addColorStop(.6, 'rgba(0,0,0,.95)'); q.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = q; x.beginPath(); x.arc(s * 21, -10, 21, 0, 7); x.fill(); }
      x.fillStyle = 'rgba(0,0,0,.85)'; x.beginPath(); x.ellipse(0, 50, 11, 15 + (o.mulut || 0) * 12, 0, 0, 7); x.fill();
      x.fillStyle = '#030506'; x.beginPath(); x.moveTo(-58, -76); x.quadraticCurveTo(-10, -104, 14, -74); x.quadraticCurveTo(-32, -40, -36, 90); x.lineTo(-74, 90); x.closePath(); x.fill();
      x.beginPath(); x.moveTo(58, -76); x.quadraticCurveTo(24, -98, 10, -74); x.quadraticCurveTo(40, -40, 46, 90); x.lineTo(76, 90); x.closePath(); x.fill(); x.restore(); }
    if (o.mata !== 0) N.mata(x, cx + 2 * k, cy - 2 * k, 40 * k, 6.5 * k, o.mata == null ? .95 : o.mata, mir);
  }
  function orangBelakang(x, cx, cy, s, o = {}) {     // tokoh dari belakang tanpa jilbab: rambut disanggul longgar (Lina/Ibu) atau pendek (Bayu)
    const tepi = o.tepi || '150,200,215', nap = Math.sin((o.t || 0) * 1.6) * 3;
    x.save(); x.translate(cx, cy); x.scale(s, s);
    const gb = x.createLinearGradient(-200, -300, 200, 0); gb.addColorStop(0, o.baju || '#1a2a2e'); gb.addColorStop(1, '#070c0e'); x.fillStyle = gb;
    x.beginPath(); x.moveTo(-225, 0); x.bezierCurveTo(-225, -170, -190, -270 - nap, -66, -306 - nap); x.lineTo(66, -306 - nap); x.bezierCurveTo(190, -270 - nap, 225, -170, 225, 0); if (o.penuh) { x.lineTo(150, 330); x.lineTo(130, 760); x.lineTo(20, 760); x.lineTo(0, 420); x.lineTo(-20, 760); x.lineTo(-130, 760); x.lineTo(-150, 330); } x.closePath(); x.fill();
    x.fillStyle = '#2a1c15'; x.beginPath(); x.moveTo(-44, -290 - nap); x.lineTo(-40, -380); x.lineTo(40, -380); x.lineTo(44, -290 - nap); x.quadraticCurveTo(0, -270, -44, -290 - nap); x.fill();
    x.fillStyle = '#05080a'; x.beginPath(); x.ellipse(0, -440, 92, 108, 0, 0, 7); x.fill();
    if (o.pendek) { x.fillStyle = '#2a1c15'; for (const q of [-1, 1]) { x.beginPath(); x.ellipse(q * 92, -425, 14, 26, 0, 0, 7); x.fill(); } }
    else { x.beginPath(); x.fillStyle = '#080d10'; x.ellipse(6, -400, 58, 46, .1, 0, 7); x.fill(); x.strokeStyle = 'rgba(150,190,200,.22)'; x.lineWidth = 3; for (const q of [14, 28, 42]) { x.beginPath(); x.ellipse(6, -400, q, q * .75, .3, 0, 5); x.stroke(); }
      x.strokeStyle = '#05080a'; x.lineWidth = 3; for (const q of [-40, 34, 52]) { x.beginPath(); x.moveTo(q, -360); x.quadraticCurveTo(q * 1.3, -330, q * 1.1, -296); x.stroke(); } }
    x.strokeStyle = `rgba(${tepi},.6)`; x.lineWidth = 5; const m = o.sisi || -1; x.beginPath(); x.ellipse(0, -440, 92, 108, 0, m < 0 ? 2.5 : -1.5, m < 0 ? 4.7 : .6); x.stroke();
    x.strokeStyle = `rgba(${tepi},.4)`; x.beginPath(); x.moveTo(m * 225, 0); x.bezierCurveTo(m * 225, -170, m * 190, -270 - nap, m * 66, -306 - nap); x.stroke();
    x.restore();
  }
  function profil(x, cx, cy, s, o = {}) {            // kepala + bahu dari samping, menghadap kanan (arah 1); separuh wajah tenggelam bayangan
    const tepi = o.tepi || '150,200,220', a = o.arah || 1, kul = o.kulit || ['rgb(122,88,68)', 'rgb(40,28,24)'];
    const hidup = o.t != null && !o.tidur, kd = hidup ? cl(1 - Math.abs(((o.t + cx * .01) % 2.7) - .2) / .1) : 0;   // 24 Des: tidak pernah beku — napas halus + kedip tiap 2,7 dtk
    x.save(); x.translate(cx + (hidup ? Math.sin(o.t * 2.3) * 1.6 + (o.gemetar || 0) * (Math.sin(o.t * 31) * 1.6 + Math.sin(o.t * 23) * 1.4) : 0), cy + (hidup ? Math.sin(o.t * 1.7) * 3 : 0)); x.scale(s * a, s); if (o.rot || hidup) x.rotate((o.rot || 0) + (hidup ? Math.sin(o.t * 1.3) * .006 : 0));
    const gb = x.createLinearGradient(-160, -250, 180, 0); gb.addColorStop(0, '#070c0e'); gb.addColorStop(1, o.baju || '#22343a'); x.fillStyle = gb;
    if (!o.kepalaSaja) { x.beginPath(); x.moveTo(-190, 40); x.bezierCurveTo(-190, -130, -140, -220, -60, -250); x.lineTo(50, -246); x.bezierCurveTo(130, -220, 160, -110, 160, 40); x.lineTo(170, 700); x.lineTo(-210, 700); x.closePath(); x.fill(); x.strokeStyle = `rgba(${tepi},.35)`; x.lineWidth = 4; x.beginPath(); x.moveTo(50, -246); x.bezierCurveTo(130, -220, 160, -110, 160, 40); x.stroke(); }
    const gk = x.createLinearGradient(110, -450, -30, -400); gk.addColorStop(0, kul[0]); gk.addColorStop(1, kul[1]);
    x.fillStyle = gk; x.beginPath(); x.moveTo(-96, -228); x.quadraticCurveTo(-52, -262, -50, -360); x.lineTo(52, -372); x.quadraticCurveTo(38, -290, 84, -232); x.closePath(); x.fill();       // leher
    const muka = () => { x.moveTo(20, -560); x.bezierCurveTo(74, -556, 92, -520, 94, -488); x.quadraticCurveTo(95, -474, 102, -462); x.lineTo(118, -436); x.quadraticCurveTo(116, -428, 100, -426); x.quadraticCurveTo(110, -416, 101, -409); x.quadraticCurveTo(108, -398, 97, -392); x.quadraticCurveTo(98, -362, 68, -352); x.quadraticCurveTo(20, -340, -10, -372); };
    x.beginPath(); muka(); x.bezierCurveTo(-60, -420, -60, -540, 20, -560); x.fill();
    x.strokeStyle = `rgba(${tepi},.8)`; x.lineWidth = 4; x.beginPath(); muka(); x.stroke();
    if (o.mulut) { const m = o.mulut; x.save(); x.beginPath(); muka(); x.closePath(); x.clip(); x.fillStyle = '#0c0708'; x.beginPath(); x.moveTo(112, -414 - m); x.quadraticCurveTo(94, -416 - 2 * m, 84, -408); x.quadraticCurveTo(92, -403 + 5 * m, 112, -404 + 3 * m); x.closePath(); x.fill(); x.restore(); x.strokeStyle = `rgba(${tepi},.35)`; x.lineWidth = 2.5; x.beginPath(); x.moveTo(104, -403 + 4 * m); x.quadraticCurveTo(96, -399 + 5 * m, 88, -403 + 2 * m); x.stroke(); }
    if (o.tidur) { x.strokeStyle = 'rgba(0,0,0,.75)'; x.lineWidth = 4; x.beginPath(); x.arc(72, -482, 15, .3, 2.6); x.stroke(); }
    else if (kd > .5) { x.strokeStyle = 'rgba(0,0,0,.8)'; x.lineWidth = 5; x.beginPath(); x.moveTo(60, -480); x.quadraticCurveTo(76, -472, 90, -479); x.stroke(); }
    else { x.fillStyle = 'rgba(214,220,212,.85)'; x.beginPath(); x.ellipse(76, -480, 11, (o.belalak ? 10.5 : 8), 0, 0, 7); x.fill(); x.fillStyle = '#040506'; x.beginPath(); x.arc(80 + (o.lirik || 0), -480 + (o.turunMata || 0), 6, 0, 7); x.fill(); x.strokeStyle = 'rgba(0,0,0,.8)'; x.lineWidth = 4; x.beginPath(); x.moveTo(60, -486); x.quadraticCurveTo(76, -494, 90, -484); x.stroke(); }
    // rambut
    x.fillStyle = '#05080a'; x.beginPath(); x.moveTo(56, -548); x.bezierCurveTo(40, -610, -110, -610, -122, -480); x.bezierCurveTo(-128, -410, -90, -360, -40, -356); x.quadraticCurveTo(-18, -420, 4, -470); x.quadraticCurveTo(40, -500, 56, -548); x.closePath(); x.fill();
    x.fillStyle = kul[1]; x.beginPath(); x.ellipse(-6, -440, 16, 26, -.1, 0, 7); x.fill();
    if (!o.pendek) { x.fillStyle = '#080d10'; x.beginPath(); x.ellipse(-126, -400, 56, 50, 0, 0, 7); x.fill(); x.strokeStyle = 'rgba(150,190,200,.2)'; x.lineWidth = 3; x.beginPath(); x.ellipse(-126, -400, 34, 28, 0, 0, 5); x.stroke(); if (!o.kepalaSaja) { x.strokeStyle = '#05080a'; x.lineWidth = 3; x.beginPath(); x.moveTo(10, -470); x.quadraticCurveTo(26, -420, 14, -370); x.stroke(); } }
    x.strokeStyle = `rgba(${tepi},.35)`; x.lineWidth = 4; x.beginPath(); x.moveTo(56, -548); x.bezierCurveTo(40, -606, -60, -612, -100, -545); x.stroke();
    if (o.tutup) {                                   // 24 Des: tangan menutup mulut digambar ulang (dulu 4 oval bertumpuk, terbaca sosis)
      const q = 1 - o.tutup, bj = o.baju || '#22343a'; x.save(); x.translate(q * 60, q * 160); const gl = x.createLinearGradient(90, 0, 330, 0); gl.addColorStop(0, '#0b1417'); gl.addColorStop(.6, bj); gl.addColorStop(1, '#0c1518'); x.fillStyle = gl; x.beginPath(); x.moveTo(112, -286); x.quadraticCurveTo(152, -300, 194, -296); x.lineTo(352, 560); x.lineTo(96, 560); x.closePath(); x.fill();
      const gh = x.createLinearGradient(186, -430, 40, -360); gh.addColorStop(0, kul[0]); gh.addColorStop(1, kul[1]);
      x.fillStyle = gh; x.beginPath(); x.moveTo(118, -284); x.bezierCurveTo(96, -330, 92, -380, 104, -424); x.bezierCurveTo(118, -452, 158, -454, 172, -426); x.bezierCurveTo(190, -388, 196, -336, 192, -288); x.closePath(); x.fill();
      for (let f = 3; f >= 0; f--) { const y0 = -432 + f * 24, L = [104, 116, 108, 88][f], an = [-.16, -.05, .06, .18][f], w = 25 - f * 1.4; x.save(); x.translate(136 - f * 2, y0); x.rotate(an); x.lineCap = 'round'; x.strokeStyle = 'rgba(14,8,6,.55)'; x.lineWidth = w + 4; x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(-L * .5, -7, -L, 2); x.stroke(); const gj = x.createLinearGradient(0, -w * .5, 0, w * .6); gj.addColorStop(0, kul[0]); gj.addColorStop(1, kul[1]); x.strokeStyle = gj; x.lineWidth = w; x.beginPath(); x.moveTo(4, 0); x.quadraticCurveTo(-L * .5, -7, -L, 2); x.stroke(); x.fillStyle = 'rgba(214,178,158,.45)'; x.beginPath(); x.ellipse(-L - 3, 0, 8, 6.5, .1, 0, 7); x.fill(); x.restore(); }
      x.strokeStyle = `rgba(${tepi},.55)`; x.lineWidth = 4; x.beginPath(); x.moveTo(192, -288); x.bezierCurveTo(196, -336, 190, -388, 172, -426); x.stroke(); x.restore(); }
    x.restore();
  }
  function ranjangBayi(x, cx, cy, k, t, o = {}) {    // ranjang bayi kayu berjeruji + bayi terbungkus selimut; (cx, cy) = tengah bawah
    x.save(); x.translate(cx, cy); x.scale(k, k); const ky = o.kayu || '#3b2c20', kt = o.tepi || '150,200,215';
    x.fillStyle = '#0a0f11'; x.fillRect(-300, -330, 600, 190);
    const gs = x.createLinearGradient(0, -300, 0, -180); gs.addColorStop(0, o.selimut || 'rgb(178,184,176)'); gs.addColorStop(1, 'rgb(60,70,72)'); const np = Math.sin(t * 2.2) * 3;
    x.fillStyle = 'rgb(96,106,106)'; x.fillRect(-290, -190, 580, 40);
    x.fillStyle = gs; x.beginPath(); x.moveTo(-90, -180); x.bezierCurveTo(-60, -270 - np, 120, -270 - np, 190, -180); x.closePath(); x.fill();
    { x.save(); x.translate(-126, -222); x.rotate(-.12); const gk = x.createRadialGradient(12, -8, 6, 0, 0, 58); gk.addColorStop(0, 'rgb(186,140,112)'); gk.addColorStop(1, 'rgb(98,68,54)'); x.fillStyle = '#17120f'; x.beginPath(); x.ellipse(-5, -4, 53, 50, 0, 0, 7); x.fill(); x.fillStyle = gk; x.beginPath(); x.moveTo(-34, 30); x.bezierCurveTo(-46, 4, -34, -34, 6, -38); x.bezierCurveTo(44, -40, 56, -8, 50, 16); x.bezierCurveTo(44, 44, -10, 54, -34, 30); x.fill(); x.fillStyle = 'rgb(122,86,68)'; x.beginPath(); x.ellipse(-36, 8, 9, 13, .1, 0, 7); x.fill(); x.strokeStyle = 'rgba(30,16,12,.85)'; x.lineWidth = 3.4; x.lineCap = 'round'; x.beginPath(); x.arc(14, -2, 9, .4, 2.7); x.stroke(); x.beginPath(); x.arc(39, -3, 7, .4, 2.7); x.stroke(); x.lineWidth = 2.6; x.beginPath(); x.arc(30, 13, 4, .3, 2.8); x.stroke(); x.strokeStyle = 'rgba(120,52,44,.8)'; x.beginPath(); x.moveTo(22, 26); x.quadraticCurveTo(29, 30, 37, 25); x.stroke(); x.restore(); }
    x.fillStyle = ky; for (let i = 0; i <= 11; i++) x.fillRect(-300 + i * 53, -340, 13, 220); x.fillRect(-318, -362, 640, 28); x.fillRect(-318, -140, 640, 34); for (const q of [-318, 294]) x.fillRect(q, -420, 28, 420);
    x.fillStyle = `rgba(${kt},.4)`; x.fillRect(-318, -364, 640, 4); for (let i = 0; i <= 11; i++) x.fillRect(-300 + i * 53, -334, 3, 194); for (const q of [-318, 294]) x.fillRect(q, -420, 4, 420);
    x.restore();
  }
  // halaman belakang malam: langit berkabut + bulan, atap tetangga, pohon pisang, tembok, tali jemuran
  const TALI = X => 790 + 34 * (1 - Math.pow((X - 600) / 480, 2));
  function halaman(x, t, o = {}) {
    N.langit(x, '#123038', '#0a181c', 0, 1400); N.cahaya(x, o.bx || 640, 760, 900, '150,205,215', .62); N.cahaya(x, o.bx || 640, 760, 330, '205,232,228', .5);
    N.kabut(x, t, 420, 760, .42, '', 12, [0, 1]);
    x.fillStyle = '#081316'; x.beginPath(); x.moveTo(-10, 1060); x.lineTo(150, 930); x.lineTo(330, 1060); x.lineTo(330, 1200); x.lineTo(-10, 1200); x.fill(); x.beginPath(); x.moveTo(850, 1080); x.lineTo(1040, 950); x.lineTo(1220, 1060); x.lineTo(1220, 1200); x.lineTo(850, 1200); x.fill();
    x.save(); x.translate(1090, 1230); x.fillStyle = '#050c0e'; x.fillRect(-16, -420, 32, 440); for (const [r, L] of [[-2.5, 300], [-2.0, 330], [-1.35, 330], [-.8, 300], [-.4, 240]]) { x.save(); x.translate(0, -410); x.rotate(r); x.beginPath(); x.moveTo(0, 0); x.quadraticCurveTo(L * .5, -62, L, 26); x.quadraticCurveTo(L * .5, 34, 0, 0); x.fill(); x.restore(); } x.restore();
    const gt = x.createLinearGradient(0, 1150, 0, 1370); gt.addColorStop(0, '#152529'); gt.addColorStop(1, '#0a1417'); x.fillStyle = gt; x.fillRect(0, 1150, W, 230); x.fillStyle = 'rgba(160,205,215,.2)'; x.fillRect(0, 1150, W, 5);
    x.strokeStyle = 'rgba(0,0,0,.35)'; x.lineWidth = 3; for (let r = 0; r < 5; r++) for (let i = 0; i < 9; i++) x.strokeRect(i * 150 - (r % 2) * 75, 1156 + r * 46, 150, 46);
    const gl = x.createLinearGradient(0, 1370, 0, H); gl.addColorStop(0, '#11201f'); gl.addColorStop(1, '#050a0b'); x.fillStyle = gl; x.fillRect(0, 1370, W, H - 1370); N.cahaya(x, 600, 1480, 560, '130,180,190', .22);
    x.strokeStyle = 'rgba(120,160,150,.16)'; x.lineWidth = 3; const r = rnd(19); for (let i = 0; i < 90; i++) { const gx = r() * W, gy = 1390 + r() * 600; x.beginPath(); x.moveTo(gx, gy); x.lineTo(gx + (r() - .5) * 14, gy - 12 - r() * 16); x.stroke(); }
    if (o.tali === false) return;
    // tiang + tali
    for (const px of [120, 1080]) { x.fillStyle = '#04090a'; x.fillRect(px - 10, 740, 20, 800); x.fillRect(px - 60, 770, 120, 14); x.fillStyle = 'rgba(160,210,220,.3)'; x.fillRect(px - 10, 740, 3, 800); }
    x.strokeStyle = 'rgba(205,222,222,.75)'; x.lineWidth = 4; x.beginPath(); for (let X = 120; X <= 1080; X += 40) x.lineTo(X, TALI(X)); x.stroke();
    x.fillStyle = '#b9a680'; for (const X of (o.jepitan || [230, 330, 880, 960])) { x.save(); x.translate(X, TALI(X)); x.rotate(o.ayunJepit ? Math.sin(t * 3 + X) * .25 : 0); x.fillRect(-6, -14, 12, 46); x.restore(); }
  }
  function halamanZoom(x, z, cx, cy, f) { x.save(); x.translate(600, 1020); x.scale(z, z); x.translate(-cx, -cy); f(); x.restore(); }
  function jendelaDapur(x, t, o = {}) {              // dari dalam dapur gelap/hangat: jendela besar ke halaman belakang
    const h = o.hangat == null ? .8 : o.hangat; N.langit(x, '#0d1719', '#05090a'); if (h > .01) { x.save(); x.globalAlpha = h; N.langit(x, '#3c2816', '#120b06'); x.restore(); }
    x.strokeStyle = 'rgba(0,0,0,.22)'; x.lineWidth = 3; for (let i = 0; i < 8; i++) for (let j = 0; j < 12; j++) x.strokeRect(i * 160, 90 + j * 110, 160, 110);
    x.save(); x.beginPath(); x.rect(210, 380, 780, 900); x.clip(); x.translate(600, 830); x.scale(o.z || .86, o.z || .86); x.translate(-600, -(o.fy || 1040)); o.luar(); x.restore();
    x.fillStyle = `rgba(200,225,230,.05)`; x.beginPath(); x.moveTo(300, 380); x.lineTo(460, 380); x.lineTo(260, 1280); x.lineTo(210, 1280); x.lineTo(210, 800); x.fill();
    x.strokeStyle = h > .3 ? '#2c1d11' : '#0b1214'; x.lineWidth = 34; x.strokeRect(200, 370, 800, 920); x.lineWidth = 18; x.beginPath(); x.moveTo(600, 380); x.lineTo(600, 1280); x.stroke();
    x.strokeStyle = `rgba(${h > .3 ? '255,190,120' : '150,200,215'},.35)`; x.lineWidth = 4; x.strokeRect(219, 389, 762, 882);
    x.fillStyle = h > .3 ? '#1d130b' : '#070c0e'; x.fillRect(0, 1330, W, H - 1330); x.fillStyle = `rgba(${h > .3 ? '255,190,120' : '150,200,215'},.3)`; x.fillRect(0, 1330, W, 5);
    // ceret + gelas di meja dapur
    x.fillStyle = '#050708'; x.beginPath(); x.ellipse(1040, 1290, 74, 60, 0, 0, 7); x.fill(); x.fillRect(1010, 1215, 60, 26); x.strokeStyle = '#050708'; x.lineWidth = 12; x.beginPath(); x.arc(1040, 1225, 52, 3.3, 6.1); x.stroke(); x.beginPath(); x.moveTo(975, 1290); x.lineTo(930, 1240); x.stroke();
    if (h > .05) N.cahaya(x, 940, 120, 900, '255,175,90', .5 * h);
  }

  // ================= KASUS 04 · JEMURAN SAMPAI MALAM (Banjarmasin) — disetujui Bos 21 Des =================
  const DGN = 'rgb(16,34,38)';
  function kamarBayi(x, t, h, o = {}) {              // kamar bayi: jendela bulan, ranjang bayi, hangat/dingin
    N.langit(x, '#173038', '#081113'); if (h > .01) { x.save(); x.globalAlpha = h; N.langit(x, '#4a301a', '#160d07'); x.restore(); }
    N.cahaya(x, 860, 720, 820, '140,195,212', .5 * (1 - h * .7)); x.fillStyle = `rgba(150,200,215,${.55 - .3 * h})`; x.fillRect(740, 470, 330, 430); x.fillStyle = '#060b0d'; x.fillRect(898, 470, 12, 430); x.fillRect(740, 670, 330, 10);
    x.fillStyle = h > .3 ? '#5b3f2a' : '#1b2e34'; for (const [a, b] of [[690, 80], [1040, 90]]) { x.beginPath(); x.moveTo(a, 440); x.lineTo(a + b, 440); x.quadraticCurveTo(a + b + 14, 700, a + b - 8, 960); x.lineTo(a - 10, 960); x.closePath(); x.fill(); }
    x.fillStyle = h > .3 ? '#1f140b' : '#0a1417'; x.fillRect(0, 1420, W, H - 1420); x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 3; for (let i = -8; i <= 8; i++) { x.beginPath(); x.moveTo(600 + i * 90, 1420); x.lineTo(600 + i * 270, H); x.stroke(); }
    x.fillStyle = h > .3 ? 'rgba(255,190,120,.16)' : 'rgba(150,200,215,.12)'; x.fillRect(0, 1414, W, 8);
    if (h > .05) { N.cahaya(x, 260, 640, 760, '255,178,96', .6 * h); x.fillStyle = `rgba(255,226,170,${.95 * h})`; x.beginPath(); x.moveTo(205, 610); x.lineTo(315, 610); x.lineTo(350, 710); x.lineTo(170, 710); x.closePath(); x.fill(); x.fillStyle = '#0c0805'; x.fillRect(250, 710, 20, 700); }
    // mainan gantung di atas ranjang
    if (o.gantung !== false) { x.strokeStyle = 'rgba(10,14,16,.9)'; x.lineWidth = 4; x.beginPath(); x.moveTo(520, 0); x.lineTo(520, 860); x.moveTo(410, 860); x.lineTo(630, 860); x.stroke(); for (const [i, q] of [410, 520, 630].entries()) { const s = Math.sin(t * 1.1 + i) * 12; x.beginPath(); x.moveTo(q, 860); x.lineTo(q + s, 960); x.stroke(); x.fillStyle = '#11191b'; x.beginPath(); x.arc(q + s, 980, 24, 0, 7); x.fill(); } }
  }
  function dasterHidup(x, cx, cy, k, t, o = {}) {    // daster yang DIPAKAI kepala tanpa badan: berdiri sendiri, di bawah kelim tidak ada kaki
    N.cahaya(x, cx, cy + 300 * k, 560 * k, '150,205,215', .3); x.fillStyle = 'rgba(0,0,0,.5)'; x.beginPath(); x.ellipse(cx, cy + 905 * k, 190 * k, 22 * k, 0, 0, 7); x.fill();
    if (o.kepala) { const hy = cy - 118 * k; daster(x, cx, cy, k, t, { isi: 1, rot: o.rot, ayun: o.ayun }); x.fillStyle = '#030506'; x.beginPath(); x.moveTo(cx - 34 * k, hy + 40 * k); x.lineTo(cx - 40 * k, cy + 26 * k); x.lineTo(cx + 40 * k, cy + 26 * k); x.lineTo(cx + 34 * k, hy + 40 * k); x.fill(); kepalaUrai(x, cx + (o.dx || 0) * k, hy, k * (o.kk || 1.1), t, { miring: o.miring == null ? .28 : o.miring, panjang: o.panjang || 380, wajah: o.wajah, mata: o.mata }); }
    else daster(x, cx, cy, k, t, { isi: 1, rot: o.rot, ayun: o.ayun });
  }
  adegan('k04_hook', (el, t, s) => {                 // HOOK: daster di jemuran terisi, di atas kerahnya kepala berambut panjang bermata pucat
    const x = ctx(el), lt = t - s.a; halaman(x, t, { bx: 600 });
    dasterHidup(x, 600, 850, .8, t, { kepala: 1, kk: 1.24, wajah: false, mata: 1, miring: .3 - .55 * eo((lt - 1.2) / .6), ayun: Math.sin(t * .9) * 22, panjang: 330 });
    x.fillStyle = '#c9b58c'; for (const X of [492, 708]) x.fillRect(X - 6, 818, 12, 84); 
    N.kabut(x, t, 1250, 480, .3, '', 26, [2]); selesaiNoir(x, t, .7, 600, 1000);
  });
  adegan('k04_hookdekat', (el, t, s) => {            // dekat: kepala di atas kerah daster menoleh ke penonton, mata menyala dari balik rambut
    const x = ctx(el), lt = t - s.a, m = eo((lt - .15) / .4); halamanZoom(x, 2.05 + .1 * eo(lt / 1.6), 600, 900, () => { halaman(x, t, { bx: 600, jepitan: [230, 960] }); dasterHidup(x, 600, 890, .8, t, { kepala: 1, kk: 1.24, wajah: false, mata: .35 + .65 * m, miring: -.5 + .62 * m, dx: -16 + 16 * m, ayun: Math.sin(t * .9) * 22, panjang: 330 }); }); selesaiNoir(x, t, .74, 600, 950);
  });
  adegan('k04_jemuran', (el, t, s) => { const x = ctx(el); halaman(x, t); daster(x, 600, 836, .62, t, { jepit: 1, ayun: Math.sin(t * .8) * 12 }); N.kabut(x, t, 1200, 500, .3, '', 24, [2]); selesaiNoir(x, t, .8, 600, 1050); });
  adegan('k04_bayi', (el, t, s) => {                 // Lina menunduk di ranjang bayi, lampu kamar hangat
    const x = ctx(el); kamarBayi(x, t, N.kedip(t, 3)); profil(x, 300, 1560, 1.55, { tepi: '255,195,125', baju: '#4a3a30', tidur: true, rot: .1 }); ranjangBayi(x, 740, 1720, 1.2, t, { tepi: '255,195,125', kayu: '#4a3220', selimut: 'rgb(214,196,164)' }); selesaiNoir(x, t, .82, 560, 1150);
  });
  adegan('k04_suami', (el, t, s) => {                // suami berhelm keluar pintu depan
    const x = ctx(el), lt = t - s.a, m = eo(lt / 3); ruangTamu(x, t, { hangat: N.kedip(t, 7) }); const k = .78 - .3 * m, by = 1170 - 90 * m; orangBelakang(x, 600, by, k, { t, baju: '#3a2d22', tepi: '255,190,120', pendek: 1, penuh: 1 });
    x.fillStyle = '#0a0c0e'; x.beginPath(); x.ellipse(600, by - 452 * k, 116 * k, 122 * k, 0, 0, 7); x.fill(); x.fillStyle = 'rgba(150,110,70,.55)'; x.fillRect(600 - 110 * k, by - 440 * k, 220 * k, 14 * k); x.strokeStyle = 'rgba(255,190,120,.7)'; x.lineWidth = 5; x.beginPath(); x.ellipse(600, by - 452 * k, 116 * k, 122 * k, 0, 3.6, 5.6); x.stroke(); selesaiNoir(x, t, .84, 600, 1000);
  });
  adegan('k04_intip', (el, t, s) => {                // Lina dari belakang di jendela dapur; daster jauh di luar
    const x = ctx(el); jendelaDapur(x, t, { hangat: .85 * N.kedip(t, 5), luar: () => { halaman(x, t); daster(x, 640, 836, .5, t, { jepit: 1, ayun: Math.sin(t * .8) * 10 }); } }); orangBelakang(x, 400, 2060, 1.75, { t, baju: '#4a3a30', tepi: '255,190,120', sisi: 1 }); selesaiNoir(x, t, .8, 600, 950);
  });
  adegan('k04_goyang', (el, t, s) => {               // dekat: daster bergoyang sendiri, sesuatu mengisi bajunya
    const x = ctx(el), lt = t - s.a, a = Math.sin(lt * 2.6) * 70 + Math.cos(lt * 1.7) * 24; halamanZoom(x, 1.5, 600, 1130, () => { halaman(x, t); daster(x, 600, 836, .8, t, { jepit: 1, ayun: a, rot: a * .0011, isi: .3 + .5 * cl(lt / 1.6) }); }); selesaiNoir(x, t, .8, 600, 1050);
  });
  adegan('k04_dekat', (el, t, s) => {                // daster tiba-tiba tepat di balik jendela dapur
    const x = ctx(el), lt = t - s.a; jendelaDapur(x, t, { hangat: .6 * N.kedip(t, 5), z: 1, fy: 1040, luar: () => { halaman(x, t, { jepitan: [230, 330, 500, 700, 880] }); daster(x, 640 + 5 * Math.sin(t * 1.3), 760 - 20 * eo(lt / 1.2), 1.12, t, { isi: .8, ayun: Math.sin(t * 1.2) * 20 }); N.kabut(x, t, 1150, 420, .3, '', 24, [2]); } }); selesaiNoir(x, t, .8, 600, 950);
  });
  adegan('k04_kedip', (el, t, s) => {                // mata Lina dari dekat, berkedip sekali
    const x = ctx(el), lt = t - s.a, b = lt < .12 ? 1 : lt < .3 ? 1 - (lt - .12) / .18 : lt < .55 ? (lt - .3) / .25 : 1; N.langit(x, '#20160f', '#070605'); N.cahaya(x, 1000, 700, 800, '150,205,220', .3);
    x.save(); x.translate(600, 960); x.scale(1.02 + lt * .03, 1.02 + lt * .03); const g = x.createLinearGradient(-500, 0, 500, 0); g.addColorStop(0, 'rgb(46,32,25)'); g.addColorStop(1, 'rgb(142,104,80)'); x.fillStyle = g; x.fillRect(-900, -1300, 1800, 2700);
    x.fillStyle = 'rgba(20,12,9,.85)'; x.beginPath(); x.moveTo(-330, -190); x.quadraticCurveTo(-30, -320, 330, -190); x.quadraticCurveTo(-20, -262, -330, -190); x.fill();
    const bh = 118 * b + 2; x.fillStyle = 'rgba(30,18,14,.55)'; x.beginPath(); x.ellipse(0, 4, 320, 160, 0, 0, 7); x.fill(); x.save(); x.beginPath(); x.moveTo(-270, 20); x.quadraticCurveTo(0, -bh * 1.5, 270, 0); x.quadraticCurveTo(0, bh * 1.05, -270, 20); x.closePath(); x.clip(); x.fillStyle = 'rgb(196,200,192)'; x.fillRect(-300, -200, 600, 400); x.fillStyle = '#1c110b'; x.beginPath(); x.arc(20, -6, 104, 0, 7); x.fill(); x.fillStyle = '#020202'; x.beginPath(); x.arc(20, -6, 50, 0, 7); x.fill();
    daster(x, 44, -56, .1, t, { isi: .6, warna: [[214, 190, 184], [130, 100, 100]] }); x.restore(); x.strokeStyle = '#080504'; x.lineWidth = 16; x.beginPath(); x.moveTo(-270, 20); x.quadraticCurveTo(0, -bh * 1.5, 270, 0); x.stroke(); x.restore(); selesaiNoir(x, t, .86, 640, 950, false);
  });
  adegan('k04_kunci', (el, t, s) => {                // tangan memutar kunci pintu dapur
    const x = ctx(el), lt = t - s.a, p = eo((lt - .35) / .35) * 1.5; N.langit(x, '#3a2616', '#120b06'); x.fillStyle = '#4b321e'; x.fillRect(0, 0, 820, H); x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 8; x.strokeRect(90, 200, 560, 700); x.strokeRect(90, 1080, 560, 900); x.fillStyle = '#140c07'; x.fillRect(820, 0, 30, H);
    N.cahaya(x, 300, 300, 1000, '255,178,96', .5 * N.kedip(t, 5)); x.fillStyle = '#9a8460'; x.fillRect(640, 820, 110, 330); x.fillStyle = '#1a130c'; x.beginPath(); x.arc(695, 1060, 17, 0, 7); x.fill(); x.fillStyle = '#c4ab78'; x.fillRect(520, 890, 190, 34);
    x.save(); x.translate(695, 1060); x.rotate(p); x.fillStyle = '#d0ba86'; x.beginPath(); x.ellipse(0, 62, 34, 44, 0, 0, 7); x.fill(); x.fillStyle = '#3a2616'; x.beginPath(); x.ellipse(0, 68, 14, 18, 0, 0, 7); x.fill(); x.restore();
    x.save(); x.translate(700, 1120); x.rotate(p * .22); x.fillStyle = '#2b1b13'; x.beginPath(); x.moveTo(560, 420); x.bezierCurveTo(360, 200, 180, 150, 60, 70); x.bezierCurveTo(20, 40, -30, 20, -36, -10); x.bezierCurveTo(-30, -44, 20, -40, 60, -10); x.bezierCurveTo(200, 10, 420, 40, 640, 190); x.closePath(); x.fill(); x.strokeStyle = 'rgba(255,190,120,.6)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-36, -10); x.bezierCurveTo(-30, -44, 20, -40, 60, -10); x.bezierCurveTo(200, 10, 420, 40, 640, 190); x.stroke();
    x.fillStyle = '#23150e'; for (const [a, b, r] of [[-8, 34, .5], [26, 66, .55], [62, 92, .6]]) { x.save(); x.translate(a, b); x.rotate(r); x.beginPath(); x.ellipse(0, 0, 58, 21, 0, 0, 7); x.fill(); x.strokeStyle = 'rgba(255,190,120,.25)'; x.lineWidth = 3; x.stroke(); x.restore(); } x.restore(); selesaiNoir(x, t, .84, 640, 1050, false);
  });
  adegan('k04_gelap', (el, t, s) => {                // lampu padam. DETAIL JANGGAL: kepala tanpa badan melayang di balik kaca (tidak disebut)
    const x = ctx(el), lt = t - s.a, h = .7 * (1 - eo((lt + .3) / .7)); jendelaDapur(x, t, { hangat: h, luar: () => { halaman(x, t, { jepitan: [230, 330, 880] }); daster(x, 480, 836, .5, t, { jepit: 1, isi: .5, ayun: Math.sin(t * 1.2) * 14 }); const a = cl((lt - .5) / .5) * (1 - cl((lt - 1.9) / .4)); if (a > .01) { x.save(); x.globalAlpha = a; kepalaUrai(x, 860 - lt * 34, 930 + Math.sin(t * 1.2) * 10, .62, t, { panjang: 520, miring: -.2, wajah: false }); x.restore(); } } });
    orangBelakang(x, 330, 2080, 1.75, { t, sisi: 1 }); selesaiNoir(x, t, .8, 640, 950);
  });
  adegan('k04_kosong', (el, t, s) => {               // tali kosong, dua jepitan masih bergoyang
    const x = ctx(el), lt = t - s.a; halaman(x, t, { jepitan: [230, 960] }); x.fillStyle = '#d0bd92'; for (const X of [540, 660]) { x.save(); x.translate(X, TALI(X)); x.rotate(Math.sin(lt * 5 + X) * .5 * Math.exp(-lt * .35)); x.fillRect(-7, -14, 14, 54); x.restore(); } N.kabut(x, t, 1150, 520, .35, '', 26, [2]); selesaiNoir(x, t, .78, 600, 1000);
  });
  adegan('k04_jepit', (el, t, s) => {                // dekat: dua jepitan bergoyang di tali
    const x = ctx(el), lt = t - s.a; halamanZoom(x, 3, 600, 850, () => { halaman(x, t, { jepitan: [] }); x.fillStyle = '#d0bd92'; for (const X of [540, 660]) { x.save(); x.translate(X, TALI(X)); x.rotate(Math.sin(lt * 5.5 + X) * .55 * Math.exp(-lt * .5)); x.fillRect(-9, -16, 8, 62); x.fillRect(2, -16, 8, 62); x.fillStyle = '#6d5c3c'; x.fillRect(-10, 4, 21, 6); x.fillStyle = '#d0bd92'; x.restore(); } }); selesaiNoir(x, t, .84, 600, 950);
  });
  function lorongBayi(x, t, o = {}) {                // lorong rumah, pintu kamar bayi terbuka sedikit bercahaya dingin; bayangan daster lewat
    lorongRumah(x, t, { hangat: .2, celah: o.celah || .7 }); const cx0 = 602, w = 84; x.save(); x.beginPath(); x.rect(cx0 + 120 * (1 - (o.celah || .7)), 608, w, 566); x.clip(); x.fillStyle = 'rgb(88,126,136)'; x.fillRect(480, 600, 260, 580); N.cahaya(x, 670, 800, 260, '180,220,228', .5); if (o.isi) o.isi(); x.restore();
    x.save(); x.globalCompositeOperation = 'screen'; const g = x.createLinearGradient(0, 1180, 0, 1800); g.addColorStop(0, 'rgba(130,185,200,.45)'); g.addColorStop(1, 'rgba(130,185,200,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(640, 1180); x.lineTo(722, 1180); x.lineTo(900, 1800); x.lineTo(520, 1800); x.fill(); x.restore();
  }
  adegan('k04_lorong', (el, t, s) => { const x = ctx(el), lt = t - s.a, z = 1.25 + .1 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-620, -920); lorongBayi(x, t); x.restore(); selesaiNoir(x, t, .84, 640, 950); });
  adegan('k04_celah', (el, t, s) => { const x = ctx(el), lt = t - s.a, z = 2.1 + .12 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-660, -900); lorongBayi(x, t, { isi: () => { daster(x, 745 - 60 * eo(lt / 2.2) + Math.sin(lt * 1.6) * 8, 742, .5, t, { isi: 1, ayun: Math.sin(lt * 1.6) * 30 }); } }); x.restore(); selesaiNoir(x, t, .84, 640, 950); });
  adegan('k04_lari', (el, t, s) => {                 // Lina dari belakang berlari di lorong ke pintu bercahaya
    const x = ctx(el), lt = t - s.a, z = 1.1 + .35 * eo(lt / 1.6); x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-630, -930); lorongBayi(x, t); x.restore(); orangBelakang(x, 560 + Math.sin(lt * 8) * 22, 1960 - 120 * eo(lt / 1.4) + Math.abs(Math.cos(lt * 8)) * -26, 1.35 - .3 * eo(lt / 1.4), { t, sisi: 1, penuh: 1 }); selesaiNoir(x, t, .84, 640, 950);
  });
  adegan('k04_berdiri', (el, t, s) => {              // kamar bayi dingin: daster berdiri di samping ranjang, tanpa kepala, tanpa kaki
    const x = ctx(el); kamarBayi(x, t, 0); ranjangBayi(x, 400, 1690, 1.02, t); dasterHidup(x, 860, 830, .86, t, { ayun: Math.sin(t * .8) * 14, rot: .05 }); selesaiNoir(x, t, .8, 640, 1100);
  });
  adegan('k04_lengan', (el, t, s) => {               // dekat: lubang lengan & kerah daster kosong, gelap
    const x = ctx(el), lt = t - s.a; kamarBayi(x, t, 0, { gantung: false }); daster(x, 780 - 30 * eo(lt / 1.6), 700, 2.3, t, { isi: 1, ayun: 10 }); selesaiNoir(x, t, .84, 520, 1050);
  });
  adegan('k04_kaki', (el, t, s) => {                 // dekat lantai: kelim daster melayang, di bawahnya tidak ada kaki
    const x = ctx(el); N.langit(x, '#15292f', '#0a1518', 0, 1320); N.cahaya(x, 600, 1200, 800, '150,205,215', .5); x.fillStyle = '#101f23'; x.fillRect(0, 1320, W, H - 1320); x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 4; for (let i = -7; i <= 7; i++) { x.beginPath(); x.moveTo(600 + i * 130, 1320); x.lineTo(600 + i * 330, H); x.stroke(); }
    x.fillStyle = '#2b2119'; x.fillRect(60, 0, 52, 1430); x.fillStyle = 'rgba(150,200,215,.4)'; x.fillRect(60, 0, 6, 1430);
    x.fillStyle = 'rgba(0,0,0,.6)'; x.beginPath(); x.ellipse(640, 1560, 420, 46, 0, 0, 7); x.fill(); daster(x, 640, -740 + Math.sin(t * 1.4) * 14, 2.3, t, { isi: 1, ayun: Math.sin(t * 1.1) * 26 }); N.kabut(x, t, 1250, 420, .35, '', 30, [2]); selesaiNoir(x, t, .8, 620, 1200);
  });
  adegan('k04_naik', (el, t, s) => {                 // kerah kosong dari dekat: rambut hitam naik dari dalam baju
    const x = ctx(el), lt = t - s.a, n = eo(lt / 1.3); kamarBayi(x, t, 0, { gantung: false }); const cy = 1180; daster(x, 600, cy, 2.2, t, { isi: 1, ayun: 0 }); x.save(); x.beginPath(); x.moveTo(0, 0); x.lineTo(W, 0); x.lineTo(W, cy); x.lineTo(736, cy); x.quadraticCurveTo(600, cy + 163, 464, cy); x.lineTo(0, cy); x.closePath(); x.clip(); kepalaUrai(x, 600, cy + 190 - 230 * n, 1.35, t, { wajah: false, mata: 0, panjang: 260 }); x.restore();
    x.strokeStyle = 'rgba(235,220,196,.6)'; x.lineWidth = 11; x.beginPath(); x.moveTo(464, cy); x.quadraticCurveTo(600, cy + 163, 736, cy); x.stroke(); selesaiNoir(x, t, .84, 600, 1050);
  });
  // bayangan lembut: gambar fn di kanvas kecil, jadikan hitam, perbesar (murah)
  const KB = kanvas(300, 510);
  function bayang(x, fn, a = .6, o = {}) { const y = KB.getContext('2d'); y.setTransform(1, 0, 0, 1, 0, 0); y.globalCompositeOperation = 'source-over'; y.clearRect(0, 0, 300, 510); y.setTransform(.25, 0, 0, .25, 0, 0); fn(y); y.setTransform(1, 0, 0, 1, 0, 0); y.globalCompositeOperation = 'source-in'; y.fillStyle = o.warna || '#010304'; y.fillRect(0, 0, 300, 510);
    x.save(); x.globalAlpha = a; x.filter = `blur(${o.blur || 12}px)`; x.translate(o.dx || 0, o.dy || 0); x.drawImage(KB, 0, 0, 1200 * (o.sx || 1), 2040 * (o.sy || 1)); x.restore(); }
  function wajahDekat(x, cx, cy, k, mir, t, o = {}) {   // wajah puncak: pucat, cekung, rahang jatuh, rongga mata tanpa bola mata; rambut jatuh ke bawah (dunia)
    const buka = o.buka == null ? 1 : o.buka; x.save(); x.translate(cx, cy); x.rotate(mir); x.scale(k, k);
    x.fillStyle = '#030506'; x.beginPath(); x.ellipse(0, -60, 236, 290, 0, 0, 7); x.fill();
    const g = x.createRadialGradient(70, -110, 10, 10, 20, 390); g.addColorStop(0, 'rgb(214,222,212)'); g.addColorStop(.42, 'rgb(150,164,158)'); g.addColorStop(1, 'rgb(26,36,38)');
    const bw = 300 + 60 * buka; const muka = () => { x.beginPath(); x.moveTo(0, -276); x.bezierCurveTo(130, -276, 176, -170, 168, -50); x.bezierCurveTo(166, 20, 138, 60, 130, 130); x.bezierCurveTo(122, 220, 70, bw, 6, bw); x.bezierCurveTo(-60, bw, -114, 220, -124, 130); x.bezierCurveTo(-134, 60, -164, 20, -166, -50); x.bezierCurveTo(-174, -170, -130, -276, 0, -276); };
    muka(); x.fillStyle = g; x.fill(); x.save(); muka(); x.clip();
    const lem = (a, b, r1, r2, q, w = 0) => { x.save(); x.translate(a, b); x.rotate(w); x.scale(1, r2 / r1); const h = x.createRadialGradient(0, 0, 0, 0, 0, r1); h.addColorStop(0, `rgba(4,8,10,${q})`); h.addColorStop(.55, `rgba(4,8,10,${q * .72})`); h.addColorStop(1, 'rgba(4,8,10,0)'); x.fillStyle = h; x.beginPath(); x.arc(0, 0, r1, 0, 7); x.fill(); x.restore(); };
    lem(-150, 60, 120, 260, .85); lem(140, 110, 70, 170, .7); lem(-78, 90, 46, 110, .5, .2); lem(92, 96, 40, 104, .5, -.2);   // pelipis & pipi cekung
    for (const s of [-1, 1]) { lem(s * 74, -46, 92, 84, 1); lem(s * 72, -44, 58, 54 + (s > 0 ? 8 : 0), 1); lem(s * 72, -44, 52, 48, 1); }
    x.strokeStyle = 'rgba(20,28,30,.5)'; x.lineCap = 'round'; x.lineWidth = 5; for (const s of [-1, 1]) for (let j = 0; j < 3; j++) { x.beginPath(); x.moveTo(s * (30 + j * 26), 26 + j * 5); x.quadraticCurveTo(s * (76 + j * 12), 44 + j * 6, s * (118 + j * 5), 12 + j * 8); x.stroke(); }
    lem(-2, 44, 24, 60, .55); lem(-14, 84, 13, 10, 1); lem(16, 84, 13, 10, 1);
    x.fillStyle = 'rgba(226,232,222,.32)'; x.beginPath(); x.ellipse(10, 10, 9, 62, .02, 0, 7); x.fill();
    if (o.senyum) {                                  // 23 Des: senyum tipis terlalu lebar (tanpa gigi), sudut menarik pipi
      const sw = 66 + 54 * buka; lem(0, 196, 150, 60, .55); x.fillStyle = '#010202'; x.beginPath(); x.moveTo(-sw, 150); x.bezierCurveTo(-sw * .5, 208, sw * .5, 208, sw, 146); x.bezierCurveTo(sw * .5, 236, -sw * .5, 238, -sw, 150); x.fill(); x.strokeStyle = 'rgba(10,16,18,.7)'; x.lineWidth = 6; for (const q of [-1, 1]) { x.beginPath(); x.moveTo(q * (sw + 2), 120); x.quadraticCurveTo(q * (sw + 20), 148, q * (sw - 2), 176); x.stroke(); }
    } else {
    const mh = 24 + 74 * buka; lem(2, 190 + mh * .2, 92, mh + 44, .75); x.fillStyle = '#010202'; x.beginPath(); x.moveTo(-54, 164); x.bezierCurveTo(-30, 132, 34, 134, 58, 160); x.bezierCurveTo(62, 164 + mh, 34, 178 + mh * 1.3, 4, 178 + mh * 1.3); x.bezierCurveTo(-34, 178 + mh * 1.3, -58, 164 + mh, -54, 164); x.fill();
    x.strokeStyle = 'rgba(170,182,174,.35)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-54, 164); x.bezierCurveTo(-30, 132, 34, 134, 58, 160); x.stroke();
    }
    x.restore(); for (const s of [-1, 1]) { N.cahaya(x, s * 70, -40, 40, '220,236,206', .55); x.fillStyle = 'rgba(232,240,216,.95)'; x.beginPath(); x.arc(s * 70 + Math.sin(t * 9) * 1.5, -40, 5.5, 0, 7); x.fill(); }
    x.restore();
  }
  function hantaman(x, t, lt, o = {}) {              // wajah pucat menerjang kamera; dipakai <= 1,5 dtk
    const e0 = o.lama || .5, k = .92 + .52 * eo(lt / e0), gt = Math.sin(t * 37) * 5 * (1 - cl(lt / .8)), mir = (o.miring || .3) - (o.putar || .55) * (1 - eo(lt / (e0 * .56))), cx = 600 + gt, cy = o.y || 900;
    rambutUrai(x, cx, cy - 190 * k, 560 * k, 1250, t, { n: 19 }); wajahDekat(x, cx, cy, k, mir, t, { buka: eo(lt / .55), senyum: o.senyum });
    // tirai rambut depan: beberapa helai tebal melintang di dahi & sisi wajah
    for (const [f, w, L, b] of [[-.95, 60, 900, -30], [-.72, 34, 760, -14], [-.3, 14, 420, 10], [.24, 10, 520, 26], [.8, 40, 820, 26], [1.0, 60, 940, 40]]) { const a = cx + mir * 260 * k + f * 40 * k, q = cx + f * 190 * k, y0 = cy - 262 * k; x.fillStyle = '#030506'; x.beginPath(); x.moveTo(a - 10, y0); x.bezierCurveTo(q - w + b, y0 + 90, q - w * .8, cy + 120, q + b + Math.sin(t * 1.1 + f * 4) * 14, y0 + L); x.bezierCurveTo(q + w * .4, cy + 120, q + w + b, y0 + 90, a + 10, y0); x.closePath(); x.fill(); }
  }
  // ================= WAJAH HALUS (24 Des 2026, audit visual Bos) — wajah puncak bergaya lukis: anatomi manusia, mata terbuka lebar, tidak ada topeng oval. Dipakai ulang dengan `id` berbeda per kasus =================
  const KULITP = { d: [152, 163, 156], g: [16, 25, 28], t: [218, 226, 214], b: [70, 54, 56] }, KULITT = { d: [150, 112, 90], g: [24, 17, 16], t: [214, 174, 146], b: [98, 50, 44] }, WJ = {};
  function lukisWajah(id, o = {}) {                  // dilukis sekali per wajah (disimpan), 1000x1300, pusat di antara mata
    if (WJ[id]) return WJ[id]; const c = kanvas(1000, 1300), x = c.getContext('2d'), K = o.kulit || KULITP, R = rnd(o.seed || 5), bk = o.buka || 0, sn = o.senyum || 0, tr = o.tirus == null ? 1 : o.tirus; x.translate(500, 600);
    const q = (a, al = 1) => `rgba(${a[0]},${a[1]},${a[2]},${al})`, B = (px, f) => { x.save(); x.filter = `blur(${px}px)`; f(); x.restore(); }, E = (a, b, rx, ry, col, w = 0) => { x.fillStyle = col; x.beginPath(); x.ellipse(a, b, rx, ry, w, 0, 7); x.fill(); };
    const dg = 372 + 58 * bk, muka = () => { x.beginPath(); x.moveTo(0, -372); x.bezierCurveTo(146, -374, 210, -262, 210, -104); x.bezierCurveTo(211, -10, 204, 62, 184, 136); x.bezierCurveTo(164, 222, 116, dg - 56, 54, dg - 8); x.quadraticCurveTo(0, dg + 16, -54, dg - 8); x.bezierCurveTo(-116, dg - 56, -164, 222, -184, 136); x.bezierCurveTo(-204, 62, -211, -10, -210, -104); x.bezierCurveTo(-210, -262, -146, -374, 0, -372); x.closePath(); };
    if (o.leher !== 0) { const gl = x.createLinearGradient(0, 300, 0, 640); gl.addColorStop(0, q(K.g)); gl.addColorStop(1, q(K.g, 0)); B(14, () => { x.fillStyle = gl; x.beginPath(); x.moveTo(-104, 240); x.quadraticCurveTo(-82, 420, -104, 660); x.lineTo(104, 660); x.quadraticCurveTo(82, 420, 104, 240); x.closePath(); x.fill(); }); }
    muka(); x.fillStyle = q(K.d); x.fill(); x.save(); muka(); x.clip();
    B(66, () => { E(262, 60, 176, 470, q(K.g, .98)); E(-266, 200, 84, 330, q(K.g, .75)); E(0, dg + 56, 230, 96, q(K.g, .9)); E(40, -424, 300, 112, q(K.g, .9)); });                    // cahaya dari kiri, kanan tenggelam
    B(26, () => { for (const s of [-1, 1]) { E(s * 94, -6, 88, 56, q(K.g, .9)); E(s * 90, -46, 76, 24, q(K.g, .62)); E(s * 192, -60, 40, 90, q(K.g, .55)); E(s * 138, 170, 40, 108, q(K.g, .66 * tr), s * .3); } });       // rongga mata, pelipis, pipi
    B(11, () => { x.fillStyle = q(K.g, .62); x.beginPath(); x.moveTo(12, -40); x.quadraticCurveTo(26, 50, 50, 116); x.quadraticCurveTo(48, 150, 12, 146); x.quadraticCurveTo(18, 60, 12, -40); x.fill(); E(2, 162, 54, 15, q(K.g, .85)); E(-42, 128, 11, 20, q(K.g, .38)); });      // hidung
    B(22, () => { E(-46, -236, 104, 64, q(K.t, .5)); E(-128, 68, 46, 30, q(K.t, .5), -.35); E(118, 74, 26, 18, q(K.t, .2)); E(-8, 36, 11, 84, q(K.t, .62)); E(-12, dg - 50, 36, 20, q(K.t, .34)); }); B(8, () => E(-8, 122, 19, 15, q(K.t, .6)));
    B(3, () => { E(-19, 150, 11, 6.5, 'rgba(3,5,6,.95)', .3); E(21, 150, 11, 6.5, 'rgba(3,5,6,.95)', -.3); });
    // mulut: terbuka memanggil | senyum terlalu lebar | sedikit terbuka
    if (bk > .05) { const w = 50 + 10 * bk, y0 = 218, y1 = 240 + 116 * bk, mm = () => { x.beginPath(); x.moveTo(-w, y0 + 18); x.bezierCurveTo(-w * .6, y0 - 6, -14, y0 - 5, 0, y0 - 2); x.bezierCurveTo(14, y0 - 5, w * .6, y0 - 6, w, y0 + 16); x.bezierCurveTo(w + 8, y0 + 60, w * .6, y1, 2, y1); x.bezierCurveTo(-w * .6, y1, -w - 8, y0 + 60, -w, y0 + 16); x.closePath(); };
      B(18, () => { x.lineWidth = 34; x.strokeStyle = q(K.g, .7); mm(); x.stroke(); }); B(5, () => { x.lineWidth = 15; x.strokeStyle = q(K.b, .8); mm(); x.stroke(); }); const kc = bk < .65; if (kc) B(2, () => { x.lineWidth = 17; x.lineJoin = 'round'; x.strokeStyle = q(K.b, 1); mm(); x.stroke(); x.lineWidth = 5; x.strokeStyle = q(K.g, .5); x.beginPath(); x.moveTo(-w - 6, y0 + 14); x.quadraticCurveTo(0, y0 - 22, w + 6, y0 + 13); x.stroke(); }); mm(); const g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, kc ? '#0a0304' : '#000'); g.addColorStop(kc ? .5 : .7, kc ? '#1c0708' : '#070304'); g.addColorStop(1, kc ? '#4a1916' : '#1c0c0d'); x.fillStyle = g; x.fill(); if (kc) { x.save(); mm(); x.clip(); B(2, () => E(0, y0 + 3, w * .62, 9, 'rgba(188,182,166,.62)')); x.restore(); B(3, () => E(-12, y1 + 9, 22, 4, q(K.t, .4))); } B(4, () => E(-14, y1 + 12, 26, 6, q(K.t, .35))); }
    else { const w = 58 + 76 * sn, yc = 226 - 34 * sn, ym = 232 + 26 * sn; B(14, () => { E(0, ym + 34, w * .8, 16, q(K.g, .6)); for (const s of [-1, 1]) E(s * (w + 14), yc + 4, 20, 34, q(K.g, .5 + .35 * sn), s * -.5); });
      B(2.5, () => { x.fillStyle = q(K.b, .85); x.beginPath(); x.moveTo(-w, yc); x.bezierCurveTo(-w * .5, ym - 24, -12, ym - 22, 0, ym - 14); x.bezierCurveTo(12, ym - 22, w * .5, ym - 24, w, yc); x.bezierCurveTo(w * .5, ym + 26, -w * .5, ym + 28, -w, yc); x.fill(); }); B(3, () => E(-10, ym + 14, w * .3, 5, q(K.t, .28)));
      x.fillStyle = '#030303'; x.beginPath(); x.moveTo(-w - 6 * sn, yc - 3 * sn); x.bezierCurveTo(-w * .5, ym - 2, -14, ym - 4, 0, ym + 1); x.bezierCurveTo(14, ym - 4, w * .5, ym - 2, w + 4 * sn, yc - 2 * sn); x.bezierCurveTo(w * .5, ym + 5 + 7 * sn, -w * .5, ym + 6 + 8 * sn, -w - 6 * sn, yc - 3 * sn); x.fill();
      if (sn > .3) { B(9, () => { x.strokeStyle = q(K.g, .5 * sn); x.lineCap = 'round'; x.lineWidth = 15; for (const s of [-1, 1]) { x.beginPath(); x.moveTo(s * 40, 112); x.bezierCurveTo(s * 78, 128, s * (w + 10), 150, s * (w + 30), yc + 40); x.stroke(); } }); B(12, () => { for (const s of [-1, 1]) E(s * 118, 112, 40, 26, q(K.t, s < 0 ? .4 : .2), s * .4); }); for (const s of [-1, 1]) B(4, () => E(s * (w + 5), yc - 2, 9, 13, q(K.g, .8), s * .5)); } }
    // kulit: bercak halus + urat tipis
    B(6, () => { for (let i = 0; i < 90; i++) E((R() - .5) * 420, -360 + R() * 720, 6 + R() * 24, 4 + R() * 14, R() < .55 ? q(K.g, .1) : q(K.t, .08), R() * 3); }); if (o.urat !== 0) { x.strokeStyle = 'rgba(52,74,88,.34)'; x.lineCap = 'round'; for (const [a, b, d] of [[-186, -150, .9], [-176, -60, .5], [-150, 130, -.4], [-60, -330, 1.5], [150, -170, 2.2], [-110, 250, -.9], [40, -320, 1.7]]) { let X = a, Y = b, D = d; x.lineWidth = 3; x.beginPath(); x.moveTo(X, Y); for (let i = 0; i < 9; i++) { D += (R() - .5) * 1.1; X += Math.cos(D) * 17; Y += Math.sin(D) * 17; x.lineTo(X, Y); } x.stroke(); } }
    x.restore(); return WJ[id] = c;
  }
  function mataHalus(x, s, t, o = {}) {              // mata manusia terbuka lebar: putih terlihat di sekeliling iris kecil
    const b = o.buka == null ? 1 : o.buka, ex = s * 94, ey = -4 + (s > 0 ? 4 : 0), a = 52, h = 26 * b + 1, atas = () => { x.moveTo(ex - s * a, ey + 9); x.bezierCurveTo(ex - s * 26, ey - h * 1.5, ex + s * 22, ey - h * 1.55, ex + s * a, ey - 2); }, L = () => { x.beginPath(); atas(); x.bezierCurveTo(ex + s * 24, ey + h * 1.0, ex - s * 22, ey + h * 1.15, ex - s * a, ey + 9); x.closePath(); };
    x.save(); L(); x.clip(); const g = x.createLinearGradient(0, ey - h * 1.2, 0, ey + h); g.addColorStop(0, 'rgb(34,40,40)'); g.addColorStop(.42, `rgb(${o.putih || '186,190,178'})`); g.addColorStop(1, 'rgb(118,120,112)'); x.fillStyle = g; x.fillRect(ex - 80, ey - 80, 160, 160);
    x.strokeStyle = 'rgba(120,40,36,.4)'; x.lineWidth = 2; for (const [p, r] of [[-44, -6], [-40, 8], [42, -4], [38, 9]]) { x.beginPath(); x.moveTo(ex + p, ey + r); x.lineTo(ex + p * .55, ey + r * .4); x.stroke(); }
    const ix = ex + (o.lirik || 0) + Math.sin(t * 31 + s) * (o.getar == null ? 1.1 : o.getar), iy = ey - 1 + (o.turun || 0), r = o.iris || 15; x.fillStyle = o.warna || '#1b2224'; x.beginPath(); x.arc(ix, iy, r, 0, 7); x.fill(); x.fillStyle = '#000'; x.beginPath(); x.arc(ix, iy, r * .55, 0, 7); x.fill(); x.fillStyle = 'rgba(244,250,242,.95)'; x.beginPath(); x.arc(ix - 5, iy - 6, 3.6, 0, 7); x.fill(); x.restore();
    x.lineCap = 'round'; x.strokeStyle = 'rgba(3,5,6,.96)'; x.lineWidth = 9; x.beginPath(); atas(); x.stroke(); x.strokeStyle = 'rgba(46,24,24,.8)'; x.lineWidth = 4; x.beginPath(); x.moveTo(ex + s * a, ey - 2); x.bezierCurveTo(ex + s * 24, ey + h, ex - s * 22, ey + h * 1.15, ex - s * a, ey + 9); x.stroke();
    x.strokeStyle = 'rgba(4,8,9,.5)'; x.lineWidth = 5; x.beginPath(); x.moveTo(ex - s * 46, ey - h * .9 - 8); x.quadraticCurveTo(ex, ey - h * 1.5 - 16, ex + s * 52, ey - h * .7 - 12); x.stroke();
  }
  const WGL = {}; let RTP = null;
  function wajahGelap(id, c, gl) {                    // salinan wajah dengan sisi kanan tenggelam bayangan, tepat sebatas wajah
    const n = id + '|' + gl.toFixed(2); if (!WGL[n]) { const d = kanvas(c.width, c.height), y = d.getContext('2d'); y.drawImage(c, 0, 0); y.globalCompositeOperation = 'source-atop'; const g = y.createLinearGradient(440, 0, 710, 0); g.addColorStop(0, 'rgba(2,5,7,0)'); g.addColorStop(1, `rgba(2,5,7,${gl})`); y.fillStyle = g; y.fillRect(0, 0, d.width, d.height); WGL[n] = d; } return WGL[n];
  }
  function rambutTepi(x, balik) {                     // garis rambut halus tak beraturan, supaya tidak terbaca topeng bersudut
    const n = balik ? 1 : 0; if (!RTP) RTP = []; if (!RTP[n]) { const c = RTP[n] = kanvas(640, 760), y = c.getContext('2d'), r = rnd(19); y.translate(320, 480); y.lineCap = 'round'; const T = [[-250, 10], [-236, -90], [-184, -204], [-120, -292], [-26, -350], [40, -338], [124, -290], [200, -190], [240, -70], [250, 10]];
      y.save(); y.filter = 'blur(9px)'; y.strokeStyle = 'rgba(3,5,6,.85)'; y.lineWidth = 30; y.beginPath(); T.forEach(([a, b], i) => y[i ? 'lineTo' : 'moveTo'](a, b)); y.stroke(); y.restore(); y.strokeStyle = '#030506';
      for (let i = 0; i < T.length - 1; i++) for (let j = 0; j < 30; j++) { const u = (j + r()) / 30, a = T[i][0] + (T[i + 1][0] - T[i][0]) * u, b = T[i][1] + (T[i + 1][1] - T[i][1]) * u, L = balik ? 3 + r() * r() * 15 : 14 + r() * r() * 66, q = (balik ? Math.atan2(-40 - b, -a) : Math.atan2(170, -a * .35)) + (r() - .5) * .8; y.globalAlpha = balik ? .4 : .3 + r() * .5; y.lineWidth = 1 + r() * 1.6; y.beginPath(); y.moveTo(a - Math.cos(q) * 14, b - Math.sin(q) * 14); y.quadraticCurveTo(a + Math.cos(q + .5) * L * .5, b + Math.sin(q + .5) * L * .5, a + Math.cos(q) * L, b + Math.sin(q) * L); y.stroke(); }
      y.globalAlpha = 1; y.fillStyle = '#030506'; if (!balik) for (const [a, b, c, d, e, f, w] of [[-126, -300, -86, -120, -118, 170, 4], [-44, -350, 10, -190, -6, 40, 3], [100, -306, 74, -90, 118, 230, 5]]) { y.beginPath(); y.moveTo(a - w, b); y.quadraticCurveTo(c - w * .5, d, e, f); y.quadraticCurveTo(c + w * .5, d, a + w, b); y.closePath(); y.fill(); } }
    x.drawImage(RTP[n], -320, -480);
  }
  function leherHalus(x, o) {                         // leher pucat menyambung dari rahang ke gelap
    const L = o.p || 900, g = x.createLinearGradient(0, 250, 0, 250 + L * .72); g.addColorStop(0, 'rgb(12,16,17)'); g.addColorStop(.14, 'rgb(66,72,67)'); g.addColorStop(.42, 'rgb(34,40,40)'); g.addColorStop(1, 'rgb(3,5,6)'); const q = () => { x.beginPath(); x.moveTo(-128, 190); x.bezierCurveTo(-104, 380, -108, 520, -150, 250 + L); x.lineTo(150, 250 + L); x.bezierCurveTo(108, 520, 104, 380, 128, 190); x.closePath(); }; x.fillStyle = g; q(); x.fill(); x.save(); q(); x.clip(); x.lineCap = 'round'; for (const [a, b, w, c] of [[-70, -18, 26, 'rgba(8,12,13,.5)'], [70, 18, 26, 'rgba(8,12,13,.5)'], [-52, -10, 9, 'rgba(150,158,148,.2)'], [52, 10, 9, 'rgba(150,158,148,.2)']]) { x.strokeStyle = c; x.lineWidth = w; x.beginPath(); x.moveTo(a, 300); x.quadraticCurveTo(a * .8, 480, b, 760); x.stroke(); } x.restore();
  }
  function wajahHalus(x, cx, cy, k, mir, t, o = {}) { // cx,cy = antara dua mata; mir = miring kepala; rambut depan jatuh ke bawah dunia
    const c = lukisWajah(o.id || 'pucat', o), P = (a, b) => [cx + (a * Math.cos(mir) - b * Math.sin(mir)) * k, cy + (a * Math.sin(mir) + b * Math.cos(mir)) * k], gl = o.gelap || 0;
    if (o.belakang !== false) rambutUrai(x, cx, cy - (o.balik ? -150 : 200) * k, (o.balik ? 470 : 640) * k, (o.panjang || 1350) * k, t, { n: 21, datar: o.balik });
    x.save(); x.translate(cx, cy); x.rotate(mir); x.scale(k, k); x.fillStyle = '#030506'; x.beginPath(); x.ellipse(0, -112, 262, 320, 0, 0, 7); x.fill(); if (o.leherKulit) leherHalus(x, o.leherKulit); x.drawImage(gl ? wajahGelap(o.id || 'pucat', c, gl) : c, -500, -600); if (o.senyum2) { x.globalAlpha = o.senyum2; x.drawImage(wajahGelap(o.id + 's2', lukisWajah(o.id + 's2', { ...o, senyum: .95 }), gl || .01), -500, -600); x.globalAlpha = 1; }
    for (const s of [-1, 1]) mataHalus(x, s, t, o.mata || {});
    const Y7 = o.balik ? -70 : 60, X7 = o.balik ? 246 : 258; x.fillStyle = '#030506'; x.beginPath(); x.moveTo(-X7, Y7); x.bezierCurveTo(-290, -300, -150, -452, 10, -446); x.bezierCurveTo(170, -452, 294, -300, X7, Y7); x.bezierCurveTo(o.balik ? 240 : 246, o.balik ? -130 : -70, 222, -204, 124, -290); x.quadraticCurveTo(40, -340, -26, -352); x.quadraticCurveTo(-120, -300, -184, -204); x.quadraticCurveTo(-240, o.balik ? -140 : -90, -X7, Y7); x.fill();
    rambutTepi(x, o.balik); x.restore();
    // helai basah melintang di depan wajah (jatuh ke bawah)
    for (const [a, b, w, L, d] of (o.helai || [[-232, -120, 34, 900, -10], [-206, -200, 20, 760, 12], [-128, -300, 7, 520, 22], [30, -344, 9, 640, 40], [84, -322, 26, 860, 34], [128, -290, 40, 940, 30], [176, -236, 46, 980, 26], [222, -150, 44, 940, 20]])) { const [X, Y] = P(a, b), l = L * k, sw = Math.sin(t * 1.3 + a) * 10 * k, W1 = w * k; x.fillStyle = '#030506'; x.beginPath(); x.moveTo(X - W1 * .5, Y); x.bezierCurveTo(X + d * k - W1, Y + l * .3, X + d * 1.6 * k - W1 * .8 + sw, Y + l * .65, X + d * k + sw * 1.4, Y + l); x.bezierCurveTo(X + d * 1.6 * k + W1 * .7 + sw, Y + l * .65, X + d * k + W1, Y + l * .3, X + W1 * .5, Y); x.closePath(); x.fill(); x.strokeStyle = 'rgba(160,200,208,.16)'; x.lineWidth = Math.max(1.2, 2.4 * k); x.beginPath(); x.moveTo(X, Y + l * .06); x.quadraticCurveTo(X + d * 1.4 * k, Y + l * .4, X + d * 1.3 * k + sw, Y + l * .8); x.stroke(); }
  }
  adegan('uji_wajah1', (el, t, s) => { const x = ctx(el); N.langit(x, '#1a343c', '#071013'); N.cahaya(x, 420, 700, 900, '155,208,220', .45); wajahHalus(x, 600, 840, 1.25, -.16, t, { id: 'kuyang', mata: { buka: 1.2, iris: 13 }, gelap: .5 }); selesaiNoir(x, t, .7, 560, 900, false); });
  adegan('uji_wajah2', (el, t, s) => { const x = ctx(el); N.langit(x, '#1a343c', '#071013'); N.cahaya(x, 420, 700, 900, '155,208,220', .45); wajahHalus(x, 600, 800, 1.25, .1, t, { id: 'tiru', buka: 1, mata: { buka: 1.25, iris: 11, turun: 4 }, gelap: .4 }); selesaiNoir(x, t, .7, 560, 900, false); });
  adegan('uji_wajah3', (el, t, s) => { const x = ctx(el); N.langit(x, '#1a343c', '#071013'); N.cahaya(x, 420, 700, 900, '155,208,220', .45); wajahHalus(x, 600, 820, 1.25, .08, t, { id: 'tiasenyum', kulit: KULITT, senyum: 1, urat: 0, mata: { buka: 1.15, iris: 14 }, gelap: .5 }); selesaiNoir(x, t, .7, 560, 900, false); });
  adegan('uji_wajah4', (el, t, s) => { const x = ctx(el); N.langit(x, '#1a343c', '#071013'); N.cahaya(x, 420, 900, 900, '155,208,220', .45); wajahHalus(x, 600, 980, 1.2, Math.PI + .12, t, { id: 'langit', senyum: .35, balik: 1, mata: { buka: 1.25, iris: 12, turun: -6 }, gelap: .4, helai: [[-150, 300, 20, 300, 0]] }); selesaiNoir(x, t, .7, 560, 900, false); });
  adegan('k04_wajah', (el, t, s) => {                // HANTAMAN: kepala di atas kerah menoleh, menerjang kamera
    const x = ctx(el), lt = t - s.a; kamarBayi(x, t, 0, { gantung: false }); N.cahaya(x, 600, 900, 700, '150,205,215', .4); daster(x, 600, 1420, 2.4, t, { isi: 1, ayun: 0 }); hantaman(x, t, lt, { miring: -.3, lama: .75, putar: .4, y: 790 }); const hl = cl((lt - 1.12) / .24); if (hl > 0) { x.fillStyle = `rgba(3,8,10,${.85 * hl})`; x.fillRect(0, 0, W, H); } selesaiNoir(x, t, .74, 600, 1000, false);
  });
  adegan('k04_menoleh', (el, t, s) => {             // dari jauh: kepala di atas kerah berputar pelan, mata terbuka ke arah Lina
    const x = ctx(el), lt = t - s.a, m = eo((lt - .1) / .7); kamarBayi(x, t, 0, { gantung: false }); ranjangBayi(x, 330, 1690, .98, t); x.save(); const z = 1.25 + .12 * eo(lt / 1.6); x.translate(760, 900); x.scale(z, z); x.translate(-760, -900); dasterHidup(x, 780, 920, .84, t, { kepala: 1, wajah: false, mata: m, miring: -.5 + .85 * m, panjang: 460 }); x.restore(); selesaiNoir(x, t, .78, 640, 1000);
  });
  adegan('k04_beku', (el, t, s) => {                 // Lina membeku, wajah disinari cahaya dingin
    const x = ctx(el), lt = t - s.a; N.langit(x, '#152a30', '#060b0d'); N.cahaya(x, 1050, 800, 900, '150,205,220', .5); profil(x, 440, 1780, 2.2, { t }); selesaiNoir(x, t, .82, 640, 900);
  });
  adegan('k04_kepala', (el, t, s) => {               // kuyang: hanya kepala berambut panjang melayang di atas atap, di depan kabut bulan; di bawahnya kosong
    const x = ctx(el), lt = t - s.a; halaman(x, t, { bx: 600 }); kepalaUrai(x, 600 + Math.sin(t * .7) * 30, 860 + Math.sin(t * 1.3) * 22, 1.75, t, { panjang: 330, wajah: false,  miring: .16 * Math.sin(t * .9) }); N.kabut(x, t, 1180, 500, .35, '', 26, [2]); selesaiNoir(x, t, .74, 600, 950);
  });
  adegan('k04_twist', (el, t, s) => {                // TWIST: di kamar bayi, daster yang dipakai kepala itu membungkuk ke ranjang; Lina di ambang pintu
    const x = ctx(el), lt = t - s.a; kamarBayi(x, t, 0); ranjangBayi(x, 420, 1640, .98, t); dasterHidup(x, 850, 800, .84, t, { kepala: 1, rot: -.14 - .03 * eo(lt / 3), miring: -.5, dx: -80, wajah: false, mata: .8, panjang: 520 }); orangBelakang(x, 1010, 2110, 1.35, { t, sisi: -1 }); selesaiNoir(x, t, .78, 600, 1100);
  });
  adegan('k04_dilema', (el, t, s) => {               // ranjang bayi dari dekat, bayangan daster & rambut jatuh menutupinya
    const x = ctx(el), lt = t - s.a; kamarBayi(x, t, 0, { gantung: false }); dasterHidup(x, 610, 760, 1.05, t, { kepala: 1, wajah: false, mata: .7 * cl((lt - .3) / .5), miring: -.1, rot: .03, panjang: 480 }); N.kabut(x, t, 500, 900, .25, '', 20, [1]);
    ranjangBayi(x, 600, 1700, 1.5, t); selesaiNoir(x, t, .84, 600, 1300);
  });
  adegan('k04_pintu', (el, t, s) => {                // pintu depan terbuka ke gelap: jalan lari
    const x = ctx(el), lt = t - s.a; x.save(); const z = 1.12 + .1 * eo(lt / 2); x.translate(600, 1000); x.scale(z, z); x.translate(-600, -980); ruangTamu(x, t, { hangat: .12, dingin: .5 }); x.restore(); selesaiNoir(x, t, .84, 600, 1000);
  });

  // ----- KASUS 04, audit visual 24 Des: satu sudut pandang jendela dapur (jauh -> dekat -> hilang), lampu tetap padam sesudah dimatikan, lari benar-benar berlari -----
  const TS = p => ({ x: 330 + 660 * p, y: 930 - 290 * p + 62 * Math.sin(Math.PI * Math.min(1, p)), k: .3 + .62 * p });   // tali serong: p 0 = tiang jauh (kiri), 1 = tiang dekat pintu (kanan)
  function taliSerong(x, t, o = {}) {
    x.fillStyle = '#04090a'; x.fillRect(323, 900, 13, 420); x.fillRect(300, 922, 60, 7); x.fillRect(972, 596, 38, 1000); x.fillRect(900, 636, 180, 20); x.fillStyle = 'rgba(160,210,220,.35)'; x.fillRect(972, 596, 6, 1000); x.fillRect(323, 900, 3, 420);
    x.fillStyle = 'rgba(206,222,222,.85)'; x.beginPath(); for (let i = 0; i <= 24; i++) { const q = TS(i / 24); x.lineTo(q.x, q.y - 1.4 - 2.6 * i / 24); } for (let i = 24; i >= 0; i--) { const q = TS(i / 24); x.lineTo(q.x, q.y + 1.4 + 2.6 * i / 24); } x.closePath(); x.fill();
    for (const [p, a] of (o.jepit || [])) { const q = TS(p); x.save(); x.translate(q.x, q.y); x.rotate(a); x.fillStyle = '#d2bf94'; const w = 13 * q.k, h = 62 * q.k; x.fillRect(-w - 1, -h * .28, w, h); x.fillRect(2, -h * .28, w, h); x.restore(); }
  }
  function dasterTali(x, p, t, o = {}) { const q = TS(p); daster(x, q.x, q.y + 6 * q.k, q.k * .84, t, { jepit: 1, isi: o.isi == null ? .4 : o.isi, ayun: o.ayun || 0, rot: (o.ayun || 0) * .0011 }); }
  const goyangD = t => Math.sin(t * 2.6) * 62 + Math.cos(t * 1.7) * 20, jepitS = (lt, i, k = .5) => Math.sin(lt * 7 + i * 2) * k * Math.exp(-lt * .5);
  function jendela4(x, t, lt, o = {}) {              // dari dalam dapur: jendela, halaman, tali serong; Lina dari belakang di kiri bawah
    jendelaDapur(x, t, { hangat: o.hangat || 0, luar: () => { halaman(x, t, { bx: 560, tali: false }); if (o.jauh) o.jauh(); taliSerong(x, t, { jepit: o.jepit }); if (o.daster != null) dasterTali(x, o.daster, t, { isi: o.isi, ayun: o.ayun }); N.kabut(x, t, 1180, 420, .28, '', 22, [2]); } });
    if (o.lina !== false) orangBelakang(x, (o.lx || 352), (o.ly || 2070), 1.72, { t, baju: (o.hangat || 0) > .3 ? '#4a3a30' : undefined, tepi: (o.hangat || 0) > .3 ? '255,190,120' : undefined, sisi: 1 });
  }
  adegan('k04b_intip', (el, t, s) => {               // Lina mengintip: daster JAUH di tali, bergoyang sendiri; benda lain diam
    const x = ctx(el), lt = t - s.a, z = 1.02 + .05 * lt; x.save(); x.translate(520, 880); x.scale(z, z); x.translate(-520, -880); jendela4(x, t, lt, { hangat: .85 * N.kedip(t, 5), daster: .17, ayun: goyangD(t) }); x.restore(); selesaiNoir(x, t, .78, 600, 900);
  });
  adegan('k04b_dekat', (el, t, s) => {               // jendela yang SAMA: daster sudah di ujung tali dekat pintu; jepitan di tempat lama masih bergoyang; Lina tersentak
    const x = ctx(el), lt = t - s.a, k = eo(lt / .22), z = 1.12 + .07 * eo(lt / 3.4); x.save(); x.translate(640, 880); x.scale(z, z); x.translate(-640, -880); jendela4(x, t, lt, { hangat: .7 * N.kedip(t, 5), daster: .76, isi: .75, ayun: Math.sin(t * 1.5) * 26, jepit: [[.13, jepitS(lt, 0, .6)], [.21, jepitS(lt, 1, .6)]], lx: 352 - 34 * k, ly: 2070 + 40 * k }); x.restore(); selesaiNoir(x, t, .78, 640, 900);
  });
  adegan('k04b_gelap', (el, t, s) => {               // lampu mati; Lina merunduk lalu mengintip lagi. DETAIL JANGGAL: kepala tanpa badan melayang di dekat tiang jauh (tidak disebut)
    const x = ctx(el), lt = t - s.a, h = .7 * (1 - eo(lt / .35)), rn = eio((lt - .5) / .45) * (1 - eio((lt - 1.45) / .6)), z = 1.19 + .06 * eo(lt / 3); x.save(); x.translate(640, 880); x.scale(z, z); x.translate(-640, -880);
    jendela4(x, t, lt, { hangat: h, daster: .76, isi: .75, ayun: Math.sin(t * 1.5) * 20, jepit: [[.13, .04], [.21, -.05]], lx: 318, ly: 2110 + 330 * rn, jauh: () => { const a = cl((lt - 1.75) / .14) * (1 - cl((lt - 2.3) / .2)); if (a > .01) { x.save(); x.globalAlpha = a; kepalaUrai(x, 520 - lt * 12, 850 + Math.sin(t * 1.4) * 8, .4, t, { panjang: 520, miring: -.2, wajah: false }); x.restore(); } } }); x.restore(); selesaiNoir(x, t, .78, 640, 900);
  });
  adegan('k04b_kosong', (el, t, s) => {              // jendela yang SAMA lagi: tali kosong, dua jepitan dekat masih berayun keras
    const x = ctx(el), lt = t - s.a, z = 1.25 + .08 * eo(lt / 3); x.save(); x.translate(680, 860); x.scale(z, z); x.translate(-680, -860); jendela4(x, t, lt, { jepit: [[.13, .04], [.21, -.05], [.7, jepitS(lt, 0, .9)], [.82, jepitS(lt, 1, .9)]], lx: 318 - 12 * eo(lt / .3), ly: 2110 }); x.restore(); selesaiNoir(x, t, .78, 680, 900);
  });
  adegan('k04b_bayi', (el, t, s) => {                // kamar bayi gelap: bayi sendirian; bayangan daster lewat di dinding (tidak disebut)
    const x = ctx(el), lt = t - s.a, z = 1.1 + .09 * lt; x.save(); x.translate(600, 1100); x.scale(z, z); x.translate(-560, -1180); kamarBayi(x, t, 0); const bx = 1050 - 620 * eio((lt - .7) / 1.9); if (lt > .6) bayang(x, y => { daster(y, bx, 560, .92, t, { isi: 1, ayun: Math.sin(t * 2) * 30 }); }, .62 * cl((lt - .6) / .4), { blur: 9 }); ranjangBayi(x, 560, 1700, 1.25, t); x.restore(); selesaiNoir(x, t, .8, 580, 1150);
  });
  adegan('k04b_telepon', (el, t, s) => {             // HP di tangan Lina: menelepon suami, tidak diangkat
    const x = ctx(el), lt = t - s.a, gt = Math.sin(t * 27) * 2.2 + Math.sin(t * 17) * 2; N.langit(x, '#0f1d22', '#04080a'); N.cahaya(x, 600, 900, 900, '120,170,190', .35); x.save(); x.translate(600 + gt, 1000 - 26 * eo(lt / 1.8)); x.rotate(-.06); x.scale(1.06, 1.06);
    const kt = (a, b, c, d, r) => { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + c, b, a + c, b + d, r); x.arcTo(a + c, b + d, a, b + d, r); x.arcTo(a, b + d, a, b, r); x.arcTo(a, b, a + c, b, r); x.closePath(); };
    const kul = x.createLinearGradient(-300, 0, 320, 0); kul.addColorStop(0, 'rgb(132,98,78)'); kul.addColorStop(1, 'rgb(70,48,38)'); x.fillStyle = kul; x.beginPath(); x.moveTo(-190, 250); x.bezierCurveTo(-330, 420, -330, 760, -300, 1200); x.lineTo(360, 1200); x.bezierCurveTo(350, 800, 330, 560, 250, 330); x.closePath(); x.fill();       // telapak
    kt(-262, -560, 524, 1010, 58); x.fillStyle = '#030506'; x.fill(); x.strokeStyle = 'rgba(180,214,224,.5)'; x.lineWidth = 5; x.stroke(); kt(-240, -538, 480, 966, 42); const gs = x.createLinearGradient(0, -538, 0, 430); gs.addColorStop(0, '#1c3a46'); gs.addColorStop(1, '#0b1a21'); x.fillStyle = gs; x.fill();
    for (let i = 0; i < 2; i++) { const p = (lt * .8 + i * .5) % 1; x.strokeStyle = `rgba(170,214,226,${.4 * (1 - p)})`; x.lineWidth = 5; x.beginPath(); x.arc(0, -250, 104 + 80 * p, 0, 7); x.stroke(); }
    x.fillStyle = '#5b7c88'; x.beginPath(); x.arc(0, -250, 104, 0, 7); x.fill(); x.fillStyle = '#d6e4e6'; x.beginPath(); x.arc(0, -282, 36, 0, 7); x.fill(); x.save(); x.beginPath(); x.arc(0, -250, 104, 0, 7); x.clip(); x.beginPath(); x.ellipse(0, -150, 74, 66, 0, 0, 7); x.fill(); x.restore();
    x.textAlign = 'center'; x.fillStyle = '#f2f6f4'; x.font = '700 76px P, Poppins, sans-serif'; x.fillText('Suami', 0, -30); x.font = '600 40px P, Poppins, sans-serif'; x.fillStyle = lt > 1.25 ? 'rgb(255,150,120)' : 'rgba(206,226,232,.9)'; x.fillText(lt > 1.25 ? 'Tidak diangkat' : 'Memanggil' + '.'.repeat(1 + Math.floor(lt * 3) % 3), 0, 40);
    x.fillStyle = 'rgb(206,58,48)'; x.beginPath(); x.arc(0, 290, 66, 0, 7); x.fill(); x.save(); x.translate(0, 296); x.rotate(2.36); x.strokeStyle = '#fff'; x.lineWidth = 17; x.lineCap = 'round'; x.beginPath(); x.arc(20, 20, 38, 3.5, 5.9 - .55); x.stroke(); x.restore();
    { const kj = { terang: 'rgb(160,118,94)', gelap: 'rgb(58,38,30)' }; x.save(); x.beginPath(); x.rect(-400, -700, 663, 1500); x.clip(); for (let j = 0; j < 4; j++) { const y = -78 + j * 116; x.fillStyle = 'rgba(0,0,0,.34)'; x.beginPath(); x.ellipse(214, y + 20, 74, 40, 0, 0, 7); x.fill(); jari(x, [[356, y - 16 - j * 3], [292, y - 6], [230, y], [176 + [10, 0, 4, 20][j], y + 8]], 84 - j * 5, kj); } x.restore(); }
    x.save(); x.translate(-262, 150); x.rotate(.28); const gj = x.createLinearGradient(-70, 0, 60, 0); gj.addColorStop(0, 'rgb(96,66,52)'); gj.addColorStop(1, 'rgb(158,120,98)'); x.fillStyle = gj; x.beginPath(); x.ellipse(0, 0, 62, 170, 0, 0, 7); x.fill(); x.strokeStyle = 'rgba(20,10,8,.4)'; x.lineWidth = 4; x.stroke(); x.fillStyle = 'rgba(230,200,182,.8)'; x.beginPath(); x.ellipse(16, -118, 30, 40, .1, 0, 7); x.fill(); x.restore(); x.restore(); selesaiNoir(x, t, .8, 600, 950);
  });
  function lariBelakang(x, cx, kaki, s, t, o = {}) {  // orang berlari menjauh, dari belakang: badan naik turun, kaki bergantian, lengan mengayun
    const f = t * (o.laju || 10.5), nn = Math.abs(Math.sin(f)) * 34, L = Math.sin(f), y0 = kaki - 760 * s, X = cx + Math.sin(f) * 9 * s, Y = y0 - nn * s; x.save(); x.translate(X, Y); x.scale(s, s); x.rotate(Math.sin(f) * .025);
    for (const q of [-1, 1]) { const ang = Math.max(0, L * q), lut = 520 + 20 * (1 - ang), px = q * 62; x.strokeStyle = '#241812'; x.lineCap = 'round'; x.lineWidth = 60; x.beginPath(); x.moveTo(px, 330); x.lineTo(px * 1.05, lut); x.stroke(); x.lineWidth = 48; x.strokeStyle = '#2c1d15'; x.beginPath(); x.moveTo(px * 1.05, lut); x.lineTo(px * .9, lut + 220 - 170 * ang); x.stroke(); x.fillStyle = '#38261b'; x.beginPath(); x.ellipse(px * .9, lut + 236 - 176 * ang, 34, 26 + 26 * ang, 0, 0, 7); x.fill(); }
    x.restore(); orangBelakang(x, X, Y, s, { t, sisi: 1 }); x.save(); x.translate(X, Y); x.scale(s, s); x.rotate(Math.sin(f) * .025);
    const g = x.createLinearGradient(-200, -200, 220, 420); g.addColorStop(0, '#152227'); g.addColorStop(1, '#0a1215'); x.fillStyle = g; x.beginPath(); x.moveTo(-62, -304); x.bezierCurveTo(-186, -270, -222, -180, -204, -60); x.bezierCurveTo(-176, 60, -196, 250, -206 + L * 20, 450); x.quadraticCurveTo(0, 490 + L * 14, 206 + L * 20, 450); x.bezierCurveTo(196, 250, 176, 60, 204, -60); x.bezierCurveTo(222, -180, 186, -270, 62, -304); x.quadraticCurveTo(0, -270, -62, -304); x.closePath(); x.fill(); x.strokeStyle = 'rgba(150,200,215,.35)'; x.lineWidth = 5; x.beginPath(); x.moveTo(206 + L * 20, 450); x.bezierCurveTo(196, 250, 176, 60, 204, -60); x.bezierCurveTo(222, -180, 186, -270, 62, -304); x.stroke(); x.strokeStyle = 'rgba(0,0,0,.3)'; x.lineWidth = 7; for (const q of [-90, -10, 80]) { x.beginPath(); x.moveTo(q * .8, 0); x.quadraticCurveTo(q, 240, q * 1.3 + L * 20, 450); x.stroke(); }
    for (const q of [-1, 1]) { const m = L * q; x.strokeStyle = q > 0 ? '#1a2a30' : '#111c20'; x.lineCap = 'round'; x.lineJoin = 'round'; x.lineWidth = 72; x.beginPath(); x.moveTo(q * 178, -190); x.lineTo(q * (242 + 14 * m), -20 - 30 * m); x.stroke(); x.lineWidth = 50; x.strokeStyle = '#2c1d15'; x.beginPath(); x.moveTo(q * (242 + 14 * m), -14 - 30 * m); x.lineTo(q * (196 + 30 * m), 96 - 120 * Math.max(0, m)); x.stroke(); }
    x.restore();
  }
  adegan('k04b_lari', (el, t, s) => {                // Lina berlari menjauh ke pintu kamar bayi: mengecil, kaki & lengan bergantian
    const x = ctx(el), lt = t - s.a, m = cl(lt / 1.5), z = 1.12 + .2 * m; x.save(); x.translate(600, 900); x.scale(z, z); x.translate(-625, -880); lorongBayi(x, t); x.restore(); lariBelakang(x, 520 + 80 * m, 2380 - 900 * eo(m * .9), 1.5 - .78 * eo(m * .9), t); selesaiNoir(x, t, .82, 640, 950);
  });
  adegan('k04b_wajah', (el, t, s) => {               // HANTAMAN: kepala kuyang di atas kerah menoleh lalu menerjang; wajah manusia, separuh tertutup rambut, tidak berkedip
    const x = ctx(el), lt = t - s.a, m = eo(lt / .5), k = .8 + .62 * m + .05 * lt, mir = -.62 + .44 * eo(lt / .34), gt = Math.sin(t * 22) * 6 * (1 - cl(lt / .7)); kamarBayi(x, t, 0, { gantung: false }); N.cahaya(x, 430, 820, 800, '155,208,220', .45); daster(x, 600, 1560, 2.5, t, { isi: 1, ayun: 0 });
    wajahHalus(x, 610 + gt, 860, k, mir, t, { id: 'kuyang', leher: 0, mata: { buka: .7 + .55 * eo((lt - .1) / .3), iris: 13 }, gelap: .5 }); const hl = cl((lt - (s.padam || 1.14)) / .2); if (hl > 0) { x.fillStyle = `rgba(3,8,10,${.9 * hl})`; x.fillRect(0, 0, W, H); } selesaiNoir(x, t, .7, 560, 900, false);
  });
  function tanganJepit(x, px, py, k, rot, o) {       // tangan dari kanan; ibu jari & telunjuk menjepit benda di (0,0)
    const kl = o.kl, rd = { terang: o.redup, gelap: kl.gelap }; x.save(); x.translate(px, py); x.rotate(rot); x.scale(k, k); x.lineCap = 'round'; x.lineJoin = 'round';
    jari(x, [[270, 34], [196, -6], [132, 22], [168, 78]], 42, rd); jari(x, [[258, -14], [176, -44], [104, -10], [138, 42]], 44, rd); jari(x, [[276, -58], [182, -106], [78, -74], [10, -15]], 44, kl);
    const p = () => { x.beginPath(); x.moveTo(206, -92); x.bezierCurveTo(268, -132, 356, -104, 440, -80); x.lineTo(1200, -96); x.lineTo(1200, 92); x.lineTo(440, 78); x.bezierCurveTo(372, 92, 330, 128, 262, 112); x.quadraticCurveTo(214, 96, 204, 24); x.quadraticCurveTo(190, -50, 206, -92); x.closePath(); };
    x.fillStyle = kl.terang; p(); x.fill(); x.save(); p(); x.clip(); x.fillStyle = kl.gelap; x.globalAlpha = .22; x.fillRect(100, -200, 1200, 400); x.strokeStyle = kl.gelap; for (const [w, al] of [[74, .26], [46, .32], [22, .4]]) { x.globalAlpha = al; x.lineWidth = w; x.beginPath(); x.moveTo(1200, 98); x.lineTo(440, 86); x.bezierCurveTo(372, 100, 330, 136, 262, 120); x.stroke(); } x.globalAlpha = .3; x.lineWidth = 14; x.beginPath(); x.moveTo(204, -96); x.bezierCurveTo(268, -138, 356, -110, 440, -86); x.lineTo(1200, -102); x.stroke(); x.strokeStyle = kl.terang; x.globalAlpha = .26; x.lineWidth = 26; x.beginPath(); x.moveTo(250, -70); x.bezierCurveTo(320, -80, 380, -60, 560, -46); x.stroke(); x.restore(); x.globalAlpha = 1;
    jari(x, [[318, 66], [214, 98], [92, 70], [13, 15]], 50, kl);
    x.fillStyle = o.baju; x.beginPath(); x.moveTo(560, -116); x.quadraticCurveTo(536, 0, 556, 112); x.lineTo(1240, 150); x.lineTo(1240, -150); x.closePath(); x.fill(); x.strokeStyle = 'rgba(0,0,0,.3)'; x.lineWidth = 7; x.beginPath(); x.moveTo(588, -114); x.quadraticCurveTo(564, 0, 584, 112); x.stroke(); x.restore();
  }
  adegan('k04b_kunci', (el, t, s) => {               // tangan Lina memutar kunci: ibu jari & telunjuk menjepit kepala kunci yang tampak berputar seperempat putaran
    const x = ctx(el), lt = t - s.a, p = -1.42 * eio((lt - .22) / .42), r = Math.sin(t * 21) * 1.6, z = 1.06 + .05 * lt; x.save(); x.translate(660, 1080); x.scale(z, z); x.translate(-660, -1080); N.langit(x, '#3a2616', '#120b06'); x.fillStyle = '#4b321e'; x.fillRect(-60, -60, 880, H + 120); x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 8; x.strokeRect(90, 160, 540, 720); x.strokeRect(90, 1300, 540, 760); x.strokeStyle = 'rgba(0,0,0,.13)'; x.lineWidth = 5; for (let i = 0; i < 9; i++) { x.beginPath(); x.moveTo(20 + i * 92, -20); x.quadraticCurveTo(34 + i * 90, 1000, 16 + i * 93, H + 20); x.stroke(); } x.fillStyle = '#140c07'; x.fillRect(820, -60, 34, H + 120); x.fillStyle = '#2a1a0f'; x.fillRect(854, -60, 420, H + 120); N.cahaya(x, 300, 300, 1000, '255,178,96', .5 * N.kedip(t, 5));
    const LX = 560, LY = 1050; { const g = x.createLinearGradient(LX - 70, 0, LX + 70, 0); g.addColorStop(0, '#c9b385'); g.addColorStop(.35, '#a08a62'); g.addColorStop(1, '#5d4c33'); x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(LX - 56, LY - 294, 140, 460); x.fillStyle = g; x.beginPath(); x.roundRect(LX - 70, LY - 306, 140, 460, 14); x.fill(); } x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(LX - 246, LY - 200, 250, 42); { const g = x.createLinearGradient(0, LY - 236, 0, LY - 188); g.addColorStop(0, '#f0ddb0'); g.addColorStop(1, '#86714b'); x.fillStyle = g; x.beginPath(); x.roundRect(LX - 262, LY - 236, 284, 48, 24); x.fill(); }
    x.fillStyle = '#1a130c'; x.beginPath(); x.arc(LX, LY, 27, 0, 7); x.fill(); x.save(); x.translate(LX, LY); x.rotate(p); { const g = x.createLinearGradient(-52, 0, 52, 0); g.addColorStop(0, '#f6e6ba'); g.addColorStop(1, '#8d7647'); x.fillStyle = 'rgba(0,0,0,.3)'; x.beginPath(); x.ellipse(10, 128, 58, 70, 0, 0, 7); x.fill(); x.fillStyle = g; } x.fillRect(-12, -4, 24, 74); x.beginPath(); x.ellipse(0, 120, 56, 68, 0, 0, 7); x.fill(); x.fillStyle = '#4b321e'; x.beginPath(); x.ellipse(0, 104, 20, 22, 0, 0, 7); x.fill(); x.restore();
    const R = 176, qx = LX - Math.sin(p) * R, qy = LY + Math.cos(p) * R; tanganJepit(x, qx + r, qy, 1.5, .52 + .46 * p, { kl: { terang: 'rgb(172,122,92)', gelap: 'rgb(62,38,27)' }, redup: 'rgb(118,80,60)', baju: '#4a3a30' }); x.restore(); selesaiNoir(x, t, .8, 620, 1050, false);
  });
  adegan('k04b_beku', (el, t, s) => {                // Lina membeku: gemetar, mulut terbuka, bayangan rambut jatuh di wajahnya
    const x = ctx(el), lt = t - s.a, g = Math.sin(t * 24) * 2.4 + Math.sin(t * 15) * 2; N.langit(x, '#152a30', '#060b0d'); N.cahaya(x, 1050, 800, 900, '150,205,220', .5); x.save(); const z = 1.03 + .1 * lt; x.translate(600, 900); x.scale(z, z); x.translate(-600, -900); profil(x, 440 + g - 20 * eo(lt / .3), 1780, 2.2, { t, mulut: .55 + .1 * Math.sin(t * 9), lirik: 3 }); x.restore(); selesaiNoir(x, t, .8, 640, 900);
  });

  // ================= KASUS 05 · DIPANGGIL SEKALI, JANGAN JAWAB (Yogyakarta) — disetujui Bos 21 Des =================
  const BIRU = [[104, 134, 156], [36, 50, 66]], KULIT5 = 'rgb(168,182,174)';
  // "Ibu" palsu: baju rumah & sanggul seperti Ibu, tapi terlalu tinggi, leher tertekuk, lengan sampai lutut
  function ibuPalsu(x, kx, ky, tinggi, t, o = {}) {
    const s = tinggi / 1000, tek = o.tekuk == null ? .9 : o.tekuk, ar = o.arah || 1; x.save(); x.translate(kx, ky); x.scale(s * ar, s); if (o.condong) x.rotate(o.condong);
    x.strokeStyle = 'rgb(96,108,106)'; x.lineCap = 'round'; x.lineWidth = 22; for (const k of [-1, 1]) { const up = Math.max(0, (o.langkah || 0) * k) * 74; x.beginPath(); x.moveTo(k * 40, -170); x.lineTo(k * 44, -8 - up); x.lineTo(k * 62, -up * .8); x.stroke(); }
    daster(x, 0, -800, .84, t, { isi: .25, warna: BIRU, bunga2: '190,206,214', ayun: Math.sin(t * .8) * 10 });
    // lengan & jari
    for (const k of [-1, 1]) { const an = (o.angkat || [0, 0])[k < 0 ? 0 : 1], ax = k * 172, ay = -636, ex = k * (196 + an * 90), ey = -400 - an * 90, hx = k * (182 + an * 210) + (o.langkah || 0) * 26, hy = -130 - an * 200 + Math.sin(t * .9 + k) * 8 - Math.abs(o.langkah || 0) * 10;
      for (const [w, c] of [[30, 'rgb(60,72,72)'], [22, KULIT5]]) { x.strokeStyle = c; x.lineWidth = w; x.lineJoin = 'round'; x.beginPath(); x.moveTo(ax, ay); x.quadraticCurveTo(ex + k * 16, (ay + ey) / 2, ex, ey); x.lineTo(hx, hy); x.stroke(); }
      x.strokeStyle = KULIT5; x.lineWidth = 9; for (let j = 0; j < 4; j++) { const dx = (j - 1.5) * 17; x.beginPath(); x.moveTo(hx, hy); x.lineTo(hx + dx, hy + 54); x.lineTo(hx + dx * 1.2 - k * 8, hy + 122 - Math.abs(j - 1.5) * 10); x.stroke(); } }
    // leher panjang menekuk ke samping
    const nx = Math.sin(tek) * 150, ny = -806 - Math.cos(tek * .8) * 128; for (const [w, c] of [[52, 'rgb(48,60,60)'], [40, 'rgb(136,150,144)']]) { x.strokeStyle = c; x.lineWidth = w; x.beginPath(); x.moveTo(0, -790); x.quadraticCurveTo(-4, ny + 10, nx, ny); x.stroke(); }
    // kepala bersanggul
    const hx = nx + Math.sin(tek) * 46, hy = ny - Math.cos(tek) * 34; rambutUrai(x, hx - 6, hy - 30, 176, o.rambut || 430, t, { n: 13 });
    x.save(); x.translate(hx, hy); x.rotate(tek + (o.gelengan || 0)); x.fillStyle = '#04070a'; x.beginPath(); x.ellipse(0, -10, 80, 96, 0, 0, 7); x.fill();
    const g = x.createRadialGradient(14, -20, 4, 0, 14, 98); g.addColorStop(0, 'rgb(206,216,206)'); g.addColorStop(.6, 'rgb(128,144,140)'); g.addColorStop(1, 'rgb(34,44,46)'); x.fillStyle = g; x.beginPath(); x.ellipse(6, 14, 54, 76, 0, 0, 7); x.fill();
    for (const q of [-1, 1]) { const h = x.createRadialGradient(6 + q * 22, 0, 1, 6 + q * 22, 0, 23); h.addColorStop(0, '#000'); h.addColorStop(.6, 'rgba(0,0,0,.95)'); h.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = h; x.beginPath(); x.arc(6 + q * 22, 0, 23, 0, 7); x.fill(); }
    x.fillStyle = '#020303'; const mb = o.mulut == null ? .3 : o.mulut; x.beginPath(); x.ellipse(6, 58, 13 + mb * 6, 5 + mb * 22, 0, 0, 7); x.fill();
    x.restore();
    x.fillStyle = '#030506'; x.beginPath(); x.ellipse(hx + 2, hy + 6, 92, 108, 0, 0, 7); x.fill();
    // tirai rambut depan menutup separuh wajah + mata titik pucat
    x.fillStyle = '#030506'; for (const [p, w, L] of [[-52, 34, 300], [-26, 20, 250], [40, 18, 260], [66, 30, 330]]) { x.beginPath(); x.moveTo(hx + p * .4 - 12, hy - 60); x.bezierCurveTo(hx + p - w, hy - 40, hx + p - w * .7, hy + 90, hx + p * 1.1 + Math.sin(t + p) * 6, hy + L); x.bezierCurveTo(hx + p + w * .6, hy + 90, hx + p + w * .8, hy - 40, hx + p * .4 + 12, hy - 60); x.closePath(); x.fill(); }
    if (o.mata !== 0) { const ma = o.mata == null ? 1 : o.mata; for (const q of [-1, 1]) { const mx = hx + Math.cos(tek) * (6 + q * 22), my = hy + Math.sin(tek) * (6 + q * 22); N.cahaya(x, mx, my, 34, '214,236,200', .6 * ma); x.fillStyle = `rgba(232,240,216,${ma})`; x.beginPath(); x.arc(mx, my, 4.6, 0, 7); x.fill(); } }
    x.restore();
  }
  function dapur5(x, t, o = {}) {                    // dapur gelap dilihat dari ambang: jendela bulan, meja, kursi, kompor, rak gantung
    N.langit(x, '#152a30', '#0a1619'); N.cahaya(x, 600, 760, 780, '140,195,210', .5);
    x.strokeStyle = 'rgba(0,0,0,.25)'; x.lineWidth = 3; for (let i = 0; i < 8; i++) for (let j = 0; j < 5; j++) x.strokeRect(100 + i * 125, 900 + j * 90, 125, 90);
    x.fillStyle = '#122830'; x.fillRect(0, -400, W, 870); x.fillStyle = 'rgba(150,200,215,.18)'; x.fillRect(0, 466, W, 5);
    x.fillStyle = 'rgba(150,202,216,.72)'; x.fillRect(350, 600, 500, 420); N.cahaya(x, 600, 800, 480, '175,218,226', .5); x.fillStyle = '#071013'; x.fillRect(592, 600, 16, 420); x.fillRect(350, 790, 500, 12); x.strokeStyle = '#071013'; x.lineWidth = 22; x.strokeRect(344, 594, 512, 432);
    // rak + panci tergantung
    x.fillStyle = '#060d10'; x.fillRect(110, 640, 190, 18); for (const [a, r] of [[150, 34], [225, 44]]) { x.beginPath(); x.moveTo(a - 2, 658); x.lineTo(a + 2, 658); x.lineTo(a + 2, 720); x.lineTo(a - 2, 720); x.fill(); x.beginPath(); x.arc(a, 745 + r * .3, r, 0, 7); x.fill(); }
    // meja dapur + kompor + ceret
    x.fillStyle = '#0a1417'; x.fillRect(870, 1090, 330, 300); x.fillStyle = 'rgba(150,200,215,.3)'; x.fillRect(870, 1088, 330, 5); x.fillStyle = '#050b0d'; x.fillRect(930, 1062, 190, 28); x.beginPath(); x.ellipse(1020, 1022, 58, 46, 0, 0, 7); x.fill(); x.strokeStyle = '#050b0d'; x.lineWidth = 9; x.beginPath(); x.arc(1020, 980, 40, 3.3, 6.1); x.stroke();
    const gl = x.createLinearGradient(0, 1390, 0, H); gl.addColorStop(0, '#13242a'); gl.addColorStop(1, '#060c0e'); x.fillStyle = gl; x.fillRect(0, 1390, W, H - 1390); x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 3; for (let i = -8; i <= 8; i++) { x.beginPath(); x.moveTo(600 + i * 90, 1390); x.lineTo(600 + i * 280, H); x.stroke(); }
    x.save(); x.globalCompositeOperation = 'screen'; const gm = x.createLinearGradient(0, 1390, 0, 1950); gm.addColorStop(0, 'rgba(130,185,200,.3)'); gm.addColorStop(1, 'rgba(130,185,200,0)'); x.fillStyle = gm; x.beginPath(); x.moveTo(400, 1390); x.lineTo(800, 1390); x.lineTo(960, 1950); x.lineTo(240, 1950); x.fill(); x.restore();
    if (o.sosok) o.sosok();
    // meja makan + kursi (kursi bisa bergeser)
    const mj = '#070e11', tp = 'rgba(150,200,215,.4)'; x.fillStyle = mj; x.fillRect(60, 1330, 380, 30); x.fillRect(90, 1360, 24, 290); x.fillRect(390, 1360, 24, 290); x.fillStyle = tp; x.fillRect(60, 1328, 380, 5);
    const kx = 330 + (o.kursi || 0); x.save(); x.translate(kx, 1690); x.rotate(o.miringKursi || 0); x.fillStyle = 'rgba(0,0,0,.4)'; x.beginPath(); x.ellipse(0, 6, 150, 18, 0, 0, 7); x.fill(); x.fillStyle = mj; x.fillRect(-100, -210, 200, 26); for (const q of [-98, 78]) x.fillRect(q, -190, 20, 194); x.fillRect(78, -500, 20, 320); x.fillRect(-98, -500, 20, 320); for (const q of [-490, -420, -350]) x.fillRect(-90, q, 180, 26); x.fillStyle = tp; x.fillRect(-98, -500, 4, 500); x.fillRect(-100, -212, 200, 4); x.fillRect(78, -500, 4, 320); x.restore();
    if (o.bingkai !== false) { x.fillStyle = '#04080a'; x.fillRect(0, 0, 150, H); x.fillRect(1050, 0, 150, H); x.fillRect(0, 0, W, 330); x.fillStyle = 'rgba(150,200,215,.28)'; x.fillRect(148, 330, 4, H); x.fillRect(1048, 330, 4, H); x.fillRect(150, 328, 900, 4); }
  }
  function tidurMiring(x, cx, cy, s, t, o = {}) { profil(x, cx, cy, s, { t, rot: -Math.PI / 2 + (o.putar || 0), tidur: !o.melek, belalak: o.melek, kepalaSaja: true, tepi: o.tepi, pendek: o.pendek, mulut: o.mulut }); }
  function selimut5(x, x0, x1, y0, tg, t, wr, sd) {  // selimut bergaris (lurik) menutup badan; naik turun napas
    const n = Math.sin(t * 1.5 + sd) * 7; const g = x.createLinearGradient(0, y0 - tg, 0, y0 + 30); g.addColorStop(0, wr[0]); g.addColorStop(1, wr[1]); const p = () => { x.beginPath(); x.moveTo(x0, y0 + 40); x.bezierCurveTo(x0 - 10, y0 - tg * .9 - n, x0 + 110, y0 - tg - n, x0 + 230, y0 - tg * .92 - n); x.bezierCurveTo((x0 + x1) / 2, y0 - tg * .7, x1 - 160, y0 - tg * .62, x1 - 70, y0 - tg * .85); x.quadraticCurveTo(x1, y0 - tg * .8, x1, y0 + 40); x.closePath(); };
    p(); x.fillStyle = g; x.fill(); x.save(); p(); x.clip(); x.lineWidth = 5; for (let i = 0; i < 34; i++) { x.strokeStyle = i % 3 ? 'rgba(0,0,0,.22)' : 'rgba(214,196,150,.2)'; const X = x0 - 20 + i * 27; x.beginPath(); x.moveTo(X, y0 - tg - 20); x.quadraticCurveTo(X + 26, y0 - tg * .4, X + 8, y0 + 50); x.stroke(); } x.restore();
    p(); x.strokeStyle = 'rgba(165,210,222,.35)'; x.lineWidth = 4; x.stroke();
  }
  function kamar5(x, t, o = {}) {                    // kamar tidur: pintu di kanan, ranjang di kiri; Ibu & Bayu berbaring, kepala di kiri
    N.langit(x, '#17303a', '#091418'); N.cahaya(x, 240, 560, 760, '140,195,212', .5);
    x.fillStyle = 'rgba(150,202,216,.6)'; x.fillRect(110, 430, 290, 360); x.fillStyle = '#071013'; x.fillRect(249, 430, 12, 360); x.fillRect(110, 600, 290, 10); x.fillStyle = '#1a2f38'; for (const a of [70, 370]) { x.beginPath(); x.moveTo(a, 400); x.lineTo(a + 80, 400); x.quadraticCurveTo(a + 90, 640, a + 68, 850); x.lineTo(a + 4, 850); x.closePath(); x.fill(); }
    x.fillStyle = '#0a1518'; x.fillRect(0, 1440, W, H - 1440); x.fillStyle = 'rgba(150,200,215,.12)'; x.fillRect(0, 1436, W, 6);
    // pintu
    const b = o.buka || 0; x.fillStyle = '#04080a'; x.fillRect(730, 560, 370, 880); if (o.balik) { x.save(); x.beginPath(); x.rect(750, 580, 330, 860); x.clip(); x.fillStyle = '#1c353d'; x.fillRect(750, 580, 330, 860); N.cahaya(x, 915, 900, 420, '165,212,222', .55); o.balik(); x.restore(); }
    if (b < 1) { const w = 330 * (1 - b); x.fillStyle = '#33251a'; x.fillRect(750 + 330 * b, 580, w, 860); x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 6; x.strokeRect(785 + 330 * b, 630, Math.max(4, w - 70), 330); x.strokeRect(785 + 330 * b, 1010, Math.max(4, w - 70), 370); x.fillStyle = '#8d7b58'; x.fillRect(767 + 330 * b, 1002, 17, 56); x.fillStyle = '#d0bd92'; x.fillRect(772 + 330 * b, 1020, 58 * (1 - b * .6), 11); x.fillStyle = 'rgba(160,210,222,.55)'; x.fillRect(750, 1432, 330, 8); }
    if (o.jari) { x.save(); x.beginPath(); x.rect(700, 540, 420, 400); x.clip(); x.strokeStyle = KULIT5; x.lineCap = 'round'; for (let j = 0; j < 4; j++) { x.globalAlpha = o.jari; x.lineWidth = 14; x.beginPath(); x.moveTo(850 + j * 34, 572); x.lineTo(846 + j * 35, 650); x.lineTo(852 + j * 33, 716 - Math.abs(j - 1.5) * 12); x.stroke(); } x.restore(); }
    if (o.belakang) o.belakang();
    // ranjang
    x.fillStyle = '#2c2018'; x.fillRect(20, 1060, 46, 640); x.fillRect(20, 1050, 60, 26); x.fillStyle = '#1d2b30'; x.fillRect(60, 1430, 860, 150); x.fillStyle = '#251a13'; x.fillRect(60, 1560, 880, 60); x.fillRect(900, 1380, 40, 330); x.fillStyle = 'rgba(160,205,218,.35)'; x.fillRect(20, 1050, 5, 640);
    x.fillStyle = '#7d9096'; x.beginPath(); x.ellipse(190, 1400, 130, 46, -.05, 0, 7); x.fill(); x.fillStyle = '#5f7278'; x.beginPath(); x.ellipse(190, 1500, 136, 46, -.03, 0, 7); x.fill();
    if (o.ibu === 'kosong') { x.fillStyle = 'rgba(20,34,40,.45)'; x.beginPath(); x.ellipse(196, 1396, 74, 22, -.05, 0, 7); x.fill(); selimut5(x, 300, 900, 1448, 40, 0, ['rgb(78,102,120)', 'rgb(24,34,42)'], 0); }
    else if (o.ibu !== false) { tidurMiring(x, 450, 1390, .56, t, { putar: o.ibuPutar || 0, mulut: o.ibuMulut, melek: o.ibuMelek }); selimut5(x, 262, 900, 1440, 130, t, ['rgb(78,102,120)', 'rgb(24,34,42)'], 0); }
    if (o.bayu === 'duduk') { x.save(); x.beginPath(); x.rect(0, 0, W, 1570); x.clip(); profil(x, 330, 1520, .74, { t, pendek: true, baju: '#2c4a52', lirik: 2, tutup: o.tutup, mulut: o.bayuMulut }); x.restore(); selimut5(x, 210, 900, 1560, 110, t, ['rgb(116,84,62)', 'rgb(36,26,22)'], 2); }
    else if (o.bayu !== false) { tidurMiring(x, 430, 1500, .5, t, { pendek: true }); selimut5(x, 262, 900, 1560, 118, t, ['rgb(116,84,62)', 'rgb(36,26,22)'], 2); }
  }
  adegan('k05_hook', (el, t, s) => {                 // HOOK: di dapur gelap berdiri "Ibu" yang terlalu tinggi, kepala tertekuk di plafon
    const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 1150); x.scale(1.06, 1.06); x.translate(-600, -1000); dapur5(x, t, { bingkai: false, sosok: () => ibuPalsu(x, 640, 1560, 960, t, { tekuk: 1.02 + .16 * eo((lt - 1.3) / .7), mulut: .25 + .5 * eo((lt - 1.3) / .5) }) }); x.restore(); N.kabut(x, t, 1380, 420, .3, '', 26, [2]); selesaiNoir(x, t, .6, 600, 1000);
  });
  adegan('k05_hookdekat', (el, t, s) => {            // lebih dekat: kepala tertekuk di plafon, rambut terurai
    const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 860); x.scale(1.85, 1.85); x.translate(-690, -690); dapur5(x, t, { bingkai: false, sosok: () => ibuPalsu(x, 640, 1560, 960, t, { tekuk: 1.18, mulut: .75 }) }); x.restore(); selesaiNoir(x, t, .7, 640, 950);
  });
  adegan('k05_jam', (el, t, s) => { const x = ctx(el); N.langit(x, '#18323a', '#0a1518'); N.cahaya(x, 300, 700, 900, '145,198,212', .5); x.save(); x.translate(600, 930); x.scale(3.4, 3.4); jamDinding(x, 0, 0, 90, t, 2, 0); x.restore(); selesaiNoir(x, t, .84, 560, 930); });
  adegan('k05_lorong', (el, t, s) => {               // lorong rumah menuju dapur gelap
    const x = ctx(el), lt = t - s.a, z = 1.15 + .12 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-600, -900); lorongRumah(x, t, { hangat: .1 }); x.save(); x.beginPath(); x.rect(470, 600, 260, 580); x.clip(); x.translate(600, 890); x.scale(.4, .4); x.translate(-600, -1060); dapur5(x, t, { bingkai: false }); x.restore(); x.strokeStyle = '#04080a'; x.lineWidth = 14; x.strokeRect(470, 600, 260, 586); N.cahaya(x, 600, 900, 420, '150,205,218', .4); x.restore(); selesaiNoir(x, t, .82, 600, 950);
  });
  function dekatBayu(x, t, o = {}) { N.langit(x, '#17313a', '#071013'); N.cahaya(x, 1080, 820, 900, '150,205,220', .5); profil(x, 420, 1800, 2.2, { t, pendek: true, baju: '#2c4a52', ...o }); }
  adegan('k05_bayu', (el, t, s) => {                 // 24 Des v3: sesuatu lewat di depan cahaya pintu; bayangannya menyapu wajah, matanya mengikuti
    const x = ctx(el), lt = t - s.a, q = (lt - .25) / 1.7, by = Math.sin(Math.PI * cl(q)); dekatBayu(x, t, { lirik: 4 * eo((lt - .3) / .3) - 7 * by, gemetar: .9 }); if (by > .01) { x.save(); x.filter = 'blur(46px)'; x.globalAlpha = .74 * by; x.fillStyle = '#01060a'; x.beginPath(); x.ellipse(1240 - 760 * cl(q), 900, 170, 720, .12, 0, 7); x.fill(); x.restore(); } N.cahaya(x, 1120, 860, 460, '170,214,224', .16 + .1 * Math.sin(lt * 3.1)); selesaiNoir(x, t, .82, 640, 900);
  });
  adegan('k05_duduk', (el, t, s) => { const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 1000); x.scale(1.45, 1.45); x.translate(-470, -1240); kamar5(x, t, { bayu: 'duduk', ibu: false, bayuMulut: .8 * eo((lt - .5) / .4) }); x.restore(); selesaiNoir(x, t, .8, 560, 950); });
  adegan('k05_ibu', (el, t, s) => { const x = ctx(el); x.save(); x.translate(600, 1000); x.scale(1.5, 1.5); x.translate(-440, -1330); kamar5(x, t, { bayu: 'duduk' }); x.restore(); selesaiNoir(x, t, .8, 560, 950); });
  adegan('k05_nenek', (el, t, s) => {                // kenangan hangat: Nenek di kursi, Bayu mendengarkan, lampu meja
    const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 1000); x.scale(1.14, 1.14); x.translate(-600, -1106); kamarBayi(x, t, N.kedip(t, 3), { gantung: false }); profil(x, 330, 1640, 1.35, { t, tepi: '255,200,130', baju: '#5a4030', kulit: ['rgb(150,108,80)', 'rgb(52,34,26)'], mulut: .3 + .3 * Math.sin(lt * 9) }); x.strokeStyle = 'rgba(206,200,188,.5)'; x.lineWidth = 5; for (let j = 0; j < 7; j++) { x.beginPath(); x.moveTo(390 - j * 6, 890 + j * 4); x.quadraticCurveTo(300 - j * 14, 830 + j * 20, 200 + j * 6, 960 + j * 10); x.stroke(); }
    profil(x, 900, 1800, 1.0, { t, arah: -1, pendek: true, tepi: '255,200,130', baju: '#3c3a30', kulit: ['rgb(150,108,80)', 'rgb(52,34,26)'] }); x.restore(); selesaiNoir(x, t, .82, 600, 1050);
  });
  adegan('k05_mata', (el, t, s) => {                 // dapur: dua mata pucat terbuka tinggi di gelap
    const x = ctx(el), lt = t - s.a; dapur5(x, t, { bingkai: false }); x.fillStyle = 'rgba(2,5,7,.5)'; x.fillRect(0, 0, W, H); N.mata(x, 760, 590, 58, 12, eo((lt - .35) / .35), .5); N.kabut(x, t, 1300, 460, .35, '', 24, [2]); selesaiNoir(x, t, .74, 640, 800);
  });
  adegan('k05_tutup', (el, t, s) => { const x = ctx(el), lt = t - s.a; dekatBayu(x, t, { tutup: eo(lt / .3), lirik: 3 }); selesaiNoir(x, t, .82, 640, 900); });
  adegan('k05_janggal', (el, t, s) => {              // DETAIL JANGGAL: jari pucat panjang di atas daun pintu (tidak disebut)
    const x = ctx(el), lt = t - s.a; kamar5(x, t, { bayu: 'duduk', tutup: 1, jari: cl((lt - .5) / .4) }); selesaiNoir(x, t, .76, 640, 1050);
  });
  adegan('k05_kursi', (el, t, s) => { const x = ctx(el), lt = t - s.a, mk = s.mulai == null ? .92 : s.mulai, g = eio((lt - mk) / 1.25); x.save(); x.translate(600, 1000); x.scale(1.35, 1.35); x.translate(-620, -1280); dapur5(x, t, { bingkai: false, kursi: 260 * g, miringKursi: .045 * Math.sin(lt * 20) * cl((lt - mk + .22) / .2) * (1 - g) }); x.restore(); selesaiNoir(x, t, .8, 640, 1000); });
  adegan('k05_langkah', (el, t, s) => {              // lorong: siluet gelap terlalu tinggi mendekat, cahaya di belakangnya
    const x = ctx(el), lt = t - s.a; lorongRumah(x, t, { hangat: .12 }); x.fillStyle = 'rgb(84,126,136)'; x.fillRect(470, 600, 260, 580); N.cahaya(x, 600, 880, 760, '155,208,220', .6);
    const m = Math.floor(lt / .55), f = m + eo((lt % .55) / .3), h = 470 + f * 130, kx = 600 + (m % 2 ? 12 : -12), ky = 1180 + f * 95; bayang(x, y => ibuPalsu(y, kx, ky, h, t, { tekuk: .75, mata: 0 }), .96, { blur: 3 }); selesaiNoir(x, t, .8, 600, 950);
  });
  adegan('k05_bawah', (el, t, s) => {                // celah bawah pintu: dua kaki kurus berhenti, cahaya dingin
    const x = ctx(el), lt = t - s.a, a = eo(lt / .5); x.fillStyle = '#070d10'; x.fillRect(0, 0, W, H); x.save(); x.translate(0, -190); N.langit(x, '#1c140e', '#0d0907', 0, 1180); x.fillStyle = '#33251a'; x.fillRect(80, 0, 1040, 1130); x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 12; x.strokeRect(200, -40, 800, 980); N.cahaya(x, 600, 1180, 760, '155,208,220', .5);
    x.fillStyle = 'rgb(150,200,212)'; x.fillRect(80, 1130, 1040, 74); x.fillStyle = '#0d1a1e'; x.fillRect(0, 1204, W, H - 1204); x.save(); x.globalCompositeOperation = 'screen'; const g = x.createLinearGradient(0, 1204, 0, 1800); g.addColorStop(0, 'rgba(140,195,210,.55)'); g.addColorStop(1, 'rgba(140,195,210,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(80, 1204); x.lineTo(1120, 1204); x.lineTo(1300, 1800); x.lineTo(-100, 1800); x.fill(); x.restore();
    for (const [i, fx] of [420, 700].entries()) { const X = fx - 330 * (1 - a) * (i ? .7 : 1); x.fillStyle = '#04080a'; x.beginPath(); x.ellipse(X, 1192, 84, 34, 0, 3.14, 6.29); x.fill(); x.fillRect(X - 46, 1130, 92, 40); for (let j = 0; j < 5; j++) { x.beginPath(); x.ellipse(X - 70 + j * 34, 1198, 14, 11, 0, 0, 7); x.fill(); } const h = x.createLinearGradient(0, 1204, 0, 1760); h.addColorStop(0, 'rgba(2,5,7,.92)'); h.addColorStop(1, 'rgba(2,5,7,0)'); x.fillStyle = h; x.beginPath(); x.moveTo(X - 80, 1204); x.lineTo(X + 80, 1204); x.lineTo(X + (X - 560) * .5 + 130, 1760); x.lineTo(X + (X - 560) * .5 - 130, 1760); x.fill(); } x.restore(); selesaiNoir(x, t, .8, 600, 1000);
  });
  adegan('k05_napas', (el, t, s) => { const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 900); x.scale(1.35, 1.35); x.translate(-600, -790); dekatBayu(x, t, { tutup: 1, lirik: 4 }); x.restore(); selesaiNoir(x, t, .84, 640, 900); });
  adegan('k05_pintu', (el, t, s) => {                // pintu kamar TERTUTUP dari dekat: gagang bergerak pelan, bayangan kaki di celah bawah
    const x = ctx(el), lt = t - s.a, gg = Math.sin(lt * 5) * .5 * cl((lt - .5) / .3); N.langit(x, '#17303a', '#091418'); x.fillStyle = '#0a1417'; x.fillRect(150, 90, 900, 1500); x.fillStyle = '#3a2a1d'; x.fillRect(190, 130, 820, 1420); N.cahaya(x, 560, 600, 800, '150,205,218', .22); x.strokeStyle = 'rgba(0,0,0,.45)'; x.lineWidth = 11; x.strokeRect(280, 230, 640, 520); x.strokeRect(280, 860, 640, 580);
    x.fillStyle = 'rgb(150,200,212)'; x.fillRect(190, 1540, 820, 26); x.fillStyle = '#0c181c'; x.fillRect(0, 1566, W, H - 1566); x.fillStyle = '#03070a'; for (const q of [430, 690]) x.fillRect(q, 1538, 110, 30); N.cahaya(x, 600, 1580, 460, '150,205,218', .35);
    x.fillStyle = '#8d7b58'; x.fillRect(222, 760, 40, 130); x.save(); x.translate(242, 800); x.rotate(gg); x.fillStyle = '#d0bd92'; x.fillRect(-12, -13, 150, 26); x.restore(); selesaiNoir(x, t, .8, 600, 900);
  });
  adegan('k05_sendiri', (el, t, s) => { const x = ctx(el), lt = t - s.a; dekatBayu(x, t, { tutup: 1, lirik: 4 }); N.cahaya(x, 1140, 900, 500, '170,214,224', .25 + .1 * Math.sin(lt * 5)); selesaiNoir(x, t, .82, 640, 900); });
  adegan('k05_geliat', (el, t, s) => { const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 1000); x.scale(1.9, 1.9); x.translate(-300, -1370); kamar5(x, t, { bayu: false, ibuPutar: .3 * eo(lt / .6) }); x.restore(); selesaiNoir(x, t, .8, 560, 950); });
  adegan('k05_ibudekat', (el, t, s) => { const x = ctx(el), lt = t - s.a, z = 1.75 + .14 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-330, -1370); kamar5(x, t, { bayu: false }); x.restore(); selesaiNoir(x, t, .8, 560, 950); });
  adegan('k05_jawab', (el, t, s) => {                // dekat: wajah Ibu tidur di bantal, selimut sampai dagu, bibirnya bergerak
    const x = ctx(el), lt = t - s.a; N.langit(x, '#1a343e', '#0f2026'); N.cahaya(x, 900, 420, 900, '150,205,220', .5); x.fillStyle = '#1b2a30'; x.fillRect(0, 1300, W, H - 1300);
    const gp = x.createLinearGradient(0, 1000, 0, 1560); gp.addColorStop(0, '#8b9ea4'); gp.addColorStop(1, '#2c3b41'); x.fillStyle = gp; x.beginPath(); x.moveTo(-60, 1090); x.bezierCurveTo(60, 1000, 520, 1010, 760, 1080); x.bezierCurveTo(880, 1130, 900, 1420, 800, 1490); x.bezierCurveTo(520, 1560, 80, 1560, -60, 1480); x.closePath(); x.fill();
    tidurMiring(x, 1330, 1090, 2.0, t, { putar: .16, mulut: lt > 1.9 ? .35 + .4 * Math.abs(Math.sin((lt - 1.9) * 6)) : 0 });
    const n = Math.sin(t * 1.5) * 8, sl = () => { x.beginPath(); x.moveTo(640, H + 20); x.bezierCurveTo(600, 1600, 610, 1240, 690, 1085 - n); x.bezierCurveTo(760, 960 - n, 980, 880 - n, 1260, 860 - n); x.lineTo(1260, H + 20); x.closePath(); }; const gs = x.createLinearGradient(640, 0, 1200, 0); gs.addColorStop(0, 'rgb(30,42,52)'); gs.addColorStop(.35, 'rgb(84,108,126)'); gs.addColorStop(1, 'rgb(40,56,68)'); sl(); x.fillStyle = gs; x.fill(); x.save(); sl(); x.clip(); x.lineWidth = 9; for (let i = 0; i < 14; i++) { x.strokeStyle = i % 3 ? 'rgba(0,0,0,.2)' : 'rgba(214,196,150,.2)'; x.beginPath(); x.moveTo(690 + i * 52, 700); x.bezierCurveTo(650 + i * 56, 1200, 640 + i * 60, 1600, 650 + i * 62, H); x.stroke(); } x.restore(); sl(); x.strokeStyle = 'rgba(165,210,222,.4)'; x.lineWidth = 5; x.stroke(); selesaiNoir(x, t, .8, 520, 1000);
  });
  adegan('k05_wajah', (el, t, s) => {                // HANTAMAN: dari ambang pintu gelap, wajah pucat menerjang
    const x = ctx(el), lt = t - s.a; N.langit(x, '#1a343c', '#071013'); N.cahaya(x, 600, 800, 900, '155,208,220', .5); N.kabut(x, t, 300, 1100, .3, '', 20, [0, 1]); hantaman(x, t, lt, { miring: -.36, y: 790, lama: .65 }); selesaiNoir(x, t, .7, 600, 1000, false);
  });
  function lenganTurun(x, x0, y0, x1, y1, k, t, o = {}) {   // lengan pucat sangat panjang dari luar bingkai + tangan berjari panjang di atas (x1, y1)
    const [mx, my] = o.siku || [(x0 + x1) / 2 + 60 * k, (y0 + y1) / 2 - 90 * k]; x.save(); x.lineCap = 'round'; x.lineJoin = 'round';
    for (const [w, c] of [[50, 'rgb(34,46,48)'], [40, 'rgb(118,134,130)'], [16, 'rgba(196,208,200,.45)']]) { x.strokeStyle = c; x.lineWidth = w * k; x.beginPath(); x.moveTo(x0, y0); x.quadraticCurveTo((x0 + mx) / 2 - 16 * k, (y0 + my) / 2, mx, my); x.quadraticCurveTo((x1 + mx) / 2 - 22 * k, (y1 + my) / 2, x1, y1); x.stroke(); }
    for (let j = 0; j < 5; j++) { const a = 2.7 - j * .42 + Math.sin(t * 1.4 + j) * .04, L = (j == 4 ? 90 : 150) * k, ax = x1 + Math.cos(a) * L, ay = y1 + Math.sin(a) * L * .62, bx = ax - 14 * k, by = ay + L * .72; for (const [w, c] of [[23, 'rgb(34,46,48)'], [17, 'rgb(150,164,157)']]) { x.strokeStyle = c; x.lineWidth = w * k * (1 - j * .05); x.beginPath(); x.moveTo(x1, y1); x.lineTo(ax, ay); x.lineTo(bx, by); x.stroke(); } x.fillStyle = 'rgb(26,34,36)'; x.beginPath(); x.ellipse(bx, by + 4 * k, 6 * k, 13 * k, .1, 0, 7); x.fill(); }
    x.restore();
  }
  adegan('k05_tunduk', (el, t, s) => {               // pintu terbuka: siluet terlalu tinggi, kepalanya terpotong kusen, lalu menunduk (rambut jatuh)
    const x = ctx(el), lt = t - s.a, m = eo((lt - .7) / 1.6), z = 1.12 + .05 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-640, -1020);
    kamar5(x, t, { bayu: 'duduk', tutup: 1, buka: 1, balik: () => { bayang(x, y => { ibuPalsu(y, 930, 1450, 1190, t, { arah: -1, tekuk: .5, mata: 0, angkat: [0, .1] }); rambutUrai(y, 905, 330 + 330 * m, 170, 520, t, { n: 13 }); y.fillStyle = '#000'; y.beginPath(); y.ellipse(905, 330 + 330 * m, 80, 96, .2, 0, 7); y.fill(); }, .97, { blur: 2 }); for (const q of [-1, 1]) { const ma = cl((lt - 1.5) / .4); N.cahaya(x, 903 + q * 22, 664 - 330 * (1 - m), 30, '214,236,200', .7 * ma); x.fillStyle = `rgba(232,240,216,${ma})`; x.beginPath(); x.arc(903 + q * 22, 664 - 330 * (1 - m), 4.5, 0, 7); x.fill(); } } });
    x.restore(); selesaiNoir(x, t, .72, 700, 950);
  });
  adegan('k05_tiru', (el, t, s) => {                 // Bayu menutup mulut; di dinding di belakangnya bayangan kepala berambut panjang bergerak mendekat
    const x = ctx(el), lt = t - s.a, m = eo(lt / 3); N.langit(x, '#24454f', '#0a171b'); N.cahaya(x, 860, 620, 900, '165,214,226', .6);
    bayang(x, y => { const hx = 1010 - 150 * m, hy = 560 + 50 * m; y.fillStyle = '#000'; y.beginPath(); y.ellipse(hx, hy, 170, 215, -.25, 0, 7); y.fill(); rambutUrai(y, hx, hy - 40, 390, 900, t, { n: 13 }); y.lineCap = 'round'; y.strokeStyle = '#000'; y.lineWidth = 120; y.beginPath(); y.moveTo(1260, 760); y.quadraticCurveTo(1150, 640, hx, hy + 60); y.stroke(); }, .8, { blur: 10 });
    profil(x, 380, 1860, 2.0, { t, pendek: true, baju: '#2c4a52', tutup: 1, lirik: -3 }); selesaiNoir(x, t, .8, 640, 900);
  });
  adegan('k05_twist', (el, t, s) => {                // TWIST: tangan pucat berjari terlalu panjang turun di atas wajah Ibu yang tidur; rambut menjuntai dari atas; Bayu di sebelahnya
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.4), z = 1.5 + .05 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-430, -1230); kamar5(x, t, { bayu: 'duduk', tutup: 1 });
    rambutUrai(x, 330, 480, 250, 470 + 60 * m, t, { n: 13, datar: 1 }); lenganTurun(x, 190, 520, 214, 1262 - 160 * (1 - m), .8, t, { siku: [112, 930 - 60 * (1 - m)] }); x.restore(); selesaiNoir(x, t, .78, 560, 950);
  });
  adegan('k05_dilema', (el, t, s) => {               // dekat ranjang: Bayu & Ibu, bayangan sosok jatuh di dinding atas mereka
    const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 1000); x.scale(1.4, 1.4); x.translate(-470, -1230); kamar5(x, t, { bayu: 'duduk', tutup: 1, belakang: () => bayang(x, y => ibuPalsu(y, 720, 1560, 1000, t, { arah: -1, tekuk: 1.2, mata: 0, angkat: [0, .5] }), .75) }); x.restore(); selesaiNoir(x, t, .82, 560, 950);
  });
  adegan('k05_pura', (el, t, s) => {                 // Bayu berbaring pura-pura tidur; mata pucat terbuka di gelap di atasnya
    const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 1000); x.scale(1.7, 1.7); x.translate(-430, -1310); kamar5(x, t, { belakang: () => { N.mata(x, 560, 1090 + 20 * eo(lt / 1.5), 40, 9, eo(lt / .3), .3); } }); x.restore(); selesaiNoir(x, t, .82, 560, 950);
  });

  // ----- KASUS 05, audit visual 24 Des: pembuka = sosok Ibu di dapur yang lehernya menekuk; langkah mulus; pintu terbuka dulu baru wajah -----
  function lorongIbu(x, t, z, o = {}) {              // lorong gelap, di ambang dapur berdiri siluet "Ibu" (daster, rambut); tekuk 0 = tampak wajar
    x.save(); x.translate(600, 1080); x.scale(z, z); x.translate(-600, -930); lorongRumah(x, t, { hangat: .1 }); x.fillStyle = 'rgb(92,136,147)'; x.fillRect(470, 600, 260, 580); N.cahaya(x, 600, 860, 560, '160,212,224', .62); x.strokeStyle = '#04080a'; x.lineWidth = 14; x.strokeRect(470, 600, 260, 586);
    x.save(); x.beginPath(); x.rect(430, 560, 340, 700); x.clip(); bayang(x, y => ibuPalsu(y, 600, 1186, o.h || 500, t, { tekuk: o.tekuk || 0, mata: 0, rambut: 330 }), .97, { blur: 2 }); x.restore(); if (o.mata) { const s0 = (o.h || 500) / 1000, tk = o.tekuk || 0, nx = Math.sin(tk) * 196, ny = -806 - Math.cos(tk * .8) * 128 - Math.cos(tk) * 34; N.mata(x, 600 + nx * s0, 1186 + ny * s0, 21, 3.6, o.mata, tk); }
    x.save(); x.globalCompositeOperation = 'screen'; const g = x.createLinearGradient(0, 1180, 0, 1700); g.addColorStop(0, 'rgba(140,195,210,.4)'); g.addColorStop(1, 'rgba(140,195,210,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(470, 1186); x.lineTo(730, 1186); x.lineTo(930, 1700); x.lineTo(270, 1700); x.fill(); x.restore(); x.restore();
  }
  adegan('k05b_panggil', (el, t, s) => {             // HOOK: Ibu berdiri di ambang dapur... lalu lehernya menekuk terlalu jauh, mata terbuka
    const x = ctx(el), lt = t - s.a, tk = s.tekuk == null ? 1.0 : s.tekuk, m = eio((lt - tk) / 1.0); lorongIbu(x, t, 1.62 + .1 * lt, { tekuk: .04 + 1.12 * m, mata: cl((lt - tk - .8) / .3) }); selesaiNoir(x, t, .7, 600, 950);
  });
  function kakiDepan(x, X, Y, k, o = {}) {           // satu kaki kurus dari depan: betis, mata kaki, punggung kaki, jari menyatu; (X, Y) = lantai di bawah jari
    x.save(); x.translate(X, Y); x.rotate(o.rot || 0); x.scale(k * (o.cermin ? -1 : 1), k); x.lineCap = 'round'; x.lineJoin = 'round';
    const p = () => { x.beginPath(); x.moveTo(-30, -460); x.bezierCurveTo(-36, -330, -24, -250, -33, -205); x.bezierCurveTo(-46, -176, -36, -150, -48, -112); x.bezierCurveTo(-62, -72, -84, -52, -88, -26); x.bezierCurveTo(-92, 0, -72, 6, -64, -6); x.bezierCurveTo(-60, 8, -40, 9, -37, -4); x.bezierCurveTo(-32, 11, -12, 12, -9, -3); x.bezierCurveTo(-4, 13, 16, 13, 18, -2); x.bezierCurveTo(22, 17, 62, 16, 60, -20); x.bezierCurveTo(60, -58, 38, -92, 38, -134); x.bezierCurveTo(36, -160, 46, -180, 34, -206); x.bezierCurveTo(24, -250, 36, -330, 31, -460); x.closePath(); };
    x.fillStyle = 'rgba(0,0,0,.5)'; x.beginPath(); x.ellipse(-12, 8, 92, 13, 0, 0, 7); x.fill(); p(); x.fillStyle = 'rgb(112,118,110)'; x.fill(); x.save(); p(); x.clip();
    for (const [a, w] of [[.34, 92], [.36, 58], [.42, 28]]) { x.strokeStyle = `rgba(8,13,15,${a})`; x.lineWidth = w; x.beginPath(); x.moveTo(44, -460); x.quadraticCurveTo(38, -260, 46, -196); x.quadraticCurveTo(48, -110, 72, -30); x.stroke(); } x.strokeStyle = 'rgba(8,13,15,.4)'; x.lineWidth = 16; x.beginPath(); x.moveTo(-36, -460); x.quadraticCurveTo(-28, -260, -44, -190); x.quadraticCurveTo(-44, -110, -96, -30); x.stroke();
    const g = x.createLinearGradient(0, -460, 0, -140); g.addColorStop(0, 'rgba(4,8,10,.92)'); g.addColorStop(1, 'rgba(4,8,10,0)'); x.fillStyle = g; x.fillRect(-120, -470, 240, 340);
    x.lineWidth = 5; for (const [a, b, c] of [[-14, -62, -26], [-6, -36, -24], [2, -10, -24], [10, 20, -26]]) { x.strokeStyle = 'rgba(168,174,162,.3)'; x.beginPath(); x.moveTo(a, -140); x.quadraticCurveTo((a + b) / 2, -80, b, c); x.stroke(); x.strokeStyle = 'rgba(8,13,15,.3)'; x.beginPath(); x.moveTo(a + 7, -138); x.quadraticCurveTo((a + b) / 2 + 9, -80, b + 9, c); x.stroke(); }
    x.strokeStyle = 'rgba(6,10,12,.75)'; x.lineWidth = 4; for (const a of [-64, -37, -9, 18]) { x.beginPath(); x.moveTo(a, 0); x.quadraticCurveTo(a + 1, -14, a + 3, -30); x.stroke(); } x.fillStyle = 'rgba(48,44,36,.85)'; for (const [a, b, r] of [[-77, -13, 7], [-50, -9, 8], [-23, -8, 8.5], [5, -8, 9.5], [39, -10, 15]]) { x.beginPath(); x.ellipse(a, b, r, r * .72, 0, 0, 7); x.fill(); }
    x.restore(); x.strokeStyle = 'rgba(150,200,212,.4)'; x.lineWidth = 3; x.beginPath(); x.moveTo(-33, -205); x.bezierCurveTo(-46, -176, -36, -150, -48, -112); x.bezierCurveTo(-62, -72, -84, -52, -88, -26); x.stroke(); x.restore();
  }
  adegan('k05b_kaki', (el, t, s) => {                // celah bawah pintu dari lantai: dua kaki kurus datang, satu langkah lalu satu langkah, berhenti; jarinya mencengkeram lantai
    const x = ctx(el), lt = t - s.a, z = 1.02 + .035 * lt, YG = 1190; x.save(); x.translate(600, 1080); x.scale(z, z); x.translate(-600, -1080); x.fillStyle = '#070d10'; x.fillRect(-60, -60, W + 120, H + 120);
    const g0 = x.createLinearGradient(0, 860, 0, YG); g0.addColorStop(0, 'rgb(74,112,122)'); g0.addColorStop(.62, 'rgb(150,200,210)'); g0.addColorStop(.64, 'rgb(96,140,150)'); g0.addColorStop(1, 'rgb(126,176,188)'); x.fillStyle = g0; x.fillRect(-60, 850, W + 120, YG - 850);
    const lk = lt + (s.tiba || 0), tc = s.cengkeram == null ? 2.1 : s.cengkeram, K = [[430, .05, 0], [742, .72, 1]].map(([X, a, c]) => { const u = eio((lk - a) / .5); return [X + 760 * (1 - u), YG - 6 - 74 * Math.sin(Math.PI * u), .1 * Math.sin(Math.PI * u), c]; }); const cr = .06 * eio((lt - tc) / .3) * (1 - eio((lt - tc - .6) / .3));
    x.save(); x.beginPath(); x.rect(-60, 850, W + 120, 420); x.clip(); for (const [X, Y, r, c] of K) { x.save(); x.translate(X, Y); x.scale(1 + cr * .5, 1 - cr); x.translate(-X, -Y); kakiDepan(x, X, Y, 1.16, { rot: r, cermin: c }); x.restore(); } x.restore();
    // daun pintu di atas celah
    x.fillStyle = '#33251a'; x.fillRect(-60, -60, W + 120, 916); x.strokeStyle = 'rgba(0,0,0,.42)'; x.lineWidth = 12; x.strokeRect(120, -80, 960, 760); x.strokeStyle = 'rgba(0,0,0,.14)'; x.lineWidth = 5; for (let i = 0; i < 12; i++) { x.beginPath(); x.moveTo(20 + i * 104, -60); x.quadraticCurveTo(34 + i * 102, 400, 16 + i * 105, 850); x.stroke(); } const gd = x.createLinearGradient(0, 700, 0, 856); gd.addColorStop(0, 'rgba(0,0,0,0)'); gd.addColorStop(1, 'rgba(0,0,0,.62)'); x.fillStyle = gd; x.fillRect(-60, 700, W + 120, 156); x.fillStyle = 'rgba(170,216,226,.5)'; x.fillRect(-60, 852, W + 120, 5);
    // lantai kamar: cahaya masuk dari celah, bayangan dua kaki memanjang ke arah kita
    const gl = x.createLinearGradient(0, YG, 0, H); gl.addColorStop(0, 'rgb(84,122,132)'); gl.addColorStop(.35, 'rgb(28,44,50)'); gl.addColorStop(1, 'rgb(8,13,16)'); x.fillStyle = gl; x.fillRect(-60, YG, W + 120, H - YG + 60); x.strokeStyle = 'rgba(0,0,0,.32)'; x.lineWidth = 5; for (let i = -7; i <= 7; i++) { x.beginPath(); x.moveTo(600 + i * 130, YG); x.lineTo(600 + i * 330, H + 40); x.stroke(); }
    x.save(); x.beginPath(); x.rect(-60, YG - 2, W + 120, H); x.clip(); x.filter = 'blur(7px)'; for (const [X, Y] of K) { const q = (YG - 6 - Y), h = x.createLinearGradient(0, YG, 0, YG + 760); h.addColorStop(0, 'rgba(2,5,7,.95)'); h.addColorStop(1, 'rgba(2,5,7,0)'); x.fillStyle = h; const D = (X - 600) * .55; x.beginPath(); x.moveTo(X - 88, YG + q * .8); x.lineTo(X + 70, YG + q * .8); x.lineTo(X + 96 + D, YG + 760); x.lineTo(X - 120 + D, YG + 760); x.closePath(); x.fill(); } x.restore(); x.restore(); selesaiNoir(x, t, .8, 600, 1050);
  });
  adegan('k05d_lega', (el, t, s) => {                // mengira dia sudah pergi: tangan turun separuh, mata turun, napas lepas (kaki di celah pintu masih ada)
    const x = ctx(el), lt = t - s.a, m = eio((lt - .1) / .8); dekatBayu(x, t, { tutup: 1 - .6 * m, lirik: 4 - 6 * m, mulut: .3 * m * (1 - eio((lt - 1.1) / .4)) }); selesaiNoir(x, t, .82, 640, 900);
  });
  adegan('k05b_diam', (el, t, s) => { const x = ctx(el), lt = t - s.a; lorongIbu(x, t, 1.5 + .05 * lt, { tekuk: .04 + .03 * Math.sin(t * .8) }); selesaiNoir(x, t, .72, 600, 950); });
  adegan('k05b_tekuk', (el, t, s) => { const x = ctx(el), lt = t - s.a, m = eio((lt - .05) / .6); lorongIbu(x, t, 1.71 + .1 * lt, { tekuk: .04 + .03 * Math.sin(t * .8) * (1 - m) + 1.16 * m, mata: cl((lt - .45) / .2) }); selesaiNoir(x, t, .68, 600, 950); });
  adegan('k05b_dinding', (el, t, s) => {             // tangan pucat berkuku panjang merayap di dinding lorong, makin dekat
    const x = ctx(el), lt = t - s.a; N.langit(x, '#27434b', '#0c181c'); N.cahaya(x, 1080, 640, 1000, '165,212,224', .5); x.strokeStyle = 'rgba(0,0,0,.12)'; x.lineWidth = 6; for (let i = 0; i < 9; i++) { x.beginPath(); x.moveTo(0, 180 + i * 210); x.lineTo(W, 130 + i * 226); x.stroke(); }
    const f = lt * 1.5, r = f - Math.floor(f), X = 860 - 120 * (Math.floor(f) + eio(r)), kr = i => .45 * Math.max(0, Math.sin(Math.PI * cl(r * 1.4 - i * .1))); x.save(); x.globalAlpha = .45; x.filter = 'blur(16px)'; x.translate(26, 40); tangan6(x, X, 930, 1.62, 1.12, t, { kl: { terang: '#02060a', gelap: '#02060a', garis: '#02060a' }, kurus: 1, kuku: { p: 92, a: '#02060a', b: '#02060a' }, pj: 1.25, lengan: 1200, tekuk: [kr(0), kr(1), kr(2), kr(3)] }); x.restore();
    tangan6(x, X, 930, 1.62, 1.12, t, { kurus: 1, kuku: KK, pj: 1.25, lengan: 1200, tekuk: [kr(0), kr(1), kr(2), kr(3)] }); selesaiNoir(x, t, .72, 560, 950);
  });
  adegan('k05b_sepi', (el, t, s) => {                // sunyi. DETAIL JANGGAL: mata Ibu yang "tidur" terbuka sebentar, lalu menutup lagi (tidak disebut)
    const x = ctx(el), lt = t - s.a, z = 1.62 + .14 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-400, -1330); kamar5(x, t, { bayu: 'duduk', tutup: 1, ibuMelek: lt > .75 && lt < 1.75 }); x.restore(); selesaiNoir(x, t, .76, 560, 1000);
  });
  adegan('k05b_langkah', (el, t, s) => {             // sosok berjalan mendekat di lorong: mulus, kaki bergantian, badan mengayun
    const x = ctx(el), lt = t - s.a + (s.lompat || 0), p = Math.pow(cl(lt / 3.4), 1.15), f = lt * 5.2, L = Math.sin(f); lorongRumah(x, t, { hangat: .1 }); x.fillStyle = 'rgb(84,126,136)'; x.fillRect(470, 600, 260, 580); N.cahaya(x, 600, 880, 760, '155,208,220', .6);
    const h = 480 + 760 * p, kx = 600 + L * 16 * (h / 700), ky = 1186 + 470 * p - Math.abs(L) * 9 * (h / 700); bayang(x, y => { y.save(); y.translate(kx, ky); y.rotate(L * .03); y.translate(-kx, -ky); ibuPalsu(y, kx, ky, h, t, { tekuk: .82 + .08 * Math.sin(f * .5), mata: 0, langkah: L }); y.restore(); }, .97, { blur: 3 }); selesaiNoir(x, t, .78, 600, 980);
  });
  function mataBesar(x, t, b, z, o = {}) {            // satu mata dari dekat; b = bukaan 0..1.4, iris mengecil saat takut
    N.langit(x, '#1a1512', '#050404'); x.save(); x.translate(600 + Math.sin(t * 27) * 2, 950 + Math.sin(t * 19) * 2); x.scale(z, z); const g = x.createLinearGradient(-500, 0, 500, 0); g.addColorStop(0, 'rgb(40,28,23)'); g.addColorStop(1, 'rgb(136,100,78)'); x.fillStyle = g; x.fillRect(-900, -1300, 1800, 2700); N.cahaya(x, 420, -160, 620, '150,205,220', .28);
    x.fillStyle = 'rgba(18,11,8,.88)'; x.beginPath(); x.moveTo(-330, -200 - 30 * b); x.quadraticCurveTo(-30, -330 - 34 * b, 330, -196 - 20 * b); x.quadraticCurveTo(-20, -270 - 30 * b, -330, -200 - 30 * b); x.fill(); const bh = 118 * b + 2; x.save(); x.filter = 'blur(18px)'; x.fillStyle = 'rgba(24,14,11,.6)'; x.beginPath(); x.ellipse(0, 4, 330, 168, 0, 0, 7); x.fill(); x.restore();
    const L = () => { x.beginPath(); x.moveTo(-270, 24); x.bezierCurveTo(-130, -bh * 1.02, 110, -bh * 1.12, 272, -4); x.bezierCurveTo(130, bh * .78, -110, bh * .86, -270, 24); x.closePath(); }; x.save(); L(); x.clip(); const gm = x.createLinearGradient(0, -bh, 0, bh * .8); gm.addColorStop(0, 'rgb(70,72,70)'); gm.addColorStop(.45, 'rgb(202,206,196)'); gm.addColorStop(1, 'rgb(150,150,142)'); x.fillStyle = gm; x.fillRect(-300, -240, 600, 480);
    x.strokeStyle = 'rgba(140,44,38,.4)'; x.lineWidth = 4; for (const [a, c, d, e] of [[-250, 10, -130, -6], [-230, 40, -140, 26], [250, -4, 140, -22], [236, 26, 130, 16]]) { x.beginPath(); x.moveTo(a, c); x.quadraticCurveTo((a + d) / 2, c - 14, d, e); x.stroke(); } const ir = o.iris || 84; x.fillStyle = '#2a1a11'; x.beginPath(); x.arc(14, -6, ir, 0, 7); x.fill(); const gi = x.createRadialGradient(14, -6, ir * .3, 14, -6, ir); gi.addColorStop(0, 'rgba(120,78,46,.0)'); gi.addColorStop(.7, 'rgba(132,86,52,.55)'); gi.addColorStop(1, 'rgba(10,6,4,.8)'); x.fillStyle = gi; x.beginPath(); x.arc(14, -6, ir, 0, 7); x.fill(); x.fillStyle = '#020202'; x.beginPath(); x.arc(14, -6, ir * (o.pupil || .42), 0, 7); x.fill(); x.fillStyle = 'rgba(240,248,246,.9)'; x.beginPath(); x.ellipse(-14, -36, 16, 20, .4, 0, 7); x.fill(); if (o.isi) o.isi(); x.restore();
    x.strokeStyle = '#080504'; x.lineWidth = 17; x.lineCap = 'round'; x.beginPath(); x.moveTo(-270, 24); x.bezierCurveTo(-130, -bh * 1.02, 110, -bh * 1.12, 272, -4); x.stroke(); x.strokeStyle = 'rgba(10,6,5,.55)'; x.lineWidth = 7; x.beginPath(); x.moveTo(-240, -30 - bh * .5); x.quadraticCurveTo(10, -60 - bh * 1.1, 262, -40 - bh * .4); x.stroke(); x.restore();
  }
  adegan('k05b_mata', (el, t, s) => { const x = ctx(el), lt = t - s.a, m = eo((lt - .25) / .25); mataBesar(x, t, .72 + .5 * m, 1.05 + .06 * lt, { iris: 92 - 22 * m, pupil: .5 - .2 * m }); selesaiNoir(x, t, .82, 620, 950, false); });
  function ibuDekat(x, t, o = {}) {                  // wajah Ibu tidur di bantal dari dekat (dipakai dua kali); bicara = bibir bergerak
    N.langit(x, '#1a343e', '#0f2026'); N.cahaya(x, 900, 420, 900, '150,205,220', .5); x.fillStyle = '#1b2a30'; x.fillRect(0, 1300, W, H - 1300);
    const gp = x.createLinearGradient(0, 1000, 0, 1560); gp.addColorStop(0, '#8b9ea4'); gp.addColorStop(1, '#2c3b41'); x.fillStyle = gp; x.beginPath(); x.moveTo(-60, 1090); x.bezierCurveTo(60, 1000, 520, 1010, 760, 1080); x.bezierCurveTo(880, 1130, 900, 1420, 800, 1490); x.bezierCurveTo(520, 1560, 80, 1560, -60, 1480); x.closePath(); x.fill();
    tidurMiring(x, 1330, 1090, 2.0, t, { putar: .16 + (o.putar || 0), mulut: o.mulut || 0 }); const n = Math.sin(t * 1.5) * 8, sl = () => { x.beginPath(); x.moveTo(640, H + 20); x.bezierCurveTo(600, 1600, 610, 1240, 690, 1085 - n); x.bezierCurveTo(760, 960 - n, 980, 880 - n, 1260, 860 - n); x.lineTo(1260, H + 20); x.closePath(); }; const gs = x.createLinearGradient(640, 0, 1200, 0); gs.addColorStop(0, 'rgb(30,42,52)'); gs.addColorStop(.35, 'rgb(84,108,126)'); gs.addColorStop(1, 'rgb(40,56,68)'); sl(); x.fillStyle = gs; x.fill(); x.save(); sl(); x.clip(); x.lineWidth = 9; for (let i = 0; i < 14; i++) { x.strokeStyle = i % 3 ? 'rgba(0,0,0,.2)' : 'rgba(214,196,150,.2)'; x.beginPath(); x.moveTo(690 + i * 52, 700); x.bezierCurveTo(650 + i * 56, 1200, 640 + i * 60, 1600, 650 + i * 62, H); x.stroke(); } x.restore(); sl(); x.strokeStyle = 'rgba(165,210,222,.4)'; x.lineWidth = 5; x.stroke();
  }
  adegan('k05b_tidur', (el, t, s) => { const x = ctx(el), lt = t - s.a, z = 1.02 + .06 * lt; x.save(); x.translate(480, 1000); x.scale(z, z); x.translate(-480, -1000); ibuDekat(x, t); x.restore(); selesaiNoir(x, t, .78, 520, 1000); });
  const ibuZoom = (x, z, dx, dy, f) => { x.save(); x.translate(480 + dx, 1000 + dy); x.scale(z, z); x.translate(-480, -1000); f(); x.restore(); };
  adegan('k05b_dengar', (el, t, s) => { const x = ctx(el), lt = t - s.a; ibuZoom(x, 1.1 + .05 * lt, 0, 0, () => ibuDekat(x, t, { putar: -.05 * eo((lt - .3) / .5) })); selesaiNoir(x, t, .78, 520, 1000); });
  adegan('k05b_menjawab', (el, t, s) => {            // bibir Ibu baru terbuka tepat di kata "menjawab"
    const x = ctx(el), lt = t - s.a, tb = s.bicara || 2.45, m = cl((lt - tb) / .14) * (1 - cl((lt - tb - (s.lama || 9)) / .15)), u = eio(lt / 3.4); ibuZoom(x, 1.162 + .3 * u, 40 * u, -40 * u, () => ibuDekat(x, t, { putar: -.05, mulut: m * (.2 + .34 * Math.abs(Math.sin((lt - tb) * 7.5))) })); selesaiNoir(x, t, .8, 540, 950);
  });
  function ambang5(x, t, b, o = {}) {                // ambang pintu kamar dari dekat; b = bukaan; di baliknya badan berdaster yang kepalanya melewati kusen
    x.save(); x.translate(600, 1000); x.scale(1.62, 1.62); x.translate(-905, -1010); kamar5(x, t, { bayu: false, ibu: false, buka: b, balik: () => { x.fillStyle = 'rgb(104,150,160)'; x.fillRect(750, 580, 330, 860); N.cahaya(x, 915, 900, 460, '180,222,230', .7); bayang(x, y => ibuPalsu(y, 915 + Math.sin(t * 1.1) * 4, 1446, 1330 + (o.turun || 0), t, { tekuk: .1, mata: 0, rambut: 900 }), .97, { blur: 3 }); } }); x.restore();
  }
  adegan('k05b_buka', (el, t, s) => {                // HANTAMAN 1: pintu terbuka; yang terlihat cuma badan — kepalanya lebih tinggi dari kusen
    const x = ctx(el), lt = t - s.a, m = eo(lt / .38); x.save(); const z = 1.0 + .05 * lt; x.translate(600 + Math.sin(t * 43) * 7 * (1 - cl(lt / .45)), 1000); x.scale(z, z); x.translate(-600, -1000); ambang5(x, t, m); x.restore(); selesaiNoir(x, t, .72, 600, 950);
  });
  adegan('k05b_tunduk', (el, t, s) => {              // HANTAMAN 2: kepala menunduk dari atas kusen, wajah masuk, mulut terbuka memanggil
    const x = ctx(el), lt = t - s.a, m = eo(lt / .75), h = eo((lt - .55) / .35), k = .72 + .2 * m + .52 * h + .07 * Math.max(0, lt - .8), mir = 1.5 - 1.22 * m - .05 * Math.max(0, lt - .8), cy = -120 + 760 * m + 160 * h + 16 * Math.max(0, lt - .8), z0 = 1.175 + .03 * lt; x.save(); x.translate(600, 1000); x.scale(z0, z0); x.translate(-600, -1000); ambang5(x, t, 1); x.restore(); x.fillStyle = `rgba(3,8,10,${.35 * m})`; x.fillRect(0, 0, W, H); x.fillStyle = '#030506'; x.beginPath(); x.moveTo(420, -20); x.lineTo(820, -20); x.quadraticCurveTo(760, cy * .5, 690, cy - 160 * k); x.lineTo(520, cy - 160 * k); x.quadraticCurveTo(470, cy * .5, 420, -20); x.fill();
    wajahHalus(x, 600 + Math.sin(lt * 15) * 5 * h * (1 - cl((lt - 1) / .5)), cy, k, mir, t, { id: h > .25 ? 'tiru' : 'tirudiam', buka: h > .25 ? 1 : 0, leher: 0, mata: { buka: .8 + .5 * h, iris: 11, turun: 5 }, gelap: .42 }); selesaiNoir(x, t, .68, 600, 900, false);
  });
  adegan('k05b_bayangibu', (el, t, s) => {           // bayangan rambut & jari panjang turun di atas wajah Ibu yang tidur
    const x = ctx(el), lt = t - s.a, z = 1.08 + .04 * lt; x.save(); x.translate(480, 1000); x.scale(z, z); x.translate(-480, -1000); ibuDekat(x, t); x.restore(); const m = eo(lt / 1.5); bayang(x, y => { rambutUrai(y, 660, -760 + 420 * m, 460, 1240, t, { n: 17, datar: 1 }); tangan6(y, 250, -260 + 800 * m, 1.5, -.12, t, { kl: { terang: '#000', gelap: '#000', garis: '#000' }, kurus: 1, kuku: { p: 92, a: '#000', b: '#000' }, pj: 1.25, lengan: 1400 }); }, .62, { blur: 10 }); selesaiNoir(x, t, .8, 520, 1000);
  });
  adegan('k05b_untukibu', (el, t, s) => {            // tangan pucat turun dari atas ke wajah Ibu; Bayu di sampingnya tidak bisa bergerak
    const x = ctx(el), lt = t - s.a, m = eio((lt - .15) / 2.2); x.save(); x.translate(600, 1000); x.scale(1.5, 1.5); x.translate(-440, -1290); kamar5(x, t, { bayu: 'duduk', tutup: 1, buka: 1, balik: () => {} }); rambutUrai(x, 560, 620, 330, 330 + 40 * m, t, { n: 15, datar: 1 }); lengan6(x, 250, 560, 236, 1010 + 190 * m, t, .72, { tekuk: [.25 * m, .1, .15, .3 * m] }); x.restore(); selesaiNoir(x, t, .76, 560, 1000);
  });

  // ================= KASUS 06 · POTONG KUKU MALAM HARI (Bandung) — disetujui Bos 21 Des =================
  const KG = { terang: 'rgb(198,146,110)', gelap: 'rgb(84,54,38)', garis: 'rgba(40,22,14,.55)' }, KD = { terang: 'rgb(166,120,92)', gelap: 'rgb(50,34,30)', garis: 'rgba(8,12,16,.6)' }, KP = { terang: 'rgb(184,184,168)', gelap: 'rgb(48,54,56)', garis: 'rgba(6,14,16,.7)' };
  // 24 Des (QC): jari & tangan satu bentuk menyatu (dulu ruas pipa bercincin, terbaca tangan robot). p = titik pangkal..ujung, w = lebar pangkal
  function jari(x, p, w, kl, kuku) {
    const n = p.length - 1, S = [], m = 7, P = i => p[Math.max(0, Math.min(n, i))], sil = kl.terang === kl.gelap;
    for (let i = 0; i < n; i++) for (let j = 0; j < m + (i === n - 1 ? 1 : 0); j++) { const u = j / m, a = P(i - 1), q = P(i), c = P(i + 1), d = P(i + 2), f = z => .5 * (2 * q[z] + (c[z] - a[z]) * u + (2 * a[z] - 5 * q[z] + 4 * c[z] - d[z]) * u * u + (3 * q[z] - a[z] - 3 * c[z] + d[z]) * u * u * u); S.push([f(0), f(1), (i + u) / n]); }
    const M = S.length - 1, nx = [], ny = [], r = [];
    for (let i = 0; i <= M; i++) { const a = S[Math.max(0, i - 1)], c = S[Math.min(M, i + 1)], dx = c[0] - a[0], dy = c[1] - a[1], L = Math.hypot(dx, dy) || 1, u = S[i][2]; nx.push(-dy / L); ny.push(dx / L); let q = .5 * w * (1 - .2 * u - .2 * u * u); for (let j = 1; j < n; j++) q *= 1 + .1 * Math.exp(-Math.pow((u - j / n) / .075, 2)); r.push(q); }
    const T = S[M], at = Math.atan2(-nx[M], ny[M]), rt = r[M];
    const bentuk = () => { x.beginPath(); x.moveTo(S[0][0] + nx[0] * r[0], S[0][1] + ny[0] * r[0]); for (let i = 1; i <= M; i++) x.lineTo(S[i][0] + nx[i] * r[i], S[i][1] + ny[i] * r[i]); x.arc(T[0], T[1], rt, at + Math.PI / 2, at - Math.PI / 2, true); for (let i = M; i >= 0; i--) x.lineTo(S[i][0] - nx[i] * r[i], S[i][1] - ny[i] * r[i]); x.arc(S[0][0], S[0][1], r[0], Math.atan2(-ny[0], -nx[0]), Math.atan2(ny[0], nx[0]), true); x.closePath(); };
    const garis = (off, lw, c, al, i0 = 0, i1 = M) => { x.globalAlpha = al; x.strokeStyle = c; x.lineWidth = lw; x.beginPath(); for (let i = i0; i <= i1; i++) x[i === i0 ? 'moveTo' : 'lineTo'](S[i][0] + nx[i] * r[i] * off, S[i][1] + ny[i] * r[i] * off); x.stroke(); };
    x.save(); x.lineCap = 'round'; x.lineJoin = 'round';
    const cakar = () => { if (!kuku) return; const L = kuku.p, kw = rt * .96, B = kuku.b || '#100c09', A = kuku.a || '#6b5e46'; x.save(); x.translate(T[0], T[1]); x.rotate(at); const g = x.createLinearGradient(-kw, 0, L, 0); g.addColorStop(0, A); g.addColorStop(.45, sil ? B : '#3a3125'); g.addColorStop(1, B); x.fillStyle = g; x.beginPath(); x.moveTo(-kw * .75, -kw * .74); x.bezierCurveTo(L * .3, -kw * 1.02, L * .72, -kw * .5, L, kw * (kuku.l || .7)); x.bezierCurveTo(L * .66, kw * .62, L * .3, kw * .86, -kw * .75, kw * .7); x.quadraticCurveTo(-kw * 1.35, 0, -kw * .75, -kw * .74); x.fill(); if (!sil) { x.strokeStyle = 'rgba(206,200,176,.3)'; x.lineWidth = Math.max(1.2, kw * .13); x.beginPath(); x.moveTo(-kw * .4, -kw * .4); x.quadraticCurveTo(L * .4, -kw * .6, L * .84, kw * .32); x.stroke(); x.strokeStyle = 'rgba(12,8,8,.5)'; x.lineWidth = Math.max(1.4, kw * .16); x.beginPath(); x.moveTo(-kw * .75, -kw * .74); x.quadraticCurveTo(-kw * 1.35, 0, -kw * .75, kw * .7); x.stroke(); } x.restore(); };
    if (sil) { x.fillStyle = kl.terang; bentuk(); x.fill(); cakar(); x.restore(); return; }
    x.strokeStyle = 'rgba(4,8,10,.34)'; x.lineWidth = Math.max(3, w * .16); bentuk(); x.stroke(); x.fillStyle = kl.terang; bentuk(); x.fill(); x.save(); bentuk(); x.clip();
    garis(0, w * 1.5, kl.gelap, .24); garis(-1, w * .74, kl.gelap, .3); garis(-1, w * .46, kl.gelap, .4); garis(-1.02, w * .22, kl.gelap, .5); garis(1.04, w * .2, kl.gelap, .42); garis(.3, w * .36, kl.terang, .22); garis(.34, w * .16, kl.terang, .3);
    x.globalAlpha = 1; const gu = x.createRadialGradient(T[0], T[1], 0, T[0], T[1], w * 1.7); gu.addColorStop(0, kuku ? 'rgba(20,14,14,.62)' : 'rgba(120,50,36,.22)'); gu.addColorStop(1, 'rgba(20,14,14,0)'); x.fillStyle = gu; x.fillRect(T[0] - w * 1.8, T[1] - w * 1.8, w * 3.6, w * 3.6);
    for (let j = 1; j < n; j++) { const c = Math.round(j * m); for (const [q, al, lw] of [[-1, .2, .05], [0, .34, .07], [1, .2, .05]]) { const i = Math.min(M - 1, Math.max(1, c + q)), X = S[i][0], Y = S[i][1], R = r[i]; x.globalAlpha = al; x.strokeStyle = kl.gelap; x.lineWidth = Math.max(1.4, w * lw); x.beginPath(); x.moveTo(X + nx[i] * R * .52, Y + ny[i] * R * .52); x.quadraticCurveTo(X + (S[i + 1][0] - X) * 1.1, Y + (S[i + 1][1] - Y) * 1.1, X - nx[i] * R * .46, Y - ny[i] * R * .46); x.stroke(); } }
    x.restore(); x.globalAlpha = 1;
    if (kuku) cakar(); else { x.save(); x.translate(T[0], T[1]); x.rotate(at); const kw = rt; x.fillStyle = 'rgba(238,212,194,.5)'; x.strokeStyle = 'rgba(40,20,14,.35)'; x.lineWidth = Math.max(1.4, kw * .12); x.beginPath(); x.ellipse(kw * .1, -kw * .06, kw * .74, kw * .54, 0, 0, 7); x.fill(); x.stroke(); x.restore(); }
    x.restore();
  }
  // tangan dilihat dari punggung, menghadap ke bawah (+y); lengan ke atas. (0,0) = pergelangan
  function tangan6(x, px, py, k, rot, t, o = {}) {
    const kl = o.kl || KP, Lg = o.lengan || 700, kk = o.kuku, u = o.buka == null ? 1 : o.buka, pj = o.pj || 1, tk = o.tekuk || [0, 0, 0, 0], sil = kl.terang === kl.gelap, lw = o.kurus ? 27 : 41;
    x.save(); x.translate(px, py); x.rotate(rot); x.scale(k * (o.cermin ? -1 : 1), k); x.lineCap = 'round'; x.lineJoin = 'round';
    const D = [[-44, 104, 100, 70, 58, -.2], [-14, 114, 112, 82, 62, -.04], [18, 111, 106, 76, 60, .1], [47, 98, 86, 58, 48, .27]];
    // ibu jari & jari dulu, punggung tangan menutup pangkalnya
    jari(x, [[-34, 40], [-88 * u - 8, 98], [-106 * u - 12, 104 + 58 * pj]], 34, kl, kk && { ...kk, p: kk.p * .8 });
    D.forEach(([a, b, l1, l2, l3, s], j) => { const an = s * u + (sm(t + j * 1.7, 1.1) * .02), t1 = tk[j], f = 1 - .55 * t1; const q = [a, b], r = [a + Math.sin(an) * l1 * pj, b + Math.cos(an) * l1 * pj * f], v = [r[0] + Math.sin(an * 1.3) * l2 * pj, r[1] + Math.cos(an * 1.3) * l2 * pj * f * (1 - .4 * t1)], w = [v[0] + Math.sin(an * 1.5) * l3 * pj * .8, v[1] + Math.cos(an * 1.5) * l3 * pj * .8 * (1 - .6 * t1)]; jari(x, [q, r, v, w], o.kurus ? 27 : 32, kl, kk); });
    const badan = () => { x.beginPath(); x.moveTo(-lw * 1.45, -Lg); x.bezierCurveTo(-lw * 1.95, -Lg * .62, -lw * 1.3, -Lg * .26, -lw * .98, -34); x.bezierCurveTo(-lw * .98, 0, -60, 24, -63, 92); x.quadraticCurveTo(-64, 112, -58, 112); for (const [a, b] of D) x.quadraticCurveTo(a, b + 30, a + 15, b + 7); x.quadraticCurveTo(68, 98, 64, 78); x.bezierCurveTo(58, 26, lw * .92, 4, lw * .94, -34); x.bezierCurveTo(lw * 1.05, -Lg * .3, lw * 1.5, -Lg * .6, lw * 1.2, -Lg); x.closePath(); };
    x.fillStyle = kl.terang; badan(); x.fill();
    if (!sil) { x.save(); badan(); x.clip(); x.fillStyle = kl.gelap; x.globalAlpha = .24; x.fillRect(-200, -Lg - 10, 400, Lg + 200);
      const sisi = (d, w, al) => { x.globalAlpha = al; x.strokeStyle = kl.gelap; x.lineWidth = w; x.beginPath(); x.moveTo(lw * 1.2 + d, -Lg); x.bezierCurveTo(lw * 1.5 + d, -Lg * .6, lw * 1.05 + d, -Lg * .3, lw * .94 + d, -34); x.bezierCurveTo(lw * .92 + d, 4, 58 + d, 26, 64 + d, 78); x.lineTo(66 + d, 130); x.stroke(); }; sisi(6, 62, .26); sisi(6, 40, .32); sisi(6, 20, .4);
      x.globalAlpha = .34; x.lineWidth = 16; x.beginPath(); x.moveTo(-lw * 1.5, -Lg); x.bezierCurveTo(-lw * 2, -Lg * .62, -lw * 1.36, -Lg * .26, -lw * 1.04, -34); x.bezierCurveTo(-lw * 1.04, 0, -66, 24, -68, 100); x.stroke();
      x.strokeStyle = kl.terang; x.globalAlpha = .2; x.lineWidth = lw * .7; x.beginPath(); x.moveTo(-lw * .3, -Lg); x.quadraticCurveTo(-lw * .7, -Lg * .5, -lw * .3, -20); x.stroke();
      for (const [j, [a, b]] of D.entries()) { x.strokeStyle = kl.terang; x.globalAlpha = o.kurus ? .3 : .16; x.lineWidth = 8; x.beginPath(); x.moveTo(-10 + j * 7, 8); x.quadraticCurveTo(a * .6, b * .5, a, b - 14); x.stroke(); x.strokeStyle = kl.gelap; x.globalAlpha = o.kurus ? .34 : .2; x.lineWidth = 5; x.beginPath(); x.moveTo(-4 + j * 7, 14); x.quadraticCurveTo(a * .6 + 9, b * .5, a + 9, b - 14); x.stroke(); const g = x.createRadialGradient(a - 2, b - 2, 1, a, b, 17); g.addColorStop(0, kl.terang); g.addColorStop(1, 'rgba(0,0,0,0)'); x.globalAlpha = .34; x.fillStyle = g; x.beginPath(); x.arc(a, b, 17, 0, 7); x.fill(); if (j < 3) { x.strokeStyle = kl.gelap; x.globalAlpha = .55; x.lineWidth = 6; const mx = (a + D[j + 1][0]) / 2 + 1; x.beginPath(); x.moveTo(mx, b + 18); x.lineTo(mx - 1, b - 8); x.stroke(); } }
      if (o.kurus) { x.strokeStyle = kl.gelap; x.globalAlpha = .26; x.lineWidth = 5; for (const q of [-8, 9]) { x.beginPath(); x.moveTo(q * 1.4, -Math.min(Lg, 420)); x.quadraticCurveTo(q * 2.2, -Math.min(Lg, 420) * .5, q, 10); x.stroke(); } x.strokeStyle = 'rgb(66,84,96)'; x.globalAlpha = .3; x.lineWidth = 4; x.beginPath(); x.moveTo(-6, -Math.min(Lg, 520)); x.bezierCurveTo(20, -Math.min(Lg, 520) * .7, -22, -Math.min(Lg, 520) * .4, 8, -30); x.quadraticCurveTo(20, 20, 6, 62); x.stroke(); }
      x.restore(); x.globalAlpha = 1; }
    if (o.lenganBaju) { x.fillStyle = o.lenganBaju; x.beginPath(); x.moveTo(-lw * 1.9, -Lg); x.lineTo(-lw * 1.7, -150); x.quadraticCurveTo(0, -120, lw * 1.7, -150); x.lineTo(lw * 1.9, -Lg); x.fill(); x.save(); x.beginPath(); x.moveTo(-lw * 1.9, -Lg); x.lineTo(-lw * 1.7, -150); x.quadraticCurveTo(0, -120, lw * 1.7, -150); x.lineTo(lw * 1.9, -Lg); x.clip(); x.strokeStyle = 'rgba(0,0,0,.24)'; x.lineWidth = 34; x.beginPath(); x.moveTo(lw * 1.8, -Lg); x.lineTo(lw * 1.66, -140); x.stroke(); x.lineWidth = 6; x.beginPath(); x.moveTo(-lw * 1.66, -174); x.quadraticCurveTo(0, -142, lw * 1.66, -174); x.stroke(); x.restore(); }
    x.restore();
  }
  function gelapkan(x, cx, cy, r, a = 1) { const g = x.createRadialGradient(cx, cy, r * .2, cx, cy, r); g.addColorStop(0, `rgba(2,4,5,${a})`); g.addColorStop(1, 'rgba(2,4,5,0)'); x.fillStyle = g; x.fillRect(cx - r, cy - r, r * 2, r * 2); }
  function potongan(x, px, py, k, rot, o = {}) {      // potongan kuku: bulan sabit kecil
    x.save(); x.translate(px, py); if (o.bayang !== 0) { x.fillStyle = 'rgba(0,0,0,.4)'; x.beginPath(); x.ellipse(4 * k, 14 * k, 34 * k, 9 * k, 0, 0, 7); x.fill(); } x.rotate(rot); x.scale(k, k);
    const g = x.createLinearGradient(0, -20, 0, 16); g.addColorStop(0, o.a || 'rgb(244,236,214)'); g.addColorStop(1, o.b || 'rgb(168,158,134)'); x.fillStyle = g; x.beginPath(); x.moveTo(-36, 12); x.bezierCurveTo(-30, -22, 30, -22, 36, 12); x.bezierCurveTo(20, -6, -20, -6, -36, 12); x.fill(); x.strokeStyle = 'rgba(40,30,20,.45)'; x.lineWidth = 2; x.stroke(); x.restore();
  }
  function kukuHitam(x, px, py, k, rot, by = 1) {
    x.save(); x.translate(px, py); x.fillStyle = `rgba(0,0,0,${.45 * by})`; x.beginPath(); x.ellipse(10 * k, 26 * k, 130 * k, 16 * k, rot * .5, 0, 7); x.fill(); x.rotate(rot); x.scale(k, k); const g = x.createLinearGradient(0, -30, 0, 30); g.addColorStop(0, '#5d5a4c'); g.addColorStop(.35, '#211f1b'); g.addColorStop(1, '#050505'); x.fillStyle = g; x.beginPath(); x.moveTo(-126, -4); x.bezierCurveTo(-80, -42, 60, -46, 140, 34); x.bezierCurveTo(60, 6, -50, 6, -112, 26); x.quadraticCurveTo(-134, 14, -126, -4); x.fill(); x.strokeStyle = 'rgba(210,222,210,.5)'; x.lineWidth = 3; x.beginPath(); x.moveTo(-110, -12); x.bezierCurveTo(-70, -36, 50, -38, 118, 18); x.stroke(); x.restore();
  }
  function guntingKuku(x, px, py, k, rot, tekan = 0) { // gunting kuku logam dari samping
    x.save(); x.translate(px, py); x.fillStyle = 'rgba(0,0,0,.35)'; x.beginPath(); x.ellipse(0, 44 * k, 190 * k, 16 * k, rot, 0, 7); x.fill(); x.rotate(rot); x.scale(k, k); const g = x.createLinearGradient(0, -30, 0, 34); g.addColorStop(0, '#dfe7e6'); g.addColorStop(.4, '#7c888a'); g.addColorStop(1, '#2d3639');
    x.fillStyle = g; x.beginPath(); x.moveTo(-190, 14); x.quadraticCurveTo(0, 40, 186, 10); x.lineTo(196, 0); x.lineTo(184, -2); x.quadraticCurveTo(0, 22, -190, 0); x.closePath(); x.fill(); x.beginPath(); x.moveTo(-190, 0); x.quadraticCurveTo(0, -20, 184, -10 + tekan * 6); x.lineTo(196, 0); x.lineTo(184, -24 + tekan * 6); x.quadraticCurveTo(0, -36, -190, -12); x.closePath(); x.fill();
    x.save(); x.translate(130, -26); x.rotate(-.2 + tekan * .13); x.fillStyle = g; x.beginPath(); x.moveTo(16, -8); x.lineTo(-300, -16); x.quadraticCurveTo(-326, -4, -300, 8); x.lineTo(16, 8); x.closePath(); x.fill(); x.strokeStyle = 'rgba(0,0,0,.35)'; x.lineWidth = 3; for (let i = 0; i < 7; i++) { x.beginPath(); x.moveTo(-290 + i * 14, -10); x.lineTo(-290 + i * 14, 4); x.stroke(); } x.restore();
    x.fillStyle = '#394346'; x.fillRect(122, -44, 16, 66); x.fillStyle = '#c8d2d2'; x.beginPath(); x.arc(130, -42, 11, 0, 7); x.fill(); x.restore();
  }
  const KAIN = {};
  function kain6(x, t, o = {}) {                       // seprai dari dekat: lipatan lembut (dibuat sekali di kanvas kecil, lalu diperbesar)
    const h = (o.hangat || 0) > .3, id = (o.seed || 71) + (h ? 'h' : 'd');
    if (!KAIN[id]) { const c = kanvas(150, 255), y = c.getContext('2d'), r = rnd(o.seed || 71); y.scale(.125, .125); const g = y.createLinearGradient(0, 0, 500, H); g.addColorStop(0, h ? '#8d6a49' : '#5f767f'); g.addColorStop(1, h ? '#3a2616' : '#1a2a30'); y.fillStyle = g; y.fillRect(0, 0, W, H); y.filter = 'blur(3px)'; y.lineCap = 'round';
      for (let i = 0; i < 9; i++) { const x0 = -200 + r() * 900, y0 = r() * H, a = -.9 + r() * .7, L = 500 + r() * 900, b = (r() - .5) * 420, w = 40 + r() * 60; for (const [d, q] of [[0, 'rgba(6,10,14,.34)'], [-w * .75, h ? 'rgba(255,220,170,.3)' : 'rgba(196,222,230,.28)']]) { y.strokeStyle = q; y.lineWidth = w; y.beginPath(); y.moveTo(x0, y0 + d); y.quadraticCurveTo(x0 + Math.cos(a) * L * .5 + b * .3, y0 + Math.sin(a) * L * .5 + b + d, x0 + Math.cos(a) * L, y0 + Math.sin(a) * L + d); y.stroke(); } }
      KAIN[id] = c; }
    x.drawImage(KAIN[id], 0, 0, W, H); x.strokeStyle = 'rgba(0,0,0,.045)'; x.lineWidth = 2; for (let i = 0; i < 150; i++) { x.beginPath(); x.moveTo(i * 9 - 60, 0); x.lineTo(i * 9 - 60, H); x.stroke(); }
    N.cahaya(x, o.lx || 840, o.ly || 560, 900, h ? '255,190,110' : '170,214,226', .32);
  }
  function kolong(x, t, o = {}) {                      // dari lantai: tepi kasur di atas, kolong gelap di tengah, lantai ke arah kamera
    const h = o.hangat || 0; N.langit(x, '#1a333b', '#0c181c'); if (h > .01) { x.save(); x.globalAlpha = h; N.langit(x, '#50361f', '#1a1008'); x.restore(); }
    N.cahaya(x, 980, 260, 900, h > .3 ? '255,186,104' : '150,205,218', .45);
    // kolong
    const gk = x.createLinearGradient(0, 720, 0, 1170); gk.addColorStop(0, '#010203'); gk.addColorStop(1, h > .3 ? '#140c06' : '#071115'); x.fillStyle = gk; x.fillRect(0, 700, W, 480);
    x.save(); x.beginPath(); x.rect(0, 720, W, 412); x.clip(); x.translate(600, 985); x.scale(1, .24); N.cahaya(x, 0, 0, 620, '120,165,176', .2); x.restore();
    if (o.dalam) o.dalam();
    // lantai
    const g = x.createLinearGradient(0, 1130, 0, H); g.addColorStop(0, h > .3 ? '#2a1b0f' : '#0c1a1f'); g.addColorStop(.35, h > .3 ? '#51371f' : '#22383f'); g.addColorStop(1, h > .3 ? '#23160b' : '#0a1316'); x.fillStyle = g; x.fillRect(0, 1130, W, H - 1130);
    x.strokeStyle = 'rgba(0,0,0,.36)'; x.lineWidth = 4; for (let i = -9; i <= 9; i++) { x.beginPath(); x.moveTo(600 + i * 110, 1130); x.lineTo(600 + i * 330, H); x.stroke(); } for (const y of [1180, 1262, 1390, 1580, 1840]) { x.beginPath(); x.moveTo(0, y); x.lineTo(W, y); x.stroke(); }
    x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(0, 1130, W, 34);
    if (o.lantai) o.lantai();
    // kasur + seprai menjuntai + kaki ranjang
    const gm = x.createLinearGradient(0, 250, 0, 720); gm.addColorStop(0, h > .3 ? '#b58a5e' : '#7b949c'); gm.addColorStop(.5, h > .3 ? '#7d5a3a' : '#40565e'); gm.addColorStop(1, h > .3 ? '#2f1f12' : '#13232a'); x.fillStyle = gm; x.beginPath(); x.moveTo(-10, 300); x.bezierCurveTo(300, 262, 860, 300, 1210, 270); x.lineTo(1210, 700); for (let i = 12; i >= 0; i--) x.lineTo(i * 100, 716 + Math.sin(i * 1.7) * 16 + sm(t + i, .8) * 3); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(0,0,0,.22)'; x.lineWidth = 16; for (let i = 0; i < 9; i++) { x.beginPath(); x.moveTo(70 + i * 140, 330 + (i % 3) * 30); x.quadraticCurveTo(60 + i * 140 + (i % 2 ? 26 : -20), 520, 74 + i * 140, 712); x.stroke(); }
    x.strokeStyle = `rgba(${h > .3 ? '255,214,160' : '190,222,232'},.3)`; x.lineWidth = 5; x.beginPath(); x.moveTo(-10, 300); x.bezierCurveTo(300, 262, 860, 300, 1210, 270); x.stroke();
    x.fillStyle = h > .3 ? '#2b1a0e' : '#0a1214'; x.fillRect(26, 690, 62, 500); x.fillRect(1120, 690, 62, 500); x.fillStyle = `rgba(${h > .3 ? '255,200,130' : '160,208,220'},.4)`; x.fillRect(84, 700, 4, 490); x.fillRect(1120, 700, 4, 490);
    if (o.depan) o.depan();
  }
  const KK = { p: 92 };                                  // kuku hitam panjang
  function lengan6(x, x0, y0, x1, y1, t, k = 1, o = {}) { const a = Math.atan2(x0 - x1, y1 - y0); tangan6(x, x1, y1, k, a, t, { kurus: 1, kuku: KK, pj: 1.25, lengan: Math.hypot(x1 - x0, y1 - y0) / k, ...o }); }
  adegan('k06_hook', (el, t, s) => {                 // HOOK: dari kolong kasur gelap terulur tangan pucat berkuku hitam panjang ke potongan kuku di lantai
    const x = ctx(el), lt = t - s.a, m = eo(lt / 2.6); kolong(x, t, { dalam: () => { N.cahaya(x, 700, 900, 260, '120,170,180', .16); rambutUrai(x, 700, 740, 330, 440, t, { n: 15 }); N.mata(x, 690, 868, 92, 15, 1, .16); }, lantai: () => { potongan(x, 380, 1600, 1.0, .4); potongan(x, 800, 1660, 1.1, -.5); potongan(x, 610, 1730, 1.1, .1); }, depan: () => { x.save(); x.beginPath(); x.rect(0, 742, W, H); x.clip(); lengan6(x, 900, 900, 590 - 20 * m, 1170 + 110 * m, t, 1.08, { tekuk: [.1, 0, .05, .2] }); gelapkan(x, 910, 890, 210); x.restore(); } });
    N.kabut(x, t, 1180, 420, .22, '', 22, [2]); selesaiNoir(x, t, .55, 600, 1000);
  });
  adegan('k06_hookdekat', (el, t, s) => {            // dekat: jari berkuku hitam mendorong satu potongan kuku ke arah penonton
    const x = ctx(el), lt = t - s.a, m = eo(lt / .7); x.save(); x.translate(600, 1000); x.scale(1.6, 1.6); x.translate(-560, -1240); kolong(x, t, { dalam: () => N.mata(x, 650, 880, 84, 13, 1, .16), lantai: () => { potongan(x, 548, 1560 + 90 * m, 1.1, .1 + .3 * m); }, depan: () => { lengan6(x, 880, 900, 560, 1170 + 90 * m, t, .9, { tekuk: [.3, 0, .3, .4] }); gelapkan(x, 890, 890, 200); } }); x.restore(); selesaiNoir(x, t, .7, 600, 1000);
  });
  function ujungJari(x, cx, cy, k, t) {                // satu ujung jari Sari dari dekat, mengarah ke kanan; kuku dengan tepi putih. (cx, cy) = ujung kuku
    x.save(); x.translate(cx, cy); x.scale(k, k); const g = x.createLinearGradient(0, -110, 0, 120); g.addColorStop(0, 'rgb(208,156,120)'); g.addColorStop(.5, 'rgb(166,116,86)'); g.addColorStop(1, 'rgb(72,46,32)'); x.fillStyle = 'rgba(0,0,0,.3)'; x.beginPath(); x.ellipse(-300, 150, 380, 34, 0, 0, 7); x.fill(); x.fillStyle = g; x.beginPath(); x.moveTo(-1000, -120); x.bezierCurveTo(-700, -112, -560, -122, -430, -112); x.bezierCurveTo(-250, -110, -90, -84, -44, -34); x.quadraticCurveTo(-22, 12, -60, 56); x.bezierCurveTo(-130, 108, -280, 116, -430, 112); x.bezierCurveTo(-560, 124, -720, 118, -1000, 128); x.closePath(); x.fill();
    x.strokeStyle = 'rgba(70,40,26,.35)'; x.lineWidth = 5; x.lineCap = 'round'; for (const q of [-470, -448, -424]) { x.beginPath(); x.moveTo(q, -96); x.quadraticCurveTo(q + 16, -60, q + 4, -22); x.stroke(); }
    const n = x.createLinearGradient(-220, -90, -40, 0); n.addColorStop(0, 'rgb(226,164,142)'); n.addColorStop(.7, 'rgb(246,204,184)'); n.addColorStop(1, 'rgb(236,190,168)'); x.fillStyle = n; x.beginPath(); x.moveTo(-216, -58); x.quadraticCurveTo(-190, -106, -110, -92); x.quadraticCurveTo(-46, -76, -26, -30); x.quadraticCurveTo(-60, -6, -130, -18); x.quadraticCurveTo(-200, -26, -216, -58); x.fill(); x.strokeStyle = 'rgba(110,60,44,.5)'; x.lineWidth = 4; x.stroke();
    x.fillStyle = 'rgb(250,244,226)'; x.beginPath(); x.moveTo(-76, -84); x.quadraticCurveTo(-34, -66, 4, -22); x.quadraticCurveTo(-10, -6, -52, -8); x.quadraticCurveTo(-38, -44, -76, -84); x.fill(); x.fillStyle = 'rgba(255,255,255,.4)'; x.beginPath(); x.ellipse(-140, -74, 46, 9, .16, 0, 7); x.fill(); x.restore();
  }
  function guntingSari(x, t, lt, o = {}) {              // gunting kuku menjepit ujung kuku; menutup, potongan melompat jatuh ke kasur
    const c = (lt + (o.fase || 0)) % 1.25, tk = c < .16 ? eo(c / .16) : 1 - eo((c - .3) / .5), f = cl((c - .1) / .75), X = o.x || 520, Y = o.y || 760; kain6(x, t, { hangat: 1 }); for (const [a, b, r] of o.tumpuk || []) potongan(x, a, b, 1.7, r);
    ujungJari(x, X, Y, o.k || 1.25, t); x.save(); x.translate(X + 372, Y - 6 + 4 * tk); x.scale(-1, 1); guntingKuku(x, 0, 0, 2.0, -.1, tk); x.restore();
    for (const [a, b, p, w] of [[1290, 380, [X + 560, Y - 80 + 16 * tk], 118], [1290, 1130, [X + 590, Y + 84], 112]]) jari(x, [[a, b], [(a + p[0]) / 2 + 60, (b + p[1]) / 2], [p[0] + 20, p[1]]], w, KG);
    if (f > 0 && f < 1) potongan(x, X + 10 + 40 * f, Y + 30 - 260 * f + 900 * f * f, 1.7, .4 + 6 * f, { bayang: 0 });
  }
  adegan('k06_gunting', (el, t, s) => { const x = ctx(el), lt = t - s.a; guntingSari(x, t, lt, { tumpuk: [[420, 1330, .4]] }); selesaiNoir(x, t, .78, 600, 900); });
  adegan('k06_guntingdekat', (el, t, s) => { const x = ctx(el), lt = t - s.a; guntingSari(x, t, lt, { x: 400, y: 620, k: 1.0, fase: .1, tumpuk: [[330, 1080, .4], [560, 1130, -.6], [450, 1200, 1.1], [740, 1090, .2]] }); selesaiNoir(x, t, .78, 600, 900); });
  adegan('k06_buang', (el, t, s) => {                // potongan kuku jatuh dari tepi kasur ke kolong gelap
    const x = ctx(el), lt = t - s.a; kolong(x, t, { hangat: N.kedip(t, 3), lantai: () => { for (const [i, X, r] of [[0, 470, .4], [1, 610, -.6], [2, 540, 1], [3, 700, .2], [4, 420, -.3]]) { const f = cl((lt - .15 - i * .16) / .5), y = 640 + (560 + i * 14) * f * f; if (f > 0) potongan(x, X + 20 * f, y, .85, r + 5 * (1 - f), { bayang: f > .95 ? 1 : 0 }); } }, depan: () => { for (const [i, X, r] of [[0, 470, .4], [1, 610, -.6], [2, 540, 1], [3, 700, .2], [4, 420, -.3]]) { const f = cl((lt - .15 - i * .16) / .5), y = 640 + (560 + i * 14) * f * f; if (f > 0 && y < 780) potongan(x, X + 20 * f, y, .85, r + 5 * (1 - f), { bayang: 0 }); } tangan6(x, 560, 330 - 30 * eo((lt - .9) / .6), 1.2, .04, t, { kl: KG, lenganBaju: '#6d4a3a', tekuk: [.2, .1, .2, .3] }); } }); selesaiNoir(x, t, .8, 600, 1000);
  });
  function sari(x, cx, cy, s, t, o = {}) { profil(x, cx, cy, s, { t, baju: o.hangat ? '#6d4a3a' : '#3d4048', tepi: o.hangat ? '255,196,128' : '165,212,226', ...o }); }
  function kamar6(x, t, o = {}) {                      // kamar kecil: langit-langit terlihat, lampu tidur kiri, jendela kanan, ranjang melintang
    const h = o.hangat || 0; N.langit(x, '#1f3b44', '#0b171b'); if (h > .01) { x.save(); x.globalAlpha = h; N.langit(x, '#5c3f24', '#1c1109'); x.restore(); }
    x.fillStyle = 'rgba(0,0,0,.42)'; x.beginPath(); x.moveTo(-10, -10); x.lineTo(1210, -10); x.lineTo(1010, 400); x.lineTo(190, 400); x.closePath(); x.fill(); x.strokeStyle = 'rgba(160,205,216,.18)'; x.lineWidth = 4; x.beginPath(); x.moveTo(0, 0); x.lineTo(190, 400); x.lineTo(1010, 400); x.lineTo(1200, 0); x.moveTo(190, 400); x.lineTo(190, 1420); x.moveTo(1010, 400); x.lineTo(1010, 1420); x.stroke();
    x.fillStyle = 'rgba(150,202,216,.55)'; x.fillRect(640, 640, 270, 350); x.fillStyle = '#0a1518'; x.fillRect(768, 640, 12, 350); x.fillRect(640, 800, 270, 10); N.cahaya(x, 775, 800, 520, '165,212,224', .45); x.fillStyle = h > .3 ? '#6b4a2e' : '#22383f'; for (const a of [590, 880]) { x.beginPath(); x.moveTo(a, 610); x.lineTo(a + 86, 610); x.quadraticCurveTo(a + 96, 830, a + 74, 1070); x.lineTo(a, 1070); x.closePath(); x.fill(); }
    x.fillStyle = h > .3 ? '#1f140b' : '#0b1518'; x.beginPath(); x.moveTo(190, 1420); x.lineTo(1010, 1420); x.lineTo(1300, H); x.lineTo(-100, H); x.fill();
    if (o.atas) o.atas();
    // meja lampu
    x.fillStyle = '#0c0f10'; x.fillRect(70, 1290, 170, 330); if (h > .02) N.cahaya(x, 155, 1130, 760, '255,180,96', .65 * h); x.fillStyle = h > .05 ? `rgba(255,226,170,${.4 + .55 * h})` : '#2a3a40'; x.beginPath(); x.moveTo(108, 1080); x.lineTo(202, 1080); x.lineTo(240, 1190); x.lineTo(70, 1190); x.fill(); x.fillStyle = '#0c0f10'; x.fillRect(148, 1190, 14, 102);
    // ranjang
    x.fillStyle = '#2a1c13'; x.fillRect(236, 1170, 44, 520); x.fillStyle = '#32454c'; x.fillRect(270, 1450, 850, 130); x.fillStyle = 'rgba(180,215,226,.25)'; x.fillRect(270, 1450, 850, 6); x.fillStyle = '#22170f'; x.fillRect(260, 1570, 880, 50); x.fillRect(1100, 1400, 40, 300); x.fillStyle = 'rgba(0,0,0,.7)'; x.fillRect(280, 1620, 820, 70);
    x.fillStyle = h > .3 ? '#c39f78' : '#90a5ac'; x.beginPath(); x.ellipse(370, 1420, 120, 48, -.06, 0, 7); x.fill();
    const wr = h > .3 ? ['rgb(150,96,70)', 'rgb(52,32,24)'] : ['rgb(98,92,104)', 'rgb(28,32,40)'];
    if (o.sari === 'duduk') { x.save(); x.beginPath(); x.rect(0, 0, W, 1500); x.clip(); sari(x, 510, 1450, .72, t, { hangat: h > .3, rot: o.rot, tidur: o.tidur, lirik: o.lirik }); x.restore(); selimut5(x, 400, 1090, 1490, 104, t, wr, 1); }
    else if (o.sari === 'tidur') { tidurMiring(x, 640, 1400, .56, t, {}); selimut5(x, 470, 1090, 1490, 140, t, wr, 1); }
    if (o.depan) o.depan();
  }
  adegan('k06_lampu', (el, t, s) => { const x = ctx(el), lt = t - s.a, h = 1 - eo((lt - .45) / .3); kamar6(x, t, { hangat: h, sari: 'tidur' }); selesaiNoir(x, t, .74, 600, 1150); });
  function dekatBantal(x, t, o = {}) {                 // wajah Sari tidur menyamping di bantal, dari dekat
    N.langit(x, '#24424c', '#0f2026'); N.cahaya(x, 860, 380, 900, '160,210,224', .5); x.fillStyle = '#1b2a30'; x.fillRect(0, 1330, W, H - 1330);
    const g = x.createLinearGradient(0, 1000, 0, 1600); g.addColorStop(0, '#a9bcc2'); g.addColorStop(1, '#35464c'); x.fillStyle = g; x.beginPath(); x.moveTo(-60, 1110); x.bezierCurveTo(80, 1010, 640, 1020, 900, 1080); x.bezierCurveTo(1060, 1130, 1090, 1450, 960, 1540); x.bezierCurveTo(600, 1620, 80, 1620, -60, 1540); x.closePath(); x.fill(); x.strokeStyle = 'rgba(0,0,0,.18)'; x.lineWidth = 14; for (const [a, b] of [[140, 1230], [300, 1330], [520, 1420]]) { x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + 160, b - 30, a + 330, b + 26); x.stroke(); }
    tidurMiring(x, 1330, 1090, 1.8, t, { putar: .16 }); const n = Math.sin(t * 1.5) * 8, sl = () => { x.beginPath(); x.moveTo(700, H + 20); x.bezierCurveTo(660, 1600, 680, 1260, 760, 1090 - n); x.bezierCurveTo(830, 960 - n, 1000, 880 - n, 1260, 860 - n); x.lineTo(1260, H + 20); x.closePath(); }; const gs = x.createLinearGradient(680, 0, 1200, 0); gs.addColorStop(0, 'rgb(34,32,42)'); gs.addColorStop(.35, 'rgb(104,96,112)'); gs.addColorStop(1, 'rgb(48,46,58)'); sl(); x.fillStyle = gs; x.fill(); x.save(); sl(); x.clip(); x.lineWidth = 9; for (let i = 0; i < 12; i++) { x.strokeStyle = 'rgba(0,0,0,.2)'; x.beginPath(); x.moveTo(760 + i * 52, 700); x.bezierCurveTo(720 + i * 56, 1200, 710 + i * 60, 1600, 720 + i * 62, H); x.stroke(); } x.restore(); sl(); x.strokeStyle = 'rgba(165,210,222,.4)'; x.lineWidth = 5; x.stroke(); if (o.kuku) o.kuku();
  }
  adegan('k06_bantal', (el, t, s) => {               // sepotong kuku jatuh di bantal di samping wajahnya
    const x = ctx(el), lt = t - s.a; const w = s.b ? s.b - s.a : 3, f = cl((lt - .75) / .32); dekatBantal(x, t, { kuku: () => { if (f > 0) potongan(x, 330, 560 + 640 * f * f - 26 * Math.sin(Math.PI * cl((lt - 1.07) / .22)), 1.5, 4 * (1 - f) + .3, { bayang: f > .98 ? 1 : 0 }); } }); selesaiNoir(x, t, .8, 480, 1000);
  });
  adegan('k06_satu', (el, t, s) => { const x = ctx(el), lt = t - s.a; kain6(x, t, { seed: 33 }); potongan(x, 600, 950, 5.4 + .3 * lt, .12); selesaiNoir(x, t, .84, 600, 950); });
  adegan('k06_beku', (el, t, s) => { const x = ctx(el), lt = t - s.a; N.langit(x, '#22404a', '#091418'); N.cahaya(x, 1060, 800, 900, '160,210,224', .5); sari(x, 420, 1790, 2.2, t, { lirik: 4 * eo((lt - .2) / .3) }); selesaiNoir(x, t, .82, 640, 900); });
  adegan('k06_buanglagi', (el, t, s) => {            // Sari (tangan dari atas kasur) melempar potongan itu lagi ke kolong, cahaya dingin
    const x = ctx(el), lt = t - s.a, f = cl((lt - .1) / .55), z = 1.12 + .05 * lt, Y = 620 + 640 * f * f; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-600, -960); kolong(x, t, { lantai: () => { if (Y >= 760) potongan(x, 590 + 60 * f, Y, 1.4, 5 * (1 - f) + .2, { bayang: f > .98 ? 1 : 0 }); }, depan: () => { if (Y < 760) potongan(x, 590 + 60 * f, Y, 1.4, 5 * (1 - f) + .2, { bayang: 0 }); tangan6(x, 570, 330 - 60 * eo((lt - .5) / .8), 1.25, .04 - .1 * eo((lt - .5) / .8), t, { kl: KD, lenganBaju: '#3d4048', tekuk: [.2, .1, .2, .3] }); } }); x.restore(); selesaiNoir(x, t, .76, 600, 950);
  });
  adegan('k06_tiga', (el, t, s) => { const x = ctx(el), lt = t - s.a, f = cl((lt - 1.15) / .28); kain6(x, t, { seed: 33 }); potongan(x, 320, 890, 2.9, -.15); potongan(x, 590, 985, 2.9, .1); if (f > 0) potongan(x, 850, 300 + 590 * f * f, 2.9, .3 + 3 * (1 - f), { bayang: f > .98 ? 1 : 0 }); selesaiNoir(x, t, .84, 600, 950); });
  adegan('k06_jajar', (el, t, s) => {                // tangan Sari di seprai; di sampingnya potongan kuku berjajar rapi
    const x = ctx(el), lt = t - s.a; x.save(); const z = 1.02 + .03 * lt; x.translate(600, 1000); x.scale(z, z); x.translate(-600, -1000); kain6(x, t, { seed: 52 }); tangan6(x, 250, 470, 1.62, .1, t, { kl: KD, lenganBaju: '#3d4048', tekuk: [.1, .05, .1, .15] }); for (let i = 0; i < 4; i++) potongan(x, 540 + i * 112, 860 + 4 * Math.sin(i * 2), 1.5, .03 * Math.sin(i * 3)); potongan(x, 996, 975, 1.5, .75); x.restore(); selesaiNoir(x, t, .84, 640, 950);
  });
  adegan('k06_janggal', (el, t, s) => {              // DETAIL JANGGAL: rambut hitam sangat panjang menjuntai dari langit-langit di atas kasur (tidak disebut)
    const x = ctx(el), lt = t - s.a; kamar6(x, t, { sari: 'duduk', rot: .1, tidur: true, atas: () => { rambutUrai(x, 560, -60, 230, 860 + 40 * eo(lt / 2), t, { n: 15, datar: 1 }); } }); selesaiNoir(x, t, .66, 600, 1000);
  });
  function baris10(x, t, n = 10, dx = 0) { for (let i = 0; i < n; i++) potongan(x, 330 + (i % 5) * 140 + dx, 830 + (i / 5 | 0) * 190, 1.75, .05 * Math.sin(i * 5)); }
  adegan('k06_sepuluh', (el, t, s) => { const x = ctx(el), lt = t - s.a, z = 1.18 - .05 * lt; kain6(x, t, { seed: 52 }); x.save(); x.translate(600, 940); x.scale(z, z); x.translate(-600, -940); baris10(x, t); x.restore(); selesaiNoir(x, t, .84, 600, 950); });
  adegan('k06_hitam', (el, t, s) => {                // kuku kesebelas: panjang & hitam, jatuh di bawah barisan
    const x = ctx(el), lt = t - s.a, f = cl(lt / .3); kain6(x, t, { seed: 52 }); x.save(); x.translate(0, -230); baris10(x, t); x.restore(); kukuHitam(x, 600, 200 + 830 * f * f, 2.2 + .12 * eo(lt / 3), .1 + 2.4 * (1 - f), cl((f - .9) / .1)); selesaiNoir(x, t, .84, 600, 980);
  });
  adegan('k06_hitamdekat', (el, t, s) => { const x = ctx(el), lt = t - s.a; kain6(x, t, { seed: 52 }); kukuHitam(x, 600, 940, 3.9 + .2 * lt, .12); potongan(x, 330, 620, 2.6, .1); potongan(x, 620, 600, 2.6, -.1); selesaiNoir(x, t, .84, 600, 950); });
  adegan('k06_bukan', (el, t, s) => { const x = ctx(el), lt = t - s.a; x.save(); x.translate(600, 900); x.scale(1.3, 1.3); x.translate(-600, -790); N.langit(x, '#22404a', '#091418'); N.cahaya(x, 1060, 800, 900, '160,210,224', .5); sari(x, 420, 1790, 2.2, t, { lirik: -3 }); x.restore(); selesaiNoir(x, t, .84, 640, 900); });
  adegan('k06_intip', (el, t, s) => {                // sudut pandang Sari turun dari atas kasur ke celah kolong; tangannya mencengkeram tepi kasur
    const x = ctx(el), lt = t - s.a, m = eo((lt + .12) / 2.9), z = 1.3 + .25 * m; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-600 + 30 * Math.sin(m * 3), -(430 + 420 * m)); kolong(x, t, { depan: () => { tangan6(x, 440, 330, 1.3, .06, t, { kl: KD, lenganBaju: '#3d4048', lengan: 900, tekuk: [.35, .3, .35, .4] }); } }); x.restore(); selesaiNoir(x, t, .8, 600, 900);
  });
  adegan('k06_kosong', (el, t, s) => { const x = ctx(el), lt = t - s.a; x.save(); const z = 1.2 + .06 * lt; x.translate(600, 1000); x.scale(z, z); x.translate(-600, -960); kolong(x, t, { dalam: () => { x.save(); x.translate(180 + 300 * lt, 965); x.scale(1, .62); N.cahaya(x, 0, 0, 470, '170,216,226', .72); x.restore(); }, lantai: () => { x.save(); x.translate(180 + 300 * lt, 1150); x.scale(1, .3); N.cahaya(x, 0, 0, 520, '170,216,226', .5); x.restore(); } }); x.restore(); N.debu(x, t, .5, '200,225,215', 10); selesaiNoir(x, t, .8, 600, 950); });
  adegan('k06_wajah', (el, t, s) => {                // HANTAMAN: wajah pucat terbalik jatuh dari atas, rambut menjuntai ke bawah
    const x = ctx(el), lt = t - s.a, m = eo(lt / .22), k = .86 + .42 * eo(lt / .7), gt = Math.sin(t * 37) * 5 * (1 - cl(lt / .8)), cy = -200 + 900 * m; N.langit(x, '#22404a', '#091418'); N.cahaya(x, 600, 800, 900, '160,210,224', .5);
    x.fillStyle = '#030506'; x.beginPath(); x.moveTo(600 - 210 * k + gt, -20); x.quadraticCurveTo(600 - 90 * k, cy - 420 * k, 600 - 90 * k + gt, cy - 230 * k); x.lineTo(600 + 90 * k + gt, cy - 230 * k); x.quadraticCurveTo(600 + 90 * k, cy - 420 * k, 600 + 230 * k + gt, -20); x.fill();
    rambutUrai(x, 600 + gt, cy + 20 * k, 430 * k, 1180, t, { n: 21, datar: 1 }); wajahDekat(x, 600 + gt, cy, k, Math.PI + .16 - .3 * (1 - eo(lt / .5)), t, { buka: eo(lt / .55) });
    for (const [f, w, L] of [[-.98, 46, 760], [-.78, 26, 620], [.8, 30, 640], [1, 48, 780]]) { const q = 600 + gt + f * 200 * k, y0 = cy - 60 * k; x.fillStyle = '#030506'; x.beginPath(); x.moveTo(q * .8 + 120, y0 - 120 * k); x.bezierCurveTo(q - w * 1.3, y0, q - w * .6, cy + 420, q + sm(t + f, 1) * 14, cy + L); x.bezierCurveTo(q + w * .6, cy + 420, q + w * 1.3, y0, q * .8 + 120, y0 - 120 * k); x.fill(); } selesaiNoir(x, t, .68, 600, 900, false);
  });
  function diLangit(x, t, m = 1, o = {}) {             // siluet turun terbalik dari gelap langit-langit tepat di atas Sari: bahu, kepala, dua lengan terlalu panjang
    const b = sm(t, 1.2) * 5, y = -150 * (1 - m); x.save(); x.translate(0, y); x.fillStyle = '#020405'; x.beginPath(); x.moveTo(300, 150); x.bezierCurveTo(420, 260, 400, 420, 430, 520); x.quadraticCurveTo(500, 585, 545, 590); x.lineTo(600, 590); x.quadraticCurveTo(660, 580, 716, 516); x.bezierCurveTo(740, 420, 720, 260, 860, 150); x.closePath(); x.fill();
    x.strokeStyle = '#020405'; x.lineCap = 'round'; x.lineJoin = 'round'; for (const [q, sx, ex, hx] of [[-1, 440, 380, 416], [1, 706, 786, 738]]) { x.lineWidth = 36; x.beginPath(); x.moveTo(sx, 500); x.quadraticCurveTo(ex, 600, ex + q * 6, 740 + b); x.stroke(); x.lineWidth = 26; x.beginPath(); x.moveTo(ex + q * 6, 740 + b); x.quadraticCurveTo(ex + q * 6, 860, hx, 960 + b * 2); x.stroke(); x.lineWidth = 11; for (let j = 0; j < 4; j++) { const f = j - 1.5; x.beginPath(); x.moveTo(hx, 960 + b * 2); x.lineTo(hx + f * 20, 1010 + b * 2); x.lineTo(hx + f * 24 - q * 10, 1086 + b * 2 - Math.abs(f) * 12); x.stroke(); } }
    const gg = x.createLinearGradient(0, 330, 0, 640); gg.addColorStop(0, '#020405'); gg.addColorStop(.76, 'rgba(2,4,5,.95)'); gg.addColorStop(1, 'rgba(2,4,5,0)'); x.fillStyle = gg; x.fillRect(-100, -300, W + 200, 940); x.fillStyle = '#020405'; x.lineWidth = 40; x.beginPath(); x.moveTo(572, 570); x.lineTo(566, 680); x.stroke(); x.beginPath(); x.ellipse(566, 730, 80, 98, .14, 0, 7); x.fill(); x.restore(); rambutUrai(x, 566, 745 + y, 190, 330, t, { n: 15 }); if (o.mata && o.wajah) { x.save(); x.translate(566, 742 + y); x.rotate(Math.PI + .14); x.scale(.235, .235); x.globalAlpha = o.mata; x.drawImage(lukisWajah('langit', { senyum: .35 }), -500, -600); for (const q of [-1, 1]) mataHalus(x, q, t, { buka: 1.25, iris: 13, turun: -6 }); const g = x.createLinearGradient(-40, 0, 214, 0); g.addColorStop(0, 'rgba(2,5,7,.1)'); g.addColorStop(1, 'rgba(2,5,7,.75)'); x.fillStyle = g; x.beginPath(); x.ellipse(0, 0, 214, 400, 0, 0, 7); x.fill(); x.restore(); } else if (o.mata) N.mata(x, 566, 742 + y, 44, 8, o.mata, .14);
  }
  adegan('k06_langit', (el, t, s) => { const x = ctx(el), lt = t - s.a; kamar6(x, t, { sari: 'duduk', atas: () => { N.cahaya(x, 560, 760, 560, '165,212,224', .6); diLangit(x, t, eo(lt / 1.4), { mata: eo((lt - .3) / .3), wajah: 1 }); } }); selesaiNoir(x, t, .55, 600, 900); });
  adegan('k06_gantian', (el, t, s) => {              // tangan pucat turun dari atas, berhenti terbuka di depan wajah Sari
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.6); N.langit(x, '#2a4a54', '#0a171b'); N.cahaya(x, 860, 760, 800, '165,212,224', .55); sari(x, 270, 1830, 1.75, t, { lirik: 4 }); rambutUrai(x, 880, -60, 560, 470, t, { n: 17, datar: 1 }); lengan6(x, 1010, -60, 860, 330 + 260 * m, t, 1.18, { tekuk: [.05, 0, .05, .1] }); selesaiNoir(x, t, .72, 640, 950);
  });
  adegan('k06_tunjuk', (el, t, s) => {               // ujung kuku hitam mendorong gunting kuku ke arah kita
    const x = ctx(el), lt = t - s.a, m = eo((lt + .05) / 1); kain6(x, t, { seed: 60 }); guntingKuku(x, 600, 1060 + 70 * m, 2.1, -.12 - .1 * m); lengan6(x, 860, -40, 720, 250 + 90 * m, t, 1.55, { tekuk: [.7, 0, .6, .7] }); selesaiNoir(x, t, .82, 620, 950);
  });
  adegan('k06_dilema', (el, t, s) => {               // tangan berkuku panjang terbuka menunggu; gunting kuku di bawahnya, tangan Sari mendekat gemetar
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.6), g = Math.sin(t * 23) * 2; kain6(x, t, { seed: 60 }); guntingKuku(x, 560, 1370, 1.7, -.1); lengan6(x, 640, -60, 600, 330, t, 1.5, { tekuk: [0, 0, 0, 0] }); tangan6(x, 190 + 60 * m + g, 1800 - 130 * m, 1.35, 3.6, t, { kl: KD, lenganBaju: '#3d4048', tekuk: [.2, .1, .2, .3] }); selesaiNoir(x, t, .82, 620, 1000);
  });
  adegan('k06_pintu', (el, t, s) => {                // pintu kamar di ujung; rambut hitam menjuntai di antara kita dan pintu
    const x = ctx(el), lt = t - s.a; x.save(); const z = 1.15 + .05 * lt; x.translate(600, 1000); x.scale(z, z); x.translate(-600, -960); lorongRumah(x, t, { hangat: .16 }); N.cahaya(x, 600, 900, 760, '165,212,224', .8); x.restore(); rambutUrai(x, 860, -80, 420, 860 + 80 * eo(lt / 1.4), t, { n: 15, datar: 1 }); selesaiNoir(x, t, .74, 560, 950);
  });

  // ----- KASUS 06, audit visual 24 Des: pembuka = tangan pucat menaruh potongan kuku di bantal; kuku menyusun diri; wajah terbalik baru -----
  function dekatBantal6(x, t, o = {}) {              // seperti dekatBantal, mata Sari bisa terbuka
    N.langit(x, '#24424c', '#0f2026'); N.cahaya(x, 860, 380, 900, '160,210,224', .5); x.fillStyle = '#1b2a30'; x.fillRect(0, 1330, W, H - 1330);
    const g = x.createLinearGradient(0, 1000, 0, 1600); g.addColorStop(0, '#a9bcc2'); g.addColorStop(1, '#35464c'); x.fillStyle = g; x.beginPath(); x.moveTo(-60, 1110); x.bezierCurveTo(80, 1010, 640, 1020, 900, 1080); x.bezierCurveTo(1060, 1130, 1090, 1450, 960, 1540); x.bezierCurveTo(600, 1620, 80, 1620, -60, 1540); x.closePath(); x.fill(); x.strokeStyle = 'rgba(0,0,0,.18)'; x.lineWidth = 14; for (const [a, b] of [[140, 1230], [300, 1330], [520, 1420]]) { x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo(a + 160, b - 30, a + 330, b + 26); x.stroke(); }
    tidurMiring(x, 1330, 1090, 1.8, t, { putar: .16, melek: o.melek }); const n = Math.sin(t * 1.5) * 8, sl = () => { x.beginPath(); x.moveTo(700, H + 20); x.bezierCurveTo(660, 1600, 680, 1260, 760, 1090 - n); x.bezierCurveTo(830, 960 - n, 1000, 880 - n, 1260, 860 - n); x.lineTo(1260, H + 20); x.closePath(); }; const gs = x.createLinearGradient(680, 0, 1200, 0); gs.addColorStop(0, 'rgb(34,32,42)'); gs.addColorStop(.35, 'rgb(104,96,112)'); gs.addColorStop(1, 'rgb(48,46,58)'); sl(); x.fillStyle = gs; x.fill(); x.save(); sl(); x.clip(); x.lineWidth = 9; for (let i = 0; i < 12; i++) { x.strokeStyle = 'rgba(0,0,0,.2)'; x.beginPath(); x.moveTo(760 + i * 52, 700); x.bezierCurveTo(720 + i * 56, 1200, 710 + i * 60, 1600, 720 + i * 62, H); x.stroke(); } x.restore(); sl(); x.strokeStyle = 'rgba(165,210,222,.4)'; x.lineWidth = 5; x.stroke(); if (o.kuku) o.kuku();
  }
  function taruhKuku(x, t, lt, o = {}) {              // tangan pucat dari atas menaruh potongan kuku di bantal, lalu naik lagi
    const lp = o.lepas == null ? 1.45 : o.lepas, f = cl((lt - lp) / .24), nk = eio((lt - lp - .3) / .85), z = 1.3 + .05 * lt, hx = 262 - 640 * nk, hy = 818 + 26 * eo(lt / lp) + 50 * nk; x.save(); x.translate(470, 1000 + (o.dy || 0)); x.scale(z, z); x.translate(-430, -1010);
    dekatBantal6(x, t, { melek: o.melek && lt > o.melek, kuku: () => {
      if (nk < .95) { x.save(); x.globalAlpha = .4 * (1 - nk); x.filter = 'blur(12px)'; x.fillStyle = '#02080b'; x.beginPath(); x.ellipse(320, 1196, 150, 30, 0, 0, 7); x.fill(); x.restore(); }
      if (o.besar) return; const Y = f < 1 ? hy + 268 + (1186 - hy - 268) * f * f : 1186 - 16 * Math.sin(Math.PI * cl((lt - lp - .24) / .16)); potongan(x, f > 0 ? 322 : hx + 62, f > 0 ? Y : hy + 268, 2.2, f > 0 ? .3 + 2 * (1 - f) : .9, { bayang: f >= 1 ? 1 : 0, a: 'rgb(252,240,206)', b: 'rgb(176,150,104)' }); } });
    if (o.besar) potongan(x, 398, 1128, 3.5, -.42, { bayang: 0, a: 'rgb(255,244,212)', b: 'rgb(196,166,116)' }); lengan6(x, -250 - 640 * nk, 40 + 50 * nk, hx, hy, t, 1.12, { tekuk: o.besar ? [.42, .34, .3, .2] : [.55 - .4 * f, .5 - .4 * f, .3, .2] }); x.restore();
  }
  adegan('k06b_hook', (el, t, s) => { const x = ctx(el), lt = t - s.a; taruhKuku(x, t, lt, { lepas: 1.36, melek: 2.8 }); selesaiNoir(x, t, .7, 500, 1000); });
  adegan('k06b_sampul', (el, t, s) => { const x = ctx(el); taruhKuku(x, t, .9, { lepas: 9, besar: 1, dy: -215 }); selesaiNoir(x, t, .7, 500, 1000); });   // khusus sampul: potongan kuku besar di depan rambut hitam
  adegan('k06b_tutupan', (el, t, s) => { const x = ctx(el), lt = t - s.a; taruhKuku(x, t, lt, { lepas: 9 }); selesaiNoir(x, t, .7, 500, 1000); });
  adegan('k06b_susun', (el, t, s) => {               // kuku terakhir bergeser sendiri sampai lurus; yang terlihat cuma BAYANGAN jari panjang
    const x = ctx(el), lt = t - s.a, m = eio((lt - .45) / .9), z = 1.05 + .06 * lt; x.save(); x.translate(600, 960); x.scale(z, z); x.translate(-600, -960); kain6(x, t, { seed: 52 }); for (let i = 0; i < 4; i++) potongan(x, 205 + i * 172, 900 + 5 * Math.sin(i * 2), 2.5, .03 * Math.sin(i * 3)); potongan(x, 893 + 60 * (1 - m), 900 + 190 * (1 - m), 2.5, .75 * (1 - m)); bayang(x, y => { tangan6(y, 1120 + 50 * (1 - m), 550 + 200 * (1 - m), 1.5, .62, t, { kl: { terang: '#000', gelap: '#000', garis: '#000' }, kurus: 1, kuku: { p: 92, a: '#000', b: '#000' }, pj: 1.25, lengan: 1400, tekuk: [.4, 0, .5, .6] }); }, .58, { blur: 9 }); x.restore(); selesaiNoir(x, t, .82, 640, 950);
  });
  adegan('k06b_wajah', (el, t, s) => {               // HANTAMAN: wajah terbalik jatuh dari langit-langit, mata terbuka lebar, lalu senyumnya melebar
    const x = ctx(el), lt = t - s.a, m = eo(lt / .24), k = .92 + .4 * eo(lt / .7) + .04 * lt, gt = Math.sin(t * 22) * 6 * (1 - cl(lt / .8)), cy = -260 + 960 * m, mir = Math.PI + .2 - .34 * (1 - eo(lt / .5)) - .1 * eio((lt - .75) / .5); N.langit(x, '#22404a', '#091418'); N.cahaya(x, 480, 800, 900, '160,210,224', .5);
    wajahHalus(x, 600 + gt, cy, k, mir, t, { id: 'langit', leher: 0, leherKulit: { p: 1000 }, senyum: .35, senyum2: eio((lt - .7) / .45), balik: 1, mata: { buka: .8 + .5 * eo((lt - .12) / .3), iris: 12, turun: -6, lirik: -12 * eio((lt - .62) / .18) + 12 * eio((lt - 1.15) / .15) }, gelap: .4, helai: [] }); selesaiNoir(x, t, .68, 560, 900, false);
  });
  adegan('k06b_hitung', (el, t, s) => {              // Sari menghitung: mata terbuka menunduk ke jarinya yang dilipat satu-satu. DETAIL JANGGAL: rambut sangat panjang turun dari langit-langit di belakangnya
    const x = ctx(el), lt = t - s.a, n = lt * 3.1, lip = i => .82 * eio((n - i) / .7); N.langit(x, '#27464f', '#0a171b'); N.cahaya(x, 900, 620, 860, '165,212,224', .5); x.fillStyle = 'rgba(150,202,216,.4)'; x.fillRect(760, 420, 300, 420); x.fillStyle = '#0d1c21'; x.fillRect(902, 420, 14, 420); x.fillRect(760, 620, 300, 12);
    x.save(); x.globalAlpha = .82; rambutUrai(x, 1010, -300 + 330 * eio(lt / 2.4), 190, 620, t, { n: 11, datar: 1 }); x.restore(); sari(x, 330, 1820, 1.7, t, { lirik: 3, turunMata: 4, rot: .13 }); tangan6(x, 860, 1500, 1.18, Math.PI - .16, t, { kl: KD, lenganBaju: '#3d4048', lengan: 700, buka: .8, tekuk: [lip(0), lip(1), lip(2), lip(3)] }); selesaiNoir(x, t, .74, 620, 950);
  });
  adegan('k06b_langit', (el, t, s) => {              // yang punya kuku: menggantung terbalik di langit-langit tepat di atas Sari, dua tangan berkuku panjang turun di kiri-kanan kepalanya
    const x = ctx(el), lt = t - s.a, m = eo((lt + .2) / 1.5), K2 = { terang: 'rgb(140,142,130)', gelap: 'rgb(22,28,30)', garis: '#000' }; kamar6(x, t, { sari: 'duduk', lirik: -2, atas: () => { N.cahaya(x, 540, 760, 620, '165,212,224', .7);
      x.fillStyle = '#020405'; x.beginPath(); x.moveTo(180, -20); x.bezierCurveTo(330, 180, 330, 330, 400, 440); x.quadraticCurveTo(470, 520, 520, 520); x.lineTo(604, 520); x.quadraticCurveTo(660, 516, 726, 440); x.bezierCurveTo(790, 330, 800, 180, 960, -20); x.closePath(); x.fill();
      x.strokeStyle = '#04080a'; x.lineCap = 'round'; for (const [ax, bx] of [[410, 262], [716, 868]]) { x.lineWidth = 44; x.beginPath(); x.moveTo(ax, 430); x.quadraticCurveTo((ax + bx) / 2, 450, bx, 560); x.stroke(); }
      } , depan: () => { const y = 700 + 150 * m, b = sm(t, 1.2) * 6; lengan6(x, 262, 556, 300 + b, y, t, .62, { kl: K2, tekuk: [.15, .05, .1, .2] }); lengan6(x, 868, 556, 806 - b, y + 24, t, .62, { kl: K2, cermin: 1, tekuk: [.1, .15, .05, .2] }); x.fillStyle = '#020405'; for (const [bx, q] of [[262, 1], [868, -1]]) { x.beginPath(); x.moveTo(bx - 27, 530); x.lineTo(bx + 27, 530); x.lineTo(bx + 25 + 5 * q, 640); x.lineTo(bx + 12 + 5 * q, 612); x.lineTo(bx + 2 + 5 * q, 652); x.lineTo(bx - 10 + 5 * q, 618); x.lineTo(bx - 22 + 5 * q, 644); x.closePath(); x.fill(); } wajahHalus(x, 560, 650 + 20 * m, .3, Math.PI + .1 + .05 * Math.sin(t * .9), t, { id: 'langit', leher: 0, leherKulit: { p: 420 }, senyum: .35, balik: 1, panjang: 900, mata: { buka: 1.3, iris: 13, turun: -8 }, gelap: .34, helai: [] }); } }); selesaiNoir(x, t, .6, 560, 850);
  });

  // ================= KASUS 07 · CERMIN DITUTUP KAIN (Medan) — disetujui Bos 21 Des =================
  const BJ7 = ['#a9b4b2', '#38464a'], CM = { x: 330, y: 560, w: 540, h: 900 };   // baju Tia; lubang kaca cermin
  function rambut7(x, cx, cy, w, h, t) {              // rambut sebahu: kubah halus + ujung helai meruncing tak rata
    x.fillStyle = '#04070a'; x.beginPath(); x.moveTo(cx, cy - h * .5); x.bezierCurveTo(cx + w * .6, cy - h * .5, cx + w * .54, cy, cx + w * .56, cy + h * .36); x.lineTo(cx - w * .56, cy + h * .36); x.bezierCurveTo(cx - w * .54, cy, cx - w * .6, cy - h * .5, cx, cy - h * .5); x.fill();
    for (let j = 0; j < 13; j++) { const f = j / 12 - .5, b = w * .11, X = cx + f * w * .9, L = h * (.52 + .1 * ((j * 5) % 4) / 3 - .1 * f * f), dx = sm(t + j, .9) * w * .012 + f * w * .06; x.beginPath(); x.moveTo(X - b * .7, cy + h * .1); x.bezierCurveTo(X - b, cy + h * .3, X - b * .5 + dx, cy + L * .85, X + dx, cy + L); x.bezierCurveTo(X + b * .5 + dx, cy + L * .85, X + b, cy + h * .3, X + b * .7, cy + h * .1); x.fill(); }
    x.strokeStyle = 'rgba(150,195,205,.13)'; x.lineWidth = Math.max(2, w * .009); for (const f of [-.34, -.16, .2, .37]) { x.beginPath(); x.moveTo(cx + f * w * .5, cy - h * .4); x.quadraticCurveTo(cx + f * w * 1.15, cy - h * .1, cx + f * w * 1.05, cy + h * .42); x.stroke(); }
  }
  function lengan7(x, s, a, t) {                       // lengan baju + tangan; a 0 = turun, 1 = melambai di samping kepala
    const ex = s * (212 + 60 * a), ey = -90 - 60 * a, hx = s * (206 + 60 * a + (a > .5 ? Math.sin(t * 7) * 22 + Math.cos(t * 5) * 8 : 0)), hy = 130 - 460 * a; x.lineCap = 'round'; x.lineJoin = 'round';
    x.strokeStyle = 'rgb(134,96,76)'; x.lineWidth = 42; x.beginPath(); x.moveTo(ex, ey); x.lineTo(hx, hy); x.stroke(); x.strokeStyle = '#7b8888'; x.lineWidth = 78; x.beginPath(); x.moveTo(s * 158, -228); x.lineTo(ex, ey); x.stroke();
    if (a <= .3) { x.fillStyle = 'rgb(142,102,82)'; x.beginPath(); x.ellipse(hx, hy + 34, 27, 44, 0, 0, 7); x.fill(); x.strokeStyle = 'rgb(142,102,82)'; x.lineWidth = 13; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(hx - 18 + j * 12, hy + 58); x.quadraticCurveTo(hx - 21 + j * 13, hy + 94, hx - 17 + j * 11, hy + 122 - Math.abs(j - 1.4) * 9); x.stroke(); } x.lineWidth = 14; x.beginPath(); x.moveTo(hx - s * 20, hy + 20); x.lineTo(hx - s * 33, hy + 74); x.stroke(); }
    if (a > .3) { x.fillStyle = 'rgb(142,102,82)'; x.beginPath(); x.ellipse(hx, hy - 26, 34, 40, 0, 0, 7); x.fill(); x.strokeStyle = 'rgb(142,102,82)'; x.lineWidth = 16; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(hx - 23 + j * 15, hy - 48); x.lineTo(hx - 34 + j * 22, hy - 108 + Math.abs(j - 1.5) * 9); x.stroke(); } x.beginPath(); x.moveTo(hx - s * 24, hy - 16); x.lineTo(hx - s * 58, hy - 48); x.stroke(); }
  }
  const KTIA = { terang: 'rgb(200,150,120)', gelap: 'rgb(82,54,42)', garis: '#000' };
  function lenganLambai(x, s, t, k = 1, amp = .36) {             // 24 Des: melambai dari siku setinggi kepala; punggung tangan & jari dilukis penuh, ibu jari di sisi dalam
    const ex = s * (212 + 50 * k), ey = -90 - 68 * k, th = (s * .1 + amp * Math.sin(t * 8.2)) * k + s * Math.PI * .96 * (1 - k), L = 230, hx = ex + Math.sin(th) * L, hy = ey - Math.cos(th) * L;
    tangan6(x, hx, hy, .46, Math.PI + th, t, { kl: KTIA, lengan: L / .46, buka: .85, cermin: s > 0 }); x.lineCap = 'round'; x.strokeStyle = '#7b8888'; x.lineWidth = 78; x.beginPath(); x.moveTo(s * 158, -228); x.lineTo(ex, ey); x.stroke();
  }
  function lenganAngkat(x, s, a, t) {                  // dua lengan terangkat (melempar kain): 0 turun, 1 di atas kepala
    const ex = s * (212 + 26 * a), ey = -90 - 236 * a, hx = s * (206 - 26 * a), hy = 130 - 690 * a, th = Math.atan2(hx - ex, ey - hy); tangan6(x, hx, hy, .46, Math.PI + th, t, { kl: KTIA, lengan: Math.hypot(hx - ex, hy - ey) / .46, buka: .5, tekuk: [.5, .5, .5, .5], cermin: s > 0 }); x.lineCap = 'round'; x.strokeStyle = '#7b8888'; x.lineWidth = 78; x.beginPath(); x.moveTo(s * 158, -228); x.lineTo(ex, ey); x.stroke();
  }
  function badan7(x) { const g = x.createLinearGradient(-200, -280, 200, 200); g.addColorStop(0, BJ7[0]); g.addColorStop(1, BJ7[1]); x.fillStyle = g; x.beginPath(); x.moveTo(-62, -296); x.bezierCurveTo(-160, -276, -200, -236, -206, -170); x.lineTo(-170, 60); x.bezierCurveTo(-190, 300, -230, 560, -246, 820); x.lineTo(246, 820); x.bezierCurveTo(230, 560, 190, 300, 170, 60); x.lineTo(206, -170); x.bezierCurveTo(200, -236, 160, -276, 62, -296); x.quadraticCurveTo(0, -260, -62, -296); x.fill(); x.strokeStyle = 'rgba(10,18,22,.28)'; x.lineWidth = 10; for (const q of [-110, -40, 40, 116]) { x.beginPath(); x.moveTo(q * .8, 40); x.quadraticCurveTo(q * 1.1, 400, q * 1.6, 820); x.stroke(); } }
  function tiaBelakang(x, cx, cy, k, t, o = {}) {      // Tia dari belakang: rambut sebahu, baju pucat; (cx, cy) = tengah pinggang
    x.save(); x.translate(cx, cy); x.scale(k, k); if (o.angkat) lenganAngkat(x, -1, o.angkat, t); else lengan7(x, -1, o.kiri || 0, t); if (o.angkat) lenganAngkat(x, 1, o.angkat, t); else if (o.lambai != null) lenganLambai(x, 1, t, o.lambai); else lengan7(x, 1, o.kanan || 0, t); badan7(x); const gs = x.createLinearGradient(0, -300, 0, 800); gs.addColorStop(0, 'rgba(3,8,11,.25)'); gs.addColorStop(1, 'rgba(3,8,11,.7)'); x.save(); x.globalCompositeOperation = 'source-atop'; x.restore(); x.fillStyle = 'rgb(84,66,58)'; x.fillRect(-36, -350, 72, 70); rambut7(x, 0, -420, 230, 300, t); x.strokeStyle = 'rgba(170,216,228,.5)'; x.lineWidth = 5; x.beginPath(); x.moveTo(-134, -290); x.bezierCurveTo(-126, -420, -120, -560, 0, -570); x.stroke(); x.restore();
  }
  // Tia / pantulannya dari depan: wajah tenggelam bayangan, mata titik; senyum 0..1
  function tiaDepan(x, cx, cy, k, t, o = {}) {
    x.save(); x.translate(cx, cy); x.scale(k, k); rambut7(x, 0, -400, 250, 340, t); if (!o.tekan) { lengan7(x, -1, o.kiri || 0, t); lengan7(x, 1, o.kanan || 0, t); } badan7(x); if (o.tekan) { x.lineCap = 'round'; for (const q of [-1, 1]) { x.strokeStyle = 'rgb(112,78,62)'; x.lineWidth = 46; x.beginPath(); x.moveTo(q * 196, -60); x.lineTo(q * o.tekan[0], o.tekan[1]); x.stroke(); x.strokeStyle = '#71807f'; x.lineWidth = 80; x.beginPath(); x.moveTo(q * 162, -224); x.lineTo(q * 200, -84); x.stroke(); } } { const gn = x.createLinearGradient(0, -370, 0, -270); gn.addColorStop(0, 'rgb(38,26,22)'); gn.addColorStop(.5, 'rgb(98,68,54)'); gn.addColorStop(1, 'rgb(122,86,68)'); x.fillStyle = gn; } x.beginPath(); x.moveTo(-34, -360); x.lineTo(34, -360); x.lineTo(50, -286); x.quadraticCurveTo(0, -250, -50, -286); x.fill(); x.save(); x.translate(0, -430); x.rotate(o.miring || 0); (o.lama7 ? wajah7 : wajahTia)(x, 0, 0, 1, t, o); x.restore(); x.restore();
  }
  // 24 Des (audit visual): wajah Tia dari depan memakai lukisan halus; dulu oval boneka dengan mata titik. senyum 0..1 larut ke senyum terlalu lebar; takut = mulut terbuka sedikit
  const PONI = (() => { const r = rnd(33), q = []; for (let i = 0; i < 34; i++) { const a = -66 + i * 4 + (r() - .5) * 5; q.push([a, 1.8 + r() * 3, 34 + r() * r() * 46 - Math.abs(a) * .1, (r() - .5) * 13 - a * .06]); } return q; })();
  function wajahTia(x, cx, cy, k, t, o = {}) {
    const z = .33 * k, sn = o.senyum || 0, gl = o.gelap == null ? .5 : o.gelap, gt = o.takut ? 1 : .25, A = o.takut ? lukisWajah('tiatakut', { kulit: KULITT, urat: 0, leher: 0, seed: 8, buka: .42, tirus: .35 }) : lukisWajah('tia', { kulit: KULITT, urat: 0, leher: 0, seed: 8, tirus: .25 }); x.save(); x.translate(cx + (Math.sin(t * 21) * 1.1 + Math.sin(t * 13) * .9) * gt * k * .5, cy + Math.sin(t * 2.1) * 1.6 * k * gt); x.save(); x.scale(z, z); x.translate(0, -22); x.imageSmoothingQuality = 'high'; x.drawImage(wajahGelap(o.takut ? 'tiatakut' : 'tia', A, gl), -500, -600); if (sn > .02) { x.globalAlpha = sn; x.drawImage(wajahGelap('tiasenyum2', lukisWajah('tiasenyum2', { kulit: KULITT, urat: 0, leher: 0, seed: 8, senyum: 1, tirus: .55 }), gl), -500, -600); x.globalAlpha = 1; }
    if (o.pucat) { const n = sn > .5 ? 'tiapucat1' : 'tiapucat0'; x.save(); x.globalAlpha = .55 * o.pucat; x.drawImage(wajahGelap(n, lukisWajah(n, { urat: 0, leher: 0, seed: 8, senyum: sn > .5 ? 1 : 0, tirus: .7 }), gl), -500, -600); x.restore(); }
    if (!o.kosong) for (const s of [-1, 1]) mataHalus(x, s, t, { buka: o.takut ? 1.15 : (o.buka == null ? .85 + .35 * sn : o.buka), iris: o.takut ? 14 : 18 - 5 * sn, warna: '#23160f', lirik: (o.lirik || 0) * 3, getar: o.takut ? 1.6 : .3 }); x.restore();
    x.scale(k, k); x.fillStyle = '#04070a'; x.beginPath(); x.moveTo(-90, 96); x.bezierCurveTo(-108, -60, -66, -136, 4, -134); x.bezierCurveTo(74, -136, 110, -60, 92, 100); x.bezierCurveTo(82, 40, 72, -30, 58, -62); x.quadraticCurveTo(20, -88, -20, -82); x.quadraticCurveTo(-54, -66, -64, -20); x.quadraticCurveTo(-74, 30, -90, 96); x.fill();
    for (const [a, w, L, d] of PONI) { x.beginPath(); x.moveTo(a - w, -100); x.quadraticCurveTo(a - w * .6 + d * .35, -92 + L * .5, a + d, -92 + L); x.quadraticCurveTo(a + w * .9 + d * .35, -92 + L * .5, a + w, -100); x.closePath(); x.fill(); } x.strokeStyle = 'rgba(150,190,200,.16)'; x.lineWidth = 1.4; for (const a of [-60, -40, -18, 12, 34, 58]) { x.beginPath(); x.moveTo(a * .5, -128); x.quadraticCurveTo(a * 1.05, -104, a * 1.06, -66); x.stroke(); } x.restore();
  }
  function wajah7(x, cx, cy, k, t, o = {}) {           // wajah gadis setengah gelap; kepala ±190 px
    const sn = o.senyum || 0, pc = o.pucat || 0; x.save(); x.translate(cx, cy); x.scale(k, k); const g = x.createRadialGradient(-26, 6, 6, 0, 10, 130); const c = (a, b) => a.map((v, i) => Math.round(v + (b[i] - v) * pc)); g.addColorStop(0, `rgb(${c([146, 118, 102], [196, 206, 198])})`); g.addColorStop(.5, `rgb(${c([88, 70, 62], [116, 130, 126])})`); g.addColorStop(1, 'rgb(16,20,24)');
    const mk = () => { x.beginPath(); x.moveTo(0, -92); x.bezierCurveTo(66, -92, 82, -40, 78, 10); x.bezierCurveTo(74, 66, 36, 106, 0, 108); x.bezierCurveTo(-36, 106, -74, 66, -78, 10); x.bezierCurveTo(-82, -40, -66, -92, 0, -92); }; mk(); x.fillStyle = g; x.fill(); x.save(); mk(); x.clip();
    for (const q of [-1, 1]) { const h = x.createRadialGradient(q * 32, -4, 2, q * 32, -4, 34); h.addColorStop(0, `rgba(3,5,7,${.75 + .25 * pc})`); h.addColorStop(1, 'rgba(3,5,7,0)'); x.fillStyle = h; x.fillRect(q * 32 - 36, -40, 72, 72); if (!o.kosong) { x.fillStyle = `rgba(222,230,224,${.8 * (o.mata == null ? 1 : o.mata)})`; x.beginPath(); x.ellipse(q * 32, -4, 12, 6.5, 0, 0, 7); x.fill(); x.fillStyle = '#030405'; x.beginPath(); x.arc(q * 32 + (o.lirik || 0), -4, 5.6 - 2.4 * pc, 0, 7); x.fill(); } }
    { const lm = (a, b, r1, sy, q) => { x.save(); x.translate(a, b); x.scale(1, sy); const h = x.createRadialGradient(0, 0, 0, 0, 0, r1); h.addColorStop(0, `rgba(6,7,9,${q})`); h.addColorStop(1, 'rgba(6,7,9,0)'); x.fillStyle = h; x.beginPath(); x.arc(0, 0, r1, 0, 7); x.fill(); x.restore(); }; lm(13, 14, 13, 2.2, .42); lm(-6, 36, 6, .7, .8); lm(8, 36, 6, .7, .8); lm(0, 78, 26, .5, .3); lm(-52, 48, 26, 1.6, .28 + .3 * sn); lm(50, 46, 26, 1.7, .4); x.fillStyle = `rgba(220,206,194,${.14 + .12 * pc})`; x.beginPath(); x.ellipse(-2, 12, 4, 19, .03, 0, 7); x.fill(); }
    // mulut: datar -> senyum tipis, pelan melebar, terlalu lebar & tidak simetris
    const w1 = 19 + 41 * sn, w2 = 19 + 33 * sn, a1 = 60 - 13 * sn, a2 = 60 - 5 * sn, d = 61 + 13 * sn; x.fillStyle = '#060404'; x.beginPath(); x.moveTo(-w1, a1); x.bezierCurveTo(-w1 * .5, d, w2 * .4, d + 3 * sn, w2, a2); x.bezierCurveTo(w2 * .4, d + 5 + 5 * sn, -w1 * .5, d + 4 + 4 * sn, -w1, a1); x.fill();
    const gs = x.createLinearGradient(-20, 0, 86, 0); gs.addColorStop(0, 'rgba(2,5,8,0)'); gs.addColorStop(1, 'rgba(2,5,8,.85)'); x.fillStyle = gs; x.fillRect(-90, -100, 190, 220); x.restore();
    // poni & rambut samping
    x.fillStyle = '#04070a'; x.beginPath(); x.moveTo(-92, 60); x.bezierCurveTo(-104, -70, -60, -124, 4, -120); x.bezierCurveTo(70, -122, 106, -60, 92, 70); x.bezierCurveTo(84, 0, 74, -50, 20, -66); x.quadraticCurveTo(-52, -54, -72, -8); x.quadraticCurveTo(-80, 20, -92, 60); x.fill(); x.restore();
  }
  function kamar7(x, t, o = {}) {                      // kamar Nenek: dinding, lemari, lantai kayu; cermin besar berdiri di tengah
    const h = o.hangat || 0; N.langit(x, '#26454e', '#0b171b'); if (h > .01) { x.save(); x.globalAlpha = h; N.langit(x, '#61452a', '#1d1209'); x.restore(); } N.cahaya(x, 600, 820, 860, h > .3 ? '255,196,120' : '160,210,224', .42);
    x.strokeStyle = 'rgba(0,0,0,.13)'; x.lineWidth = 5; for (let i = 0; i < 13; i++) { x.beginPath(); x.moveTo(i * 100, 0); x.lineTo(i * 100, 1520); x.stroke(); }
    x.fillStyle = h > .3 ? '#2a1a0e' : '#0f1d21'; x.fillRect(0, 1520, W, H - 1520); x.fillStyle = 'rgba(170,214,226,.16)'; x.fillRect(0, 1516, W, 6); x.strokeStyle = 'rgba(0,0,0,.4)'; x.lineWidth = 4; for (let i = -8; i <= 8; i++) { x.beginPath(); x.moveTo(600 + i * 100, 1520); x.lineTo(600 + i * 250, H); x.stroke(); }
  }
  function isiCermin(x, t) {                           // kamar yang terlihat di dalam kaca (gelap, pintu terbuka di belakang)
    N.langit(x, '#1d3a43', '#0a171b', CM.y, CM.y + CM.h); N.cahaya(x, 600, 900, 460, '165,212,224', .45); x.fillStyle = '#050b0e'; x.fillRect(690, 800, 130, 440); x.fillStyle = '#38505a'; x.fillRect(676, 790, 12, 450); x.fillRect(676, 788, 156, 12); x.fillStyle = '#122126'; x.fillRect(CM.x, 1240, CM.w, 260); x.fillStyle = '#1b2b31'; x.fillRect(340, 1130, 200, 130); x.fillStyle = '#7f959c'; x.beginPath(); x.ellipse(396, 1126, 58, 24, 0, 0, 7); x.fill();
  }
  function cermin(x, t, o = {}) {                      // cermin berdiri berbingkai kayu ukir sederhana, atas melengkung
    const { x: X, y: Y, w: w0, h: h0 } = CM, lb = (d) => { x.beginPath(); x.moveTo(X - d, Y + h0 + d); x.lineTo(X - d, Y + 150); x.bezierCurveTo(X - d, Y - 40 - d, X + w0 + d, Y - 40 - d, X + w0 + d, Y + 150); x.lineTo(X + w0 + d, Y + h0 + d); x.closePath(); };
    x.fillStyle = 'rgba(0,0,0,.45)'; x.beginPath(); x.ellipse(600, Y + h0 + 96, 370, 34, 0, 0, 7); x.fill(); x.fillStyle = '#1c120b'; for (const q of [X - 30, X + w0 - 20]) x.fillRect(q, Y + h0 + 20, 50, 80);
    lb(46); const g = x.createLinearGradient(X - 46, 0, X + w0 + 46, 0); g.addColorStop(0, '#6a4a2e'); g.addColorStop(.5, '#3b2717'); g.addColorStop(1, '#1b110a'); x.fillStyle = g; x.fill(); x.strokeStyle = 'rgba(190,220,226,.4)'; x.lineWidth = 4; lb(46); x.stroke(); x.strokeStyle = 'rgba(0,0,0,.5)'; x.lineWidth = 8; lb(20); x.stroke();
    x.save(); lb(0); x.clip(); isiCermin(x, t); if (o.isi) o.isi(); x.strokeStyle = 'rgba(214,238,244,.09)'; x.lineWidth = 60; x.beginPath(); x.moveTo(X + 60, Y + 420); x.lineTo(X + 330, Y - 20); x.stroke(); x.lineWidth = 20; x.beginPath(); x.moveTo(X + 160, Y + 480); x.lineTo(X + 440, Y + 10); x.stroke(); x.restore();
    if (o.atas) o.atas();
  }
  // kain dihitung sebagai permukaan (peta tinggi + cahaya samping) supaya wajah & tangan yang menekan dari dalam terlihat seperti kain sungguhan
  const KW = 180, KH = 290, KZ = 4, KX = 240, KY = 420, KC = kanvas(KW, KH), KI = KC.getContext('2d').createImageData(KW, KH), KTIN = new Float32Array(KW * KH);
  const KBENTUK = (() => { const a = new Float32Array(KW * KH), g = (dx, dy, sx, sy) => Math.exp(-(dx * dx) / (sx * sx) - (dy * dy) / (sy * sy)); const kap = (px, py, ax, ay, bx, by, r) => { const vx = bx - ax, vy = by - ay, u = Math.max(0, Math.min(1, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy))), d = Math.hypot(px - ax - u * vx, py - ay - u * vy) / r; return Math.exp(-d * d); };
    for (let j = 0; j < KH; j++) for (let i = 0; i < KW; i++) { const X = KX + i * KZ - 600, Y = KY + j * KZ - 850, r = Math.pow(X / 112, 2) + Math.pow((Y - 6) / 152, 2);
      let z = 88 * Math.exp(-Math.pow(r, 1.7)) + 26 * g(X, Y, 210, 260); z += 15 * g(X, Y + 58, 70, 22) + 19 * g(X, Y - 10, 15, 36) + 14 * g(X, Y - 132, 40, 18) + 9 * (g(X - 62, Y - 28, 26, 30) + g(X + 62, Y - 28, 26, 30)); z -= 34 * (g(X - 42, Y + 22, 23, 18) + g(X + 42, Y + 22, 23, 18)) + 58 * g(X, Y - 82, 27, 33);
      for (const q of [-1, 1]) { const hx = X - q * 218, hy = Y - 190; let m = 40 * g(hx, hy - 30, 46, 50); for (const [a, b, c, d] of [[-30, 10, -52, -104], [-10, 0, -18, -132], [12, 0, 18, -126], [32, 10, 50, -92], [-q * 34, 40, -q * 88, -14]]) m = Math.max(m, 34 * kap(hx, hy, a, b, c, d, 15)); z += m; }
      a[j * KW + i] = z; } return a; })();
  function kain7(x, t, o = {}) {                       // kain putih menutup cermin; buka 0..1 = melorot; tekan 0..1 = bentuk wajah & tangan dari dalam
    const b = o.buka || 0, X0 = 250, X1 = 950, yA = 470 + 1030 * b, yB = 1500 + 70 * b + (o.naik || 0), L = yB - yA, tk = o.tekan || 0, np = o.napas || 0; const p = () => { x.beginPath(); x.moveTo(X0, yB); x.bezierCurveTo(X0 - 6, yA + L * .5, X0 - 2, yA + L * .3, X0 + 30, yA + Math.min(140, L * .4)); x.bezierCurveTo(X0 + 90, yA - 60, X1 - 90, yA - 60, X1 - 30, yA + Math.min(140, L * .4)); x.bezierCurveTo(X1 + 2, yA + L * .3, X1 + 6, yA + L * .5, X1, yB); for (let i = 14; i >= 0; i--) x.lineTo(X0 + i * 50, yB + Math.sin(i * 1.7 + 1) * 16 + sm(t + i, 1) * 3); x.closePath(); };
    const D = KI.data, w = o.putihHangat ? [250, 242, 226] : o.hangat ? [255, 228, 186] : [214, 230, 232], w2 = o.putihHangat ? [104, 88, 72] : o.hangat ? [70, 44, 24] : [20, 36, 44];
    for (let j = 0; j < KH; j++) { const v = j / KH, amp = 5 + 9 * v; for (let i = 0; i < KW; i++) { const u = i + (i - 90) * -.16 * v, k = j * KW + i, f = KBENTUK[k]; KTIN[k] = amp * (Math.sin(u * .21 + 1.2 * Math.sin(v * 3 + 1) + Math.sin(t * 1.3 + v * 4) * .22 * np) + .38 * Math.sin(u * .47 + 2 + v * 2)) * (1 - tk * Math.min(.85, f / 90)) + tk * f; } }
    for (let j = 0; j < KH; j++) for (let i = 0; i < KW; i++) { const k = j * KW + i, gx = (KTIN[j * KW + Math.min(KW - 1, i + 1)] - KTIN[j * KW + Math.max(0, i - 1)]) / 8, gy = (KTIN[Math.min(KH - 1, j + 1) * KW + i] - KTIN[Math.max(0, j - 1) * KW + i]) / 8, n = 1 / Math.sqrt(gx * gx + gy * gy + 1); let s = (gx * .62 + gy * .5 + .6) * n; s = Math.max(0, Math.min(1, s * 1.02)) * (1 - .3 * i / KW); const m = k * 4; D[m] = w2[0] + (w[0] - w2[0]) * s; D[m + 1] = w2[1] + (w[1] - w2[1]) * s; D[m + 2] = w2[2] + (w[2] - w2[2]) * s; D[m + 3] = 255; }
    KC.getContext('2d').putImageData(KI, 0, 0); x.fillStyle = 'rgba(0,0,0,.35)'; x.save(); x.translate(16, 14); p(); x.fill(); x.restore(); x.save(); p(); x.clip(); x.imageSmoothingQuality = 'high'; if (b > .02) x.drawImage(KC, KX, yA - 70, KW * KZ, L + 160); else x.drawImage(KC, KX, KY, KW * KZ, KH * KZ); x.restore(); x.strokeStyle = 'rgba(220,240,244,.35)'; x.lineWidth = 4; p(); x.stroke();
  }
  function ambil(x, z, cx, cy, f) { x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-cx, -cy); f(); x.restore(); }
  adegan('k07_hook', (el, t, s) => {                 // HOOK: cermin tertutup kain putih; wajah & dua tangan menekan kain dari dalam
    const x = ctx(el), lt = t - s.a; ambil(x, 1.16, 600, 975, () => { kamar7(x, t); cermin(x, t); kain7(x, t, { tekan: .82 + .18 * eo(lt / 1.6), napas: 1 }); }); N.kabut(x, t, 1500, 420, .25, '', 22, [2]); selesaiNoir(x, t, .6, 600, 950);
  });
  adegan('k07_hookdekat', (el, t, s) => { const x = ctx(el), lt = t - s.a; ambil(x, 1.6 + .16 * eo(lt / .5), 600, 930, () => { kamar7(x, t); cermin(x, t); kain7(x, t, { tekan: 1, napas: 1.4 }); }); selesaiNoir(x, t, .7, 600, 900); });
  adegan('k07_kamar', (el, t, s) => {                // kamar Nenek yang kosong: ranjang rapi, lampu, bingkai foto berpita
    const x = ctx(el), h = N.kedip(t, 3); kamar7(x, t, { hangat: h }); x.fillStyle = '#1a1009'; x.fillRect(90, 1120, 46, 540); x.fillRect(90, 1110, 700, 40); x.fillStyle = '#3a2413'; x.fillRect(130, 1150, 640, 200); x.fillStyle = '#e6cfa8'; x.beginPath(); x.moveTo(110, 1400); x.quadraticCurveTo(460, 1330, 1130, 1392); x.lineTo(1170, 1600); x.lineTo(90, 1600); x.fill(); x.fillStyle = 'rgba(70,44,24,.35)'; for (let i = 0; i < 8; i++) x.fillRect(180 + i * 130, 1390, 16, 210); x.fillStyle = '#fff0d2'; x.beginPath(); x.ellipse(300, 1360, 150, 52, -.03, 0, 7); x.fill(); x.fillStyle = '#1a1009'; x.fillRect(70, 1590, 1120, 70);
    x.fillStyle = '#130c06'; x.fillRect(430, 560, 300, 380); x.fillStyle = '#b59a72'; x.fillRect(456, 586, 248, 328); x.fillStyle = '#38281a'; x.beginPath(); x.ellipse(580, 716, 56, 70, 0, 0, 7); x.fill(); x.beginPath(); x.moveTo(476, 914); x.bezierCurveTo(480, 800, 540, 790, 580, 790); x.bezierCurveTo(620, 790, 680, 800, 684, 914); x.fill(); x.strokeStyle = '#0b0705'; x.lineWidth = 34; x.beginPath(); x.moveTo(420, 660); x.lineTo(560, 548); x.stroke();
    N.cahaya(x, 980, 1000, 700, '255,190,110', .5 * h); x.fillStyle = `rgba(255,230,180,${.9 * h})`; x.beginPath(); x.moveTo(930, 980); x.lineTo(1030, 980); x.lineTo(1070, 1100); x.lineTo(890, 1100); x.fill(); x.fillStyle = '#130c06'; x.fillRect(972, 1100, 16, 190); x.fillRect(880, 1288, 220, 40); selesaiNoir(x, t, .8, 600, 1000);
  });
  adegan('k07_tutupan', (el, t, s) => {              // dinding rumah: tiga cermin berbeda ukuran, semua tertutup kain putih
    const x = ctx(el), lt = t - s.a; kamar7(x, t, { hangat: .7 * N.kedip(t, 4) }); const M = (cx, cy, k, n, q) => { x.save(); x.translate(cx, cy); x.scale(k, k); x.translate(-600, -1000); cermin(x, t); kain7(x, t, { putihHangat: 1, napas: n, tekan: q }); x.restore(); }; x.save(); x.translate(-30 * lt, 0); M(160, 1282, .44, .3, 0); M(942, 1268, .5, .3 + 2.2 * cl((lt - 1.1) / .4), .34 * eio((lt - 1.15) / .5) * (.75 + .25 * Math.sin(lt * 5))); M(548, 1178, .74, .3, 0); x.restore(); selesaiNoir(x, t, .8, 600, 950);
  });
  adegan('k07_diam', (el, t, s) => { const x = ctx(el), lt = t - s.a; kamar7(x, t, { hangat: .35 }); cermin(x, t); kain7(x, t, { napas: .4 }); tiaBelakang(x, 420 + 40 * eo(lt / 2), 1840, 1.15, t); selesaiNoir(x, t, .74, 600, 1000); });
  adegan('k07_tarik', (el, t, s) => {                // kain ditarik, melorot dari cermin; terlihat dirinya sendiri di kaca
    const x = ctx(el), lt = t - s.a, m = eio((lt - .15) / .7); kamar7(x, t); cermin(x, t, { isi: () => tiaDepan(x, 610, 1200, .78, t, { mata: .7 }) }); kain7(x, t, { buka: m }); tiaBelakang(x, 330, 1880, 1.2, t, { kanan: .5 * (1 - m) }); selesaiNoir(x, t, .7, 600, 1000);
  });
  const pantul = (x, t, k = .78, o = {}) => tiaDepan(x, 610, 1200 + (k - .78) * 520, k, t, o);
  adegan('k07_sendiri', (el, t, s) => { const x = ctx(el), lt = t - s.a; ambil(x, 1.1 + .03 * lt, 600, 1010, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t) }); tiaBelakang(x, 300, 1880, 1.2, t); }); selesaiNoir(x, t, .7, 600, 950); });
  adegan('k07_lambai', (el, t, s) => { const x = ctx(el), lt = t - s.a; ambil(x, 1.1, 600, 1010, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t) }); tiaBelakang(x, 290, 1870, 1.2, t, { kiri: 0, kanan: eo(lt / .4) }); }); selesaiNoir(x, t, .7, 600, 950); });
  adegan('k07_pantul', (el, t, s) => { const x = ctx(el), lt = t - s.a; ambil(x, 2.0 + .06 * lt, 610, 1000, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t) }); }); selesaiNoir(x, t, .8, 600, 900); });
  adegan('k07_mundur', (el, t, s) => {               // Tia mundur ke arah kamera; pantulannya tetap di tempat
    const x = ctx(el), lt = t - s.a, m = eo((lt + .05) / 1.1); kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, .82) }); tiaBelakang(x, 420 - 200 * m, 1700 + 480 * m, .86 + .95 * m, t); selesaiNoir(x, t, .7, 620, 950);
  });
  adegan('k07_maju', (el, t, s) => {                 // pantulan mendekat dari dalam kaca, tanpa Tia bergerak
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.3); ambil(x, 1.25, 600, 1000, () => { kamar7(x, t); cermin(x, t, { isi: () => { pantul(x, t, .8 + .75 * m, { miring: .1 * m, lirik: 0 }); } }); }); selesaiNoir(x, t, .74, 600, 900);
  });
  function kaca7(x, t) { N.langit(x, '#20404a', '#0a171b'); N.cahaya(x, 520, 760, 800, '165,212,224', .5); }
  function bahu7(x, y = 1330) { const g = x.createLinearGradient(0, y, 0, H); g.addColorStop(0, '#6d7c7e'); g.addColorStop(1, '#141f24'); { const gn = x.createLinearGradient(0, y - 260, 0, y + 60); gn.addColorStop(0, 'rgb(26,18,16)'); gn.addColorStop(.45, 'rgb(84,58,46)'); gn.addColorStop(1, 'rgb(104,72,58)'); x.fillStyle = gn; } x.fillRect(500, y - 260, 200, 330); x.fillStyle = g; x.beginPath(); x.moveTo(470, y); x.bezierCurveTo(240, y + 50, 60, y + 130, 10, y + 420); x.lineTo(-20, H + 10); x.lineTo(W + 20, H + 10); x.lineTo(1190, y + 420); x.bezierCurveTo(1140, y + 130, 960, y + 50, 730, y); x.quadraticCurveTo(600, y + 90, 470, y); x.fill(); }
  adegan('k07_kaca', (el, t, s) => {                 // wajah & telapak menempel di kaca, uap napas
    const x = ctx(el), lt = t - s.a, m = eo(lt / .3); kaca7(x, t); rambut7(x, 600, 960, 640, 900, t); bahu7(x); wajah7(x, 600, 850, 2.7 + .12 * m, t, { pucat: .25, miring: .08 }); for (const q of [-1, 1]) { x.save(); x.translate(600 + q * 380, 1130); x.rotate(q * .12); x.fillStyle = 'rgb(134,116,106)'; x.strokeStyle = 'rgb(134,116,106)'; x.lineCap = 'round'; x.beginPath(); x.ellipse(0, 40, 82, 92, 0, 0, 7); x.fill(); x.lineWidth = 42; for (let j = 0; j < 4; j++) { x.beginPath(); x.moveTo(-54 + j * 36, -14); x.lineTo(-80 + j * 54, -200 + Math.abs(j - 1.5) * 26); x.stroke(); x.fillStyle = 'rgba(214,196,184,.55)'; x.beginPath(); x.ellipse(-80 + j * 54, -198 + Math.abs(j - 1.5) * 26, 15, 21, 0, 0, 7); x.fill(); } x.lineWidth = 44; x.beginPath(); x.moveTo(-q * 60, 60); x.lineTo(-q * 140, -30); x.stroke(); x.fillStyle = 'rgba(214,196,184,.3)'; x.beginPath(); x.ellipse(0, 50, 56, 60, 0, 0, 7); x.fill(); x.restore(); }
    N.cahaya(x, 600, 1060, 230, '220,236,240', .3 + .16 * Math.sin(t * 2.2)); x.strokeStyle = 'rgba(220,240,246,.1)'; x.lineWidth = 90; x.beginPath(); x.moveTo(60, 900); x.lineTo(720, 0); x.stroke(); selesaiNoir(x, t, .8, 600, 880);
  });
  adegan('k07_senyum', (el, t, s) => { const x = ctx(el), lt = t - s.a; kaca7(x, t); bahu7(x, 1560); rambut7(x, 600, 980, 1120, 1500, t); wajah7(x, 600, 850, 5.0 + .14 * lt, t, { pucat: .3, senyum: .85 * eio((lt - .15) / .8) }); gelapkan(x, 900, 780, 620, .92); x.fillStyle = '#04070a'; for (const [p, w, L] of [[700, 60, 1500], [790, 80, 1640], [880, 90, 1560], [640, 26, 1240]]) { x.beginPath(); x.moveTo(640, 330); x.bezierCurveTo(p - w, 420, p - w * .8, 900, p + sm(t + p, 1) * 8, L); x.bezierCurveTo(p + w * .7, 900, p + w, 420, 720, 330); x.fill(); } x.strokeStyle = 'rgba(220,240,246,.1)'; x.lineWidth = 90; x.beginPath(); x.moveTo(60, 900); x.lineTo(720, 0); x.stroke(); selesaiNoir(x, t, .84, 600, 900); });
  function tiaProfil(x, cx, cy, s, t, o = {}) {        // Tia dari samping: rambut sebahu terurai menutup sanggul
    profil(x, cx, cy, s, { t, pendek: true, baju: '#5f6e70', tepi: '165,212,226', ...o }); const a = o.arah || 1; x.save(); x.translate(cx, cy); x.scale(s * a, s); if (o.rot) x.rotate(o.rot); x.fillStyle = '#05080a'; x.beginPath(); x.moveTo(-20, -566); x.bezierCurveTo(-130, -580, -160, -470, -156, -380); x.bezierCurveTo(-156, -300, -170, -240, -176, -196); x.quadraticCurveTo(-110, -168, -34, -200); x.bezierCurveTo(-20, -280, -30, -340, -2, -420); x.bezierCurveTo(14, -470, 30, -500, 20, -540); x.closePath(); x.fill(); x.strokeStyle = 'rgba(150,195,205,.22)'; x.lineWidth = 3; for (const q of [0, 26, 52]) { x.beginPath(); x.moveTo(-60 - q * .7, -540 + q); x.bezierCurveTo(-120 - q * .4, -440, -90 - q * .5, -300, -80 - q, -196); x.stroke(); } x.restore();
  }
  adegan('k07_nangis', (el, t, s) => { const x = ctx(el), lt = t - s.a; N.langit(x, '#22404a', '#091418'); N.cahaya(x, 1080, 800, 900, '165,212,224', .55); const g = Math.sin(t * 21) * 1.6; tiaProfil(x, 400 + g, 1830, 2.3, t, { }); const f = (lt % 1.7) / 1.7, Y = 750 + 230 * f * f; x.strokeStyle = 'rgba(200,230,240,.55)'; x.lineWidth = 7; x.lineCap = 'round'; x.beginPath(); x.moveTo(574 + g, 748); x.quadraticCurveTo(590 + g, 800, 572 + g, Y); x.stroke(); x.fillStyle = 'rgba(226,244,250,.95)'; x.beginPath(); x.ellipse(572 + g, Y, 9, 13, 0, 0, 7); x.fill(); selesaiNoir(x, t, .82, 600, 900); });
  adegan('k07_tutup', (el, t, s) => {                // kain dilempar menutup cermin. DETAIL JANGGAL: ujung jari pucat mencengkeram bingkai bawah di bawah tepi kain (tidak disebut)
    const x = ctx(el), lt = t - s.a, m = 1 - eo(lt / .55), j = eo((lt - .75) / .3); kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, 1.5, { senyum: 1, pucat: .3 }) }); if (j > 0) { x.save(); x.strokeStyle = 'rgb(186,198,190)'; x.lineCap = 'round'; for (let i = 0; i < 4; i++) { const X = 690 + i * 33 + (i - 1.5) * 3, Ye = 1440 + (88 - Math.abs(i - 1.5) * 9) * j; x.strokeStyle = 'rgba(14,20,22,.8)'; x.lineWidth = 27; x.beginPath(); x.moveTo(X, 1420); x.lineTo(X + 2, Ye); x.stroke(); x.strokeStyle = 'rgb(150,164,158)'; x.lineWidth = 21; x.beginPath(); x.moveTo(X, 1420); x.lineTo(X + 2, Ye); x.stroke(); x.strokeStyle = 'rgba(30,40,42,.55)'; x.lineWidth = 3; x.beginPath(); x.moveTo(X - 7, 1476); x.lineTo(X + 8, 1475); x.stroke(); x.fillStyle = 'rgb(54,62,62)'; x.beginPath(); x.ellipse(X + 2, 1444 + (88 - Math.abs(i - 1.5) * 9) * j, 6, 9, 0, 0, 7); x.fill(); } x.restore(); } kain7(x, t, { buka: m, naik: -70, napas: .6 }); const pg = eio((lt - .5) / .6); tiaBelakang(x, 560 - 330 * pg, 1840 + 70 * pg, 1.1 + .1 * pg, t, { angkat: Math.max(.001, (.45 + .55 * eo(lt / .18)) * (1 - eio((lt - .5) / .45))) }); selesaiNoir(x, t, .66, 640, 1050);
  });
  adegan('k07_kain', (el, t, s) => {                 // kain bernapas: cekung-cembung di tempat mulut
    const x = ctx(el), lt = t - s.a; ambil(x, 1.7 + .05 * lt, 600, 930, () => { kamar7(x, t); cermin(x, t); const hd = 1 - eio((lt - (s.henti == null ? 99 : s.henti)) / .45); kain7(x, t, { tekan: (.5 + .2 * Math.sin(lt * 2.3) + .05 * Math.cos(lt * 4.1)) * hd, napas: 2 * hd }); }); selesaiNoir(x, t, .8, 600, 900);
  });
  adegan('k07_takut', (el, t, s) => { const x = ctx(el); N.langit(x, '#22404a', '#091418'); N.cahaya(x, 1080, 800, 900, '165,212,224', .55); tiaProfil(x, 380, 1800, 2.2, t, { lirik: 3 }); selesaiNoir(x, t, .82, 600, 900); });
  adegan('k07_sibak', (el, t, s) => {                // tangan mengangkat tepi kain; celah kaca gelap
    const x = ctx(el), lt = t - s.a, m = eo((lt + .06) / 1.2); N.langit(x, '#10262d', '#050b0e'); N.cahaya(x, 420, 900, 520, '150,200,214', .3); x.fillStyle = '#3b2717'; x.fillRect(0, 0, 110, H); x.fillStyle = 'rgba(190,220,226,.35)'; x.fillRect(106, 0, 5, H); const e = 170 + 330 * m, p = () => { x.beginPath(); x.moveTo(230 + 60 * m, -10); x.bezierCurveTo(300, 400, e + 40, 700, e, 1010); x.bezierCurveTo(e + 30, 1300, 320, 1700, 260, H + 10); x.lineTo(W + 10, H + 10); x.lineTo(W + 10, -10); x.closePath(); }; const g = x.createLinearGradient(200, 0, W, 0); g.addColorStop(0, '#dfeaea'); g.addColorStop(.35, '#9db1b6'); g.addColorStop(1, '#33474e'); x.fillStyle = g; p(); x.fill(); x.save(); p(); x.clip(); x.lineCap = 'round'; for (let i = 0; i < 9; i++) { x.strokeStyle = i % 2 ? 'rgba(16,30,36,.26)' : 'rgba(255,255,255,.16)'; x.lineWidth = 24 + (i % 3) * 14; x.beginPath(); x.moveTo(360 + i * 100, -20); x.quadraticCurveTo(e + 60 + i * 60, 1010, 340 + i * 110, H); x.stroke(); } x.restore(); tangan6(x, e + 330, 1060, 1.5, 1.35, t, { kl: KD, lenganBaju: '#5f6e70', tekuk: [.6, .6, .7, .8], buka: .4 }); selesaiNoir(x, t, .82, 520, 950);
  });
  adegan('k07_kosong', (el, t, s) => { const x = ctx(el), lt = t - s.a; ambil(x, 1.5 + .05 * lt, 600, 1030, () => { kamar7(x, t); cermin(x, t); kain7(x, t, { buka: .16 + .76 * eio((lt + .1) / .75), napas: 1 }); }); selesaiNoir(x, t, .76, 600, 900); });
  adegan('k07_kosong2', (el, t, s) => { const x = ctx(el), lt = t - s.a; kamar7(x, t); cermin(x, t); kain7(x, t, { buka: .92 }); tiaBelakang(x, 560, 1880 - 30 * eo(lt / 1), 1.0, t); selesaiNoir(x, t, .66, 600, 950); });
  adegan('k07_wajah', (el, t, s) => {                // HANTAMAN: kembaran Tia, pucat, senyum terlalu lebar, menerjang
    const x = ctx(el), lt = t - s.a; kamar7(x, t); N.cahaya(x, 600, 850, 800, '165,212,224', .45); hantaman(x, t, lt, { miring: .3, y: 800, lama: .6, senyum: 1 }); selesaiNoir(x, t, .7, 600, 900, false);
  });
  adegan('k07_belakang', (el, t, s) => {             // Tia setinggi dada, wajah tenggelam bayangan; di belakang bahunya kembaran yang lebih tinggi, hampir gelap: mata & sedikit senyum
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.3); kamar7(x, t); N.cahaya(x, 760, 560, 620, '165,212,224', .5); const hx = 800 - 40 * m, hy = 640 - 20 * m; tiaDepan(x, hx - 70, 1660, 2.2, t, { pucat: .6, senyum: 0, kosong: 1, mata: 0, miring: 0 }); x.fillStyle = 'rgba(3,7,10,.35)'; x.fillRect(0, 0, W, H); rambut7(x, hx, hy + 40, 540, 760, t); x.save(); x.translate(hx, hy); x.rotate(.34); wajah7(x, 0, 0, 1.95, t, { pucat: .55, senyum: .9, kosong: 1 }); x.restore(); gelapkan(x, hx + 30, hy + 10, 330, .8); for (const q of [-1, 1]) { const X = hx + Math.cos(.34) * q * 62 + 3, Y = hy + Math.sin(.34) * q * 62 - 8; N.cahaya(x, X, Y, 44, '220,236,206', .65); x.fillStyle = 'rgba(232,240,216,.95)'; x.beginPath(); x.arc(X, Y, 6, 0, 7); x.fill(); }
    tiaDepan(x, 400, 1990, 2.35, t, { lirik: 4, mata: .8 }); gelapkan(x, 470, 1000, 330, .55); selesaiNoir(x, t, .72, 640, 850);
  });
  adegan('k07_jaribahu', (el, t, s) => {             // dekat bahu Tia: jari pucat merayap dari belakang
    const x = ctx(el), lt = t - s.a, m = eo((lt + .05) / .9); N.langit(x, '#24424c', '#0a171b'); N.cahaya(x, 860, 520, 760, '165,212,224', .55); rambut7(x, 930, 330, 640, 900, t); x.fillStyle = '#04070a'; x.fillRect(620, 500, 640, 900); N.mata(x, 930, 250, 124, 17, 1, .3); x.save(); x.translate(600, 900); x.scale(2.5, 2.5); x.translate(-330, 230); const g = x.createLinearGradient(-200, -280, 200, 200); g.addColorStop(0, BJ7[0]); g.addColorStop(1, BJ7[1]); rambut7(x, 200, -400, 250, 340, t); x.fillStyle = 'rgb(92,76,68)'; x.fillRect(150, -380, 86, 110); x.fillStyle = g; x.beginPath(); x.moveTo(160, -296); x.bezierCurveTo(250, -262, 400, -268, 470, -200); x.bezierCurveTo(520, -120, 520, 100, 520, 400); x.lineTo(0, 400); x.lineTo(0, -250); x.quadraticCurveTo(80, -262, 160, -296); x.fill(); x.restore();
    const px = 890, py = 640 + 40 * m; x.save(); x.beginPath(); x.rect(0, 0, W, H); x.clip(); tangan6(x, px, py - 60, 1.7, .12, t, { kl: KP, lengan: 60, tekuk: [.5 - .3 * m, .4 - .3 * m, .5 - .3 * m, .6 - .3 * m], buka: .9 }); gelapkan(x, px, py - 170, 260); x.restore(); selesaiNoir(x, t, .8, 640, 900);
  });
  adegan('k07_lantai', (el, t, s) => {               // cermin terbuka & kosong, kain tergeletak di lantai; jejak kaki basah keluar dari cermin
    const x = ctx(el), lt = t - s.a; ambil(x, 1.05 + .03 * lt, 600, 1080, () => { kamar7(x, t); cermin(x, t); kain7(x, t, { buka: .92 }); }); selesaiNoir(x, t, .7, 600, 1050);
  });
  adegan('k07_bahu', (el, t, s) => {                 // dari samping: tangan kembarannya terangkat di belakang bahu Tia
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.6); N.langit(x, '#2a4a54', '#0a171b'); N.cahaya(x, 380, 700, 900, '165,212,224', .55); bayang(x, y => { y.save(); tiaProfil(y, 210 + 40 * m, 1560, 1.95, t, {}); y.fillRect(60 + 40 * m, 760, 230, 420); y.restore(); }, .97, { blur: 2 }); { const X = 372 + 40 * m, Y = 624; N.cahaya(x, X, Y, 34, '220,236,206', .7); x.fillStyle = 'rgba(232,240,216,.95)'; x.beginPath(); x.arc(X, Y, 5, 0, 7); x.fill(); } tiaProfil(x, 760, 1900, 1.85, t, { lirik: -5 }); tangan6(x, 330 + 110 * m, 1450 - 20 * m, 1.25, -1.38, t, { kl: KP, lenganBaju: '#7b8888', lengan: 500, tekuk: [.1, .1, .15, .2] }); selesaiNoir(x, t, .78, 600, 950);
  });
  adegan('k07_dilema', (el, t, s) => {               // wajah Tia dari dekat, melirik ke belakang; mata pucat terbuka di gelap di belakangnya
    const x = ctx(el), lt = t - s.a; N.langit(x, '#1c3841', '#081215'); N.cahaya(x, 1080, 800, 800, '165,212,224', .5); rambut7(x, 180, 860, 420, 800, t); N.mata(x, 200, 760, 84, 13, eo((lt - .2) / .3), .22); tiaProfil(x, 620, 1840, 2.1, t, { lirik: -5 * eo((lt - .5) / .3) }); selesaiNoir(x, t, .8, 600, 900);
  });
  // ----- KASUS 07, audit visual 24 Des: tangan sudah melambai di bingkai 0; wajah pantulan = wajah Tia (bukan topeng putih); gambar akhir = tertukar, menyambung ke gambar pertama -----
  const lambai7 = (t, k = 1) => .86 + .13 * Math.sin(t * 6.4) * k;
  function telapakKaca(x, cx, cy, k, q, t) {          // telapak ditekan ke kaca dari dalam: bantalan jari memucat
    x.save(); x.translate(cx, cy); x.rotate(q * -.12); x.scale(-k * q, k); const g = x.createLinearGradient(-90, 0, 100, 0); g.addColorStop(0, 'rgb(138,102,82)'); g.addColorStop(1, 'rgb(58,42,36)'); x.fillStyle = g; x.strokeStyle = g; x.lineCap = 'round';
    x.beginPath(); x.moveTo(-70, -30); x.bezierCurveTo(-86, 40, -70, 118, -30, 150); x.lineTo(44, 150); x.bezierCurveTo(78, 110, 88, 30, 72, -34); x.quadraticCurveTo(0, -62, -70, -30); x.fill(); const J = [[-54, -30, -96, -182, 34], [-18, -44, -34, -232, 36], [20, -44, 30, -226, 36], [56, -28, 92, -168, 32]]; for (const [a, b, c, d, w] of J) { x.lineWidth = w; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo((a + c) / 2, (b + d) / 2, c, d); x.stroke(); } x.lineWidth = 40; x.beginPath(); x.moveTo(-58, 70); x.quadraticCurveTo(-118, 40, -146, -28); x.stroke();
    x.save(); x.filter = `blur(${(5 * k).toFixed(1)}px)`; x.fillStyle = 'rgba(226,198,178,.5)'; for (const [a, b, c, d] of J) { x.beginPath(); x.ellipse(a + (c - a) * .97, b + (d - b) * .97, 13, 19, Math.atan2(c - a, b - d), 0, 7); x.fill(); } x.beginPath(); x.ellipse(-140, -18, 13, 19, -.4, 0, 7); x.fill(); x.fillStyle = 'rgba(226,198,178,.2)'; for (const [a, b, c, d] of J) { x.lineWidth = 16; x.strokeStyle = 'rgba(226,198,178,.16)'; x.beginPath(); x.moveTo(a, b); x.quadraticCurveTo((a + c) / 2, (b + d) / 2, c, d); x.stroke(); } x.beginPath(); x.ellipse(0, -14, 60, 22, 0, 0, 7); x.fill(); x.beginPath(); x.ellipse(-36, 84, 28, 46, .3, 0, 7); x.fill(); x.beginPath(); x.ellipse(42, 88, 20, 42, -.1, 0, 7); x.fill(); x.restore(); x.strokeStyle = 'rgba(20,12,10,.3)'; x.lineWidth = 4; for (const [a, b, c, d] of J) for (const u of [.36, .68]) { const mx = a + (c - a) * u, my = b + (d - b) * u; x.beginPath(); x.moveTo(mx - 13, my + 1); x.lineTo(mx + 13, my - 1); x.stroke(); } x.restore();
  }
  adegan('k07b_lambai', (el, t, s) => {              // HOOK: Tia melambai cepat (tangan sudah terangkat di bingkai 0); pantulannya diam, tangan di samping badan, menatap ke luar cermin
    const x = ctx(el), lt = t - s.a; ambil(x, 1.13 + .05 * lt, 600, 1000, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, .84, { buka: .95 }) }); tiaBelakang(x, 250, 1800, 1.22, t, { kiri: 0, lambai: 1 }); }); selesaiNoir(x, t, .66, 600, 950);
  });
  adegan('k07b_pantul', (el, t, s) => {              // dekat pantulan: tetap diam; tangan Tia melambai di depan, lengannya masuk dari tepi kiri (dulu lengan bajunya mengambang)
    const x = ctx(el), lt = t - s.a; ambil(x, 2.05 + .16 * lt, 612, 905, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, .84, { buka: 1 }) }); }); x.save(); x.filter = 'blur(5px)'; x.translate(118 - 262 * 2.25, 1740 + 158 * 2.25); x.scale(2.25, 2.25); lenganLambai(x, 1, t * .72, 1, .2); x.restore(); selesaiNoir(x, t, .76, 640, 900);
  });
  adegan('k07b_sampul', (el, t, s) => {              // khusus sampul: tangan melambai di kiri, wajah pantulan tidak tertutup
    const x = ctx(el); ambil(x, 2.1, 640, 905, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, .84, { buka: 1.1, gelap: .35 }) }); }); x.save(); x.translate(150 - 262 * 2.1, 1500 + 158 * 2.1); x.scale(2.1, 2.1); lenganLambai(x, 1, .4267, 1); x.restore(); selesaiNoir(x, t, .8, 600, 900);
  });
  adegan('k07b_diam', (el, t, s) => {                // pantulan tetap di tempat, menatap; kepalanya pelan-pelan miring (tidak disebut)
    const x = ctx(el), lt = t - s.a; ambil(x, 2.1 + .2 * lt, 612, 880, () => { kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, .86, { buka: 1.1, miring: .3 * eio((lt - .3) / 1.1) }) }); }); selesaiNoir(x, t, .76, 600, 880);
  });
  adegan('k07b_mundur', (el, t, s) => {              // Tia mundur ke arah kamera (membesar); pantulan tidak ikut mengecil
    const x = ctx(el), lt = t - s.a, m = eo((lt + .05) / 1.2), L = Math.sin(lt * 7) * (1 - m); kamar7(x, t); cermin(x, t, { isi: () => pantul(x, t, .86, { buka: 1 }) }); tiaBelakang(x, 420 - 210 * m + L * 14, 1700 + 480 * m - Math.abs(L) * 16, .86 + .95 * m, t); selesaiNoir(x, t, .7, 620, 950);
  });
  adegan('k07b_maju', (el, t, s) => {                // pantulan melangkah maju di dalam kaca
    const x = ctx(el), lt = t - s.a, m = eo(lt / 1.5), L = Math.sin(lt * 7.5) * (1 - m); ambil(x, 1.22 + .05 * lt, 600, 1000, () => { kamar7(x, t); cermin(x, t, { isi: () => { x.save(); x.translate(L * 10, -Math.abs(L) * 12); pantul(x, t, .84 + .86 * m, { miring: .1 * m, buka: 1.05 }); x.restore(); } }); }); selesaiNoir(x, t, .74, 600, 900);
  });
  adegan('k07b_kaca', (el, t, s) => {                // wajah & dua telapak menempel di kaca dari dalam, kaca berembun oleh napas
    const x = ctx(el), lt = t - s.a, m = eo(lt / .3); kaca7(x, t); rambut7(x, 600, 960, 660, 900, t); bahu7(x); wajahTia(x, 600, 850, 2.75 + .14 * m + .05 * lt, t, { miring: .08, buka: 1.1, gelap: .4 }); telapakKaca(x, 205, 1210, 1.05 + .06 * m, 1, t); telapakKaca(x, 1000, 1190, 1.05 + .06 * m, -1, t); N.cahaya(x, 600, 1100, 250, '220,236,240', .3 + .18 * Math.sin(t * 2.2)); x.strokeStyle = 'rgba(220,240,246,.1)'; x.lineWidth = 90; x.beginPath(); x.moveTo(60, 900); x.lineTo(720, 0); x.stroke(); selesaiNoir(x, t, .78, 600, 880);
  });
  adegan('k07b_senyum', (el, t, s) => {              // wajah yang sama, pelan-pelan tersenyum terlalu lebar; mata tidak ikut tersenyum
    const x = ctx(el), lt = t - s.a; kaca7(x, t); bahu7(x, 1600); rambut7(x, 600, 980, 1080, 1500, t); x.save(); x.translate(600, 850); x.rotate(.1 * eio((lt - .1) / .9)); wajahTia(x, 0, 0, 4.5 + .16 * lt, t, { senyum: eio((lt - .15) / .85), buka: 1 + .2 * eio((lt - .15) / .8), gelap: .75 }); x.restore(); x.strokeStyle = 'rgba(220,240,246,.1)'; x.lineWidth = 90; x.beginPath(); x.moveTo(60, 900); x.lineTo(720, 0); x.stroke(); selesaiNoir(x, t, .82, 560, 900);
  });
  adegan('k07b_wajah', (el, t, s) => {               // HANTAMAN: wajah Tia yang lain, sudah di luar cermin, menerjang dengan senyum terlalu lebar
    const x = ctx(el), lt = t - s.a, m = eio(lt / .55), k = 3.5 + 1.2 * m + .15 * lt, gt = Math.sin(lt * 15) * 5 * (1 - cl(lt / .7)); N.langit(x, '#1d3a43', '#071013'); N.cahaya(x, 430, 760, 900, '165,212,224', .5); x.save(); x.translate(600 + gt, 830); x.rotate(-.1 + .32 * eio(lt / .6)); rambut7(x, 0, 40 * k / 4, 255 * k, 350 * k, t); x.save(); x.translate(0, 430 * k); x.scale(k, k); lengan7(x, -1, 0, t); lengan7(x, 1, 0, t); badan7(x); x.fillStyle = 'rgba(3,8,11,.42)'; x.fillRect(-300, -300, 600, 1200); { const gn = x.createLinearGradient(0, -370, 0, -270); gn.addColorStop(0, 'rgb(12,12,13)'); gn.addColorStop(1, 'rgb(78,70,64)'); x.fillStyle = gn; } x.beginPath(); x.moveTo(-34, -372); x.lineTo(34, -372); x.lineTo(50, -286); x.quadraticCurveTo(0, -250, -50, -286); x.fill(); x.restore(); wajahTia(x, 0, 0, k, t, { senyum: 1, pucat: .8, buka: 1.3, gelap: .6 }); x.restore(); const hl = cl((lt - 1.25) / .2); if (hl > 0) { x.fillStyle = `rgba(3,8,10,${.9 * hl})`; x.fillRect(0, 0, W, H); } selesaiNoir(x, t, .68, 560, 900, false);
  });
  adegan('k07b_belakang', (el, t, s) => {            // dua wajah yang sama: Tia ketakutan di depan, yang lain tersenyum tepat di belakang bahunya, makin mendekat
    const x = ctx(el), lt = t - s.a, m = eio(lt / 2.4); kamar7(x, t); N.cahaya(x, 300, 560, 760, '165,212,224', .5); tiaDepan(x, 800 - 60 * m, 1690 - 10 * m, 2.15, t, { senyum: 1, pucat: .75, buka: 1.25, miring: .1 + .16 * m, gelap: .8 }); x.fillStyle = 'rgba(3,7,10,.34)'; x.fillRect(0, 0, W, H); tiaDepan(x, 400, 2080, 2.35, t, { takut: 1, lirik: 3 * eo((lt - .8) / .3), gelap: .55 }); selesaiNoir(x, t, .72, 600, 900);
  });
  adegan('k07b_tukar', (el, t, s) => {               // GAMBAR AKHIR: komposisi sama dengan bingkai pertama — yang di luar melambai, yang terkurung di dalam kaca Tia yang menangis (tidak disebut)
    const x = ctx(el), lt = t - s.a; ambil(x, 1.13 + .03 * lt, 600, 1000, () => { kamar7(x, t); cermin(x, t, { isi: () => { pantul(x, t, 1.12, { takut: 1, gelap: .35, tekan: [138, -110] }); telapakKaca(x, 462, 1172 + 6 * Math.sin(t * 9), .5, 1, t); telapakKaca(x, 758, 1162 + 6 * Math.sin(t * 9 + 1.5), .5, -1, t); N.cahaya(x, 606, 1010, 90, '220,236,240', .3 + .16 * Math.sin(t * 5)); } }); tiaBelakang(x, 250, 1800, 1.22, t, { kiri: 0, lambai: eio((lt - .1) / .7) }); }); selesaiNoir(x, t, .66, 600, 950);
  });
  adegan('k07b_jari', (el, t, s) => {                // dari depan, dekat: wajah kembarannya tepat di samping telinga Tia; jarinya turun dari belakang bahu
    const x = ctx(el), lt = t - s.a, m = eo((lt + .1) / 1.1), g = Math.sin(t * 23) * 2; N.langit(x, '#24424c', '#0a171b'); N.cahaya(x, 260, 420, 860, '165,212,224', .5); x.save(); x.translate(850 - 46 * m, 640 + 10 * m); x.rotate(.16 + .16 * m); rambut7(x, 0, 110, 640, 880, t); wajahTia(x, 0, 0, 2.55, t, { senyum: 1, pucat: .8, buka: 1.25, lirik: -2.5, gelap: .8 }); x.restore(); x.fillStyle = 'rgba(3,7,10,.22)'; x.fillRect(0, 0, W, H);
    x.save(); x.translate(-190 + g, 60); rambut7(x, 600, 960, 660, 900, t); bahu7(x); wajahTia(x, 600, 850, 2.8, t, { takut: 1, lirik: 3.2 * eo((lt - .35) / .25), gelap: .5 }); x.restore();
    x.save(); x.beginPath(); x.moveTo(540, 1392); x.bezierCurveTo(770, 1440, 950, 1520, 1000, 1810); x.lineTo(1000, H); x.lineTo(400, H); x.lineTo(400, 1392); x.closePath(); x.clip(); tangan6(x, 800, 1230 + 34 * m, 1.6, .16, t, { kl: KP, lengan: 60, tekuk: [.5 - .3 * m, .4 - .3 * m, .5 - .3 * m, .6 - .3 * m], buka: .8 }); x.restore(); selesaiNoir(x, t, .74, 560, 900);
  });
  adegan('k07_pintu', (el, t, s) => {                // lorong ke pintu depan: jalan lari; di tepi kiri bahu & rambut kembarannya masuk bingkai
    const x = ctx(el), lt = t - s.a; ambil(x, 1.12 + .05 * lt, 600, 960, () => { lorongRumah(x, t, { hangat: .16, celah: .5 }); N.cahaya(x, 660, 900, 760, '165,212,224', .8); }); x.save(); x.translate(60 * eo(lt / 1.2) - 60, 0); rambut7(x, 90, 900, 420, 1100, t); x.fillStyle = '#04070a'; x.beginPath(); x.moveTo(-60, 1240); x.bezierCurveTo(260, 1260, 330, 1460, 340, H); x.lineTo(-60, H); x.fill(); x.restore(); selesaiNoir(x, t, .76, 640, 950);
  });
  // ===== NASKAH V3 (24 Des 2026, riset akar masalah): sudut "aku", K04-K06 =====
  adegan('k05c_kosong', (el, t, s) => {              // "sebelahku kosong": bantal Ibu penyok, selimutnya rata; anak itu duduk sendirian
    const x = ctx(el), lt = t - s.a, z = 1.46 + .05 * lt; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-430, -1330); kamar5(x, t, { bayu: 'duduk', ibu: 'kosong' }); x.restore(); selesaiNoir(x, t, .8, 560, 950);
  });
  adegan('k05c_jawab', (el, t, s) => {               // GAMBAR AKHIR: tangannya turun dari mulut... lalu mulutnya mulai terbuka
    const x = ctx(el), lt = t - s.a, z = 1 + .035 * lt; x.save(); x.translate(620, 900); x.scale(z, z); x.translate(-620, -900); dekatBayu(x, t, { tutup: Math.max(.04, 1 - .96 * eio((lt - .35) / .75)), lirik: 4, mulut: 1.5 * eo((lt - (s.jawab || 1.75)) / .22) }); x.restore(); selesaiNoir(x, t, .8, 640, 900);
  });
  const jatuhBantal = (x, t, lt, L, o = {}) => {     // potongan kuku jatuh pelan ke bantal di samping wajah; L = [detik mendarat, x, y, putaran]
    const z = 1.3 + .035 * lt; x.save(); x.translate(470, 1000); x.scale(z, z); x.translate(-430, -1010);
    dekatBantal6(x, t, { melek: o.melek != null && lt > o.melek, kuku: () => { for (const [td, X, Y, r] of L) { const lama = o.lama || 1.9, f = cl((lt - td + lama) / lama), p = Math.pow(f, o.pangkat || 1.7), y0 = o.y0 == null ? 440 : o.y0, y = f < 1 ? y0 + (Y - y0) * p : Y - 15 * Math.sin(Math.PI * cl((lt - td) / .17)); if (f <= 0 && !o.dariAwal) continue; potongan(x, X + (1 - f) * 34 * Math.sin(f * 5), y, 2.2 + .5 * (1 - f), r + (o.putar == null ? 5.2 : o.putar) * (1 - f), { bayang: f >= 1 ? 1 : 0, a: 'rgb(255,246,216)', b: 'rgb(180,152,106)' }); } } });
    x.restore();
  };
  adegan('k06c_jatuh', (el, t, s) => {               // HOOK: potongan kuku jatuh pelan dari atas ke bantalku. DETAIL JANGGAL: ujung rambut panjang bergoyang di tepi atas
    const x = ctx(el), lt = t - s.a; jatuhBantal(x, t, lt, [[s.jatuh || 1.9, 262, 1186, .3]], { melek: (s.jatuh || 1.9) + .45, dariAwal: 1, y0: 850, pangkat: 1.35, putar: 1.5 }); x.save(); x.globalAlpha = .8; rambutUrai(x, 1010, -150 + 24 * Math.sin(t * .7), 250, 330, t, { n: 12, datar: 1 }); x.restore(); selesaiNoir(x, t, .7, 500, 1000);
  });
  adegan('k06c_tik', (el, t, s) => {                 // pura-pura tidur; tik... tik... tik: tiga potong lagi mendarat
    const x = ctx(el), lt = t - s.a, T = s.tik || [1.5, 2.1, 2.7]; jatuhBantal(x, t, lt, [[T[0], 214, 1196, .2], [T[1], 330, 1240, -.3], [T[2], 262, 1290, .6]], { lama: .5, y0: -260, pangkat: 1.3 }); selesaiNoir(x, t, .7, 500, 1000);
  });
  adegan('k06c_jendela', (el, t, s) => {             // kubuang ke luar jendela: tangan melempar dua potong ke gelap
    const x = ctx(el), lt = t - s.a, m = eo(lt / .42), b = eio((lt - .5) / .6); N.langit(x, '#1d3740', '#0a1519'); x.fillStyle = '#0c181c'; x.fillRect(150, 300, 900, 1080); x.save(); x.beginPath(); x.rect(186, 336, 828, 1008); x.clip(); N.langit(x, '#2d5763', '#0c1d23', 336, 1344); N.cahaya(x, 560, 640, 760, '185,222,230', .62); N.kabut(x, t, 520, 640, .4, '', 14, [0, 1]);
    x.fillStyle = '#071215'; x.beginPath(); x.moveTo(150, 1190); x.lineTo(380, 1040); x.lineTo(600, 1170); x.lineTo(820, 1010); x.lineTo(1060, 1180); x.lineTo(1060, 1360); x.lineTo(150, 1360); x.fill();
    for (const [d, vx, vy] of [[0, -170, -760], [.08, -420, -620]]) { const q = lt - .3 - d; if (q > 0) potongan(x, 620 + vx * q, 900 + vy * q + 640 * q * q, Math.max(.9, 3.1 - 1.5 * q), 5 * q + .4, { bayang: 0, a: 'rgb(255,248,222)', b: 'rgb(206,184,140)' }); } x.restore();
    x.fillStyle = '#122329'; for (const [X, w] of [[96, 74], [1030, 74]]) x.fillRect(X, 300, w, 1080); x.fillStyle = '#182c33'; x.fillRect(120, 1370, 960, 40); x.fillStyle = 'rgba(170,214,226,.3)'; x.fillRect(120, 1370, 960, 5);
    tangan6(x, 1010 - 270 * m + 120 * b, 1500 - 360 * m + 190 * b, 1.4, Math.PI - .62 + .1 * m, t, { kl: KD, lenganBaju: '#3d4048', lengan: 900, tekuk: [.6 - .5 * m, .5 - .45 * m, .5 - .4 * m, .5 - .35 * m] }); selesaiNoir(x, t, .74, 600, 950);
  });
  adegan('k06c_sadar', (el, t, s) => {               // "dari tadi kukunya jatuh... dari atas": matanya naik pelan; rambut panjang turun di depannya
    const x = ctx(el), lt = t - s.a, d = s.atas || 2.6, m = eio((lt - d + .25) / .8); N.langit(x, '#24444e', '#091418'); N.cahaya(x, 980, 620, 900, '165,212,226', .52); sari(x, 400, 1800, 2.05, t, { lirik: 3 - 2 * m, turunMata: -6 * m, rot: -.17 * m, belalak: m > .4 }); x.save(); rambutUrai(x, 935, -760 + 720 * eio((lt - d + 1.1) / 1.5), 210, 700, t, { n: 12, datar: 1 }); x.restore(); selesaiNoir(x, t, .78, 620, 850);
  });

  // ---------- K04 v3: hujan, daster hangat, rambut, bedak ----------
  const uap = (x, cx, cy, k, t, a) => { x.save(); x.filter = 'blur(16px)'; x.lineCap = 'round'; for (let i = 0; i < 5; i++) { const f = ((t * .42 + i * .2) % 1), X = cx + (i - 2) * 34 * k + Math.sin(t * 1.3 + i * 2 + f * 4) * 26 * k; x.globalAlpha = a * Math.sin(Math.PI * f); x.strokeStyle = 'rgb(214,232,236)'; x.lineWidth = (26 + 34 * f) * k; x.beginPath(); x.moveTo(X, cy - 300 * f * k); x.quadraticCurveTo(X + 30 * k * Math.sin(i + t), cy - (300 * f + 60) * k, X - 14 * k, cy - (300 * f + 130) * k); x.stroke(); } x.restore(); };
  const tanganKain = (x, px, py, k, t, o = {}) => tangan6(x, px, py, k, Math.PI / 2 + (o.rot || .16), t, { kl: KD, lenganBaju: '#27424a', lengan: 760, tekuk: o.tekuk || [.12, .08, .1, .16] });
  adegan('k04c_hujan', (el, t, s) => {               // HOOK & GAMBAR AKHIR: hujan malam; dasterku di jemuran kering, uap hangat keluar dari kerahnya; tanganku menyentuhnya
    const x = ctx(el), lt = t - s.a, m = eo((lt - (s.tangan == null ? .1 : s.tangan)) / .7), a = Math.sin(t * 1.1) * 14; halamanZoom(x, 1.62 + .03 * lt, 600, 1090, () => { halaman(x, t); N.hujan(x, t, .5, 1900); daster(x, 600, 836, .8, t, { jepit: 1, ayun: a, isi: .62 + .14 * Math.sin(t * 2.1) }); uap(x, 600, 850, .62, t, .5); });
    x.save(); x.beginPath(); x.rect(0, 0, 250, H); x.rect(930, 0, 270, H); x.clip(); N.hujan(x, t + 3.1, .34, 2100); x.restore(); tanganKain(x, 1260 - 440 * m, 1010, 1.12, t, { rot: .2 }); selesaiNoir(x, t, .76, 600, 980);
  });
  adegan('k04c_hangat', (el, t, s) => {              // lebih dekat: kainnya mengembang seperti bernapas di bawah telapakku
    const x = ctx(el), lt = t - s.a, n = Math.sin(lt * 2.6); halamanZoom(x, 2.75 + .1 * lt, 640, 985, () => { halaman(x, t); N.hujan(x, t, .4, 1900); daster(x, 600, 836, .8, t, { jepit: 1, ayun: 6 * n, isi: .85 + .35 * n }); }); uap(x, 560, 760, 1.5, t, .5); tanganKain(x, 830 + 10 * n, 1040, 1.62, t, { rot: .12, tekuk: [.05, .02, .04, .1] }); selesaiNoir(x, t, .8, 600, 960);
  });
  adegan('k04c_rambut', (el, t, s) => {              // di kerahnya ada rambut panjang: kujepit, kutarik... tidak habis-habis
    const x = ctx(el), lt = t - s.a, m = eio((lt - .35) / 2.1), px = 690 + 150 * m, py = 940 - 170 * m; N.langit(x, '#1b3a43', '#0a171b'); N.cahaya(x, 420, 420, 900, '165,212,222', .5); daster(x, 560, 740, 3.25, t, { isi: 1, ayun: 6, seed: 41 }); x.save(); x.lineCap = 'round';
    for (let i = 0; i < 9; i++) { const f = i / 8 - .5, sw = Math.sin(t * .9 + i) * 12; x.strokeStyle = i % 3 ? '#040607' : '#10191c'; x.lineWidth = 5 - Math.abs(f) * 3; x.beginPath(); x.moveTo(560 + f * 210, 770); x.bezierCurveTo(540 + f * 300 + sw, 980, 480 + f * 380 - sw, 1250, 470 + f * 420 + sw * 1.6, 1500 + (i * 37) % 160); x.stroke(); }
    for (const [d, w] of [[0, 6], [10, 4], [-9, 4]]) { x.strokeStyle = '#030506'; x.lineWidth = w; x.beginPath(); x.moveTo(600 + d, 776); x.bezierCurveTo(630 + d, 900 + 40 * (1 - m), px - 130, py + 110 * (1 - m) + 34, px + 4, py + d * .3); x.stroke(); } x.strokeStyle = '#05080a'; x.lineWidth = 4; for (const d of [0, 16]) { x.beginPath(); x.moveTo(px + 6, py); x.bezierCurveTo(px + 20 + d, py + 160, px - 40 + d + 20 * Math.sin(t * 1.4), py + 330, px - 10 + d, py + 380 + 210 * m); x.stroke(); } x.restore();
    tanganJepit(x, px, py, 1.05, -.12, { kl: KD, redup: 'rgb(118,84,66)' }); selesaiNoir(x, t, .8, 600, 900);
  });
  adegan('k04c_bedak', (el, t, s) => {               // lubang lengan dari dekat: bekas bedak putih berbentuk telapak bayi, butirnya masih melayang
    const x = ctx(el), lt = t - s.a, z = 1 + .05 * lt; x.save(); x.translate(600, 950); x.scale(z, z); x.translate(-600, -950); N.langit(x, '#1b3a43', '#0a171b'); N.cahaya(x, 420, 520, 900, '170,214,224', .5); daster(x, 1420, 190, 4.6, t, { isi: 1, ayun: 6 }); x.save(); x.translate(640, 800); x.rotate(-.5); x.fillStyle = 'rgba(244,247,244,.9)'; x.filter = 'blur(3px)'; x.beginPath(); x.moveTo(-46, 70); x.bezierCurveTo(-66, 30, -58, -14, -44, -30); x.lineTo(46, -34); x.bezierCurveTo(58, 0, 58, 50, 40, 74); x.quadraticCurveTo(0, 96, -46, 70); x.fill(); x.lineCap = 'round'; x.strokeStyle = 'rgba(244,247,244,.9)'; for (const [a, b, c, d, w] of [[-34, -34, -50, -104, 23], [-10, -40, -14, -128, 24], [16, -40, 22, -122, 24], [38, -34, 56, -96, 21], [-48, 34, -104, -6, 24]]) { x.lineWidth = w; x.beginPath(); x.moveTo(a, b); x.lineTo(c, d); x.stroke(); } x.restore();
    const r = rnd(63); x.fillStyle = 'rgb(240,246,244)'; for (let i = 0; i < 110; i++) { const a = r() * 6.28, d = 70 + r() * 210; x.globalAlpha = .16 + .5 * r() * (1 - d / 300); x.beginPath(); x.arc(640 + Math.cos(a) * d, 820 + Math.sin(a) * d * .8, 2 + 5 * r(), 0, 7); x.fill(); } for (let i = 0; i < 26; i++) { const f = (t * (.12 + .1 * r()) + r()) % 1; x.globalAlpha = .5 * Math.sin(Math.PI * f); x.beginPath(); x.arc(460 + r() * 380 + 20 * Math.sin(t + i), 860 + 520 * f, 2 + 2.4 * r(), 0, 7); x.fill(); } x.globalAlpha = 1; x.restore(); selesaiNoir(x, t, .8, 600, 900, false);
  });
  adegan('k04c_buka', (el, t, s) => {                // pintu kamar bayi kubuka
    const x = ctx(el), lt = t - s.a, z = 1.5 + .22 * eo(lt / 1.4); x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-600, -900); lorongBayi(x, t, { celah: .35 + .65 * eio((lt - .1) / .7) }); x.restore(); selesaiNoir(x, t, .76, 620, 950);
  });
  adegan('k04c_tidur', (el, t, s) => {               // bayiku masih tidur
    const x = ctx(el), lt = t - s.a, z = 1.55 + .06 * lt; x.save(); x.translate(600, 1080); x.scale(z, z); x.translate(-520, -1430); kamarBayi(x, t, 0); ranjangBayi(x, 560, 1700, 1.25, t); x.restore(); selesaiNoir(x, t, .78, 560, 1050);
  });
  adegan('k04c_jepit', (el, t, s) => {               // di luar: tali kosong dalam hujan, dua jepitan masih bergoyang
    const x = ctx(el), lt = t - s.a; halamanZoom(x, 2.5, 600, 880, () => { halaman(x, t, { jepitan: [] }); N.hujan(x, t, .5, 1900); x.fillStyle = '#d0bd92'; for (const X of [520, 680]) { x.save(); x.translate(X, TALI(X)); x.rotate(Math.sin(lt * 5.5 + X) * .6 * Math.exp(-lt * .45)); x.fillRect(-9, -16, 8, 62); x.fillRect(2, -16, 8, 62); x.fillStyle = '#6d5c3c'; x.fillRect(-10, 4, 21, 6); x.fillStyle = '#d0bd92'; x.restore(); } }); N.hujan(x, t + 2, .3, 2200); selesaiNoir(x, t, .8, 600, 950);
  });
  adegan('k04c_kepala', (el, t, s) => {              // kuyang: cuma kepala, melayang di hujan
    const x = ctx(el), lt = t - s.a; halaman(x, t, { bx: 600 }); N.hujan(x, t, .4, 1900); kepalaUrai(x, 600 + Math.sin(t * .7) * 30, 820 + Math.sin(t * 1.3) * 22 - 14 * lt, 1.75 + .05 * lt, t, { panjang: 330, wajah: false, miring: .16 * Math.sin(t * .9) }); N.kabut(x, t, 1180, 500, .35, '', 26, [2]); selesaiNoir(x, t, .74, 600, 950);
  });
  const bungkusBayi = (x, cx, cy, k, t) => { x.save(); x.translate(cx, cy); x.rotate(.12 + Math.sin(t * 1.2) * .03); x.scale(k, k); const g = x.createLinearGradient(0, -90, 0, 110); g.addColorStop(0, 'rgb(206,212,204)'); g.addColorStop(1, 'rgb(92,102,104)'); x.fillStyle = g; x.beginPath(); x.moveTo(-190, -10); x.bezierCurveTo(-190, -110, -60, -120, 40, -92); x.bezierCurveTo(160, -60, 230, 10, 214, 62); x.bezierCurveTo(190, 120, -120, 130, -190, -10); x.fill(); x.strokeStyle = 'rgba(0,0,0,.2)'; x.lineWidth = 6; for (const q of [0, 60, 120]) { x.beginPath(); x.moveTo(-30 + q, -92 + q * .28); x.quadraticCurveTo(10 + q, 10, -20 + q, 100 - q * .12); x.stroke(); }
    x.translate(-112, -26); x.rotate(-.3); const gk = x.createRadialGradient(12, -8, 6, 0, 0, 62); gk.addColorStop(0, 'rgb(196,150,120)'); gk.addColorStop(1, 'rgb(104,72,56)'); x.fillStyle = '#17120f'; x.beginPath(); x.ellipse(-4, -6, 58, 54, 0, 0, 7); x.fill(); x.fillStyle = gk; x.beginPath(); x.ellipse(6, 2, 50, 47, 0, 0, 7); x.fill(); x.strokeStyle = 'rgba(30,16,12,.85)'; x.lineWidth = 4; x.lineCap = 'round'; for (const [a, w] of [[-10, 10], [24, 9]]) { x.beginPath(); x.arc(a, 0, w, .4, 2.7); x.stroke(); } x.strokeStyle = 'rgba(120,52,44,.8)'; x.beginPath(); x.moveTo(0, 26); x.quadraticCurveTo(8, 31, 17, 25); x.stroke(); x.restore(); };
  adegan('k04c_gendong', (el, t, s) => {             // TWIST: daster berkepala tanpa tangan; rambutnya keluar dari lubang lengan dan menggendong bayiku
    const x = ctx(el), lt = t - s.a, z = 1.04 + .05 * lt, ay = Math.sin(t * 1.2), rt = .035 * ay; x.save(); x.translate(600, 1000); x.scale(z, z); x.translate(-600, -1000); kamarBayi(x, t, 0, { gantung: false }); x.translate(600, 760); x.rotate(rt); x.translate(-600, -760); daster(x, 600, 700, 1.42, t, { isi: 1, ayun: 16 * ay });
    x.save(); x.lineCap = 'round'; for (const a of [-1, 1]) for (let i = 0; i < 10; i++) { const o = (i - 4.5) * 5; x.strokeStyle = i % 4 ? '#040607' : '#131d21'; x.lineWidth = 13 - i * .5; x.beginPath(); x.moveTo(600 + a * (292 + o * .3), 985 + o); x.bezierCurveTo(600 + a * (360 + o), 1120 + o, 600 + a * (300 + o), 1290 + o + 6 * ay, 600 + a * 40, 1262 + o * 1.1); x.stroke(); } x.restore();
    bungkusBayi(x, 600, 1150, 1.22, t); x.save(); x.lineCap = 'round'; for (const a of [-1, 1]) for (let i = 0; i < 4; i++) { x.strokeStyle = '#040607'; x.lineWidth = 9 - i; x.beginPath(); x.moveTo(600 + a * (258 + i * 8), 1206 + i * 10); x.bezierCurveTo(600 + a * 190, 1178 + i * 16 + 5 * ay, 600 + a * 120, 1196 + i * 18, 600 + a * (46 + i * 12), 1214 + i * 17); x.stroke(); } x.restore();
    x.fillStyle = '#030506'; x.beginPath(); x.moveTo(552, 590); x.lineTo(545, 736); x.lineTo(655, 736); x.lineTo(648, 590); x.fill(); kepalaUrai(x, 600 - 10, 540, 1.5, t, { miring: -.2 + .05 * ay, panjang: 300, wajah: false, mata: .85 }); x.restore(); selesaiNoir(x, t, .74, 600, 980);
  });
  adegan('k06c_dua', (el, t, s) => {                 // balik lagi... jadi dua: potongan kedua mendarat tepat di katanya
    const x = ctx(el), lt = t - s.a, d = s.jatuh || 1, f = cl((lt - d + .3) / .3); kain6(x, t, { seed: 33 }); potongan(x, 430, 890, 3.1, -.15); if (f > 0) potongan(x, 760, 260 + 720 * f * f, 3.1, .12 + 3 * (1 - f), { bayang: f > .98 ? 1 : 0 }); selesaiNoir(x, t, .84, 600, 950);
  });
  adegan('k04c_angkat', (el, t, s) => {              // jemuran diangkat sebelum magrib: langit jingga, tanganku menarik dasternya dari tali
    const x = ctx(el), lt = t - s.a, m = eio((lt - (s.tarik || .55)) / 1.25), g0 = eo(lt / .7); halamanZoom(x, 1.62, 600, 1090, () => { halaman(x, t); x.save(); x.globalCompositeOperation = 'overlay'; const g = x.createLinearGradient(0, 300, 0, 1500); g.addColorStop(0, 'rgba(255,150,70,.75)'); g.addColorStop(.6, 'rgba(255,120,60,.6)'); g.addColorStop(1, 'rgba(120,50,30,.5)'); x.fillStyle = g; x.fillRect(0, 0, W, H); x.restore(); daster(x, 600 + 620 * m, 836 + 90 * m, .8, t, { jepit: m < .02 ? 1 : 0, ayun: 60 * m, rot: -.18 * m }); });
    tanganKain(x, 1160 - 330 * g0 + 1000 * m, 990 + 140 * m, 1.12, t, { rot: .2 }); selesaiNoir(x, t, .74, 600, 980);
  });
})();
