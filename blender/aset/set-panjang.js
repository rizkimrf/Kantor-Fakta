// SET VIDEO PANJANG 16:9 Radio Kentongan (Kiki, 15 Des 2026) — gaya sama dengan cetakan Shorts:
// garis tepi tebal #0A1418, warna datar, palet teal malam / amber lampu / merah ON AIR / krem.
// Tiap set dipecah jadi lapisan (latar jauh, tengah, depan) supaya Blender memberi paralaks.
// Pemakaian: SET_PANJANG[nama]() -> string <svg> 1920x1080 (atau ukuran yang ditulis di fungsinya).
(function (root) {
  const K = "#0A1418";
  const g = (w = 8) => `stroke="${K}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const svg = (isi, w = 1920, h = 1080, defs = "") => `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>${defs}</defs>${isi}</svg>`;
  let seed = 7; const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const hujanGaris = (n, x0, x1, y0, y1, a = .22) => { let s = ""; for (let i = 0; i < n; i++) { const x = x0 + rnd() * (x1 - x0), y = y0 + rnd() * (y1 - y0), l = 30 + rnd() * 50; s += `<path d="M${x} ${y} l${-l * .18} ${l}" stroke="rgba(200,225,235,${a})" stroke-width="2.5"/>`; } return s; };
  const kelapa = (x, y, s, w = "#0C1B22") => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 Q20 -160 -10 -330" fill="none" stroke="${w}" stroke-width="16"/>${[-150, -100, -40, 30, 90, 150].map(a => `<path d="M-10 -330 Q${Math.cos(a * Math.PI / 180) * 90} ${-330 - 60 + Math.abs(a) * .3} ${Math.cos(a * Math.PI / 180) * 170} ${-330 + 40 + Math.abs(a) * .5}" fill="none" stroke="${w}" stroke-width="14"/>`).join("")}</g>`;
  const pisang = (x, y, s, w) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 0 V-260" stroke="${w}" stroke-width="22"/>${[[-1, -240], [1, -220], [-1, -170], [1, -130]].map(([d, yy]) => `<path d="M0 ${yy} Q${d * 120} ${yy - 90} ${d * 260} ${yy - 10} Q${d * 140} ${yy + 10} 0 ${yy + 20} Z" fill="${w}"/>`).join("")}</g>`;
  const papan = (x, y, w, h, c1, c2, n) => { let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c1}" ${g(8)}/>`; for (let i = 1; i < n; i++) s += `<path d="M${x + i * w / n} ${y} V${y + h}" stroke="${c2}" stroke-width="5"/>`; return s; };
  const jam = (cx, cy, r, mnt = 13, jm = 1) => { const ah = (jm + mnt / 60) * 30, am = mnt * 6; const h = (a, l, w) => `<line x1="${cx}" y1="${cy}" x2="${cx + Math.sin(a * Math.PI / 180) * l}" y2="${cy - Math.cos(a * Math.PI / 180) * l}" stroke="${K}" stroke-width="${w}" stroke-linecap="round"/>`; return `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#EDE6D6" ${g(10)}/>${[...Array(12)].map((_, i) => `<line x1="${cx + Math.sin(i * Math.PI / 6) * r * .78}" y1="${cy - Math.cos(i * Math.PI / 6) * r * .78}" x2="${cx + Math.sin(i * Math.PI / 6) * r * .9}" y2="${cy - Math.cos(i * Math.PI / 6) * r * .9}" stroke="${K}" stroke-width="5"/>`).join("")}${h(ah, r * .5, 10)}${h(am, r * .75, 7)}<circle cx="${cx}" cy="${cy}" r="8" fill="${K}"/>`; };
  const kentongan = (x, y, s, nyala = 0) => `<g transform="translate(${x} ${y}) scale(${s})" ${g(9)}>
    <path d="M0 -260 V-10" fill="none" stroke="#6B4A2E" stroke-width="10"/>
    <rect x="-80" y="0" width="160" height="470" rx="70" fill="#B8913E"/>
    <path d="M-80 70 H80 M-80 400 H80" fill="none" stroke="#7A5A2A" stroke-width="9"/>
    <rect x="-16" y="110" width="32" height="250" rx="16" fill="#1A120C"/>
    <path d="M-60 0 Q0 -30 60 0" fill="none"/>
    <path d="M70 120 q40 40 10 110" fill="none" stroke="#D7263D" stroke-width="9"/>
    ${nyala ? `<ellipse cx="0" cy="235" rx="140" ry="300" fill="rgba(255,190,90,${nyala})" stroke="none"/>` : ""}</g>`;

  const S = {};
  // ================= GANG KAMPUNG MALAM (hujan) =================
  S.gang_langit = () => svg(`
    <rect width="1920" height="1080" fill="url(#lg)"/>
    <circle cx="1460" cy="170" r="70" fill="#EDE6D6" opacity=".22"/><circle cx="1460" cy="170" r="160" fill="#EDE6D6" opacity=".05"/>
    <path d="M1180 200 Q1300 120 1420 190 Q1520 140 1640 210 Q1760 180 1820 240 L1180 250 Z" fill="#10262E" opacity=".9"/>
    <path d="M100 160 Q260 90 420 150 Q560 110 700 170 L100 190 Z" fill="#10262E" opacity=".8"/>
    <path d="M0 640 L0 560 L140 560 L180 520 L300 520 L340 560 L520 560 L560 500 L700 500 L740 560 L900 570 L960 540 L1020 570 L1200 560 L1240 510 L1380 510 L1420 560 L1600 560 L1640 520 L1780 520 L1820 560 L1920 560 L1920 640 Z" fill="#0C1B22"/>
    ${kelapa(250, 560, .9)}${kelapa(1650, 560, 1.05)}${kelapa(1100, 570, .7)}
    ${hujanGaris(90, 0, 1920, 0, 600, .14)}`, 1920, 1080,
    `<linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#081820"/><stop offset=".6" stop-color="#16384A"/><stop offset="1" stop-color="#1D4556"/></linearGradient>`);

  S.gang_rumah = () => {
    const VX = 960, VY = 585;
    const rumahKiri = (x0, x1, top0, warna, lampu) => {
      const k = (x) => (x - VX) / (x0 - VX); const y0b = 1080, ya = VY + (y0b - VY) * k(x1);
      const t0 = top0, t1 = VY + (top0 - VY) * k(x1);
      let s = `<path d="M${x0} ${y0b} L${x1} ${ya} L${x1} ${t1} L${x0} ${t0} Z" fill="${warna}" ${g(8)}/>`;
      for (let i = 1; i < 6; i++) { const xx = x0 + (x1 - x0) * i / 6, kk = k(xx); s += `<path d="M${xx} ${VY + (y0b - VY) * kk} V${VY + (top0 - VY) * kk}" stroke="rgba(10,20,24,.45)" stroke-width="4"/>`; }
      const rx = x0 + (x1 - x0) * .3, rk = k(rx), rx2 = x0 + (x1 - x0) * .55, rk2 = k(rx2);
      if (lampu) s += `<path d="M${rx} ${VY + (top0 + 150 - VY) * rk} L${rx2} ${VY + (top0 + 150 - VY) * rk2} L${rx2} ${VY + (top0 + 330 - VY) * rk2} L${rx} ${VY + (top0 + 330 - VY) * rk} Z" fill="#E8913A" opacity=".85" ${g(6)}/>`;
      s += `<path d="M${x0 - 30} ${t0 - 10} L${x1 + 8} ${t1 - 6} L${x1 - 10} ${VY + (top0 - 120 - VY) * k(x1)} L${x0 - 30} ${top0 - 150} Z" fill="#3A4650" ${g(8)}/>`;
      return s;
    };
    const rumahKanan = (x0, x1, top0, warna, lampu) => rumahKiri(x0, x1, top0, warna, lampu);
    return svg(`
    <defs><radialGradient id="natr" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="rgba(255,170,80,.75)"/><stop offset="1" stop-color="rgba(255,170,80,0)"/></radialGradient></defs>
    <path d="M520 1080 L935 ${VY} L985 ${VY} L1400 1080 Z" fill="#1A2A30" ${g(6)}/>
    <path d="M700 1080 L948 ${VY + 5} M1220 1080 L972 ${VY + 5}" stroke="rgba(255,170,80,.25)" stroke-width="10"/>
    ${[...Array(9)].map((_, i) => `<path d="M${960 + (rnd() - .5) * 300} ${700 + i * 40} l${(rnd() - .5) * 30} 26" stroke="rgba(255,190,110,.35)" stroke-width="5"/>`).join("")}
    ${rumahKiri(0, 420, 330, "#2A3A40", true)}${rumahKiri(420, 720, 380, "#24343A", false)}${rumahKiri(720, 880, 470, "#2E3E44", true)}
    ${rumahKanan(1920, 1580, 360, "#24343A", false)}${rumahKanan(1580, 1180, 420, "#2A3A40", false)}${rumahKanan(1180, 1040, 490, "#24343A", true)}
    <g transform="translate(1300 560)" ${g(8)}>
      <path d="M-170 0 L0 -90 L170 0 Z" fill="#5A4030"/>
      <path d="M-140 0 V300 M140 0 V300 M-140 190 H140" fill="none" stroke="#6B4A2E" stroke-width="14"/>
      <rect x="-150" y="190" width="300" height="24" fill="#6B4A2E"/>
      <rect x="-120" y="-70" width="240" height="40" rx="6" fill="#EDE6D6"/><text x="0" y="-42" text-anchor="middle" font-family="P" font-size="26" fill="${K}" stroke="none">POS RONDA</text>
    </g>${kentongan(1300, 580, .28)}
    <path d="M1005 ${VY} V360" stroke="${K}" stroke-width="10"/><path d="M1005 365 h-40" stroke="${K}" stroke-width="8"/>
    <ellipse cx="966" cy="372" rx="22" ry="12" fill="#FFC98A" ${g(5)}/><circle cx="966" cy="420" r="150" fill="url(#natr)"/>
    <path d="M0 250 Q480 330 1005 362 Q1400 330 1920 290" fill="none" stroke="${K}" stroke-width="4" opacity=".8"/>
    <path d="M0 300 Q500 370 1005 380 Q1500 360 1920 340" fill="none" stroke="${K}" stroke-width="3" opacity=".6"/>`);
  };

  S.sosok = () => svg(`
    <defs><linearGradient id="tepi" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="rgba(255,190,110,.0)"/><stop offset=".85" stop-color="rgba(255,190,110,.0)"/><stop offset="1" stop-color="rgba(255,190,110,.35)"/></linearGradient></defs>
    <path d="M150 60 Q205 60 210 140 Q214 200 190 230 L235 300 Q262 560 250 980 L60 980 Q40 560 70 300 L112 230 Q88 200 92 140 Q96 60 150 60 Z" fill="#04080B"/>
    <path d="M150 60 Q205 60 210 140 Q214 200 190 230 L235 300 Q262 560 250 980 L60 980 Q40 560 70 300 L112 230 Q88 200 92 140 Q96 60 150 60 Z" fill="url(#tepi)"/>
    <path d="M92 120 Q70 300 86 420 M208 120 Q236 300 220 430" fill="none" stroke="#04080B" stroke-width="26"/>`, 300, 1000);

  S.gang_depan = () => svg(`
    ${[0, 1, 2, 3, 4].map(i => `<rect x="${i * 56 - 10}" y="${520 + (i % 2) * 70 - i * 18}" width="46" height="700" rx="12" fill="${i % 2 ? '#5E5232' : '#6E6038'}" ${g(7)}/>`).join("")}
    <path d="M-20 700 L300 640 M-20 860 L300 800" stroke="#4A3F26" stroke-width="18"/>
    ${pisang(1860, 420, 1.5, "#0E2622")}
    <ellipse cx="1000" cy="1050" rx="420" ry="60" fill="rgba(255,170,80,.12)" stroke="rgba(10,20,24,.6)" stroke-width="6"/>
    <path d="M1100 380 Q1500 220 1940 240 L1940 0 L1300 0 Q1200 200 1100 380 Z" fill="#0E2622" opacity=".95"/>`);

  // ================= KENTONGAN POS RONDA (dekat) =================
  S.ken_latar = () => svg(`
    ${papan(-10, -10, 1940, 1100, "#33251A", "#1E150E", 16)}
    <rect x="-10" y="80" width="1940" height="70" fill="#5A4030" ${g(8)}/>
    <g transform="translate(330 330) rotate(-3)"><rect x="-160" y="-50" width="320" height="100" rx="8" fill="#D8C69A" ${g(7)}/><text x="0" y="16" text-anchor="middle" font-family="P" font-size="44" fill="${K}">POS RONDA</text><text x="0" y="40" text-anchor="middle" font-family="P" font-size="20" fill="#5A4030">RT 03</text></g>
    <rect width="1920" height="1080" fill="url(#rr)"/>
    <rect x="1560" y="150" width="360" height="930" fill="#0A1A20"/>${hujanGaris(40, 1560, 1920, 150, 1050, .3)}`, 1920, 1080,
    `<radialGradient id="rr" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="rgba(255,170,80,.18)"/><stop offset=".6" stop-color="rgba(8,14,18,.25)"/><stop offset="1" stop-color="rgba(4,9,12,.8)"/></radialGradient>`);
  S.ken_benda = () => svg(`
    ${kentongan(940, 300, 1.45)}
    <g transform="translate(1250 330) rotate(18)" ${g(8)}><circle cx="0" cy="-10" r="10" fill="#888"/><rect x="-14" y="0" width="28" height="360" rx="12" fill="#7A5A2A"/><ellipse cx="0" cy="370" rx="26" ry="30" fill="#5A4030"/></g>
    ${[...Array(10)].map(() => `<circle cx="${700 + rnd() * 600}" cy="${200 + rnd() * 700}" r="${3 + rnd() * 3}" fill="rgba(200,225,235,.4)"/>`).join("")}`);

  // ================= KARTU LOGO =================
  S.logo_kartu = (logo) => svg(`
    <rect width="1920" height="1080" fill="url(#lr)"/>
    ${[0, 1, 2].map(i => `<path d="M560 ${740 + i * 26} ${[...Array(40)].map((_, j) => `L${560 + j * 20} ${740 + i * 26 + Math.sin(j * .9 + i) * (14 - i * 4)}`).join(" ")}" fill="none" stroke="rgba(215,38,61,${.5 - i * .14})" stroke-width="3"/>`).join("")}
    ${logo ? `<image href="${logo}" x="810" y="170" width="300" height="300"/>` : ""}
    <text x="960" y="590" text-anchor="middle" font-family="L" font-weight="700" font-size="96" fill="#EDE6D6" style="letter-spacing:6px">RADIO KENTONGAN</text>
    <text x="960" y="690" text-anchor="middle" font-family="M" font-size="64" fill="#D7263D" style="letter-spacing:10px">101,3 FM</text>`, 1920, 1080,
    `<radialGradient id="lr" cx="50%" cy="45%" r="65%"><stop offset="0" stop-color="#1D4556"/><stop offset="1" stop-color="#04090C"/></radialGradient>`);

  // ================= STUDIO 16:9 =================
  S.studio_latar = (onair = 1) => svg(`
    <rect width="1920" height="1080" fill="url(#sl)"/>
    ${[0, 1, 2].map(r => [0, 1, 2, 3].map(c => `<rect x="${90 + c * 150}" y="${330 + r * 150}" width="132" height="132" rx="10" fill="#1F2E34" opacity=".6"/>`).join("")).join("")}
    ${jam(1135, 235, 78)}
    <rect x="720" y="120" width="300" height="96" rx="16" fill="${onair ? '#D7263D' : '#4A1A20'}" ${g(8)}/><text x="870" y="186" text-anchor="middle" font-family="P" font-size="54" fill="${onair ? '#fff' : '#8A5A60'}">ON AIR</text>
    ${onair ? `<ellipse cx="870" cy="168" rx="260" ry="120" fill="rgba(215,38,61,.18)"/>` : ""}
    <rect x="1250" y="120" width="560" height="520" rx="10" fill="#0B2229" ${g(14)}/>
    ${[...Array(14)].map(() => `<rect x="${1280 + rnd() * 500}" y="${420 + rnd() * 160}" width="${6 + rnd() * 8}" height="${6 + rnd() * 8}" fill="#E8913A" opacity="${.5 + rnd() * .5}"/>`).join("")}
    <path d="M1250 470 L1400 430 L1520 455 L1650 420 L1810 450 L1810 640 L1250 640 Z" fill="#081A20"/>
    ${hujanGaris(70, 1255, 1805, 125, 630, .32)}
    <path d="M1530 120 V640 M1250 380 H1810" stroke="${K}" stroke-width="12"/>
    <rect x="90" y="800" width="560" height="24" fill="#5A4030" ${g(6)}/>
    <g transform="translate(160 700)" ${g(7)}><rect width="190" height="100" rx="14" fill="#7A5A2A"/><circle cx="55" cy="50" r="30" fill="#3A2A1E"/><rect x="105" y="25" width="65" height="20" rx="4" fill="#EDE6D6"/></g>
    <g transform="translate(400 720)" ${g(7)}><rect width="170" height="80" rx="12" fill="#C9A24A"/><circle cx="45" cy="40" r="22" fill="#3A2A1E"/><rect x="85" y="25" width="65" height="14" rx="4" fill="#EDE6D6"/></g>`, 1920, 1080,
    `<radialGradient id="sl" cx="22%" cy="25%" r="85%"><stop offset="0" stop-color="#6A4A32"/><stop offset=".5" stop-color="#2A3438"/><stop offset="1" stop-color="#16384A"/></radialGradient>`);
  S.studio_meja = () => svg(`
    <path d="M-20 760 Q960 720 1940 760 L1940 1100 L-20 1100 Z" fill="#3A2A1E" ${g(10)}/>
    <path d="M-20 760 Q960 720 1940 760 L1940 800 Q960 762 -20 800 Z" fill="#5A4030" ${g(8)}/>
    <g transform="translate(250 790)" ${g(7)}><rect width="560" height="130" rx="14" fill="#2B2B33"/>${[0, 1, 2, 3, 4, 5, 6].map(i => `<rect x="${40 + i * 70}" y="30" width="10" height="80" fill="${K}" stroke="none"/><rect x="${28 + i * 70}" y="${40 + (i * 37) % 50}" width="34" height="20" rx="4" fill="#EDE6D6"/>`).join("")}<circle cx="520" cy="30" r="9" fill="#6FE06F"/><circle cx="520" cy="62" r="9" fill="#D7263D"/></g>
    <path d="M1900 160 L1580 300 L1240 440" fill="none" stroke="${K}" stroke-width="22"/><path d="M1900 160 L1580 300 L1240 440" fill="none" stroke="#3A3A44" stroke-width="12"/>
    <g transform="translate(1175 470) rotate(-14) scale(.8)" ${g(9)}><rect x="-70" y="-120" width="140" height="240" rx="70" fill="#3A3A44"/>${[...Array(6)].map((_, i) => `<path d="M-55 ${-80 + i * 32} H55" stroke="#22222A" stroke-width="6"/>`).join("")}<rect x="-80" y="100" width="160" height="40" rx="10" fill="#22222A"/></g>
        <g transform="translate(1520 800)" ${g(8)}><path d="M0 0 h150 v150 q0 40 -40 40 h-70 q-40 0 -40 -40 Z" fill="#EDE6D6"/><path d="M150 40 q60 0 60 50 q0 50 -60 50" fill="none"/><rect x="10" y="12" width="130" height="18" fill="#C9963A" stroke="none"/></g>
    <path d="M1560 760 q-30 -60 0 -110 q30 -50 0 -100 M1620 760 q-30 -60 0 -110 q30 -50 0 -100" fill="none" stroke="rgba(237,230,214,.35)" stroke-width="8"/>`);

  // ================= TERAS RUMAH KAYU (tamu) =================
  S.teras_latar = () => svg(`
    <rect width="1920" height="1080" fill="#081820"/>
    ${pisang(180, 760, 1.6, "#0C1E1C")}${pisang(470, 800, 1.2, "#0A1A18")}
    ${papan(620, 150, 1320, 800, "#4A3426", "#2E2018", 18)}
    <g ${g(9)}><rect x="760" y="260" width="300" height="560" fill="#3A2A1E"/><rect x="790" y="290" width="240" height="500" fill="#2E2118"/><circle cx="1000" cy="560" r="12" fill="#C9A24A"/></g>
    <g ${g(9)}><rect x="1260" y="300" width="420" height="300" fill="#2E2118"/><path d="M1470 300 V600" /><path d="M1280 340 H1450 M1280 400 H1450 M1280 460 H1450 M1280 520 H1450 M1490 340 H1660 M1490 400 H1660 M1490 460 H1660 M1490 520 H1660" stroke="#1E150E" stroke-width="6"/></g>
    <path d="M560 160 L1940 120 L1940 40 L520 90 Z" fill="#3A4650" ${g(9)}/>
    ${hujanGaris(60, 520, 1920, 160, 1040, .3)}
    ${[...Array(26)].map((_, i) => `<path d="M${560 + i * 54} 165 v${40 + rnd() * 70}" stroke="rgba(200,225,235,.45)" stroke-width="3"/>`).join("")}
    <path d="M520 940 L1940 940 L1940 1080 L380 1080 Z" fill="#5A4030" ${g(8)}/>${[...Array(8)].map((_, i) => `<path d="M${470 + i * 200} 1080 L${620 + i * 170} 940" stroke="#3A2A1E" stroke-width="5"/>`).join("")}
    <g transform="translate(1180 210)" ${g(6)}><path d="M0 -60 V0" fill="none"/><rect x="-28" y="0" width="56" height="80" rx="10" fill="rgba(255,190,110,.9)"/><rect x="-36" y="-8" width="72" height="14" rx="4" fill="#3A2A1E"/><rect x="-36" y="78" width="72" height="16" rx="4" fill="#3A2A1E"/></g>
    <circle cx="1180" cy="260" r="420" fill="url(#lt)"/>
    <g transform="translate(1260 820)" ${g(8)}><rect x="0" y="0" width="420" height="40" rx="6" fill="#6B4A2E"/><path d="M30 40 V120 M390 40 V120" fill="none" stroke="#6B4A2E" stroke-width="18"/></g>`, 1920, 1080,
    `<radialGradient id="lt" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="rgba(255,170,80,.38)"/><stop offset="1" stop-color="rgba(255,170,80,0)"/></radialGradient>`);
  S.teras_depan = () => svg(`
    <rect x="70" y="-20" width="130" height="1120" fill="#5A4030" ${g(9)}/><path d="M110 -20 V1100" stroke="#3A2A1E" stroke-width="6"/>
    <rect x="-20" y="900" width="1960" height="40" fill="#6B4A2E" ${g(8)}/>
    ${[...Array(16)].map((_, i) => `<rect x="${260 + i * 110}" y="940" width="34" height="160" fill="#5A4030" ${g(6)}/>`).join("")}`);

  // ================= END SCREEN (tempat elemen YouTube) =================
  S.endscreen = () => svg(`
    <rect width="1920" height="1080" fill="rgba(4,9,12,.55)"/>
    <text x="150" y="215" font-family="P" font-size="56" fill="#EDE6D6">SIARAN BERIKUTNYA</text>
    <path d="M150 240 H560" stroke="#D7263D" stroke-width="6"/>
    <rect x="150" y="300" width="720" height="405" rx="18" fill="rgba(255,255,255,.05)" stroke="rgba(237,230,214,.75)" stroke-width="5" stroke-dasharray="18 12"/>
    <rect x="950" y="300" width="720" height="405" rx="18" fill="rgba(255,255,255,.05)" stroke="rgba(237,230,214,.75)" stroke-width="5" stroke-dasharray="18 12"/>
    <text x="510" y="760" text-anchor="middle" font-family="P" font-size="34" fill="#FFB547">Kasus berikutnya</text>
    <text x="1310" y="760" text-anchor="middle" font-family="P" font-size="34" fill="#FFB547">Pilihan Warga</text>
    <text x="960" y="920" text-anchor="middle" font-family="L" font-weight="700" font-size="44" fill="#EDE6D6">Warga Yang Belum Tidur, radionya jangan dimatikan dulu.</text>`);

  root.SET_PANJANG = S;
})(typeof window !== "undefined" ? window : globalThis);
