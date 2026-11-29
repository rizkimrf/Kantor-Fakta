> **STATUS: DITUNDA oleh Bos 29 Nov 2026** — caption TikTok diunggah manual. Dokumen ini arsip bila suatu hari dilanjutkan.

# Pengajuan audit TikTok — "Ternyata Begitu Uploader" (disiapkan Ken 29 Nov 2026, Bos yang menekan Submit)
Tujuan: caption ikut otomatis (mode `direct`, Content Posting API Direct Post). Sebelum lolos audit: video masuk inbox, caption disalin Bos dari Kantor Visual.
Catatan jujur: TikTok sering menolak pengajuan pertama untuk alat internal; kalau ditolak, baca "Review comments", Ken perbaiki, ajukan lagi. Unggah lewat inbox tetap jalan selama menunggu.

## Isian tab Production (developers.tiktok.com → Ternyata Begitu Uploader → Production)
| Kolom | Isi |
|---|---|
| App icon | `aset/brand/ikon-tiktok-1024.png` (Tebe, 1024×1024) |
| App name | Ternyata Begitu Uploader |
| Category | Video / Entertainment (pilih yang paling dekat: "Entertainment" atau "Education") |
| Description (≤120) | Internal tool that publishes the Ternyata Begitu channel's own educational videos to its TikTok account. |
| Terms of Service URL | link halaman kebijakan (artifact "Ternyata Begitu Policies") + `#terms` — Bos harus membagikannya ke "Siapa saja yang punya link" |
| Privacy Policy URL | link yang sama + `#privacy` |
| Platforms | Desktop |
| Products | Login Kit · Content Posting API (Direct Post ON) · Display API |
| Scopes | user.info.basic, user.info.stats, video.list, video.upload, video.publish |

## Penjelasan produk & scope (kolom 1000 huruf) — salin apa adanya
Ternyata Begitu is a small Indonesian educational channel. This desktop tool is used only by our own team to publish our own original animated videos to our own TikTok account (@ternyatabegitu_official); no other users sign in. Login Kit (user.info.basic): the channel owner authorizes the tool once on TikTok's authorization page; we read the open ID and display name to confirm the correct account. Content Posting API (video.upload, video.publish): after the owner approves a finished video in our review dashboard, the tool queries creator_info, uses a privacy level offered by TikTok for that account, respects the account's comment/duet/stitch settings, marks the post as AI-generated content, and posts the video with its caption. video.upload is used as a fallback to send the video to the TikTok inbox as a draft. Display API (user.info.stats, video.list): we read our own account's follower count and our own videos' view, like, comment and share counts once a day to learn which topics our audience likes. We do not access any other user's data.

## Video demo (wajib, direkam Bos di laptop, ±2 menit, mp4 ≤50MB)
TikTok mewajibkan demo memakai SANDBOX dan menunjukkan alur lengkap. Rekam layar dengan **Win + Alt + R** (Xbox Game Bar), tekan lagi untuk berhenti; file ada di Videos\Captures.
1. Buka developers.tiktok.com → aplikasi → Sandbox "Kantor Uploader": tunjukkan Products & Scopes (5 scope).
2. PowerShell: `python login_tiktok.py` → halaman izin TikTok tampil (sorot daftar izin) → klik Izinkan → PowerShell "Selesai".
3. Buka Kantor Visual → tunjukkan kartu video yang sudah disetujui Bos (judul + caption).
4. Ken menjalankan unggah mode direct ke sandbox (privasi "Hanya saya") — Bos merekam layar TikTok di HP/browser: video muncul di profil @ternyatabegitu_official lengkap dengan caption & label AI.
5. Tunjukkan data statistik terbaca (Ken menampilkan ringkasan views/likes dari Display API di Kantor Visual).
Langkah 4–5 dikerjakan bersama Ken di chat saat Bos siap merekam.

## Setelah lolos
Pengaturan environment: `TIKTOK_CLIENT_KEY`/`SECRET` pakai kunci **Production** (bukan sandbox), login ulang `login_tiktok.py` dengan kunci itu, `TIKTOK_MODE=direct`. Caption ikut otomatis.
