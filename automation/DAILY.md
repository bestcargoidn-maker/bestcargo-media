# Best Cargo: posting harian IG + Threads

Repo ini publik. Jangan pernah commit token, harga, atau data pelanggan.

## Aturan konten
- Bahasa Indonesia, gaya santai. 1 topik per hari. Baca `brand.json`.
- JANGAN tampilkan harga pasti (Rp/kg, Rp/CBM). Pakai "harga termurah", "harga bersaing", ajak cek harga via WA 0851-8818-8122 (wa.me/6285188188122).
- Topik kargo setiap hari sampai info penukaran uang ditambahkan ke `brand.json` (setelah itu selang-seling kargo / penukaran uang).
- Data rute & estimasi: `data/rute.csv`; kategori barang jalur laut China: `data/kategori_laut_china.txt`.
- Lihat `log.csv`; jangan ulangi topik/rute yang sama dalam 14 hari terakhir.

## Pilar (putar)
1. Promo rute (China, Bangkok, Jepang, Korea, Malaysia, Singapore, Vietnam, Hongkong, Taiwan, Filipina) ke Jakarta/Medan/Pekanbaru
2. Edukasi: berat volume, kode marking, barang lartas, tips packing, udara vs laut
3. Kepercayaan & layanan: aman, dibantu dari awal sampai barang diterima
4. FAQ: berapa lama sampai, minimal kirim, cara order
5. Jalur laut China per kategori barang (tanpa harga)

## Langkah (jalankan dari root repo)
1. Tanggal = hari ini WIB (`TZ=Asia/Jakarta date +%F`). Kalau tanggal itu sudah ada di `log.csv`, berhenti.
2. Tulis spec JSON di /tmp: `{"tag","title","highlight","points"(maks 3, pendek),"cta"}`. Title maks ~8 kata, highlight maks ~3 kata.
3. `python3 -I automation/render.py /tmp/spec.json posts/<tanggal>.png`, lalu lihat gambarnya; perbaiki kalau teks terpotong/menumpuk.
4. Tulis caption IG (/tmp/ig.txt, dengan 6-10 hashtag) dan Threads (/tmp/th.txt, maks 450 karakter, tanpa hashtag berlebihan).
5. `git add posts/<tanggal>.png && git commit -m "post <tanggal>" && git push origin main`.
6. URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/posts/<tanggal>.png`. Cek `curl -sI` sampai 200.
7. `python3 -I automation/post.py <URL> /tmp/ig.txt /tmp/th.txt`.
8. Tambah baris ke `automation/log.csv` (tanggal,topik,ig_id,threads_id), commit, push.
9. Kalau error token (kode 190 / expired), laporkan bahwa token perlu dibuat ulang di Meta for Developers.
