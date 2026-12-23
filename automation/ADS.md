# Best Cargo: boost iklan otomatis

Otorisasi pemilik (ELTON, 17 Des 2026, 21.02 & 21.04 WIB): "Iklan otomatis juga boleh, 100rb per hari, aktifkan sekarang jg boleh" dan "saya mau yang di iklan hanya video reels". Berlaku untuk setiap run terjadwal selama dalam batas di bawah.

- Batas yang disetujui pemilik: belanja TOTAL maks Rp100.000 per hari. Budget kampanye "Best Cargo Auto Boost" dipasang Rp57.000/hari (ELTON, 23 Des 2026), karena Meta boleh melewati budget harian sampai 75% dalam satu hari (57.000 x 1,75 = 99.750). Jangan pernah dinaikkan tanpa persetujuan ELTON.
- Jalankan: `python3 -I automation/boost.py` (cek dulu dengan `--dry-run`).
- HANYA video Reels yang di-boost (dari reels_log.csv), bukan feed. Bukan money changer.
- Postingan/Reels hari besar TIDAK BOLEH diiklankan (ELTON, 22 Des 2026).
- Setiap Reels diiklankan MAKSIMAL 5 hari (ELTON, 22 Des 2026). Skrip memasang waktu berhenti di Meta, jadi iklan berhenti sendiri walau skrip tidak jalan. Reels yang sudah pernah diiklankan tidak diiklankan lagi.
- Ganti posting yang di-boost tiap 3 hari ke Reels dengan performa terbaik 14 hari terakhir (kalau tidak ada Reels baru, boost lama tetap jalan sampai batas 5 harinya, lalu tidak ada iklan sampai ada Reels kargo baru); yang lama dijeda.
- Catatan di `automation/boost_log.csv`. Commit & push setelah berubah.
- Error token/izin/pembayaran: jangan coba-coba berulang, laporkan jelas.
