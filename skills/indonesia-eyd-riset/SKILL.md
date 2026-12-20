---
name: indonesia-eyd-riset
description: "Berpikir dan menulis naskah akademik serta riset berbahasa Indonesia (Markdown & LaTeX): proposal, latar belakang, rumusan masalah, tujuan, tinjauan pustaka, metode, abstrak, pendahuluan paper, bab skripsi/tesis. Gunakan saat pengguna menyusun tulisan ilmiah yang menuntut struktur argumen ketat, batas bab yang bersih, dan kebahasaan lugas."
---

# Menulis & Berpikir Riset (Paper, Proposal, Skripsi)

**Langkah 0 (Wajib):** Baca penuh [Standar Kebahasaan](../indonesia-eyd-writing-skill/SKILL.md) sebelum menulis. Tulisan riset yang kuat berdiri di atas **dua syarat sekaligus**: penalaran ilmiah yang bersih dan bahasa Indonesia yang lugas, datar, bebas dramatisasi, bebas kalke teknis, serta bebas redundansi.

*Pagar cepat:* latar belakang tidak membocorkan detail metodologi; jangan mengarang sitasi/angka/temuan; jangan menggeser korelasi menjadi sebab-akibat; tanpa `, sehingga`/`, yang` pembatas; tanpa pengulangan ide antarparagraf atau antarbab.

---

## 1. Cara Berpikir & Prinsip Menulis Riset

Sebelum menulis satu paragraf pun, kunci kerangka berpikir dan prinsip gaya ilmiah ini (*Booth; Heilmeier; Whitesides; Pinker; Williams & Bizup; Sword*):

1. **Tiga tingkat masalah (*Craft of Research*):** Topik (*apa yang dikaji*) → Pertanyaan (*ketidaktahuan/celah apa yang ingin dijawab*) → Konsekuensi (*apa dampaknya jika celah ini dibiarkan*).
2. **Anatomi argumen:** Setiap klaim ilmiah harus ditopang **Bukti** (data/sitasi primer), **Alasan**, dan **Jembatan logika** (*mengapa bukti itu sah mendukung klaim*), serta **Batas berlakunya**.
3. **Tolak mitos "rumit = ilmiah" (*Stylish Academic Writing* — Sword; *The Sense of Style* — Pinker):** ketajaman riset lahir dari mekanisme yang jernih dan kata kerja aktif, bukan tumpukan nominalisasi (*zombie nouns*) atau konsep abstrak kosong (*metaconcepts*). Lawan *Curse of Knowledge* dengan menjelaskan istilah/singkatan saat pertama muncul dan menjaga alur **Lama → Baru** (*Clarity & Grace* — Williams & Bizup) di setiap kalimat.
4. **Cegah cacat sintaksis khas makalah Indonesia:** jangan meletakkan preposisi di depan Subjek (`*Dalam penelitian ini membahas...`, `*Menurut X menyatakan bahwa...`), jangan membalik aspek pada pasif persona (`*kami akan uji` → `akan kami uji`), dan tulis bentuk terikat serangkai (`subbab`, `nonbaku`, `pascapanen`).
5. **Kenali format dokumen:**
   - **Proposal / Skripsi / Tesis berbab:** Bab I memisahkan ketat Latar Belakang, Rumusan Masalah, Tujuan, dan Batasan; detail teknis metode baru muncul di Bab Metodologi.
   - **Paper konferensi / jurnal pendek:** *Introduction* tetap memakai corong konteks → gap → tujuan, tetapi ditutup 2–4 poin kontribusi inti secara ringkas (detail teknis tetap di *Methods*).
   - Pedoman kampus/jurnal dari pengguna selalu mengalahkan saran format umum.

---

## 2. Latar Belakang Model CARS & Batas Tegas Antar-Bagian

Bangun Latar Belakang dengan pola corong **CARS (*Create a Research Space* — Swales)**:
1. **Wilayah (*Territory*):** Konteks nyata, urgensi bidang, dan apa yang sudah mapan (ringkas, didukung rujukan). Jika pedoman mewajibkan definisi istilah kunci dari judul, perkenalkan di awal.
2. **Celah (*Niche*):** *Pivot* tajam ke kegagalan, keterbatasan, atau ketidaktahuan pada kondisi/metode saat ini (tunjukkan mekanisme penyebab keterbatasan dan dampaknya secara datar—bukan dramatis).
3. **Arah Pengisian Celah (*Occupying the Niche*):** Nyatakan secara **konseptual** persoalan apa yang ditangani penelitian ini, tanpa membocorkan rincian teknis metode.

### Matriks Batas Anti-Bocor & Anti-Redundansi Antarbagian

| Bagian | Isi Wajib | **DILARANG Masuk ke Sini** |
| --- | --- | --- |
| **Latar Belakang** | Konteks nyata, urgensi, celah (*gap*) metode/kondisi saat ini, arah konseptual masalah yang diselesaikan. | ❌ **Detail metodologi/implementasi** (nama library, arsitektur rinci, teknik sampling, hiperparameter, rumus uji statistik). ❌ Mengulas paper satu per satu. |
| **Rumusan Masalah** | Pertanyaan analitis/evaluatif yang diturunkan langsung dari celah di Latar Belakang dan dapat dijawab dengan bukti. | ❌ Pertanyaan *"Bagaimana cara membuat/mengimplementasikan X?"* tanpa dimensi evaluasi/analisis. ❌ Pertanyaan yang mengandaikan hasil (*"Seberapa besar X meningkatkan Y?"* → ganti *"Sejauh mana Y berbeda antara X dan pembanding?"*). |
| **Tujuan** | Terjemahan **1-ke-1** dari Rumusan Masalah dengan verba terukur (*mengevaluasi, membandingkan, menganalisis, merancang, mengukur*). | ❌ Verba kabur (*memahami, mengetahui*). ❌ Tujuan yatim yang tidak berakar di Rumusan Masalah. |
| **Tinjauan Pustaka** | Sintesis tematik: kelompokkan studi terdahulu berdasar pendekatan/asumsi, bandingkan keterbatasannya, lalu tunjukkan posisi studi kita. | ❌ Mengulang cerita umum Latar Belakang. ❌ Daftar kliping kronologis (*"A meneliti X. B meneliti Y."*) tanpa perbandingan. |
| **Metodologi** | Cetak biru yang dapat direplikasi: masalah tiap komponen, masukan–proses–keluaran, data/sampel, pembanding (*baseline*), metrik, protokol uji. | ❌ Mencampur hasil eksperimen di tengah uraian metode. |
| **Hasil** | Fakta objektif dari data (angka, arah metrik, variasi/interval kepercayaan, kondisi pengujian). | ❌ Spekulasi penyebab atau interpretasi panjang. |
| **Pembahasan** | Makna temuan, mekanisme penyebab, perbandingan dengan Tinjauan Pustaka, serta **keterbatasan** spesifik. | ❌ Mengulang mentah semua angka dari Hasil. ❌ Generalisasi melampaui sampel/kondisi uji. |
| **Kesimpulan** | Jawaban langsung atas setiap Rumusan Masalah sesuai batas bukti. | ❌ Data, sitasi, atau klaim baru yang tidak ada di isi. |

---

## 3. Benang Merah (*Golden Thread*) & Kejujuran Ilmiah

- **Uji Benang Merah:** Pastikan satu garis utuh tanpa putus: `Istilah kunci & Gap (Latar Belakang) → Rumusan Masalah → Tujuan → Sub-masalah & Metode/Metrik → Hasil → Kesimpulan`. Setiap istilah teknis di Rumusan Masalah dan Tujuan wajib sudah dikenalkan di Latar Belakang.
- **Pertahankan istilah topik pengguna:** Jangan diam-diam mengganti istilah judul/topik (mis. `"pengaruh"` → `"hubungan"`); pertahankan istilahnya dan catat keterbatasan rancangan di luar naskah.
- **Prosa, bukan daftar butir:** Tulis latar belakang, metode, kontribusi, dan hasil sebagai paragraf prosa yang saling terhubung; pakai daftar hanya untuk rincian setara (daftar RQ, variabel, jadwal).
- **Kejujuran sumber, referensi, & angka:**
  - Jangan mengarang judul, penulis, tahun, DOI, tautan, data, atau temuan. Setiap referensi yang dimasukkan ke naskah harus **terverifikasi eksistensinya, memiliki DOI/tautan aktif yang dapat diakses, serta tepat ejaan judul–penulis–tahunnya**; jika belum dapat diperiksa, tandai `[perlu verifikasi referensi]` dan jangan sajikan seolah sudah terverifikasi. Gunakan kata rencana (`bertujuan`, `akan diuji`) untuk proposal; jangan pernah menulis hasil yang belum ada sebagai temuan dan jangan selipkan catatan proses (*"abstrak ini belum memuat hasil"*) ke dalam naskah.
  - Bedakan perilaku yang ditulis di makalah rujukan dari perilaku aktual di kode resminya bila keduanya berbeda.
  - Jangan menyebut `"signifikan"` tanpa dasar uji statistik/bukti yang sesuai.

---

## 4. Alur Eksekusi & Verifikasi

1. **Kunci kerangka dulu** untuk naskah panjang (proposal/bab utuh): susun peta **1 ide pokok per paragraf** + cek batas bab + cek benang merah sebelum menulis penuh.
2. **Tulis draf utuh dalam prosa** mengikuti [Standar Kebahasaan](../indonesia-eyd-writing-skill/SKILL.md) (nada datar, anti-kalke, alur Lama→Baru, tanpa pengulangan ide antarparagraf).
3. **Verifikasi mandiri & anti-redundansi:**
   - Cek ulang setiap paragraf: apakah ada dua paragraf atau dua bagian yang menjelaskan ulang hal yang sama? Gabungkan atau ganti salah satunya dengan rujukan singkat.
   - Jika bekerja pada berkas `.md`/`.tex`, jalankan dari folder `indonesia-eyd-writing-skill`:
     `python3 scripts/editorial/naskah.py peta <berkas>`, `redundansi <berkas>`, `check <berkas>`, `inspect <berkas>`, dan `referensi <berkas> [--bib <berkas.bib>] --online` (untuk memastikan nol referensi halusinasi/salah tulis).
   - Untuk naskah panjang/bab utuh, sangat dianjurkan memanggil [auditor independen](../indonesia-eyd-writing-skill/agents/auditor.md) dengan konteks segar untuk menguji Lensa Struktural + Kebahasaan sebelum menyerahkan.
4. **Serahkan versi akhir saja**, plus catatan singkat di luar naskah hanya untuk data/sitasi/keputusan yang perlu dilengkapi penulis.

> Jika pengguna membawa **paper/skripsi jadi** untuk diaudit atau direview mendalam, gunakan `indonesia-eyd-audit`.
