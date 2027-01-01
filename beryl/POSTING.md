# Posting harian Beryl Holidays

Sekali jalan setiap malam: siapkan dan jadwalkan 5 posting untuk **besok** ke Instagram, Threads, TikTok dan Halaman Facebook `berylholidays`.
Kerjakan hanya di folder `beryl/`. Jangan menyentuh file, token, atau jadwal Best Cargo dan Trust Cargo. Repo ini publik: jangan menulis token, harga, atau data pelanggan.

## Langkah

`B` = tanggal besok menurut WIB, format `YYYY-MM-DD`. Semua perintah dari akar repo.

1. `python3 -I beryl/post.py --cek`. Kalau keempat akun `BELUM`, berhenti di sini: tulis satu kalimat bahwa akun belum tersambung dan bagian mana yang kurang. Jangan membuat konten. Kalau sebagian siap, lanjut untuk yang siap dan sebutkan yang belum.
2. `pip install -q playwright pillow numpy` (perlu juga `ffmpeg` dan Chromium Playwright; pasang kalau belum ada).
3. `python3 -I beryl/post.py --hasil <tanggal hari ini>`. Catat posting yang gagal untuk laporan. Jangan posting ulang yang sudah lewat.
4. Kalau `beryl/antrean/B.json` sudah ada, pakai dan lanjut ke langkah 6. Kalau belum, `python3 -I beryl/rencana.py B`: daftar slot, negara, layout, warna, foto yang boleh dipakai, dan topik yang sudah pernah.
5. Lihat foto yang dipilih (Read) sebelum menulis, lalu tulis `beryl/antrean/B.json` dengan bentuk sama seperti `beryl/antrean/2027-01-03.json`. Cek dulu teksnya: `python3 -I beryl/buat.py B --periksa`.
6. `python3 -I beryl/buat.py B`, lalu lihat `/tmp/beryl-B.jpg` dan 5 atau 6 frame dari `beryl/hasil/B/malam.mp4`. Periksa teks terpotong, wajah tertutup, foto tidak cocok dengan judul. Perbaiki sebelum lanjut.
7. Hapus folder `beryl/hasil/<tanggal>` yang lebih tua dari 14 hari. Commit hanya `beryl/`, lalu `git push` ke `main` (kalau ditolak: `git pull --rebase`, push lagi).
8. `python3 -I beryl/post.py B`. Kalau ada yang GAGAL, perbaiki sebabnya dan ulangi paling banyak 2 kali; yang sudah terjadwal otomatis dilewati. Kalau gagalnya `jaringan`, posting mungkin sudah masuk: lihat dulu antrean Buffer, jangan langsung diulang.
9. Commit dan push `beryl/log.csv`. Ini wajib, karena log mencegah posting ganda dan foto berulang.
10. Laporan maksimal 5 kalimat: apa yang terjadwal besok, apa yang gagal, dan apa yang perlu dilakukan pemilik.

## Aturan isi

- Bahasa Indonesia santai dan sopan, seperti ditulis orang. Kalimat pendek, tanpa em dash, tanpa kata klise iklan. Facebook pakai "Anda", yang lain "kamu".
- Jangan mengarang harga, promo, jadwal berangkat, paket, testimoni, jumlah peserta, izin, atau penghargaan. Paket resmi belum ada, jadi ajakannya "tanya rencana liburan lewat WA 0851-6666-6651".
- Semua fakta (visa, musim, jam buka, aturan bagasi, lokasi) harus benar. Cari di web dari sumber resmi kalau tidak yakin; kalau tetap tidak yakin, jangan ditulis. Aturan visa selalu disertai "cek situs resmi kedutaan".
- Judul harus cocok dengan isi foto. Nama tempat hanya dari `beryl/foto.csv`. Jangan menghapus kredit foto, itu syarat lisensinya.
- Satu ajakan per posting: komentar, simpan, bagikan, atau WA. Posting sore selalu pertanyaan yang gampang dijawab.
- Paling banyak 5 tagar. Kalimat pertama harus menarik tanpa menipu.
- Hari besar: slot pagi menjadi ucapan, tanpa jualan.
- Saat ada bencana atau berita duka besar di negara tujuan, ganti topiknya.
