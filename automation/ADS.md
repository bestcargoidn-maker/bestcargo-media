# Best Cargo: boost iklan otomatis

- Batas yang disetujui pemilik: TOTAL maks Rp100.000 per hari (budget kampanye "Best Cargo Auto Boost"). Jangan pernah dinaikkan tanpa persetujuan ELTON.
- Jalankan: `python3 -I automation/boost.py` (cek dulu dengan `--dry-run`).
- Hanya posting kargo yang di-boost (bukan ucapan hari besar, bukan money changer).
- Ganti posting yang di-boost tiap 3 hari ke posting dengan performa terbaik 7 hari terakhir; yang lama dijeda.
- Catatan di `automation/boost_log.csv`. Commit & push setelah berubah.
- Error token/izin/pembayaran: jangan coba-coba berulang, laporkan jelas.
