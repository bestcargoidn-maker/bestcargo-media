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
- Kalau ada video mentah asli di `footage/`, utamakan dipakai (potong, teks, logo, nomor).

## Langkah
1. Setup sekali per sesi: `pip install playwright numpy` (pakai Chrome sistem, tidak perlu download browser).
2. Tanggal = `TZ=Asia/Jakarta date +%F`. Kalau sudah ada di `automation/reels_log.csv`, berhenti.
3. Dari folder `automation/reels/`: buat skrip scene baru meniru `reel1.py` / `reel2.py` (pakai `engine.py`), buat musik dengan `music.py`, render ke `../../reels_out/<tanggal>.mp4`. Cek beberapa frame (pratinjau still) sebelum render penuh.
4. Caption IG (/tmp/ig.txt) + Threads (/tmp/th.txt), contoh di `reels/contoh-caption.md`.
5. Commit & push mp4 ke `reels_out/`, URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/reels_out/<tanggal>.mp4`.
6. `python3 -I automation/post.py --reel <URL> /tmp/ig.txt /tmp/th.txt`.
7. Catat di `automation/reels_log.csv` (tanggal,topik,ig_id,threads_id), commit, push.
8. Error: maksimal 2 kali coba, lalu laporkan jelas di ringkasan.
