# Best Cargo: boost iklan otomatis

Otorisasi pemilik (ELTON, 17 Des 2026, 21.02 & 21.04 WIB): "Iklan otomatis juga boleh, 100rb per hari, aktifkan sekarang jg boleh" dan "saya mau yang di iklan hanya video reels". Berlaku untuk setiap run terjadwal selama dalam batas di bawah.

- Batas yang disetujui pemilik: TOTAL maks Rp100.000 per hari (budget kampanye "Best Cargo Auto Boost"). Jangan pernah dinaikkan tanpa persetujuan ELTON.
- Jalankan: `python3 -I automation/boost.py` (cek dulu dengan `--dry-run`).
- HANYA video Reels yang di-boost (dari reels_log.csv), bukan feed. Bukan ucapan hari besar, bukan money changer.
- Ganti posting yang di-boost tiap 3 hari ke Reels dengan performa terbaik 14 hari terakhir (kalau tidak ada Reels baru, boost lama tetap jalan); yang lama dijeda.
- Catatan di `automation/boost_log.csv`. Commit & push setelah berubah.
- Error token/izin/pembayaran: jangan coba-coba berulang, laporkan jelas.
