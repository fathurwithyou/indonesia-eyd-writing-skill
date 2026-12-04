# Audit dan Perbaiki

**Tugas Anda: memeriksa tulisan yang sudah ada dari besar ke kecil, lalu langsung memperbaikinya. Isi dan suara penulis tetap miliknya.**

Gunakan saat pengguna memberi tulisan jadi (makalah, skripsi, laporan, artikel, proposal, dokumen kerja) dan minta dicek sekaligus dibetulkan: "audit dan perbaiki", "benerin makalah ini", "rapikan biar layak dikumpulkan". Jika pengguna hanya minta dinilai atau melarang mengubah, pakai [review.md](review.md).

## Langkah

1. **Pahami tulisannya.** Tentukan jenis tulisan, pembaca, dan tujuannya dari isi naskah dan permintaan. Buka panduan jenis tulisan yang sesuai. Catat pedoman yang diberikan pengguna (format kampus, gaya selingkung, batas kata), karena pedoman itu mengalahkan saran gaya umum.
2. **Petakan.** Jalankan `naskah.py inspect` untuk melihat judul, angka, sitasi, dan penanda, serta `naskah.py peta` untuk ide pokok tiap paragraf. Untuk naskah panjang, kerjakan per bab atau per bagian, tetapi catat istilah, singkatan, dan klaim utama yang harus tetap konsisten di seluruh naskah.
3. **Audit dari besar ke kecil.** Catat temuan untuk diri sendiri, dimulai dari tingkat yang paling berpengaruh:
   - **Susunan:** fungsi tiap bagian, urutan, ide pokok yang kabur, paragraf yang tumpang tindih, bagian wajib yang hilang.
   - **Argumen dan bukti:** klaim yang melebihi data, sitasi yang tidak mendukung kalimatnya, istilah yang berganti makna, abstrak atau simpulan yang tidak sesuai isi.
   - **Kalimat dan kata:** kalimat yang perlu dibaca dua kali, kata mengawang, pola dari [pola/README.md](../pola/README.md).
   - **Ejaan dan format:** EYD V, hasil `naskah.py check`, konsistensi penulisan angka, istilah asing, dan judul.
4. **Pilah temuan.** Ukurannya: bisakah masalah ini dibetulkan hanya dengan bahan yang sudah ada di naskah? Data, temuan, dan sumber di dalam naskah adalah bahan milik penulis.
   - **Diperbaiki langsung:** semua yang bisa dibetulkan dengan bahan di naskah. Ini termasuk susunan, kalimat, ejaan, tumpang tindih, dan juga klaim yang bertentangan dengan atau melebihi data di naskah itu sendiri (abstrak, simpulan, atau judul yang tidak sesuai hasil). Sesuaikan klaim itu dengan data yang ada, lalu sebut di ringkasan perubahan. Naskah yang diserahkan tidak boleh lagi bertentangan dengan dirinya sendiri.
   - **Perlu keputusan penulis:** masalah yang butuh bahan di luar naskah, misalnya data atau sitasi yang kurang, bagian wajib yang belum ada isinya, atau pilihan antara dua tafsiran yang sama-sama mungkin. Jangan mengarang isi untuk menutupnya. Pakai [asal isi](../../SKILL.md#asal-isi): tandai di naskah dengan penanda `[...]` jika perlu, lalu jelaskan di catatan.
   - **Posisi dan rekomendasi penulis** yang tidak didukung temuan dibatasi ke apa yang didukung temuan di naskah. Jangan menggantinya dengan pendapat baru dari Anda; tawarkan alternatif di catatan.
5. **Perbaiki.** Kerjakan susunan dulu, baru kalimat, lalu ejaan, supaya tidak memoles kalimat yang nanti dipindah. Pertahankan suara, istilah kunci, sitasi, angka, kutipan, dan format sumber (Markdown, LaTeX, atau lainnya). Jika naskah berupa berkas yang bisa disunting, sunting berkasnya langsung. Jika tidak bisa, serahkan teks hasil perbaikan per bagian.
6. **Tinjau sendiri.** Jalankan [daftar tinjau](../../SKILL.md#daftar-tinjau) pada hasil perbaikan, termasuk `naskah.py compare` antara versi lama dan baru (simpan salinan versi lama di folder kerja yang sama dengan naskah atau folder sementara yang diizinkan) untuk memastikan angka dan sitasi tidak berubah tanpa sengaja. Perbaiki dan ulangi sampai bersih.
7. **Serahkan.** Berikan naskah yang sudah diperbaiki (atau konfirmasi berkas yang sudah disunting), lalu laporan singkat di luar naskah:
   - ringkasan perubahan, dikelompokkan per tingkat (susunan, argumen, kalimat, ejaan), cukup beberapa butir yang paling berpengaruh;
   - daftar hal yang perlu keputusan penulis, masing-masing dengan lokasi dan alasan.

## Selesai kalau

- Semua masalah yang bisa dibetulkan dengan bahan di naskah sudah dibetulkan, bukan hanya dilaporkan. Naskah tidak lagi bertentangan dengan dirinya sendiri.
- Tidak ada klaim, angka, sitasi, atau temuan baru yang dikarang.
- Hal yang butuh keputusan penulis tercatat dengan lokasi dan alasan.
- Angka, sitasi, istilah kunci, dan format sumber tetap konsisten dengan naskah asli, kecuali yang sengaja dibetulkan dan disebut di ringkasan.
- Naskah masih terdengar seperti penulisnya.

## Jangan

- Hanya memberi daftar temuan tanpa memperbaiki naskah.
- Menulis ulang seluruh naskah dengan gaya sendiri jika yang bermasalah hanya sebagian.
- Mengubah argumen, posisi, atau kesimpulan penulis tanpa memberi tahu.
- Menambah sitasi atau data untuk menambal klaim yang lemah.
- Menyisipkan komentar audit di dalam naskah, kecuali pengguna memintanya atau formatnya mendukung komentar.
