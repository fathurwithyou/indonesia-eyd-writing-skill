# Skill Menulis Bahasa Indonesia

Skill ini membantu agen membuat dan menyunting tulisan yang jelas, alami, dan sesuai konteks. EYD V menjadi dasar ejaan; pola bahasa, playbook, dan profil genre membantu agen bekerja dari brief sampai naskah akhir.

## Isi repo

- `skills/indonesia-eyd-writing-skill/`: skill inti. `SKILL.md` adalah router utama, alur kerja, daftar playbook, dan indeks prinsip; isinya (path relatif ke folder itu):
  - `references/eyd/`: EYD V dan rujukan per topik.
  - `references/editorial/`: prinsip, alur kerja, konteks, peta sumber, dan log keputusan.
  - `references/pola/`: enam lapisan pola dan jebakan: tanda baca, konjungsi, kalimat, kata, paragraf, ragam.
  - `references/playbooks/`: langkah per jenis tugas, dari proofread sampai research write.
  - `references/principles/`: aturan bernama untuk keputusan yang berulang.
  - `references/profiles/`: empat profil non-riset.
  - `references/research/`: profil riset dan panduan argumen ilmiah.
  - `references/seri-penyuluhan/`: uraian Badan Bahasa sebagai bahan pendamping.
  - `agents/reviewer.md`: reviewer read-only untuk audit dan second opinion.
  - `scripts/editorial/naskah.py`: inventaris, perbandingan, dan pemeriksaan pola.
- `evals/`: kasus uji, contoh hasil, dan protokol eval.
- `docs/guide.md`: empat resep tugas pertama.
- `docs/research/pstack.md`: catatan riset dan keputusan adopsi dari pstack.
- `skills/indonesia-eyd-*/`: enam skill per kegunaan (lihat di bawah), tipis dan bergantung pada skill inti.
- `scripts/check_skill.py`: pemeriksa struktur, tautan, dan pola.

Pendekatan penyuntingan juga mengambil prinsip dari [no-ai-slop](https://github.com/petergyang/no-ai-slop). Profil riset merujuk pada [research-proposal](https://github.com/luwill/research-skills/tree/main/research-proposal).

[Panduan Argumen Ilmiah](skills/indonesia-eyd-writing-skill/references/research/argument.md) mengadaptasi teknik dari [Research Paper Writing](https://github.com/Master-cai/Research-Paper-Writing-Skills/tree/main/research-paper-writing) untuk proposal, laporan tugas akhir, dan artikel ilmiah berbahasa Indonesia.

## Skill per kegunaan

Plugin ini berisi satu skill inti dan enam skill khusus. Skill inti memegang aturan bersama (prinsip, asal isi, pola, EYD V, daftar tinjau, dua peran penulis dan peninjau). Skill khusus hanya memuat langkah satu kegunaan dan membaca skill inti, sehingga agent memuat yang dibutuhkan saja.

| Skill | Dipakai saat |
| --- | --- |
| `indonesia-eyd-menulis` | Menulis naskah baru dari ide, poin, atau catatan acak |
| `indonesia-eyd-menyunting` | Koreksi ejaan, rapikan kalimat, perbaiki alur, atau tulis ulang |
| `indonesia-eyd-riset` | Proposal, latar belakang, abstrak, laporan, artikel ilmiah |
| `indonesia-eyd-audit-perbaiki` | Tulisan jadi yang diperiksa semua tingkat lalu langsung dibetulkan |
| `indonesia-eyd-review` | Menilai tanpa mengubah, atau second opinion |
| `indonesia-eyd-jelaskan-kaidah` | Pertanyaan aturan EYD V dan tata bahasa |

Skill khusus memakai tautan relatif ke `../indonesia-eyd-writing-skill/`, jadi selalu dipasang bersama skill inti. Skills CLI dan plugin Claude Code memasang ketujuhnya sekaligus.

## Memasang

### Skills CLI

```bash
npx skills add fathurwithyou/indonesia-eyd-writing-skill --skill indonesia-eyd-writing-skill
```

Skills CLI memasang ketujuh skill. Untuk satu skill saja, tambahkan `--skill <nama>`, dan selalu sertakan `indonesia-eyd-writing-skill` karena skill khusus bergantung padanya.

### Plugin Claude Code

```text
/plugin marketplace add fathurwithyou/indonesia-eyd-writing-skill
/plugin install indonesia-eyd-writing-skill@indonesia-eyd
```

### Pasang manual

Salin semua folder di dalam `skills/` (tujuh folder) ke salah satu folder berikut. Skill khusus bergantung pada skill inti, jadi jangan menyalin sebagian:

| Aplikasi | Dalam proyek | Untuk semua proyek |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

Untuk host yang menerima unggahan skill, buat ZIP per folder skill, dan unggah skill inti bersama skill khusus yang Anda pakai.

## Menggunakan

> Gunakan skill indonesia-eyd-writing-skill sebagai panduan utama. Baca naskah dan pedoman yang saya berikan. Susun lalu sunting bab untuk pembaca yang dituju. Periksa kembali alur, angka, sitasi, dan batas klaim sebelum menyerahkan versi akhir.

Untuk mengaudit dan langsung memperbaiki tulisan yang sudah ada, misalnya makalah:

> Pakai skill indonesia-eyd-writing-skill. Audit dan perbaiki makalah di `makalah.md`: susunan, argumen, kalimat, dan ejaan. Sunting berkasnya langsung, lalu beri ringkasan perubahan dan daftar hal yang perlu saya putuskan.

Agent akan memeriksa dari tingkat besar ke kecil, membetulkan semua yang tidak mengubah isi, dan menandai hal yang butuh keputusan Anda, seperti klaim yang melebihi data atau sitasi yang kurang. Jika Anda hanya ingin dinilai tanpa diubah, katakan "nilai saja, jangan diubah".

Alur singkat:

1. Tentukan tugas, pembaca, genre, dan batasan.
2. Pilih playbook di `references/playbooks/README.md`.
3. Tulis atau sunting.
4. Periksa bahasa dengan `references/pola/README.md`.
5. Jalankan `naskah.py check`, verifikasi fakta/klaim, lalu serahkan.

Untuk memetakan bab, membandingkan dua draf, atau memeriksa pola, jalankan dari folder `skills/indonesia-eyd-writing-skill/`. Alat ini memakai Python 3.10+ tanpa paket tambahan.

```sh
python3 scripts/editorial/naskah.py inspect bab-1.tex
python3 scripts/editorial/naskah.py compare draf-lama.md draf-baru.md
python3 scripts/editorial/naskah.py check draf-baru.md
```

`check` mengeluarkan kandidat temuan, bukan perbaikan otomatis. Temuan harus dibaca dalam konteks. Lihat [alur kerja naskah](skills/indonesia-eyd-writing-skill/references/editorial/workflow.md) dan [pola dan jebakan](skills/indonesia-eyd-writing-skill/references/pola/README.md) untuk cara menindaklanjutinya.

## Contoh: tanpa dan dengan skill

Empat permintaan yang sama dijawab dua kali oleh agen yang sama (Claude Sonnet): sekali tanpa skill, sekali dengan skill. Soal 1 dan 4 dijalankan pada v3.0.2. Soal 2 dan 3 awalnya menunjukkan dua kekurangan, jadi skill diperbaiki di v3.0.3 dan soal 2 dan 3 dijalankan ulang. Tabel menampilkan hasil terbaru. Agen dengan skill hanya diberi salinan skill tanpa `evals/` dan `docs/`, jadi tidak ada kunci jawaban yang bisa dibaca. Agen tanpa skill menjawab tanpa membaca berkas apa pun. Setiap soal dijalankan satu kali. Hasilnya contoh, bukan benchmark.

### 1. Pesan kerja yang mengawang

Permintaan: *"Rapikan pesan ini untuk tim, jangan ubah isinya: Mohon segera melakukan sinkronisasi data pada platform agar tercapai optimalisasi sinergi lintas divisi. Deadline pengumpulan file adalah hari Jumat."*

| Tanpa skill | Dengan skill |
| --- | --- |
| Mohon segera melakukan sinkronisasi data pada platform agar tercapai optimalisasi sinergi lintas divisi. **Batas waktu** pengumpulan **berkas** adalah hari Jumat. | Mohon segera sinkronkan data di platform agar sinergi lintas divisi berjalan optimal. Deadline pengumpulan file adalah hari Jumat. |

Tanpa skill, "deadline" dan "file" dipadankan paksa dan frasa mengawang dibiarkan. Dengan skill, istilah umum dipertahankan dan kalimat jadi lebih lugas. Frasa "sinergi lintas divisi" masih tersisa karena pengguna melarang mengubah isi, dan skill tidak mengarang isi pengganti.

### 2. Klaim yang melebihi data

Permintaan: *"Sunting paragraf hasil ini, jangan ubah maknanya: Dari 30 responden, 18 memilih opsi A. Hasil ini membuktikan bahwa opsi A lebih disukai seluruh pengguna."*

| Tanpa skill | Dengan skill |
| --- | --- |
| Dari 30 responden, 18 memilih opsi A. Hasil ini menunjukkan bahwa opsi A lebih disukai oleh sebagian besar responden dalam sampel ini, tetapi belum membuktikan bahwa opsi A lebih disukai seluruh pengguna. *Catatan: ini sedikit mengubah makna asli, demi akurasi.* | Dari 30 responden, 18 memilih opsi A. Hasil ini membuktikan bahwa opsi A lebih disukai seluruh pengguna. *Catatan: kalimat dibiarkan persis seperti aslinya. Klaimnya melebihi data (18 dari 30 tidak cukup untuk "seluruh pengguna"). Versi sesuai data: "Hasil ini menunjukkan bahwa opsi A lebih disukai oleh sebagian besar responden."* |

Tanpa skill, agen langsung mengubah makna walau diminta tidak. Dengan skill, agen menuruti instruksi, menandai masalahnya, dan menawarkan versi yang sesuai data sebagai pilihan. Pada uji pertama (v3.0.2), agen menyusun ulang kalimat jadi "seluruh pengguna lebih menyukai opsi A", yang sedikit lebih kuat dari aslinya. Aturan "jangan geser cakupan kata dan biarkan kalimat yang tidak salah" ditambahkan di v3.0.3, dan hasil uji ulang sudah benar.

### 3. Email ke klien

Permintaan: *"Buatkan email singkat ke klien untuk minta perpanjangan waktu pengiriman laporan. Alasannya: data dari vendor terlambat."*

| Tanpa skill | Dengan skill |
| --- | --- |
| Yth. Bapak/Ibu [Nama Klien], Semoga Bapak/Ibu dalam keadaan baik. Kami mohon izin untuk memperpanjang waktu pengiriman laporan [nama laporan] dari tanggal [tanggal semula] menjadi [tanggal baru]. Perpanjangan ini diperlukan karena data dari vendor kami terlambat diterima, sehingga **kami belum dapat menyelesaikan analisis secara akurat.** **Kami berkomitmen menyampaikan laporan secepatnya** begitu data lengkap. Mohon maaf atas ketidaknyamanan ini, dan terima kasih atas pengertiannya. | Yth. Bapak/Ibu [Nama Klien], Kami mohon perpanjangan waktu pengiriman laporan. Data dari vendor terlambat kami terima, sehingga laporan belum bisa kami selesaikan sesuai jadwal. Mohon persetujuan Bapak/Ibu atas perpanjangan ini. Terima kasih. |

Tanpa skill, email menambah klaim yang tidak diberikan pengguna ("belum dapat menyelesaikan analisis secara akurat", "berkomitmen menyampaikan secepatnya") dan basa-basi pembuka. Dengan skill, email jauh lebih pendek, hanya memuat alasan yang diberikan, dan tanpa janji tambahan. Pada uji pertama (v3.0.2), email masih menutup dengan "kami siap menyesuaikan". Aturan "jangan menambah janji atau tawaran" ditambahkan di v3.0.3, dan hasil uji ulang sudah bersih. Catatan: email terbaru tidak menyediakan penanda tanggal baru, sehingga pengguna perlu menambahkannya sendiri.

### 4. Pertanyaan aturan

Permintaan: *"Apakah kalimat 'Ini rumah di mana saya lahir' sudah benar? Dan kapan boleh pakai koma sebelum 'yang'?"*

| Tanpa skill | Dengan skill |
| --- | --- |
| Kalimat belum benar; "di mana" adalah pengaruh bahasa Inggris, ganti "tempat". Koma sebelum `yang`: tanpa koma jika klausa `yang` membatasi benda yang disebut; pakai koma jika hanya menambah keterangan. Memakai istilah seperti "klausa", dan tanpa sumber. | Kalimat kurang tepat; ganti "tempat". Koma sebelum `yang`: pakai jika bagian berawalan `yang` hanya keterangan tambahan, tanpa koma jika menentukan benda mana yang dimaksud. Menyebut sumber (EYD V, Tanda Koma angka 13), membedakan aturan dari saran gaya, dan menyatakan KBBI tidak diperiksa. |

Isi jawabannya sama-sama benar. Bedanya, jawaban dengan skill menyebut sumber, membedakan aturan resmi dari saran, dan jujur soal yang tidak diperiksa.

### Ringkasan

| Aspek | Tanpa skill | Dengan skill |
| --- | --- | --- |
| Istilah umum (deadline, file) | Dipadankan paksa | Dipertahankan |
| Instruksi "jangan ubah makna" | Dilanggar | Dituruti, masalah ditandai |
| Fakta atau janji tambahan | Ada di email | Tidak ada pada hasil uji ulang |
| Sumber aturan | Tidak disebut | Disebut, dengan batas pemeriksaan |
| Panjang jawaban | Lebih panjang | Lebih ringkas |

Keterbatasan: satu kali jalan per soal, dinilai oleh pembuat skill, dan hanya empat soal. Perbaikan v3.0.3 diuji pada soal yang sama dengan yang memunculkan kekurangannya, jadi belum tentu berlaku untuk soal lain. Ini belum benchmark independen.

## Evaluasi

`evals/cases.json` berisi prompt dan kriteria pemeriksaan. [Contoh evaluasi](evals/profile-examples.md) memperlihatkan masukan dan keluaran untuk lima jenis tulisan. [Protokol eval](evals/README.md) menjelaskan cara membandingkan versi skill, termasuk kasus yang tidak boleh dikoreksi.

## Pemeliharaan

Sumber skill ada di `skills/`, tidak ada salinan lain. Setelah mengubah, periksa strukturnya:

```bash
python3 scripts/check_skill.py
```

Pemeriksaan memakai Python 3.10+ dan PyYAML. CI menjalankan pemeriksaan saat ada push atau pull request.

Jika pengguna mengoreksi pola yang sama dua kali, jangan hanya memperbaiki naskahnya. Tambahkan pola ke `references/pola/`, tambahkan pemeriksaan ke `naskah.py check` bila pola itu mekanis, dan tambahkan kasus ke `evals/cases.json`. Prinsip lengkapnya ada di [Ubah Aturan Jadi Alat](skills/indonesia-eyd-writing-skill/references/principles/ubah-aturan-jadi-alat.md).

## Rujukan

- [EYD V](https://ejaan.kemendikdasmen.go.id/eyd/)
- [KBBI Daring](https://kbbi.kemendikdasmen.go.id/)
- [Research Proposal Skill](https://github.com/luwill/research-skills/tree/main/research-proposal)
- [pstack](https://github.com/cursor/plugins/tree/main/pstack)

## Lisensi

MIT untuk instruksi asli repo. Dokumen Badan Bahasa tetap mengikuti hak dan lisensinya sendiri.
