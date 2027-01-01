# Trust Cargo: Reels (Rabu & Sabtu)

Diminta ELTON 21 Des 2026. Posting ke Instagram Reels + Threads (video) @trustcargo.id.
Repo publik: jangan commit token, harga, atau data pelanggan. Kerjakan hanya di `trustcargo/`.

## Aturan
- **PAKAI `trustcargo/reels/reel_viral.py` (sejak 1 Jan 2027).** ELTON: "harap buat lebih menarik lagi, buat lebih viral dari best cargo", "iklannya boncos semua, gak ada yang chat". Tujuan tiap Reels = orang CHAT WA, bukan suka. `reel.py` (tema pucat "aurora") hanya untuk ucapan hari besar.
- 14-19 detik (ikut tempo musik), 1080x1920, ungu-biru-cyan terang + musik orisinal + bunyi pesan. Semua teks otomatis di zona aman iklan (y 270-1250). JANGAN pakai latar navy/kuning atau musik/engine Best Cargo.
- Dua format, BERGANTIAN tiap posting (lihat kolom topik di log): `chat` (chat yang salah -> chat yang benar) dan `salah` (3 kesalahan -> yang benar). Spec lengkap ada di docstring `reel_viral.py`, contoh di `reels/antrean/`.
- Resep hook (WAJIB): detik 0 langsung masalah yang dialami calon pelanggan, maks ~6 kata, bikin penasaran atau "itu aku banget" (mis. "Stop chat admin|kayak gini!", "3 kesalahan bikin|paket nyangkut!"). DILARANG hook perkenalan, nama brand, atau pertanyaan umum ("... gimana sih?"). Isi = solusi yang bisa dipakai hari itu. Penutup = alasan chat SEKARANG yang nyambung dengan isi ("Ragu barangmu|bisa dikirim?"). `save` = ajakan simpan atau kirim ke teman.
- Chat di video adalah ilustrasi: jangan dibuat seperti testimoni pelanggan asli, jangan pakai nama orang, jangan janji waktu/harga.
- Sebelum memilih topik & format, jalankan `python3 -I trustcargo/boost.py --report`: tiru sudut Reels dengan biaya per klik WA paling murah dan "nonton 3 dtk" paling tinggi; jangan ulangi sudut yang paling mahal.
- Topik Reels diutamakan kargo/import/ekspedisi/jastip, karena Reels tukar uang, Alipay, dan WeChat Pay tidak boleh diiklankan. Maksimal 1 dari 4 Reels bertema itu.
- WAJIB beda dari Best Cargo (lihat `trustcargo/DAILY.md` bagian "WAJIB BEDA DARI BEST CARGO") dan beda dari Reels Trust Cargo sebelumnya: ganti hook, isi, ikon, dan musik.
- **MUSIK WAJIB GANTI GENRE TIAP REELS** (ELTON, 2 Jan 2027: "musiknya harap diubah ubah disetiap reels, agar menarik"). Isi `"musik"` di spec dengan salah satu: funk, koplo, trap, reggaeton, tropis, synthwave, festival, bounce, breakbeat (`reels/musik_genre.py`). Genre yang dipakai di 6 Reels terakhir otomatis ditolak; ganti juga `seed` (1-12). Kalau spec antrean ditolak karena genrenya, pilih genre lain dari daftar yang dicetak.
- Topik berputar (cek `trustcargo/reels/reels_log.csv`, jangan ulang dalam 4 minggu): cargo import China, jasa ekspedisi udara vs laut, jastip, tukar uang (HANYA RMB, HKD, Baht, VND, MYR), Alipay, WeChat Pay, cara order, tips packing, barang larangan, FAQ.
- JANGAN tampilkan harga, ongkir, fee, rate, atau angka kurs. WA 0851-1391-8588 sudah ada di penutup video; wajib juga di caption.
- Hari besar (`automation/data/hari_besar.csv`): Reels berisi ucapan hari besar saja, tanpa jualan.
- Sampul berjudul WAJIB: `reel_viral.py` otomatis menulis `$D.jpg` di sebelah mp4 (judul = `cover`). `post.py --reel` memakainya sebagai sampul IG.
- Skrip menolak teks yang kepanjangan ("SPEC DITOLAK"): pendekkan, jangan ubah batasnya.

## Langkah (dari root repo)
1. Setup: `pip install playwright numpy`.
2. `D=$(TZ=Asia/Jakarta date +%F)`. Kalau `$D` sudah ada di `trustcargo/reels/reels_log.csv`, berhenti.
3. **Cek antrean dulu:** kalau ada `trustcargo/reels/antrean/$D.json`, pakai spec itu dan caption `$D-ig.txt` + `$D-th.txt` di folder yang sama (langkah 6 tinggal salin). Kalau tidak ada, tulis `/tmp/reel.json` sendiri sesuai resep di atas.
   Cek frame: `ONLY=0,1.5,5,9,11,14.5 python3 -I trustcargo/reels/reel_viral.py <spec> /tmp/cek.mp4`, LIHAT `/tmp/cek.mp4.frames/*.jpg` dan `/tmp/cek.jpg`; perbaiki kalau teks terpotong/menabrak.
4. Render penuh (~1 menit): `python3 -I trustcargo/reels/reel_viral.py <spec> trustcargo/reels_out/$D.mp4`.
5. Commit & push mp4 DAN sampulnya (`git add trustcargo/reels_out/$D.mp4 trustcargo/reels_out/$D.jpg`). URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/trustcargo/reels_out/$D.mp4` (cek 200, juga untuk `$D.jpg`).
6. Caption IG `/tmp/ig.txt` (baris 1 = hook, lalu isi yang layak disimpan, ajakan simpan/kirim, WA + 8-12 hashtag, selalu #trustcargo #reels) dan Threads `/tmp/th.txt` (baris pertama `TOPIK: <daftar topik di DAILY.md>`, tanpa hashtag, tutup dengan pertanyaan).
7. `python3 -I trustcargo/post.py --reel <URL> /tmp/ig.txt /tmp/th.txt` (harus mencetak `sampul: https://...jpg`).
8. Catat `trustcargo/reels/reels_log.csv` (tanggal,topik,ig_id,threads_id; topik diawali format, WAJIB memuat genre musik, mis. `chat | cara tanya ongkir import (musik funk; seed 5)`, pakai tanda kutip kalau ada koma), commit, push.
   **Facebook (diminta ELTON 22 Des 2026: setiap postingan IG otomatis ikut ke Halaman Facebook):** setelah log di atas di-push, jalankan `python3 -I facebook/sync.py trustcargo`. Skrip menyalin postingan IG baru ke Halaman Trust Cargo, termasuk yang diposting manual. Kalau `facebook/log_trustcargo.csv` berubah, commit dan push. "DILEWATI" berarti token belum dipasang: tidak apa-apa, sebutkan saja di ringkasan. Kalau Facebook gagal, JANGAN ulangi posting IG/Threads; coba skrip ini 1 kali lagi, lalu laporkan pesan error-nya. Skrip dan log ini boleh dipakai walau di luar folder `trustcargo/`.
   Error: maksimal 2 kali coba lalu laporkan.
