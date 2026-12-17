# Best Cargo: posting harian IG + Threads

Repo ini publik. Jangan pernah commit token, harga, atau data pelanggan.

## HARI BESAR (cek paling awal)
- Kalau tanggal hari ini (WIB) ada di `data/hari_besar.csv`: posting HANYA ucapan hari besar itu. TIDAK ada promosi/jualan kargo, tidak ada ajakan cek ongkir. Hanya logo + nomor WA (sudah ada di template).
- Desain: buat file HTML baru di `automation/templates/<tanggal>.html` meniru gaya `templates/hari-ibu.html` dan `templates/natal.html`: ilustrasi flat ORISINAL (SVG buatan sendiri) sesuai hari besar, judul tulisan tangan (font Script + Brush), tanggal, 1 kutipan santai, logo, dan `{{FOOTER_NAVY}}` atau `{{FOOTER_YELLOW}}`. Tetap pakai palet brand (jangan ganti ke warna lain). Render: `python3 -I automation/render_page.py automation/templates/<tanggal>.html posts/<tanggal>.png`. Lihat hasilnya dan rapikan kalau ada yang menumpuk.
- Caption: ucapan hangat, hormat, tidak menyinggung; tutup dengan "Salam hangat dari keluarga besar Best Cargo" + WA. Hashtag hanya seputar hari besar + #bestcargo.

## Aturan konten
- Bahasa Indonesia, gaya santai. 1 topik per hari. Baca `brand.json`.
- JANGAN tampilkan harga pasti (Rp/kg, Rp/CBM). Pakai "harga termurah", "harga bersaing", ajak cek harga via WA.
- WAJIB 2 nomor di setiap gambar dan caption: 📦 Kirim barang / Logistik 0813-8138-9388 (wa.me/6281381389388) dan 💱 Tukar uang / Money changer 0851-8818-8122 (wa.me/6285188188122).
- Palet tetap: navy #003479, kuning #FFDE59, krem #F6F3EA. Selang-seling latar navy / krem / kuning supaya grid 3 kolom menyatu.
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
3. Gaya desain BERGANTIAN: bold -> clean -> ticket -> bold ... (lihat gaya posting terakhir di log.csv kolom topik, tulis gayanya juga di sana, mis. `ticket | promo China`). Hari besar tidak ikut hitungan. Render: `python3 -I automation/render_html.py <bold|clean|ticket> /tmp/spec.json posts/<tanggal>.png` (spec boleh berisi `from`, `to`, `icon`: plane|ship). Kalau Chrome tidak ada, pakai `automation/render.py`., lalu lihat gambarnya; perbaiki kalau teks terpotong/menumpuk.
4. Tulis caption IG (/tmp/ig.txt, dengan 6-10 hashtag) dan Threads (/tmp/th.txt).
   Gaya Threads: santai, ngobrol, SELALU tutup dengan pertanyaan yang memancing komentar (mis. "Kalian biasanya belanja dari negara mana? 👇", "Tim udara atau tim laut?"). Tiap bagian maks 450 karakter, hashtag maks 1.
   UTAS: untuk topik tips/edukasi/FAQ (dan boleh 2-3x seminggu), buat utas 3-5 bagian, pisahkan tiap bagian dengan baris `---`. Bagian 1 = hook + gambar, bagian tengah = isi (1 poin per bagian, beri nomor 1/4, 2/4 ...), bagian terakhir = pertanyaan pemancing komentar + 2 nomor WA. post.py otomatis memposting sebagai utas.
5. `git add posts/<tanggal>.png && git commit -m "post <tanggal>" && git push origin main`.
6. URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/posts/<tanggal>.png`. Cek `curl -sI` sampai 200.
7. `python3 -I automation/post.py <URL> /tmp/ig.txt /tmp/th.txt`.
8. Tambah baris ke `automation/log.csv` (tanggal,topik,ig_id,threads_id), commit, push.
9. Kalau error token (kode 190 / expired), laporkan bahwa token perlu dibuat ulang di Meta for Developers. post.py menerima token IG jenis EAA (graph.facebook.com, akun IG 17841403530906197) maupun IGAA (graph.instagram.com).
