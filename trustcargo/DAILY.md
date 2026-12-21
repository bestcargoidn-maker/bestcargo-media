# Trust Cargo: posting otomatis IG + Threads, 3x sehari

Brand terpisah dari Best Cargo. JANGAN ubah apa pun di luar folder `trustcargo/`.
Repo ini publik: jangan commit token, harga, atau data pelanggan.

- Akun: @trustcargo.id (IG + Threads). IG user id 17841466185559499.
- WA (satu-satunya nomor): 0851-1391-8588, https://wa.me/6285113918588
- Layanan: (1) Kirim barang / kargo (udara & laut), (2) Jastip (jasa titip belanja luar negeri), (3) Penukaran uang / money changer.
- Token: `TRUST_IG_ACCESS_TOKEN`, `TRUST_THREADS_ACCESS_TOKEN`. JANGAN pakai token Best Cargo.

## Slot (WIB)
| Slot | Jam | Gaya render | Isi |
|---|---|---|---|
| pagi | 08.00 | `pagi` | Edukasi/tips: cara jastip, barang larangan, tips packing, berat volume, udara vs laut, tips tukar uang sebelum ke luar negeri, cara cek keaslian uang |
| siang | 12.00 | `siang` | Promo layanan. Putar bergantian: kirim barang -> jastip -> penukaran uang (lihat baris slot siang terakhir di log.csv) |
| malam | 19.00 | `malam` | Kepercayaan/FAQ: kenapa Trust Cargo, cara order, berapa lama sampai, keamanan barang & uang, alur jastip |

## Hari besar
Kalau tanggal hari ini ada di `automation/data/hari_besar.csv`: slot **pagi** berisi ucapan hari besar itu (tanpa jualan; title = "Selamat <hari besar>", highlight = kalimat hangat singkat, points boleh kosong, cta = "Salam hangat dari Trust Cargo", gaya `malam`). Slot siang & malam tetap jalan seperti biasa tapi boleh menyinggung suasana hari besar.

## Aturan konten
- Bahasa Indonesia santai. JANGAN tampilkan harga, ongkir, fee jastip, atau angka kurs. Pakai "harga bersaing", "kurs bersaing", ajak cek via WA.
- Jangan klaim negara/rute/estimasi spesifik yang tidak pernah disebut pemilik; kalau perlu, tulis "tanya rute & estimasi via WA".
- Jangan ulangi topik yang ada di `trustcargo/log.csv` dalam 14 hari terakhir. Pilih icon (plane|ship|money|bag) yang sesuai topik dan berbeda dari posting sebelumnya.
- WA 0851-1391-8588 sudah otomatis di footer gambar; wajib juga di caption IG dan Threads.

## Langkah (jalankan dari root repo; SLOT = pagi|siang|malam dari perintah jadwal)
1. `D=$(TZ=Asia/Jakarta date +%F)`. Kalau baris `$D,<SLOT>` sudah ada di `trustcargo/log.csv`, berhenti (jangan dobel).
2. Tulis spec `/tmp/spec.json`: `{"tag","title","highlight","points"(maks 3, pendek),"cta","icon"}`. Title maks ~7 kata, highlight maks ~4 kata.
3. `python3 -I trustcargo/render.py <SLOT> /tmp/spec.json trustcargo/posts/$D-<SLOT>.png`. LIHAT gambarnya; kalau teks terpotong/menumpuk, pendekkan lalu render ulang.
4. Caption IG `/tmp/ig.txt`: santai, 3-6 baris, tutup dengan "📲 Chat WA 0851-1391-8588 (wa.me/6285113918588)" + 6-10 hashtag (selalu #trustcargo).
   Threads `/tmp/th.txt`: baris PERTAMA `TOPIK: <Kirim Barang|Jastip|Penukaran Uang|Ekspedisi Terpercaya>`, lalu teks santai tanpa hashtag, maks 450 karakter, sebut WA, dan tutup dengan pertanyaan pemancing komentar. Untuk tips/FAQ boleh utas 3-4 bagian dipisah baris `---`.
5. `git add trustcargo/posts/$D-<SLOT>.png && git commit -m "trustcargo $D <SLOT>" && git push origin main` (kalau ditolak, `git pull --rebase origin main` lalu push lagi).
6. URL: `https://raw.githubusercontent.com/bestcargoidn-maker/bestcargo-media/main/trustcargo/posts/$D-<SLOT>.png`. Cek `curl -sI` sampai 200.
7. `python3 -I trustcargo/post.py <URL> /tmp/ig.txt /tmp/th.txt`. (Kalau token Threads belum ada, Threads otomatis dilewati.)
8. Tambah baris `trustcargo/log.csv`: `tanggal,slot,topik,ig_id,threads_id`, commit, push.
9. Error token (kode 190/expired): laporkan bahwa token Trust Cargo perlu dibuat ulang di Meta for Developers. Maksimal 2 kali coba untuk error lain.
