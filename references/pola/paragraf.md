# Paragraf dan Keterkaitan Antarkalimat

## Kapan dibuka

Saat paragraf terasa seperti kumpulan kalimat; saat pembaca bertanya "ini tentang apa?"; saat transisi terasa dipaksakan; saat rujukan `hal ini` atau `tersebut` membingungkan.

## Prinsip

Satu paragraf membawa satu gagasan utama. Kalimat-kalimat di dalamnya bekerja untuk gagasan itu, bukan untuk daftar topik yang kebetulan berdekatan.

## 1. Ide pokok dan kalimat topik

Setiap paragraf harus jelas mau menyampaikan apa. Uji ide pokok:

1. Tulis ide pokok paragraf dalam satu kalimat.
2. Jika tidak bisa, atau hasilnya dua hal berbeda, paragraf itu belum jelas. Pecah atau buang kalimat yang tidak mendukung ide pokok.
3. Pastikan ide pokok itu mudah ditemukan pembaca, biasanya di kalimat pertama.

Letakkan ide pokok di awal, kecuali ada alasan gaya untuk menundanya.

- Lemah: `Ada berbagai faktor. Faktor pertama adalah harga. Faktor kedua adalah kualitas. Faktor ketiga adalah layanan.`
- Lebih jelas: `Harga, kualitas, dan layanan menentukan keputusan pembelian. Harga menjadi pertimbangan pertama...`

Kalimat topik tidak harus selalu satu kalimat pertama. Yang penting, pembaca dapat menyebutkan fungsi paragraf itu setelah membacanya.

## 2. Urutan

Pilih urutan yang sesuai hubungan gagasan:

- umum ke khusus;
- masalah ke solusi;
- klaim ke bukti;
- sebab ke akibat;
- kronologis;
- perbandingan.

Jika urutannya acak, paragraf terasa seperti daftar. Periksa apakah setiap kalimat menambah, menjelaskan, atau membatasi kalimat sebelumnya.

## 3. Transisi

Transisi membantu jika hubungannya memang ada. Jangan menambahkan `Selain itu`, `Oleh karena itu`, atau `Dengan demikian` hanya agar paragraf terasa mengalir.

| Hubungan | Penghubung yang lazim |
| --- | --- |
| Tambahan | `Selain itu`, `Lebih lanjut`, `Di samping itu` |
| Pertentangan | `Namun`, `Akan tetapi`, `Sebaliknya` |
| Sebab-akibat | `Karena itu`, `Akibatnya`, `Oleh sebab itu` |
| Contoh | `Misalnya`, `Sebagai contoh`, `Contohnya` |
| Penegasan | `Dengan kata lain`, `Artinya` |
| Urutan | `Pertama`, `Kedua`, `Akhirnya` |

Jika dua paragraf berturut-turut dimulai dengan transisi yang sama, periksa apakah hubungannya benar-benar sama atau hanya pengulangan.

## 4. Rujukan

`Hal ini`, `tersebut`, `itu`, `mereka`, dan `nya` harus menunjuk satu benda atau orang yang jelas.

- Kabur: `Kebijakan itu gagal. Hal ini mengecewakan banyak pihak.`
- Jelas: `Kebijakan itu gagal. Kegagalan tersebut mengecewakan banyak pihak.`

Jika ada dua benda yang bisa dirujuk oleh `hal ini` atau `tersebut`, ulangi kata bendanya. Jangan membuat pembaca menebak.

## 5. Pengulangan

Pengulangan bisa berfungsi sebagai penekanan atau pengikat. Pengulangan yang tidak berfungsi membuat paragraf berputar.

- Pertahankan pengulangan istilah teknis agar konsisten.
- Ganti pengulangan kata umum dengan kata ganti hanya jika rujukannya jelas.
- Hapus kalimat yang hanya mengulang kalimat sebelumnya dengan kata lain.

## 6. Tumpang tindih antarparagraf

Dua paragraf tidak boleh membahas isi yang sama. Cara mengecek:

1. Tulis ide pokok setiap paragraf dalam satu kalimat, berurutan. Ini peta naskah. `python3 scripts/editorial/naskah.py peta <berkas>` membantu menampilkan kalimat pertama tiap paragraf.
2. Bandingkan setiap ide pokok dengan yang lain, termasuk yang tidak bersebelahan.
3. Jika dua ide pokok sama atau hampir sama, gabungkan isinya ke satu paragraf, lalu hapus yang lain.
4. Jika sebagian isinya sama, pindahkan bagian yang sama ke satu tempat dan biarkan paragraf lain merujuknya.

Bedakan merujuk dan mengulang:

| Merujuk (boleh) | Mengulang (tidak boleh) |
| --- | --- |
| Satu frasa atau kalimat singkat yang menunjuk isi sebelumnya untuk membangun poin baru. | Menjelaskan lagi isi yang sudah dijelaskan, walau dengan kata lain. |
| `Seperti disebut di atas, biaya naik 20%. Karena itu, tim memangkas jumlah rapat.` | Paragraf 1 menjelaskan penyebab biaya naik. Paragraf 2 dibuka dengan menjelaskan penyebab yang sama lagi sebelum masuk ke poin baru. |

Pengecualian: ringkasan atau abstrak memang mengulang isi bab; penutup boleh merangkum dalam satu atau dua kalimat jika jenis tulisannya memerlukan; pengulangan yang disengaja dalam tulisan kreatif.

ID pola untuk reviewer: `paragraf/ide-pokok-kabur` (paragraf tanpa ide pokok yang jelas) dan `paragraf/tumpang-tindih` (dua paragraf membahas isi yang sama). Keduanya berstatus Saran atau Periksa, bukan Kaidah.

## 7. Panjang

Tidak ada jumlah kalimat yang berlaku untuk semua genre. Paragraf pendek bisa terasa terpotong; paragraf panjang bisa kehilangan fokus.

Pecah paragraf jika:

- muncul gagasan utama kedua;
- ada lompatan waktu, tempat, atau sudut pandang;
- pembaca perlu bernapas sebelum rincian berikutnya.

Gabungkan paragraf jika dua paragraf pendek hanya membawa satu gagasan dan transisinya lemah.

## 8. Daftar atau prosa

Gunakan daftar untuk:

- langkah berurutan;
- rincian setara yang mudah dipindai;
- syarat atau pilihan.

Gunakan prosa untuk:

- argumen yang perlu alasan;
- hubungan sebab-akibat;
- narasi.

Jangan mengubah setiap paragraf menjadi daftar. Jangan memaksakan daftar menjadi prosa jika pembaca perlu memindai.

## 9. Daftar periksa

- Apakah ide pokok setiap paragraf bisa ditulis dalam satu kalimat?
- Apakah ada dua paragraf yang membahas isi yang sama? Apakah yang tersisa hanya rujukan singkat?
- Apakah setiap kalimat mendukung gagasan itu?
- Apakah urutannya logis?
- Apakah transisi benar-benar menunjukkan hubungan?
- Apakah `hal ini`/`tersebut` punya rujukan jelas?
- Apakah ada pengulangan yang tidak berfungsi?
- Apakah bentuk daftar/prosa sesuai kebutuhan?

## Sumber

- Badan Bahasa, *Seri Penyuluhan Bahasa Indonesia: Kalimat*, §8.1 dan contoh kepaduan paragraf: [seri-penyuluhan-bahasa-indonesia-kalimat.md](../seri-penyuluhan/seri-penyuluhan-bahasa-indonesia-kalimat.md).
- Prinsip editorial: [../editorial/principles.md](../editorial/principles.md).
