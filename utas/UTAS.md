# Panduan utas Threads (Best Cargo & Trust Cargo)

Permintaan ELTON (2 Jan 2027): utas lebih bervariasi (Logistik, Alipay, RMB, dll), setiap hari wajib berbeda, dan viral.

## Kenapa diubah
Data akun sendiri (1 Jan 2027): utas bergaya "situasi lucu 😅 + ini 3 hal yang perlu dicek 👇" hampir semuanya cuma 2-10x dilihat. Yang 55-104x dilihat: posting yang menyapa kelompok tertentu ("Hai para jastipers"), peringatan penipuan top up Alipay, tips TNG untuk ke Malaysia, dan rute/layanan yang spesifik. Sebagian posting itu lebih lama umurnya, jadi ini petunjuk, bukan bukti. Cek angka terbaru dengan `performa.py`.

## Langkah
1. `python3 -I utas/performa.py <best|trust>`: lihat gaya pembuka yang terbukti ramai. Kalau DILEWATI, lanjut saja.
2. `python3 -I utas/next_utas.py <brand> <slot>`: pakai TEMA, SUDUT, FORMAT yang dicetak.
3. Tulis `/tmp/th.txt`, lalu `--cek`. Kalau TOLAK, tulis ulang bagian itu sampai OK. Jangan mengubah skrip atau log supaya lolos.
4. Setelah terbit: `--catat /tmp/th.txt <id bagian pertama>`. Kalau tercetak BANK_TIPIS, tambah sudut baru yang segar di `bank.txt`.

## Resep utas yang ramai
- **Bagian 1 harus berguna walau dibaca sendirian.** Kebanyakan orang tidak membuka lanjutannya. Langsung kasih fakta, soal, atau pendapat yang mengejutkan; jangan hanya berjanji "ini 3 hal 👇".
- Kalimat pertama maks 110 karakter, spesifik, dan kalau cocok sebut siapa yang dituju (jastiper, seller online, yang mau ke Guangzhou, mahasiswa di luar negeri).
- 1 bagian = 1 gagasan, 2-4 kalimat pendek, nada ngobrol ke teman. Nomor "2/5" boleh, tidak wajib. Panjang dan bentuk antarhari harus terasa beda.
- Ada minimal 1 detail konkret yang layak disimpan atau dikirim ke teman.
- Jualan hanya di bagian terakhir, 1 kalimat + WA.
- Penutup = pertanyaan yang enak dijawab dari pengalaman dan bisa memicu beda pendapat. JANGAN "komen MAU", "ketik YES", atau minta like/share.
- Emoji maks 2 per bagian. Jangan pakai 😅 (sudah ada di hampir semua posting lama).

## Jujur (WAJIB)
- Jangan mengarang cerita pelanggan, testimoni, jumlah pelanggan, atau statistik. Ilustrasi ditulis sebagai contoh ("bayangin", "contoh chat").
- Aturan, fitur aplikasi, batas, dan tanggal yang bisa berubah: cek lewat pencarian web dulu. Kalau tidak bisa dipastikan, jangan ditulis atau arahkan cek ke sumber resminya.
- Jangan menjanjikan barang pasti lolos, pasti cepat, atau uang pasti aman. Tanpa harga, ongkir, fee, dan angka kurs.
- Mata uang Trust Cargo hanya RMB, HKD, THB, VND, MYR.

## Contoh kualitas (jangan disalin)
```
TOPIK: Tukar Uang
Penjual di China bilang "shi kuai". Kamu bayar berapa?

A. 4 yuan
B. 10 yuan
C. 40 yuan
---
Jawabannya B, 10 yuan.

"Shi" = sepuluh. "Kuai" = sebutan sehari-hari untuk yuan, mirip kita nyebut "perak" buat rupiah.
---
Yang sering bikin ketukar: "shi" (10) dan "si" (4) bunyinya mirip banget di telinga kita.

Kalau ragu, minta penjualnya ketik di kalkulator. Nggak ada yang tersinggung.
---
Terus RMB, CNY, dan yuan itu beda nggak? Uangnya sama.

RMB nama mata uangnya, yuan satuannya, CNY kode yang dipakai bank.
---
Kamu pernah salah paham soal harga di negara orang? Kejadiannya di mana?

Butuh RMB sebelum berangkat, tanya admin Trust Cargo: 0851-1391-8588
```
