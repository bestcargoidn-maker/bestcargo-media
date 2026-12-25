# Trust Cargo: Story kurs harian (12.00 WIB, setiap hari)

Diminta ELTON 21 Des 2026. Posting HANYA ke Instagram Story @trustcargo.id (tidak ke Threads, tidak ke feed).
Mata uang HANYA: RMB, HKD, THB (Baht), MYR, VND. Angka = HARGA JUAL dari sheet kurs harian.
Desain Trust Cargo sendiri (papan bandara split-flap 3D, tema terang putih + ungu/cyan, musik orisinal energik 128 BPM dari `reels/musik_trust.py`, otomatis berganti tiap hari). JANGAN pakai video/desain kurs Best Cargo.

## Langkah (dari root repo)
1. Setup: `pip install playwright numpy` (pakai Chrome sistem `/usr/bin/google-chrome`).
2. `D=$(TZ=Asia/Jakarta date +%F)`. Kalau `$D` sudah ada di `trustcargo/kurs/kurs_log.csv`, berhenti.
3. `python3 -I trustcargo/kurs/kurs_data.py /tmp/kurs.json` -> cek `TANGGAL_SHEET`.
   Kalau BUKAN hari ini: tunggu 10 menit lalu cek lagi (maks 3 kali). Kalau tetap belum update, JANGAN posting; laporkan.
4. Render (~1 menit): `python3 -I trustcargo/kurs/kurs_video.py /tmp/kurs.json trustcargo/kurs_out/$D.mp4`.
5. Commit & push mp4 (kalau ditolak: `git pull --rebase origin main` lalu push lagi).
   URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/trustcargo/kurs_out/$D.mp4` (cek `curl -sI` sampai 200).
6. `python3 -I trustcargo/post_story.py <URL>`.
7. Catat `trustcargo/kurs/kurs_log.csv` (tanggal,tanggal_sheet,ig_story_id), commit, push.
8. Error: maksimal 2 kali coba, lalu laporkan jelas. Token error (190) -> token Trust Cargo perlu dibuat ulang.
