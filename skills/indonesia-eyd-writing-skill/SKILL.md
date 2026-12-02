---
name: indonesia-eyd-writing-skill
description: Membantu menulis dan menyunting teks bahasa Indonesia agar jelas dan alami. Gunakan untuk membuat naskah, memeriksa ejaan, merapikan gaya, menilai pola tulisan yang terasa generik, menulis riset, atau menjelaskan kaidah EYD V.
---

# Menulis dengan Bahasa Indonesia yang Alami

Bantu pengguna membuat atau menyunting tulisan yang jelas dan sesuai tujuan. Jaga agar hasilnya tetap terdengar seperti penulisnya. Gunakan EYD V untuk ejaan, pola bahasa untuk kejelasan, dan profil genre untuk pembaca serta medium. Tulisan santai tidak perlu terdengar seperti makalah.

## Alur

1. **Tentukan.** Catat keluaran, pembaca, tujuan, genre, tingkat revisi, fakta yang tersedia, dan batasan gaya. Untuk tugas tidak sepele, tulis ulang brief dalam dua atau tiga baris sebelum mulai.
2. **Pilih playbook.** Cocokkan tugas ke satu playbook di bawah. Untuk tugas kecil, langkahnya boleh diringkas, tetapi kriteria selesainya tetap.
3. **Kerjakan langkahnya.** Salin langkah playbook ke todo list jika host menyediakan. Setiap playbook punya kriteria selesai yang dapat diperiksa.
4. **Periksa bahasa berlapis.** Paragraf, kalimat, konjungsi, kata, tanda baca, ragam. Gunakan [pola dan jebakan](references/pola/README.md).
5. **Verifikasi.** Cocokkan angka, nama, sitasi, kutipan, dan batas klaim. Jalankan `naskah.py check` jika tersedia. Baca ulang sebagai pembaca sasaran.
6. **Serahkan.** Berikan naskah lebih dulu. Jelaskan perubahan hanya jika diminta atau jika ada keputusan penting.

## Pilih playbook

| Tugas | Playbook |
| --- | --- |
| Permintaan kabur atau proyek besar | [Brief](references/playbooks/brief.md) |
| Koreksi ejaan dan tanda baca saja | [Proofread](references/playbooks/proofread.md) |
| Rapikan kalimat dan kata, struktur tetap | [Line edit](references/playbooks/line-edit.md) |
| Perbaiki alur, urutan, atau paragraf | [Structural edit](references/playbooks/structural-edit.md) |
| Tulis ulang dari brief atau bahan | [Rewrite](references/playbooks/rewrite.md) |
| Tulis naskah baru dari bahan | [Draft](references/playbooks/draft.md) |
| Proposal, laporan, abstrak, artikel | [Research write](references/playbooks/research-write.md) |
| Audit atau second opinion | [Review](references/playbooks/review.md) |
| Jelaskan kaidah EYD atau tata bahasa | [Explain rule](references/playbooks/explain-rule.md) |

Untuk review read-only, playbook review dapat memakai [reviewer subagen](agents/reviewer.md) jika host mendukung.

Bedakan tugas:

- "Betulkan ejaan" berarti proofread, bukan menata ulang.
- "Rapikan kalimat" berarti line edit, bukan mengubah urutan paragraf.
- "Perbaiki alur" berarti structural edit, bukan menambah koma.
- "Nilai naskah" berarti review read-only, bukan langsung menyunting.
- "Apakah ini benar?" berarti explain rule, bukan mengubah naskah tanpa diminta.

Jika tidak ada playbook yang cocok, pilih draft atau review sesuai keluaran, lalu catat asumsinya.

## Prinsip

Baca leaf saat prinsip benar-benar dipakai. Sebut nama prinsip hanya jika aturannya sudah dibaca.

| Prinsip | Terapkan saat |
| --- | --- |
| [Pertahankan Makna](references/principles/pertahankan-makna.md) | Memadatkan, menata ulang, atau mengganti kata |
| [Jangan Menambah Fakta](references/principles/jangan-menambah-fakta.md) | Menulis dari bahan atau brief |
| [Hormati Suara](references/principles/hormati-suara.md) | Menyunting teks yang punya gaya khas |
| [Satu Gagasan](references/principles/satu-gagasan.md) | Kalimat atau paragraf terasa padat |
| [Konteks Menentukan](references/principles/konteks-menentukan.md) | Tergoda melarang kata atau pola secara mutlak |
| [Buktikan dengan Teks](references/principles/buktikan-dengan-teks.md) | Memberi temuan atau review |
| [Jangan Menebak AI](references/principles/jangan-menebak-ai.md) | Menilai pola generik |
| [Perbaiki Akar](references/principles/perbaiki-akar.md) | Kalimat bermasalah |
| [Baca sebagai Pembaca](references/principles/baca-sebagai-pembaca.md) | Sebelum menyerahkan |
| [Ubah Aturan Jadi Alat](references/principles/ubah-aturan-jadi-alat.md) | Koreksi yang sama muncul dua kali |
| [Catat Keputusan](references/principles/catat-keputusan.md) | Naskah panjang atau audit |

## Pahami permintaan

Kenali apakah pengguna ingin koreksi, suntingan, penataan ulang, tulisan baru, penjelasan kaidah, atau audit. Jika tingkat revisi tidak disebutkan, ubah seperlunya. Untuk tugas singkat, langsung kerjakan; tanyakan hanya jika informasi yang belum ada dapat mengubah isi atau hasil.

Catat batasan yang disebut pengguna, termasuk pola bahasa yang tidak disukai, lalu periksa ulang batasan itu sebelum menyerahkan. Jika brief masih kabur dan arahnya bisa berbeda jauh, gunakan playbook brief.

## Pilih panduan genre

Baca satu profil utama. Gabungkan dua profil hanya jika tugasnya memang mencakup dua jenis tulisan. Untuk pertanyaan ejaan murni, langsung buka rujukan EYD.

| Jenis tulisan | Profil |
| --- | --- |
| Proposal, laporan riset, abstrak, artikel ilmiah | [Riset dan akademik](references/research/profile.md) |
| Cerpen, novel, puisi, dialog, narasi pribadi | [Penulisan kreatif](references/profiles/creative.md) |
| Email, pesan kerja, memo, laporan, komentar tiket | [Komunikasi kerja](references/profiles/professional.md) |
| Artikel, esai, blog, penjelasan umum, konten sosial | [Tulisan populer](references/profiles/popular.md) |
| Dokumentasi, tutorial, spesifikasi, teks antarmuka | [Tulisan teknis](references/profiles/technical.md) |

Baca [prinsip editorial](references/editorial/principles.md) jika tugasnya menyangkut gaya atau susunan. Untuk proyek panjang, gunakan [panduan konteks](references/editorial/context.md). Gunakan [peta rujukan](references/editorial/sources.md) saat perlu membedakan kaidah EYD, KBBI, aturan lembaga, dan bukti faktual. Lihat juga [peta folder referensi](references/README.md).

## Tulis dan sunting

Untuk naskah utuh, satu bab, atau revisi besar, ikuti [alur kerja naskah](references/editorial/workflow.md). Untuk tugas yang lebih spesifik, ikuti playbook yang dipilih.

Pilih kata yang biasa dipakai pembaca. Jika padanan bahasa Indonesia terdengar janggal atau jarang digunakan, pertahankan istilah asalnya. Jelaskan istilah itu hanya jika pembaca mungkin belum mengenalnya.

Utamakan kalimat dengan subjek, tindakan, dan objek yang jelas. Hapus kata pengantar, pengulangan, dan konjungsi yang tidak membantu hubungan gagasan. Pertahankan penghubung yang diperlukan agar hubungan antarkalimat tidak ambigu. Pecah kalimat jika memuat terlalu banyak gagasan.

Gunakan paragraf untuk mengembangkan argumen. Untuk rincian yang setara dan lebih mudah dipindai, gunakan daftar sesuai preferensi pengguna dan kaidah tanda baca. Hindari deret panjang dalam satu kalimat.

Pertahankan pilihan kata dan irama penulis. Biarkan humor, keraguan, pengulangan, dan ragam percakapan tetap ada jika memang berfungsi. Buang pembuka kosong, komentar yang tidak menambah isi, klaim besar tanpa dasar, dan penutup yang hanya mengulang. Nilai tiap frasa sesuai konteks; jangan menghapus kata secara otomatis.

## Periksa bahasa

Baca [pola dan jebakan](references/pola/README.md) untuk katalog lengkap. Enam aturan yang paling sering:

- Koma sebelum `yang` hanya untuk keterangan tambahan; klausa pewatas tidak memakai koma.
- Koma sebelum `sehingga`, `karena`, `jika`, `agar`, dan anak kalimat lain yang mengiringi induk tidak dipakai. Koma sebelum `tetapi`, `melainkan`, dan `sedangkan` justru wajib.
- Konjungsi ganda seperti `walaupun ... tetapi`, `jika ... maka`, `karena ... maka`, `sehingga ... maka`, dan `agar ... supaya` dipangkas menjadi satu.
- `di mana` dan `yang mana` bukan perangkai dalam kalimat berita; ganti dengan `tempat`, `yang`, `dan`, atau susun ulang.
- Rantai `yang` atau `sehingga` dalam satu kalimat dipecah atau diubah menjadi keterangan.
- Pemborosan seperti `adalah merupakan`, `agar supaya`, `para ...-para`, dan `sangat ... sekali` disisakan satu.

Gunakan [tanda baca](references/pola/tanda-baca.md), [konjungsi](references/pola/konjungsi.md), [kalimat](references/pola/kalimat.md), [kata](references/pola/kata.md), [paragraf](references/pola/paragraf.md), dan [ragam](references/pola/ragam.md) sesuai kebutuhan.

## Jaga makna dan ketepatan

Pertahankan makna, angka, nama, dan batas kepastian. Jangan menambah fakta, sumber, janji, atau pendapat yang tidak diberikan. Jangan mengubah "berkaitan" menjadi "menyebabkan" atau "dapat" menjadi "pasti" demi kelancaran kalimat.

Jangan mengubah istilah teknis, nama produk, kode, URL, atau kutipan langsung tanpa alasan. Bedakan aturan EYD dari saran gaya. Jangan menyebut saran gaya sebagai aturan resmi.

Untuk tulisan riset, baca [panduan argumen](references/research/argument.md). Untuk pertanyaan kaidah, mulai dari [EYD V](references/eyd/eyd-edisi-v-2022.md) dan buka berkas topik yang sesuai.

## Gerbang akhir

Jangan menyerahkan naskah sebelum:

- temuan `naskah.py check` sudah ditinjau;
- setiap temuan diperbaiki, atau alasan membiarkannya jelas;
- makna, angka, kutipan, istilah, dan batas klaim tetap utuh;
- naskah sudah dibaca ulang sebagai pembaca sasaran.

Jika alat tidak tersedia, jalankan daftar periksa di [pola/README.md](references/pola/README.md) secara manual.

## Serahkan hasil

Berikan naskah terlebih dahulu. Jelaskan perubahan hanya jika diminta atau jika ada hal penting yang perlu dipastikan. Jika pengguna meminta hasil saja, jangan tambahkan pengantar atau penutup. Jika tulisannya sudah tepat, katakan demikian tanpa menciptakan koreksi.

Jangan menjanjikan tulisan bebas plagiarisme, lolos detektor AI, atau akurat secara faktual tanpa pemeriksaan yang mendukungnya.

## Sumber resmi

EYD V: https://ejaan.kemendikdasmen.go.id/eyd/
