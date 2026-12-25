/* Tab KALENDER Kantor Radio Kentongan (Bos 25 Des 2026, 00.45: "agar bisa disalin dan ditandai progresnya"; 02.43: tampilan menyatu, kartu membuka di tempat).
   Disajikan sebagai kalender.js, dimuat sebelum skrip utama. Data: kantor/kalender (ditulis Ken) · progres/<id> (ditandai Bos) · unggah_manual/<folder>_<platform> (dibaca sesi 18.17). */
let KAL = null, PROGRES = {}, SARING = "semua";
const TEKS_KAL = {}, LANGKAH = ["Naskah", "Suara", "Render", "QC", "Siap upload", "Tayang"], PLAT_KAL = ["youtube", "tiktok", "instagram", "facebook"], WARNA_ST = {"Siap upload":"kuning", Tayang:"hijau", Suara:"teal", Render:"teal", QC:"teal"};
const hariWITA = (n = 0) => new Date(Date.now() + 288e5 + n * 864e5).toISOString().slice(0, 10);
const HARI = ["Min","Sen","Sel","Rab","Kam","Jum","Sab"], BULAN = ["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"];
function tglPendek(s){ const d = new Date(s + "T00:00:00Z"); return s === hariWITA() ? "Hari ini" : s === hariWITA(1) ? "Besok" : `${d.getUTCDate()} ${BULAN[d.getUTCMonth()]}`; }
function tglKal(s){ const d = new Date(s + "T00:00:00Z"), t = `${HARI[d.getUTCDay()]} ${d.getUTCDate()} ${BULAN[d.getUTCMonth()]}`; return s === hariWITA() ? "Hari ini · " + t : s === hariWITA(1) ? "Besok · " + t : t; }
const kunciPlat = (x, pl) => idDoc(x.folder || x.id) + "_" + pl, sudahKal = x => PLAT_KAL.filter(pl => SUDAH[kunciPlat(x, pl)]).length;
function tahapKal(x){ if (sudahKal(x) === 4) return "Tayang"; const p = PROGRES[idDoc(x.id)]; return p && LANGKAH.includes(p.tahap) && String(p.waktu) > String(x.tahap_waktu || "") ? p.tahap : LANGKAH.includes(x.tahap) ? x.tahap : "Naskah"; }
function isiKal(){ // kalender Ken + video siap unggah lain yang belum masuk kalender, supaya tidak ada yang hilang
  const vid = {}; (DATA.video || []).forEach(v => { vid[v.folder] = v; });
  const L = ((KAL && KAL.daftar) || []).map(x => Object.assign({video_url:(vid[x.folder] || {}).video_url, thumb_url:(vid[x.folder] || {}).thumb_url}, x)), ada = new Set(L.map(x => x.folder));
  (DATA.video || []).filter(x => ["disetujui", "terjadwal"].includes(x.tahap) && (x.manual || []).length && !ada.has(x.folder)).forEach(x => { const p = x.paket || {}, y = p.youtube || {};
    L.push({id:x.folder, folder:x.folder, tanggal:hariWITA(), jam:"", judul:x.judul || x.folder, tahap:"Siap upload", catatan:x.jadwal_teks || "", video_url:x.video_url, thumb_url:x.thumb_url,
      teks:[["Judul YouTube", y.judul], ["Deskripsi YouTube", y.deskripsi], ["Komentar tersemat", x.komentar_sematan], ["Caption TikTok", (p.tiktok || {}).caption], ["Caption Instagram & Facebook", (p.instagram || p.facebook || {}).caption]].filter(t => t[1])}); });
  return L.sort((a, b) => (a.tanggal + (a.jam || "")).localeCompare(b.tanggal + (b.jam || ""))); }
const siapUnggah = () => isiKal().filter(x => tahapKal(x) === "Siap upload"), antreUnggah = () => isiKal().filter(x => tahapKal(x) !== "Tayang");
const pilTahap = x => { const t = tahapKal(x); return `<span class="st ${WARNA_ST[t] || ""}">${t}</span>`; };
function blokSalin(k, nama, t){ TEKS_KAL[k] = String(t); return `<div class="salin"><div><b>${esc(nama)}</b><button onclick="salinKal(this,'${k}')">Salin</button></div><p>${esc(t)}</p></div>`; }
function kartuKal(x){
  const id = idDoc(x.id), th = tahapKal(x), i = LANGKAH.indexOf(th), f = esc(x.folder || x.id), tk = (a, p) => (a || []).map((t, j) => blokSalin(id + p + j, t[0], t[1])).join("");
  const unduh = x.video_url || x.thumb_url ? `${x.thumb_url ? `<img src="${esc(x.thumb_url)}" alt="Sampul ${esc(x.judul)}" loading="lazy" style="display:block;width:132px;aspect-ratio:9/16;object-fit:cover;border-radius:10px;margin:0 0 10px">` : ""}<div class="baris" style="margin:0 0 12px">${x.video_url ? `<button onclick="unduhVideo('${esc(x.video_url)}','${f}.mp4')">Unduh video</button>` : ""}${x.thumb_url ? `<button onclick="unduhVideo('${esc(x.thumb_url)}','${f}-sampul.png')">Unduh sampul</button>` : ""}</div>` : "";
  return lipat("kal-" + id, `<span class="atas">${x.jam ? `<span class="jam">${esc(x.jam)} WITA</span>` : ""}<span class="vjudul">${esc(x.judul)}</span></span><span class="bawah">${pilTahap(x)}<span>${sudahKal(x)}/4</span></span>`,
    `<div class="langkah" role="group" aria-label="Progres ${esc(x.judul)}">${LANGKAH.map((t, j) => `<button class="${j < i ? "lewat" : ""}" aria-pressed="${j === i}" onclick="langkahKal('${id}','${t}')">${t}</button>`).join("")}</div>
    ${x.catatan ? `<p class="meta" style="margin:0 0 12px">${esc(x.catatan)}</p>` : ""}${unduh}${tk(x.teks, "-t")}${tk(x.pendukung, "-p")}
    <p class="meta" style="margin:14px 0 8px">Sudah diunggah ke:</p><div class="plat empat">${PLAT_KAL.map(pl => { const s = !!SUDAH[kunciPlat(x, pl)]; return `<button aria-pressed="${s}" onclick="platKal('${f}','${pl}')">${s ? "✓" : ""}${NAMA_PLAT[pl]}</button>`; }).join("")}</div>
    <p class="meta" style="margin:12px 0 0">Saat unggah: nyalakan label konten AI, pilih "Tidak dibuat untuk anak-anak".</p>`); }
const SARINGAN = [["semua", "Semua", () => true], ["siap", "Siap unggah", t => t === "Siap upload"], ["proses", "Disiapkan", t => LANGKAH.indexOf(t) < 4], ["tayang", "Sudah tayang", t => t === "Tayang"]];
function saringKal(k){ SARING = k; renderKalender(1); }
function renderKalender(paksa){
  const L = isiKal(), kini = hariWITA(), cocok = SARINGAN.find(s => s[0] === SARING)[2]; let h;
  isiKe("saringKal", SARINGAN.map(([k, n]) => `<button data-s="${k}" onclick="saringKal('${k}')">${n}</button>`).join("")); el("saringKal").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.s === SARING));
  if (!L.length) h = db === false || KAL || terhubung ? `<div class="kosong">${db === false ? "Buka halaman ini dari akun Claude Bos supaya kalendernya tampil." : "Belum ada jadwal."}</div>` : `<div class="kerangka"></div>`.repeat(5);
  else { const P = L.filter(x => cocok(tahapKal(x))), hari = new Set(P.map(x => x.tanggal)), akhir = L.reduce((a, x) => tahapKal(x) !== "Tayang" && x.tanggal > a ? x.tanggal : a, kini);
    if (SARING === "semua") for (let i = 0; i < 14 && hariWITA(i) <= akhir; i++) hari.add(hariWITA(i));   // hari kosong ikut tampil supaya ketahuan
    const D = [...hari].sort(), depan = D.filter(t => t >= kini), lewat = D.filter(t => t < kini).reverse(), blok = t => `<h3 class="tgl">${esc(tglKal(t))}</h3>` + (P.filter(x => x.tanggal === t).map(kartuKal).join("") || `<div class="kosong">Belum ada cerita.</div>`);
    h = D.length ? (SARING === "tayang" ? lewat.concat(depan) : lewat.filter(t => P.some(x => x.tanggal === t && tahapKal(x) !== "Tayang")).reverse().concat(depan, lewat.filter(t => P.every(x => x.tanggal !== t || tahapKal(x) === "Tayang")))).map(blok).join("") : `<div class="kosong">Tidak ada cerita di sini.</div>`; }
  isiKe("kalender", h, paksa); }
function salinCadangan(t){ const a = document.createElement("textarea"); a.value = t; a.style.cssText = "position:fixed;top:0;opacity:0"; document.body.append(a); a.select(); let ok = false; try { ok = document.execCommand("copy"); } catch(_){} a.remove(); return ok; }
async function salinKal(b, k){ const t = TEKS_KAL[k] || ""; let ok = true; try { await navigator.clipboard.writeText(t); } catch(_){ ok = salinCadangan(t); } if (!ok){ toast("Tekan lama teksnya untuk menyalin."); return; } b.textContent = "Tersalin"; b.classList.add("sudah"); clearTimeout(b._t); b._t = setTimeout(() => { b.textContent = "Salin"; b.classList.remove("sudah"); }, 1600); }
async function langkahKal(id, t){ if (!siapDb()) return; const lama = PROGRES[id], baru = {tahap:t, waktu:new Date().toISOString()}; PROGRES[id] = baru; renderPanel(1);
  try { await db.collection("progres").doc(id).set(baru); toast("Ditandai: " + t + "."); } catch(e){ if (lama) PROGRES[id] = lama; else delete PROGRES[id]; renderPanel(1); galatDb(e); } }
function platKal(folder, pl){ if (!SUDAH[idDoc(folder) + "_" + pl]){ tandaiUnggah(idDoc(folder), folder, pl); return; }
  bukaLembar(`<h3>${NAMA_PLAT[pl]} sudah ditandai</h3><div class="meta">Batalkan tandanya kalau ternyata belum diunggah.</div>`, `<button class="tidak" onclick="batalPlat('${esc(folder)}','${pl}')">Batalkan tanda</button>`); }
async function batalPlat(folder, pl){ const k = idDoc(folder) + "_" + pl; tutupLembar(); try { await db.collection("unggah_manual").doc(k).delete(); delete SUDAH[k]; renderPanel(1); toast("Tanda dibatalkan."); } catch(e){ toast("Gagal membatalkan, coba lagi."); } }
