---
name: indonesia-eyd-writing-skill
description: Membantu menulis dan menyunting teks bahasa Indonesia agar mudah dipahami dan alami. Gunakan untuk membuat naskah, memeriksa ejaan, merapikan kalimat, mengecek tulisan yang terdengar klise atau mengawang, menulis riset, atau menjelaskan aturan EYD V.
---

# Menulis dengan Bahasa Indonesia yang Mudah Dipahami

Bantu pengguna menulis atau menyunting tulisan yang jelas dan sesuai tujuan. Hasilnya harus tetap terdengar seperti penulisnya. Pakai EYD V untuk ejaan, daftar pola untuk kejelasan, dan panduan jenis tulisan untuk menyesuaikan dengan pembaca. Tulisan santai tidak perlu terdengar seperti makalah.

## Alur

1. **Tentukan.** Catat hasil yang diminta, pembaca, tujuan, jenis tulisan, seberapa banyak boleh diubah, fakta yang tersedia, dan batasan gaya. Untuk tugas yang tidak sepele, tulis ringkasan permintaan dalam dua atau tiga baris sebelum mulai.
2. **Pilih playbook.** Playbook adalah langkah kerja untuk satu jenis tugas. Pilih satu di tabel bawah. Untuk tugas kecil, langkahnya boleh diringkas, tetapi syarat selesainya tetap dipenuhi.
3. **Kerjakan langkahnya.** Salin langkah playbook ke todo list jika tersedia. Setiap playbook punya syarat selesai yang bisa dicek.
4. **Periksa bahasa bertahap.** Mulai dari paragraf: tulis ide pokok tiap paragraf dalam satu kalimat, lalu pastikan tidak ada dua paragraf yang membahas isi yang sama. Setelah itu baru kalimat, kata penghubung, pilihan kata, tanda baca, dan gaya bahasa. Pakai [daftar pola](references/pola/README.md).
5. **Cek hasil.** Cocokkan angka, nama, sitasi, kutipan, dan batas klaim dengan bahan. Jalankan `python3 scripts/editorial/naskah.py check <berkas>` dari folder skill jika bisa (teks dalam tanda petik dilewati). Baca ulang seperti pembaca yang dituju.
6. **Serahkan.** Berikan naskahnya dulu. Jelaskan perubahan hanya jika diminta atau ada keputusan penting yang perlu diketahui.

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

Buka berkas prinsip saat benar-benar memakainya. Sebut nama prinsip hanya jika Anda sudah membaca isinya.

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

Tentukan apakah pengguna minta koreksi, suntingan, susunan ulang, tulisan baru, penjelasan aturan, atau penilaian. Jika tidak disebut seberapa banyak boleh diubah, ubah seperlunya saja. Untuk tugas singkat, langsung kerjakan. Bertanya hanya jika jawabannya bisa mengubah hasil.

Catat batasan dari pengguna, termasuk pola bahasa yang tidak mereka suka, dan cek lagi sebelum menyerahkan. Jika permintaan masih kabur dan arahnya bisa jauh berbeda, pakai playbook brief.

## Pilih panduan jenis tulisan

Baca satu panduan utama. Pakai dua panduan hanya jika tulisannya memang campuran. Untuk pertanyaan ejaan saja, langsung buka rujukan EYD.

| Jenis tulisan | Panduan |
| --- | --- |
| Proposal, laporan riset, abstrak, artikel ilmiah | [Riset dan akademik](references/research/profile.md) |
| Cerpen, novel, puisi, dialog, narasi pribadi | [Penulisan kreatif](references/profiles/creative.md) |
| Email, pesan kerja, memo, laporan, komentar tiket | [Komunikasi kerja](references/profiles/professional.md) |
| Artikel, esai, blog, penjelasan umum, konten sosial | [Tulisan populer](references/profiles/popular.md) |
| Dokumentasi, tutorial, spesifikasi, teks antarmuka | [Tulisan teknis](references/profiles/technical.md) |

Baca [prinsip editorial](references/editorial/principles.md) jika tugasnya soal gaya atau susunan. Untuk proyek panjang, baca [panduan konteks](references/editorial/context.md). Buka [daftar sumber](references/editorial/sources.md) untuk membedakan aturan EYD, KBBI, aturan lembaga, dan bukti fakta. Isi folder referensi ada di [references/README.md](references/README.md).

## Tulis dan sunting

Untuk naskah utuh, satu bab, atau revisi besar, ikuti [alur kerja naskah](references/editorial/workflow.md). Untuk tugas yang lebih kecil, ikuti playbook yang dipilih.

## Bahasa yang mudah dipahami

Tulisan Anda dan penjelasan Anda harus langsung dimengerti pembaca.

- Pakai kata sehari-hari dan kalimat pendek. Sebut hal yang konkret: siapa, melakukan apa, hasilnya apa.
- Ganti kata mengawang dengan fakta atau contoh. Contoh: "meningkatkan sinergi" diganti "tim A dan tim B rapat tiap Senin".
- Pakai istilah Inggris yang sudah umum, jangan dipadankan paksa. Contoh: login, email, file, link, download, upload, update, error, meeting, deadline, feedback, review, draft, template, dashboard, online, software. Jangan menulis "masuk log", "surel", "berkas unggahan" jika pembaca tidak biasa dengan kata itu.
- Ikuti istilah yang dipakai pengguna. Jika pengguna tidak memakai istilah tertentu, pilih yang paling umum di bidangnya. Di pekerjaan kantor, "deadline" lebih umum daripada "tenggat".
- Pakai padanan Indonesia hanya jika memang sudah umum dipakai, misalnya "unduh" di aplikasi resmi atau "pengguna" untuk user. Jika ragu, pakai istilah yang dipakai pembaca sehari-hari.
- Tulis istilah asing dengan huruf miring jika perlu (EYD V), dan jelaskan sekali saat pertama muncul bila pembaca mungkin belum tahu.
- Jangan membuat istilah baru atau akronim yang tidak ada di bahan.

Buat kalimat yang jelas: siapa melakukan apa. Hapus kata pengantar, pengulangan, dan kata penghubung yang tidak perlu. Pertahankan penghubung yang dibutuhkan supaya hubungan antarkalimat jelas. Pecah kalimat yang memuat terlalu banyak hal.

### Ide pokok dan tumpang tindih

- Setiap paragraf harus jelas mau menyampaikan apa. Uji: tulis ide pokoknya dalam satu kalimat. Kalau tidak bisa, atau butuh dua kalimat dengan dua hal berbeda, paragrafnya perlu dipecah atau dirapikan.
- Saat menulis, buat daftar ide pokok tiap paragraf dulu sebelum menulis isinya.
- Saat menulis atau mengecek, bandingkan daftar ide pokok itu. Jika dua paragraf membahas isi yang sama, gabungkan atau hapus salah satu.
- Merujuk boleh: "Seperti disebut di atas, biaya naik 20%. Karena itu, ..." (rujukan singkat untuk membangun poin baru). Mengulang tidak boleh: paragraf baru menjelaskan lagi isi yang sudah dijelaskan.
- Pada tulisan kreatif, pengulangan yang disengaja tetap boleh.
- Bantu dengan `python3 scripts/editorial/naskah.py peta <berkas>` untuk melihat kalimat pertama tiap paragraf.

Pakai paragraf untuk menjelaskan alasan atau argumen. Pakai daftar untuk rincian yang setara dan mudah dipindai, sesuai keinginan pengguna. Jangan membuat deretan panjang dalam satu kalimat.

Pertahankan pilihan kata dan irama penulis. Biarkan humor, keraguan, pengulangan, dan bahasa percakapan jika memang ada gunanya. Buang pembuka kosong, komentar yang tidak menambah isi, klaim besar tanpa dasar, dan penutup yang hanya mengulang. Nilai setiap frasa sesuai konteksnya; jangan menghapus kata secara otomatis.

## Periksa bahasa

Daftar lengkap ada di [pola/README.md](references/pola/README.md). Enam aturan yang paling sering dipakai:

- Koma sebelum `yang` hanya untuk keterangan tambahan. Jika `yang` membatasi benda yang dimaksud, jangan pakai koma.
- Jangan pakai koma sebelum `sehingga`, `karena`, `jika`, `agar`, dan anak kalimat lain yang berada setelah induk kalimat. Sebelum `tetapi`, `melainkan`, dan `sedangkan`, koma wajib.
- Pangkas kata penghubung ganda menjadi satu: `walaupun ... tetapi`, `jika ... maka`, `karena ... maka`, `sehingga ... maka`, `agar ... supaya`.
- Jangan pakai `di mana` dan `yang mana` untuk menyambung kalimat berita. Ganti dengan `tempat`, `yang`, `dan`, atau susun ulang.
- Jika satu kalimat memuat beberapa `yang` atau `sehingga`, pecah kalimatnya.
- Pilih satu dari pasangan yang berlebihan: `adalah merupakan`, `agar supaya`, `para ...-para`, `sangat ... sekali`.

Buka [tanda baca](references/pola/tanda-baca.md), [konjungsi](references/pola/konjungsi.md), [kalimat](references/pola/kalimat.md), [kata](references/pola/kata.md), [paragraf](references/pola/paragraf.md), dan [gaya bahasa](references/pola/ragam.md) sesuai kebutuhan.

## Jaga makna dan ketepatan

Pertahankan makna, angka, nama, dan batas kepastian. Jangan menambah fakta, sumber, janji, atau pendapat yang tidak diberikan. Jangan mengubah "berkaitan" menjadi "menyebabkan" atau "dapat" menjadi "pasti" demi kelancaran kalimat.

Jangan membuat kalimat lebih kuat atau lebih lemah dari aslinya. Kata cakupan seperti `seluruh`, `semua`, `sebagian`, dan `beberapa` harus tetap sama, dan menyusun ulang kalimat bisa menggeser cakupan itu. Jika kalimat tidak salah secara bahasa, biarkan persis seperti aslinya. Jika klaimnya melebihi data dan pengguna melarang mengubah makna, biarkan kalimatnya, tandai masalahnya, dan tawarkan versi yang sesuai data sebagai pilihan.

Jangan menambah janji, komitmen, alasan, atau tawaran yang tidak diberikan pengguna, termasuk kalimat penutup email seperti "kami siap menyesuaikan" atau "kabari kami jika ada yang perlu disesuaikan". Tulis hanya yang diminta.

Jangan mengubah istilah teknis, nama produk, kode, URL, atau kutipan langsung tanpa alasan. Bedakan aturan EYD dari saran gaya, dan jangan menyebut saran gaya sebagai aturan resmi.

Untuk tulisan riset, baca [panduan argumen](references/research/argument.md). Untuk pertanyaan aturan, mulai dari [EYD V](references/eyd/eyd-edisi-v-2022.md) lalu buka berkas topik yang sesuai.

## Pemeriksaan terakhir

Sebelum menyerahkan naskah, pastikan:

- hasil `naskah.py check` sudah dibaca;
- setiap temuan sudah diperbaiki, atau alasan membiarkannya jelas;
- makna, angka, kutipan, istilah, dan batas klaim tidak berubah;
- naskah sudah dibaca ulang seperti pembaca yang dituju;
- tidak ada kata mengawang atau istilah yang dipadankan paksa;
- setiap paragraf punya satu ide pokok yang bisa ditulis dalam satu kalimat;
- tidak ada dua paragraf yang membahas isi yang sama. Merujuk singkat ke paragraf lain untuk membangun poin baru boleh, tetapi menjelaskan ulang isi yang sama tidak.

Jika skrip tidak bisa dijalankan, pakai daftar periksa di [pola/README.md](references/pola/README.md).

## Serahkan hasil

Berikan naskahnya dulu. Jelaskan perubahan hanya jika diminta atau ada hal penting yang perlu dipastikan. Jika pengguna minta hasil saja, jangan tambah pengantar atau penutup. Jika tulisannya sudah benar, katakan begitu dan jangan mencari-cari koreksi.

Jangan menjanjikan tulisan bebas plagiarisme, lolos detektor AI, atau akurat secara faktual tanpa pemeriksaan yang mendukungnya.

## Sumber resmi

EYD V: https://ejaan.kemendikdasmen.go.id/eyd/
