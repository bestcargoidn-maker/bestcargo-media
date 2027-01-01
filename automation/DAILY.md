# Best Cargo: posting harian IG + Threads

Repo ini publik. Jangan pernah commit token, harga, atau data pelanggan.

## HARI BESAR / TANGGAL MERAH (cek paling awal, WAJIB posting)
- Hari besar & tanggal merah TIDAK BOLEH dilewati: hari itu tetap ada 1 posting feed, dan temanya HARUS hari besar itu.
- Kalau tanggal hari ini (WIB) ada di `data/hari_besar.csv` (atau `python3 -I automation/next_style.py` mencetak `HARI_BESAR=`): posting HANYA ucapan hari besar itu. TIDAK ada promosi/jualan kargo, tidak ada ajakan cek ongkir. Hanya logo + nomor WA (sudah ada di template).
- DESAIN SUDAH DISETUJUI: kalau `automation/templates/<tanggal>.html` SUDAH ADA (mis. 2026-12-22 Hari Ibu, 2026-12-25 Natal), pakai file itu apa adanya, jangan dibuat ulang, langsung render.
- ATURAN TEMA (dari ELTON): ilustrasi WAJIB mengikuti hari itu (Hari Ibu = ibu & anak, Natal = pohon & kado, Tahun Baru = kembang api & terompet, Imlek = lampion & angpao, Idulfitri = ketupat & masjid, 17 Agustus = bendera merah putih, Hari Guru = guru & papan tulis, dst). DILARANG memakai ikon pesawat, kapal, kotak paket, truk, atau elemen kargo apa pun di posting hari besar. Gaya santai dan hangat, TIDAK formal/kaku (judul tulisan tangan, kutipan ngobrol). Contoh konsep: ilustrasi besar karakter di satu sisi, judul "Selamat ..." gaya tulisan tangan, tanggal, kutipan pendek, latar lembut dengan daun/bunga/hati/bintang.
- Desain (kalau belum ada): buat file HTML baru di `automation/templates/<tanggal>.html` meniru gaya `templates/hari-ibu.html` dan `templates/natal.html`: ilustrasi flat ORISINAL (SVG buatan sendiri) sesuai hari besar, judul tulisan tangan (font Script + Brush), tanggal, 1 kutipan santai, logo, dan `{{FOOTER_NAVY}}` atau `{{FOOTER_YELLOW}}`. Tetap pakai palet brand. WARNA LATAR WAJIB mengikuti slot grid dari `next_style.py` (`WARNA=navy|krem|kuning`, plus footer yang disarankan) supaya 3 kolom grid tetap senada. Ilustrasi & susunan elemen harus beda dari ucapan sebelumnya. Render: `python3 -I automation/render_page.py automation/templates/<tanggal>.html posts/<tanggal>.png`. Lihat hasilnya dan rapikan kalau ada yang menumpuk.
- Caption: ucapan hangat dan santai (bahasa ngobrol, bukan bahasa resmi), hormat, tidak menyinggung; tutup dengan "Salam hangat dari keluarga besar Best Cargo" + WA. Hashtag IG hanya seputar hari besar + #bestcargo. Threads tanpa hashtag, `TOPIK: Ekpedisi Terpercaya`.

## Aturan konten
- Bahasa Indonesia, gaya santai. 1 topik per hari. Baca `brand.json`.
- JANGAN tampilkan harga pasti (Rp/kg, Rp/CBM). Pakai "harga termurah", "harga bersaing", ajak cek harga via WA.
- WAJIB 2 nomor di setiap gambar dan caption: 📦 Kirim barang / Logistik 0813-8138-9388 (wa.me/6281381389388) dan 💱 Tukar uang / Money changer 0851-8818-8122 (wa.me/6285188188122).
- Palet tetap: navy #003479, kuning #FFDE59, krem #F6F3EA. Latar SELALU berurutan navy -> krem -> kuning (1 baris grid = 1 set senada).
- TEMPLATE WAJIB BERGANTI SETIAP HARI: ada 9 layout (`bold, magazine, chat, split, steps, ticket, poster, clean, stamp`), diputar oleh `next_style.py`, jadi layout yang sama baru muncul lagi setelah 9 posting. Ganti juga elemennya: `icon` (plane|ship|box|globe|truck|money) jangan sama dengan kemarin, dan isi poin/judul harus baru.
- TOPIK WAJIB BERGANTI SETIAP HARI dan mencakup SEMUA lini usaha (lihat Pilar). Ikuti `PILAR=` dari `next_style.py`; jangan 2 hari berturut-turut dengan lini usaha yang sama.
- Data rute & estimasi: `data/rute.csv`; kategori barang jalur laut China: `data/kategori_laut_china.txt`.
- Lihat `log.csv`; jangan ulangi topik/rute yang sama dalam 14 hari terakhir.

## Pilar (putar otomatis lewat `next_style.py`, 1 lini usaha per hari)
1. IMPORT kargo: promo rute (China, Bangkok, Jepang, Korea, Malaysia, Singapore, Vietnam, Hongkong, Taiwan, Filipina) ke Jakarta/Medan/Pekanbaru. Data: `data/rute.csv`. Icon plane/ship.
2. Penukaran uang (money changer): tukar valas (CNY, HKD, MYR, SGD, THB, USD, VND, dll.), aman & resmi, kurs bersaing, cek kurs hari ini via WA money changer. JANGAN tulis angka kurs. Icon money/globe. CTA ke WA 0851-8818-8122.
3. EXPORT: kirim barang dari Indonesia ke luar negeri, dibantu dokumen & packing, tujuan/estimasi tanya via WA logistik. Jangan klaim negara/estimasi yang tidak ada di data. Icon globe/box.
4. Alipay: layanan Alipay Best Cargo (bantu pembayaran/top up Alipay untuk belanja & bayar supplier China). Jangan tulis rate/fee; ajak tanya via WA money changer. Icon money.
5. Barang Import / edukasi: kategori jalur laut China (`data/kategori_laut_china.txt`), barang lartas, berat volume, kode marking, tips packing, udara vs laut. Icon box/ship.
6. Ekspedisi terpercaya: aman, dibantu dari awal sampai barang diterima, FAQ (berapa lama, minimal kirim, cara order). Icon truck/box.

## Langkah (jalankan dari root repo)
1. Tanggal = hari ini WIB (`TZ=Asia/Jakarta date +%F`). Kalau tanggal itu sudah ada di `log.csv`, berhenti.
2. Tulis spec JSON di /tmp: `{"tag","title","highlight","points"(maks 3, pendek),"cta"}`. Title maks ~8 kata, highlight maks ~3 kata.
3. Layout: jalankan `python3 -I automation/next_style.py`. Pakai `LAYOUT=` yang dicetak (jangan pilih sendiri) dan tulis `LOG_TOPIK` di kolom topik log.csv (mis. `split | promo Jepang`). Hari besar ikut memakai slot warnanya (`hari besar <warna> | <nama>`).
   Render: `python3 -I automation/render_html.py <layout> /tmp/spec.json posts/<tanggal>.png` (spec boleh berisi `from`, `to`, `icon`, dan untuk layout `chat`: `question`). Lalu LIHAT gambarnya; perbaiki kalau teks terpotong/menumpuk (pendekkan judul/poin).
4. Tulis caption IG (/tmp/ig.txt, dengan 6-10 hashtag) dan Threads (/tmp/th.txt).
   Gaya Threads: santai, ngobrol, SELALU tutup dengan pertanyaan yang memancing komentar (mis. "Kalian biasanya belanja dari negara mana? 👇", "Tim udara atau tim laut?"). Tiap bagian maks 450 karakter. JANGAN pakai hashtag di Threads (hashtag pertama otomatis jadi topik "Best Cargo").
   TOPIK THREADS WAJIB: baris PERTAMA /tmp/th.txt = `TOPIK: <pilihan>`, pakai `TOPIK_THREADS=` dari `next_style.py` (ejaan persis): `IMPORT` (pilar 1), `Penukaran Uang` (pilar 2), `EXPORT` (pilar 3), `Alipay` (pilar 4), `Barang Import` (pilar 5), `Ekpedisi Terpercaya` (pilar 6 & ucapan hari besar). post.py membaca baris itu dan mengirimnya sebagai topic_tag, baris itu tidak ikut tampil.
   UTAS WAJIB SETIAP HARI (permintaan ELTON 2 Jan 2027: lebih bervariasi, tiap hari wajib berbeda, viral), kecuali hari besar: 4-6 bagian dipisah baris `---`, ikuti `utas/UTAS.md`. Sebelum menulis spec di langkah 2, jalankan `python3 -I utas/next_utas.py best harian`: SUDUT yang dicetak jadi topik gambar, caption IG, dan utas hari ini. Naskah WAJIB lolos `python3 -I utas/next_utas.py best harian --cek /tmp/th.txt` (tercetak OK) sebelum posting. 2 nomor WA cukup di bagian terakhir utas.
5. `git add posts/<tanggal>.png && git commit -m "post <tanggal>" && git push origin main`.
6. URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/posts/<tanggal>.png`. Cek `curl -sI` sampai 200.
7. `python3 -I automation/post.py <URL> /tmp/ig.txt /tmp/th.txt`.
8. Tambah baris ke `automation/log.csv` (tanggal,topik,ig_id,threads_id). Kalau bukan hari besar, jalankan `python3 -I utas/next_utas.py best harian --catat /tmp/th.txt <threads_id bagian pertama>`. Lalu commit (log.csv, utas_log.csv, dan utas/bank.txt kalau ditambah) dan push.
   **Facebook (diminta ELTON 22 Des 2026: setiap postingan IG otomatis ikut ke Halaman Facebook):** setelah log di atas di-push, jalankan `python3 -I facebook/sync.py bestcargo`. Skrip menyalin postingan IG baru ke Halaman Best Cargo, termasuk yang diposting manual. Kalau `facebook/log_bestcargo.csv` berubah, commit dan push. "DILEWATI" berarti token belum dipasang: tidak apa-apa, sebutkan saja di ringkasan. Kalau Facebook gagal, JANGAN ulangi posting IG/Threads; coba skrip ini 1 kali lagi, lalu laporkan pesan error-nya.
9. Kalau error token (kode 190 / expired), laporkan bahwa token perlu dibuat ulang di Meta for Developers. post.py menerima token IG jenis EAA (graph.facebook.com, akun IG 17841403530906197) maupun IGAA (graph.instagram.com).
