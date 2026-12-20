# Best Cargo: Reels (Selasa & Jumat, ~18.00 WIB)

Repo publik: jangan commit token, harga, atau data pelanggan.

## Aturan
- Durasi 15–25 detik, 1080x1920, gaya & palet sama dengan feed (navy #003479, kuning #FFDE59, krem #F6F3EA).
- JANGAN tampilkan harga pasti. Wajib 2 nomor di video dan caption:
  📦 Kirim barang / Logistik 0813-8138-9388 (wa.me/6281381389388)
  💱 Tukar uang / Money changer 0851-8818-8122 (wa.me/6285188188122)
- Musik: hanya musik yang dibuat sendiri (`reels/music.py`), bukan lagu berhak cipta.
- Kalau hari ini hari besar (`data/hari_besar.csv`), Reels berisi ucapan hari besar saja, tanpa jualan.
- Jangan ulangi topik Reels dalam 4 minggu terakhir (`reels_log.csv`). Ide: rute negara, tips packing, berat volume, udara vs laut, cara order, barang lartas, jalur laut China per kategori, FAQ.
- TEMPLATE REELS WAJIB BERBEDA-BEDA: jangan pakai susunan scene, transisi, animasi teks, dan gaya musik yang sama dengan Reels sebelumnya. Lihat kolom topik `reels_log.csv`, tulis juga gayanya (mis. `kinetic-type | tips packing`). Putar gaya: kinetic-type (teks besar beranimasi), chat-wa (simulasi percakapan), countdown/listicle (3 poin bernomor), peta-rute (pesawat/kapal bergerak antar negara), split-before-after, kuis/tebak (jawab di akhir). Gaya yang sama baru boleh dipakai lagi setelah 4 Reels lain. Palet tetap brand.
- Kalau ada video mentah asli di `footage/`, utamakan dipakai (potong, teks, logo, nomor).

## Wajib beda gaya tiap Reels (permintaan ELTON, 20 Des 2026)
Setiap Reels HARUS beda template/gaya dan elemen visual dari Reels sebelumnya, supaya tidak membosankan. Tidak cukup hanya ganti teks/topik.
- Cek `reels_log.csv`: kolom topik ditulis `gaya | topik` (mis. `split-vs | udara vs laut`). Gaya yang dipakai di 3 Reels terakhir TIDAK boleh dipakai lagi.
- Yang harus berubah setiap kali (minimal 4 dari ini): layout/komposisi scene, latar (bukan selalu gradasi navy + titik; boleh krem #F6F3EA, kuning #FFDE59 penuh, split warna, foto/footage, pola garis/grid), animasi masuk & transisi (bukan selalu wipe kuning diagonal), bentuk elemen (kartu, tiket, stiker, polaroid, chat bubble, timeline, angka besar, ikon besar), tata letak CTA penutup, tempo & karakter musik (bpm, seed, nada dasar).
- Tetap konsisten: logo, palet brand, font Montserrat, 2 nomor WA, tanpa harga pasti.
- Daftar gaya untuk diputar (tambah gaya baru kalau sudah habis): `rute-peta` (reel1), `tips-bernomor` (reel2), `split-vs` (reel3), `chat-wa` (percakapan bubble WA tanya-jawab), `tiket-boarding` (tiket/boarding pass + stempel), `timeline-langkah` (alur langkah vertikal dengan progress bar), `krem-minimal` (latar krem, tipografi besar, gerak halus), `kuning-bold` (latar kuning penuh, teks navy, zoom/punch cepat), `polaroid-footage` (memakai `footage/`), `kuis-mitos-fakta` (mitos vs fakta, kartu dibalik).
- Buat skrip scene baru `reelN.py` per gaya baru; jangan hanya menyalin reel sebelumnya lalu ganti teks. Boleh tambah CSS/fungsi baru di skrip (engine.py dipakai untuk render saja).

## Langkah
1. Setup sekali per sesi: `pip install playwright numpy` (pakai Chrome sistem, tidak perlu download browser).
2. Tanggal = `TZ=Asia/Jakarta date +%F`. Kalau sudah ada di `automation/reels_log.csv`, berhenti.
3. Dari folder `automation/reels/`: buat skrip scene baru meniru `reel1.py` / `reel2.py` (pakai `engine.py`), buat musik dengan `music.py`, render ke `../../reels_out/<tanggal>.mp4`. Cek beberapa frame (pratinjau still) sebelum render penuh.
4. Caption IG (/tmp/ig.txt) + Threads (/tmp/th.txt), contoh di `reels/contoh-caption.md`.
5. Commit & push mp4 ke `reels_out/`, URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/reels_out/<tanggal>.mp4`.
6. `python3 -I automation/post.py --reel <URL> /tmp/ig.txt /tmp/th.txt`.
7. Catat di `automation/reels_log.csv` (tanggal,topik,ig_id,threads_id) dengan topik berformat `gaya | topik`, commit, push.
8. Error: maksimal 2 kali coba, lalu laporkan jelas di ringkasan.
