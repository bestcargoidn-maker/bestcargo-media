# Trust Cargo: posting otomatis IG + Threads, 3x sehari

Brand terpisah dari Best Cargo. JANGAN ubah apa pun di luar folder `trustcargo/`.
Repo ini publik: jangan commit token, harga, atau data pelanggan.

- Akun: @trustcargo.id (IG + Threads). IG user id 17841466185559499.
- WA (satu-satunya nomor): 0851-1391-8588, https://wa.me/6285113918588
- Layanan (lihat `brand.json`): cargo import & jasa ekspedisi (udara/laut), jastip, penukaran uang HANYA RMB, HKD, Baht (THB), VND, MYR, Alipay & WeChat Pay (top up / bantu bayar supplier China).
- Token: `TRUST_IG_ACCESS_TOKEN`, `TRUST_THREADS_ACCESS_TOKEN`. JANGAN pakai token Best Cargo.

## Slot (WIB) = isi konten
| Slot | Jam | Isi |
|---|---|---|
| pagi | 08.00 | Edukasi/tips, topiknya dari next_utas.py. Contoh: cara jastip, barang larangan, tips packing, berat volume, udara vs laut, tips tukar uang sebelum ke luar negeri, cara aman bayar supplier China |
| siang | 12.00 | Promo layanan, pakai `LAYANAN=` dari next_layout.py (kata pertama kolom topik log = nama layanan itu). Urutan putar: Cargo import -> Jastip -> Tukar uang (Baht/Yuan/dll.) -> Alipay -> WeChat Pay -> Jasa ekspedisi |
| malam | 19.00 | Kepercayaan/FAQ, topiknya dari next_utas.py. Contoh: kenapa Trust Cargo, cara order, berapa lama sampai, keamanan barang & uang, alur jastip, pertanyaan pelanggan |

## Desain: 24 layout x 29 objek, TIDAK BOLEH DOBEL (permintaan ELTON 25 Des 2026)
ELTON: "jangan ada design yang ke double", "setiap hari template, dan elementnya selalu berbeda beda, namun warnanya tetap sama", "identitas warna tetap seperti kita", "jangan ada postingan yang sama antara best dan trust, di hari yang sama".
- Jalankan `python3 -I trustcargo/next_layout.py <SLOT>`. Pakai `LAYOUT=` dan `WARNA=` yang dicetak (jangan pilih sendiri). Layout tidak berulang dalam 18 posting, objek tidak berulang dalam 8 posting, warna navy -> sky -> blue.
- `obj`: pilih dari daftar `OBJEK` yang dicetak, WAJIB cocok dengan topik (mis. tukar uang -> `uang`/`dompet`/`paspor`, packing -> `kardus`/`lakban`, FAQ waktu -> `jam`/`kalender`). `coin` perlu `symbol` (¥ HK$ ฿ ₫ RM), `phone` perlu `chat`, layout `route` perlu `from`, `to`, layout `steps` memakai `"obj":"-"`.
- `render.py` MENOLAK gambar yang melanggar. Kalau ditolak, ikuti hasil next_layout.py; jangan pakai `--uji` untuk posting asli dan jangan mengubah log untuk melewatinya.
- Isi 3 points selalu. Di layout `cari` dan `laptop`, title dan highlight tampil terpisah, jadi keduanya harus tetap masuk akal sendiri-sendiri.
- Warna tetap identitas Trust Cargo (navy, biru, cyan, sky; emas hanya aksen).

## Hari besar (WAJIB desain khusus, permintaan ELTON 22 Des 2026)
Kalau tanggal hari ini ada di `automation/data/hari_besar.csv`: slot **pagi** berisi ucapan hari besar itu, TANPA jualan.
- Kalau sudah ada `trustcargo/hari_besar/<tanggal>-*.html`, pakai itu. Kalau belum, BUAT file HTML baru di sana.
- Desain mengikuti hari itu: ilustrasi SVG ORISINAL buatan sendiri yang menggambarkan hari itu (mis. ibu memeluk anak untuk Hari Ibu, pohon natal & salju untuk Natal, kembang api untuk Tahun Baru, ketupat & masjid untuk Idulfitri, lampion untuk Imlek, bendera & pejuang untuk 17 Agustus). Warna ikut suasana harinya (boleh keluar dari palet biru). Judul pakai font tulisan tangan `Hand`, tanggal, 1 kalimat ucapan, logo kecil + WA lewat `{{FOOTER_LIGHT}}` / `{{FOOTER_DARK}}`.
- DILARANG ikon kargo/pesawat/kapal/kardus/koin di ucapan hari besar. Jangan meniru gambar/logo/teks brand lain; hanya konsep.
- Gaya teks santai, tidak formal (contoh: "Makasih ya, Bu, udah jadi tempat pulang paling nyaman. Sehat dan bahagia selalu! 💛").
- Contoh kualitas: `trustcargo/hari_besar/2026-12-22-hari-ibu.html`, `trustcargo/hari_besar/2026-12-25-natal.html`. Ilustrasi & susunan harus beda dari ucapan sebelumnya.
- Render: `python3 -I trustcargo/render_hari_besar.py trustcargo/hari_besar/<file>.html trustcargo/posts/$D-pagi.png`, LIHAT hasilnya dan rapikan bagian yang menumpuk/aneh.
- Log: kolom layout = `hari-besar`, warna = `WARNA=` dari next_layout.py, obj kosong. Caption IG & Threads juga santai, hashtag seputar hari itu + #trustcargo. Threads `TOPIK: Ekspedisi Terpercaya`, tanpa utas.
- Ucapan hari besar HANYA 1x sehari (slot pagi). Slot siang & malam WAJIB konten biasa sesuai slotnya, tidak bertema hari besar dan tidak mengulang ucapan.

## WAJIB BEDA DARI BEST CARGO
- Seluruh teks dan desain Trust Cargo harus berbeda dari Best Cargo. Sebelum menulis, lihat `BEST_CARGO_HARI_INI=` dari next_layout.py (termasuk rencana yang belum tayang) dan baca 10 baris terakhir `automation/log.csv` (topik Best Cargo). Semua slot memakai layanan/sudut bahasan yang BERBEDA dari Best Cargo hari itu, dan JANGAN membuat judul, kalimat, atau sudut topik yang sama/mirip di hari yang sama.
- Jangan pakai frasa khas Best Cargo: "Harga Termurah", "One Cargo for All Countries", "Kirim aman!", "Cek harga via WA/WhatsApp", "Order dari ...?", "Belanja dari ...? Kirim aman", "Tukar valas jadi gampang", "Kargo udara <negara>".
- Gaya Trust Cargo: kata kunci "terpercaya", "bersaing", "konsultasi gratis", "tanpa pusing", "dibantu admin". Tagline: "Kirim, Titip, Tukar. Semua Terpercaya." CTA pakai variasi seperti "Konsultasi gratis via WA", "Tanya admin sekarang", "Cek kurs hari ini".
- Jangan pakai warna kuning Best Cargo (#FFDE59) atau template Best Cargo (`automation/render_html.py`). Hanya `trustcargo/render.py`.

## Aturan konten
- Mata uang yang dilayani HANYA RMB, HKD, Baht (THB), VND, MYR. JANGAN sebut SGD/S$, USD/$, atau mata uang lain.
- Bahasa Indonesia santai, ngobrol, jangan terlalu formal. JANGAN tampilkan harga, ongkir, fee jastip, rate Alipay/WeChat Pay, atau angka kurs. Pakai "bersaing", ajak cek via WA.
- Jangan klaim negara/rute/estimasi spesifik yang belum pasti; tulis "tanya rute & estimasi via WA".
- Jangan ulangi topik yang ada di `trustcargo/log.csv` dalam 14 hari terakhir.
- WA 0851-1391-8588 sudah otomatis di footer gambar; wajib juga di caption IG dan Threads.

## Threads: utas bervariasi + viral (permintaan ELTON 2 Jan 2027)
ELTON: "utas lebih bervariasi ya: Logistic, Alipay, RMB, dll", "setiap hari wajib berbeda", "dan utas yang viral".
Ikuti `utas/UTAS.md` (boleh dipakai walau di luar folder `trustcargo/`). Ringkasnya:
- `python3 -I utas/next_utas.py trust <SLOT>` menentukan TEMA, SUDUT, dan FORMAT hari ini. Gambar, caption IG, dan utas slot ini semuanya membahas SUDUT itu. Jangan pilih topik sendiri.
- Slot siang tetap promo `LAYANAN=` dari next_layout.py, sudutnya dari next_utas.py (1 posting atau utas 2-3 bagian). Pagi dan malam WAJIB utas 4-6 bagian.
- Baris PERTAMA `/tmp/th.txt` = `TOPIK: <pilihan dari TOPIK_THREADS=>`. Bagian dipisah baris `---`.
- Sebelum posting, naskah WAJIB lolos `--cek`; sesudah terbit WAJIB `--catat`.
- Slot hari besar tetap tanpa utas (script mencetak `HARI_BESAR`).

## Langkah (jalankan dari root repo; SLOT = pagi|siang|malam dari perintah jadwal)
1. `D=$(TZ=Asia/Jakarta date +%F)`. Kalau ada baris yang diawali `$D,<SLOT>,` di `trustcargo/log.csv`, berhenti (jangan dobel).
2. `python3 -I trustcargo/next_layout.py <SLOT>` -> LAYOUT, WARNA, daftar OBJEK. Lalu `python3 -I utas/next_utas.py trust <SLOT>` -> TEMA, SUDUT, FORMAT (kecuali slot hari besar).
3. Tulis spec `/tmp/spec.json`: `{"tag","title","highlight","points"(maks 3, pendek),"cta","obj",...}`. Title maks ~6 kata, highlight maks ~4 kata, tiap point maks ~6 kata.
4. `python3 -I trustcargo/render.py <LAYOUT> /tmp/spec.json trustcargo/posts/$D-<SLOT>.png --warna <WARNA>`. LIHAT gambarnya; kalau teks terpotong/menumpuk/menabrak objek, pendekkan lalu render ulang.
5. Caption IG `/tmp/ig.txt`: santai, 3-6 baris, tutup dengan "📲 Chat WA 0851-1391-8588 (wa.me/6285113918588)" + 8-12 hashtag relevan (selalu #trustcargo; contoh: #cargoimport #jasaekspedisi #jastip #alipay #wechatpay #tukarbaht #moneychanger #importchina #kirimbarang).
   Threads `/tmp/th.txt` sesuai `utas/UTAS.md`, lalu `python3 -I utas/next_utas.py trust <SLOT> --cek /tmp/th.txt` sampai tercetak OK.
6. `git add trustcargo/posts/$D-<SLOT>.png && git commit -m "trustcargo $D <SLOT>" && git push origin main` (kalau ditolak: `git pull --rebase origin main`, lalu push lagi).
7. URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/trustcargo/posts/$D-<SLOT>.png`. Cek `curl -sI` sampai 200.
8. `python3 -I trustcargo/post.py <URL> /tmp/ig.txt /tmp/th.txt`.
9. Tambah baris `trustcargo/log.csv`: `tanggal,slot,layout,topik,ig_id,threads_id,warna,obj` (threads_id = id bagian pertama). Jalankan `python3 -I utas/next_utas.py trust <SLOT> --catat /tmp/th.txt <threads_id>`, lalu commit (log.csv, utas_log.csv, dan utas/bank.txt kalau ditambah) dan push.
   **Facebook (diminta ELTON 22 Des 2026: setiap postingan IG otomatis ikut ke Halaman Facebook):** setelah log di atas di-push, jalankan `python3 -I facebook/sync.py trustcargo`. Skrip menyalin postingan IG baru ke Halaman Trust Cargo, termasuk yang diposting manual. Kalau `facebook/log_trustcargo.csv` berubah, commit dan push. "DILEWATI" berarti token belum dipasang: tidak apa-apa, sebutkan saja di ringkasan. Kalau Facebook gagal, JANGAN ulangi posting IG/Threads; coba skrip ini 1 kali lagi, lalu laporkan pesan error-nya. Skrip dan log ini boleh dipakai walau di luar folder `trustcargo/`.
10. Error token (kode 190/expired): laporkan bahwa token Trust Cargo perlu dibuat ulang di Meta for Developers. Maksimal 2 kali coba untuk error lain.

## Iklan Reels (AKTIF sejak 22 Des 2026, jadwal harian 19.40 WIB)
Aturan dari ELTON (22 Des 2026):
- Posting/Reels ucapan hari besar TIDAK BOLEH diiklankan.
- Iklan hanya untuk Reels, dan setiap Reels diiklankan MAKSIMAL 5 hari, lalu dihentikan.
- Budget Trust Cargo: Rp80.000 per hari. Kampanye sendiri ("Trust Cargo Chat WA") di akun iklan yang sama dengan Best Cargo. JANGAN ubah kampanye Best Cargo, jangan naikkan budget tanpa persetujuan ELTON.
- Tujuan iklan = klik ke WhatsApp (sejak 1 Jan 2027, ELTON: "iklannya boncos semua, gak ada yang chat"). Tombol iklan membuka wa.me dengan pesan yang sudah terisi, diawali "Halo Trust Cargo, saya lihat Reels-nya". Kampanye lama "Trust Cargo Auto Boost" (mengejar suka) HARUS tetap dijeda, supaya budget tidak dobel.
- Ukuran berhasil: biaya per klik WA (`python3 -I trustcargo/boost.py --report`), bukan jumlah suka. Klik belum tentu jadi chat; jumlah chat hanya terlihat di WhatsApp.
- Kalau WhatsApp 0851-1391-8588 sudah ditautkan ke Halaman Facebook Trust Cargo, iklan bisa dinaikkan ke tujuan percakapan WhatsApp (destination WHATSAPP, optimasi CONVERSATIONS). Laporkan ke ELTON kalau sudah bisa.
- Reels tukar uang, Alipay, WeChat Pay tidak diiklankan (mengikuti Best Cargo, yang tidak mengiklankan money changer).
- Jalankan dari root repo: `python3 -I trustcargo/boost.py --check`, `--dry-run`, lalu tanpa opsi. Log: `trustcargo/boost_log.csv` (commit & push setelah berubah).
- Env: META_ADS_TOKEN, META_AD_ACCOUNT_ID, TRUST_IG_ACCESS_TOKEN. Page Facebook Trust Cargo (1566009683270320) sudah ada di skrip.
- IG @trustcargo.id dimiliki portofolio "Cargo Termurah Dan Terpercaya" dan dibagikan ke portofolio BestCargo. Jangan dipindahkan/dihapus: posting otomatis dan iklan bisa terputus.
