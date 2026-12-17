# Best Cargo: Story kurs harian (12.15 WIB, setiap hari)

Sumber data: Google Sheet "UPDATE KURS HARIAN" (dibaca otomatis, baris bertanggal terakhir).
Angka = HARGA JUAL (Best Cargo hanya jual). Posting HANYA ke Instagram Story @bestcargo.id, tidak ke Threads.

## Langkah
1. Setup sekali per sesi: `pip install playwright numpy` (pakai Chrome sistem).
2. Tanggal = `TZ=Asia/Jakarta date +%F`. Kalau tanggal itu sudah ada di `kurs/kurs_log.csv`, berhenti.
3. Cek sheet: `python3 -c "import sys;sys.path.insert(0,'automation/kurs');from kurs_story import parse,fetch;print(parse(fetch()))"`.
   Kalau tanggal di sheet BUKAN hari ini, tunggu 10 menit lalu cek lagi (maks 3 kali). Kalau tetap belum update, JANGAN posting; laporkan.
4. Render: `cd automation/kurs && python3 kurs_video.py ../../kurs_out/<tanggal>.mp4` (sekitar 3 menit).
5. Commit & push mp4 ke `kurs_out/`. URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/kurs_out/<tanggal>.mp4`
   (tunggu ~30 detik setelah push sampai URL bisa diakses).
6. `python3 -I automation/kurs/post_story.py <URL>`.
7. Catat di `automation/kurs/kurs_log.csv` (tanggal,tanggal_sheet,ig_story_id), commit, push.
8. Error: maksimal 2 kali coba, lalu laporkan jelas.
