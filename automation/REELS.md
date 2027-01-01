# Best Cargo: Reels (Selasa & Jumat, ~18.00 WIB)

Repo publik: jangan commit token, harga, atau data pelanggan.

## Aturan
- Durasi 15–25 detik, 1080x1920, palet sama dengan feed (navy #003479, kuning #FFDE59, krem #F6F3EA).
- JANGAN tampilkan harga pasti. Wajib 2 nomor di video dan caption:
  📦 Kirim barang / Logistik 0813-8138-9388 (wa.me/6281381389388)
  💱 Tukar uang / Money changer 0851-8818-8122 (wa.me/6285188188122)
- Musik: hanya musik yang dibuat sendiri, bukan lagu berhak cipta.
- **MUSIK WAJIB GANTI TIAP REELS** (ELTON, 2 Jan 2027: "musiknya harap diubah ubah disetiap reels, agar menarik"), termasuk Reels hari besar. Genre, tempo (beda minimal 8 bpm), dan instrumen utama harus beda dari 6 Reels terakhir; tidak cukup ganti `seed` atau nada dasar. Buat skrip musik baru `reels/music_<genre>.py` kalau genrenya belum ada (ide: bossa nova, ska, swing jazz, keroncong modern, surf rock, disco, lo-fi hip hop, marching band, gamelan pop). Jangan memutar ulang musik Reels lama, dan jangan memakai `trustcargo/reels/` atau genre yang dipakai Trust Cargo 7 hari terakhir. Tulis di kolom topik log: `gaya | topik (musik <genre> <bpm>)`.
  Sudah dipakai: 18 Des `music.py`, 22 Des lembut, 25 Des lonceng, 29 Des kuis (marimba), 1 Jan kalender (ukulele 120 bpm).
- Kalau hari ini hari besar (`data/hari_besar.csv`), Reels berisi ucapan hari besar saja, tanpa jualan.
- Jangan ulangi topik Reels dalam 4 minggu terakhir (`reels_log.csv`). Topik Reels juga harus memutar semua lini usaha: import, export, penukaran uang, Alipay, edukasi barang import, ekspedisi terpercaya. Ide: rute negara, tips packing, berat volume, udara vs laut, cara order, barang lartas, jalur laut China per kategori, FAQ.
- Kalau ada video mentah asli di `footage/`, utamakan dipakai (potong, teks, logo, nomor).

## Wajib beda gaya tiap Reels (permintaan ELTON, 20 Des 2026). SATU-SATUNYA aturan rotasi gaya Reels
Setiap Reels HARUS beda template/gaya dan elemen visual dari Reels sebelumnya, supaya tidak membosankan. Tidak cukup hanya ganti teks/topik.
- Cek `reels_log.csv`: kolom topik ditulis `gaya | topik` (mis. `split-vs | udara vs laut`). Gaya yang sama baru boleh dipakai lagi setelah 4 Reels lain (jadi tidak boleh sama dengan 4 Reels terakhir). Hari besar juga dihitung dan ditulis gayanya.
- Yang harus berubah dari Reels sebelumnya: susunan scene, latar (bukan selalu gradasi navy + titik; boleh krem #F6F3EA, kuning #FFDE59 penuh, split warna, footage, pola garis/grid), animasi teks & transisi (bukan selalu wipe kuning diagonal), bentuk elemen (kartu, tiket, bubble chat, timeline, angka besar, ikon besar), tata letak CTA penutup, dan karakter musik (bpm, seed, nada dasar).
- Tetap konsisten: logo, palet brand, font Montserrat, 2 nomor WA, tanpa harga pasti.
- Daftar gaya (pakai nama ini persis di log; boleh tambah gaya baru):
  1. `kinetic-type`: teks besar beranimasi, kata per kata.
  2. `chat-wa`: simulasi percakapan WA tanya-jawab (bubble).
  3. `listicle`: countdown / 3 poin bernomor (contoh: `reels/reel2.py`).
  4. `peta-rute`: pesawat/kapal bergerak antar negara (contoh: `reels/reel1.py`).
  5. `split-vs`: dua pilihan dibandingkan / sebelum-sesudah (contoh: `reels/reel3.py`).
  6. `kuis`: tebak / mitos vs fakta, jawaban di akhir atau kartu dibalik (contoh: `reels/reel6.py`, musik `reels/music_kuis.py`).
  7. `tiket-boarding`: tiket/boarding pass + stempel.
  8. `timeline-langkah`: alur langkah vertikal dengan progress bar (cocok untuk cara order).
  9. `krem-minimal`: latar krem, tipografi besar, gerak halus.
  10. `kuning-bold`: latar kuning penuh, teks navy, zoom/punch cepat.
  11. `footage`: memakai video asli dari `footage/` (prioritas kalau ada).
  12. `bunga-tumbuh`: cerita ilustrasi, benih tumbuh jadi bunga, latar berganti warna (contoh: `reels/reel4.py`, musik `reels/music_lembut.py`).
  13. `kamera-turun`: satu gerakan kamera dari atas ke bawah tanpa potongan, lampu hias menyala mengikuti (contoh: `reels/reel5.py`, musik `reels/music_lonceng.py`).
  14. `kalender-sobek`: kalender dinding disobek lembar demi lembar, halaman terakhir membesar jadi latar baru (contoh: `reels/reel7.py`, musik `reels/music_kalender.py`).
- Gaya baru: buat skrip scene baru `reelN.py`, jangan menyalin reel lama lalu ganti teks. Boleh tambah CSS/fungsi sendiri di skrip (engine.py untuk render).

## Langkah
1. Setup sekali per sesi: `pip install playwright numpy` (pakai Chrome sistem, tidak perlu download browser).
2. Tanggal = `TZ=Asia/Jakarta date +%F`. Kalau sudah ada di `automation/reels_log.csv`, berhenti.
3. Dari folder `automation/reels/`: pilih gaya sesuai aturan rotasi di atas, buat/pakai skrip scene gaya itu (render lewat `engine.py`), buat musik genre baru (lihat aturan musik), render ke `../../reels_out/<tanggal>.mp4`. Cek beberapa frame (pratinjau still) sebelum render penuh.
4. Caption IG (/tmp/ig.txt) + Threads (/tmp/th.txt), contoh di `reels/contoh-caption.md`. Threads: tanpa hashtag, baris pertama `TOPIK: <IMPORT|EXPORT|Barang Import|Ekpedisi Terpercaya|Penukaran Uang|Alipay>` sesuai isi (lihat DAILY.md langkah 4).
5. Commit & push mp4 ke `reels_out/`, URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/reels_out/<tanggal>.mp4`.
6. `python3 -I automation/post.py --reel <URL> /tmp/ig.txt /tmp/th.txt`.
7. Catat di `automation/reels_log.csv` (tanggal,topik,ig_id,threads_id) dengan topik berformat `gaya | topik`, commit, push.
   **Facebook (diminta ELTON 22 Des 2026: setiap postingan IG otomatis ikut ke Halaman Facebook):** setelah log di atas di-push, jalankan `python3 -I facebook/sync.py bestcargo`. Skrip menyalin postingan IG baru ke Halaman Best Cargo, termasuk yang diposting manual. Kalau `facebook/log_bestcargo.csv` berubah, commit dan push. "DILEWATI" berarti token belum dipasang: tidak apa-apa, sebutkan saja di ringkasan. Kalau Facebook gagal, JANGAN ulangi posting IG/Threads; coba skrip ini 1 kali lagi, lalu laporkan pesan error-nya.
8. Error: maksimal 2 kali coba, lalu laporkan jelas di ringkasan.
