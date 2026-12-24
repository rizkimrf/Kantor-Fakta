/* Tab KALENDER Kantor Radio Kentongan (Bos 25 Des 2026, 00.45: "kalender ... agar bisa disalin dan ditandai progresnya"). Disajikan sebagai kalender.js, dimuat sebelum skrip utama.
   Data: kantor/kalender (ditulis Ken) · progres/<id> (ditandai Bos) · unggah_manual/<folder>_<platform> (dibaca sesi evaluasi 18.17). */
let KAL = null, PROGRES = {};
const TEKS_KAL = {}, BUKA_KAL = {}, LANGKAH = ["Naskah", "Suara", "Render", "QC", "Siap upload", "Tayang"], PLAT_KAL = ["youtube", "tiktok", "instagram", "facebook"];
{ const g = document.createElement("style"); g.textContent = `
.ktgl{margin:20px 0 8px;font-size:17px}
.katas{display:flex;gap:10px;align-items:baseline}
.kjam{flex:none;color:var(--redup);font-size:13px;font-variant-numeric:tabular-nums}
.kst{display:flex;gap:10px;align-items:center;margin-top:8px}
.klangkah,.kplat{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.klangkah button{padding:10px 11px;font-size:12.5px;background:transparent;color:var(--redup)}
.klangkah button.klewat{color:var(--hijau);border-color:rgba(123,199,154,.4)}
.klangkah button[aria-pressed="true"]{background:var(--teks);color:#14222A;border-color:var(--teks)}
.kplat button{flex:1 1 calc(50% - 6px);padding:11px 8px}
.kplat button[aria-pressed="true"]{background:rgba(123,199,154,.16);border-color:var(--hijau);color:var(--hijau)}
.ksalin{border:1px solid var(--garis);border-radius:10px;padding:10px 12px;margin-top:10px}
.ksalin>div{display:flex;justify-content:space-between;align-items:center;gap:10px}
.ksalin p{margin:8px 0 0;white-space:pre-line;overflow-wrap:anywhere}
.ksalin button{flex:none;background:var(--teal);border-color:var(--teal);color:#fff;min-width:92px}
.kbuka{margin-top:10px}.kbuka>summary{cursor:pointer;padding:10px 0;font-weight:600;font-size:14px}
.kjudul{margin:14px 0 0;font-weight:600;font-size:13px;color:var(--redup)}`; document.head.append(g); }
const hariWITA = (n = 0) => new Date(Date.now() + 288e5 + n * 864e5).toISOString().slice(0, 10);
function tglKal(s){ const d = new Date(s + "T00:00:00Z"), t = `${["Min","Sen","Sel","Rab","Kam","Jum","Sab"][d.getUTCDay()]} ${d.getUTCDate()} ${["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"][d.getUTCMonth()]}`; return s === hariWITA() ? "Hari ini · " + t : s === hariWITA(1) ? "Besok · " + t : t; }
const kunciPlat = (x, pl) => idDoc(x.folder || x.id) + "_" + pl, sudahKal = x => PLAT_KAL.filter(pl => SUDAH[kunciPlat(x, pl)]).length;
function tahapKal(x){ if (sudahKal(x) === 4) return "Tayang"; const p = PROGRES[idDoc(x.id)]; return p && LANGKAH.includes(p.tahap) && String(p.waktu) > String(x.tahap_waktu || "") ? p.tahap : x.tahap || "Naskah"; }
function isiKal(){ // kalender Ken + video siap unggah lain yang belum masuk kalender, supaya tidak ada yang hilang
  const vid = {}; (DATA.video || []).forEach(v => { vid[v.folder] = v; });
  const L = ((KAL && KAL.daftar) || []).map(x => Object.assign({video_url:(vid[x.folder] || {}).video_url, thumb_url:(vid[x.folder] || {}).thumb_url}, x)), ada = new Set(L.map(x => x.folder));
  (DATA.video || []).filter(x => ["disetujui", "terjadwal"].includes(x.tahap) && (x.manual || []).length && !ada.has(x.folder)).forEach(x => { const p = x.paket || {}, y = p.youtube || {};
    L.push({id:x.folder, folder:x.folder, tanggal:hariWITA(), jam:"", judul:x.judul || x.folder, tahap:"Siap upload", catatan:x.jadwal_teks || "", video_url:x.video_url, thumb_url:x.thumb_url,
      teks:[["Judul YouTube", y.judul], ["Deskripsi YouTube", y.deskripsi], ["Komentar tersemat", x.komentar_sematan], ["Caption TikTok", (p.tiktok || {}).caption], ["Caption Instagram & Facebook", (p.instagram || p.facebook || {}).caption]].filter(t => t[1])}); });
  return L.sort((a, b) => (a.tanggal + (a.jam || "")).localeCompare(b.tanggal + (b.jam || ""))); }
function siapUnggah(){ return isiKal().filter(x => tahapKal(x) === "Siap upload"); }
function blokSalin(k, nama, t){ TEKS_KAL[k] = String(t); return `<div class="ksalin"><div><b>${esc(nama)}</b><button onclick="salinKal(this,'${k}')">Salin</button></div><p>${esc(t)}</p></div>`; }
function bukaKal(k, judul, isi){ return `<details class="kbuka" ${BUKA_KAL[k] ? "open" : ""} ontoggle="BUKA_KAL['${k}']=this.open"><summary>${esc(judul)}</summary>${isi}</details>`; }
function kartuKal(x){
  const id = idDoc(x.id), th = tahapKal(x), i = LANGKAH.indexOf(th), n = sudahKal(x), f = esc(x.folder || x.id);
  const teks = (x.teks || []).map((t, j) => blokSalin(id + "-t" + j, t[0], t[1])).join(""), dukung = (x.pendukung || []).map((t, j) => blokSalin(id + "-p" + j, t[0], t[1])).join("");
  const unduh = x.video_url || x.thumb_url ? `<div class="baris">${x.video_url ? `<button onclick="unduhVideo('${esc(x.video_url)}','${f}.mp4')">Unduh video</button>` : ""}${x.thumb_url ? `<button onclick="unduhVideo('${esc(x.thumb_url)}','${f}-sampul.png')">Unduh sampul</button>` : ""}</div>` : "";
  return `<div class="kartu"><div class="katas">${x.jam ? `<span class="kjam">${esc(x.jam)} WITA</span>` : ""}<span class="vjudul">${esc(x.judul)}</span></div>
    <div class="kst"><span class="pill ${th === "Tayang" ? "hijau" : i >= 2 ? "kuning" : ""}">${esc(th)}</span><span class="meta">${n}/4 platform</span></div>
    <div class="klangkah" role="group" aria-label="Progres ${esc(x.judul)}">${LANGKAH.map((t, j) => `<button class="${j < i ? "klewat" : ""}" aria-pressed="${j === i}" onclick="langkahKal('${id}','${t}')">${t}</button>`).join("")}</div>
    ${x.catatan ? `<p class="meta" style="margin:10px 0 0">${esc(x.catatan)}</p>` : ""}${unduh}
    ${teks ? (i >= 2 && i < 5 ? teks : bukaKal(id + "-teks", i < 2 ? "Teks unggah (draf)" : "Teks unggah", teks)) : ""}${dukung ? bukaKal(id + "-dukung", "Threads, Story, dan balasan komentar", dukung) : ""}
    ${i >= 2 ? `<p class="kjudul">Sudah diunggah di</p><div class="kplat">${PLAT_KAL.map(pl => { const s = !!SUDAH[kunciPlat(x, pl)]; return `<button aria-pressed="${s}" onclick="platKal('${f}','${pl}')">${s ? "✓ " : ""}${NAMA_PLAT[pl]}</button>`; }).join("")}</div>
    <p class="meta" style="margin:10px 0 0">Saat unggah: nyalakan label konten AI, pilih "Tidak dibuat untuk anak-anak".</p>` : ""}</div>`;
}
function renderKalender(){
  const el = document.getElementById("kalender"); if (!el) return; const L = isiKal(), kini = hariWITA(); let h;
  if (!L.length) h = `<div class="kosong">${db === false ? "Buka halaman ini dari akun Claude Bos supaya kalendernya tampil." : KAL || terhubung ? "Belum ada jadwal." : "Memuat kalender…"}</div>`;
  else {
    const aktif = L.filter(x => tahapKal(x) !== "Tayang"), tayang = L.filter(x => tahapKal(x) === "Tayang").reverse(), akhir = aktif.reduce((a, x) => x.tanggal > a ? x.tanggal : a, kini), lewat = aktif.filter(x => x.tanggal < kini), hari = new Set(aktif.filter(x => x.tanggal >= kini).map(x => x.tanggal));
    for (let i = 0; i < 14 && hariWITA(i) <= akhir; i++) hari.add(hariWITA(i));   // hari kosong ikut tampil supaya ketahuan
    const lama = a => a.map(x => `<div class="meta" style="margin:12px 0 6px">${esc(tglKal(x.tanggal))}</div>` + kartuKal(x)).join("");
    h = (KAL && KAL.catatan ? `<p class="meta" style="margin:4px 0 0">${esc(KAL.catatan)}</p>` : "") + (lewat.length ? bukaKal("lewat", `Hari sebelumnya, belum ditandai (${lewat.length})`, lama(lewat)) : "") + [...hari].sort().map(t => { const a = aktif.filter(x => x.tanggal === t); return `<h2 class="ktgl">${esc(tglKal(t))}</h2>` + (a.map(kartuKal).join("") || `<div class="kosong">${tayang.some(x => x.tanggal === t) ? "Semua sudah tayang." : "Belum ada cerita."}</div>`); }).join("")
      + (tayang.length ? `<div style="margin-top:20px">${bukaKal("tayang", `Sudah tayang (${tayang.length})`, lama(tayang))}</div>` : ""); }
  if (el._h !== h){ el.innerHTML = h; el._h = h; }
}
function salinKal(b, k){ salinTeks(TEKS_KAL[k] || ""); b.textContent = "Tersalin"; clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = "Salin"; }, 1600); }
async function langkahKal(id, t){
  if (!db){ toast("Belum terhubung ke penyimpanan kantor."); return; }
  const lama = PROGRES[id], baru = {tahap:t, waktu:new Date().toISOString()}; PROGRES[id] = baru; renderPanel();
  try { await db.collection("progres").doc(id).set(baru); toast("Ditandai: " + t + "."); } catch(e){ if (lama) PROGRES[id] = lama; else delete PROGRES[id]; renderPanel(); toast("Gagal menyimpan, coba lagi."); }
}
function platKal(folder, pl){
  if (!SUDAH[idDoc(folder) + "_" + pl]){ tandaiUnggah(idDoc(folder), folder, pl); return; }
  bukaLembar(`<h3>${NAMA_PLAT[pl]} sudah ditandai</h3><p class="meta">Batalkan tandanya kalau ternyata belum diunggah.</p><div class="baris"><button class="tidak" onclick="batalPlat('${esc(folder)}','${pl}')">Batalkan tanda</button></div>`);
}
async function batalPlat(folder, pl){ const k = idDoc(folder) + "_" + pl; tutupLembar(); try { await db.collection("unggah_manual").doc(k).delete(); delete SUDAH[k]; renderPanel(); toast("Tanda dibatalkan."); } catch(e){ toast("Gagal membatalkan, coba lagi."); } }
