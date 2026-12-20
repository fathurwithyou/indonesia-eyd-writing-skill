---
name: indonesia-eyd-audit
description: "Mengaudit atau meninjau (review) paper, makalah, skripsi, laporan, atau artikel berbahasa Indonesia lewat dua lensa: (1) Struktural, Argumen, Anti-Redundansi, & Audit Referensi Anti-Halusinasi (DOI, keteraksesan, ketepatan metadata), dan (2) 7 Lapisan Kebahasaan. Mendukung mode Tinjauan Saja maupun Audit & Perbaiki menggunakan auditor independen berkonteks segar."
---

# Audit & Review Naskah (Dua Lensa)

**Langkah 0 (Wajib):** Baca penuh [Standar Kebahasaan](../indonesia-eyd-writing-skill/SKILL.md). Jika yang diaudit adalah paper, proposal, atau skripsi, baca juga [indonesia-eyd-riset](../indonesia-eyd-riset/SKILL.md) agar batas bab dan benang merah riset ikut teruji.

*Pagar cepat:* bedakan tegas mode **Tinjauan Saja (tanpa menyunting)** vs **Audit & Perbaiki**; audit selalu berjalan dari **Lensa 1 (Struktural & Anti-Redundansi)** ke **Lensa 2 (7 Lapisan Kebahasaan)**; setiap temuan wajib berbukti kutipan/baris dengan istilah editorial alami; jangan mengarang data atau sitasi untuk menambal celah.

---

## 1. Tentukan Mode

- **Mode Tinjauan Saja (*review*, tanpa menyunting):** *"nilai naskah ini"*, *"kasih masukan"*, *"review tanpa ubah"*, *"second opinion"*.
  → Laporkan temuan berbukti saja. **Dilarang menyunting naskah atau menulis draf pengganti.**
- **Mode Audit & Perbaiki:** *"audit dan perbaiki"*, *"benerin makalah ini"*, *"rapikan biar layak dikumpulkan"*.
  → Temukan semua cacat, pilah mana yang bisa dibetulkan dari bahan di naskah vs mana yang butuh keputusan penulis, **langsung perbaiki**, lalu serahkan naskah + ringkasan perubahan + daftar keputusan penulis.

---

## 2. Jalankan Audit Independen (Konteks Segar)

Untuk menghindari *author blindness*, gunakan [auditor independen](../indonesia-eyd-writing-skill/agents/auditor.md):
- **Jika host mendukung subagen** dan naskah tidak sepele (≥3 paragraf atau berbentuk berkas/paper): delegasikan audit ke subagen dengan instruksi [auditor.md](../indonesia-eyd-writing-skill/agents/auditor.md) agar naskah dibaca dengan **konteks segar**.
- **Jika subagen tidak tersedia** (atau teks sangat singkat): terapkan sendiri seluruh protokol 2 lensa dari [auditor.md](../indonesia-eyd-writing-skill/agents/auditor.md) dengan disiplin pembaca baru.
- **Jika naskah berbentuk berkas (`.md`/`.tex`):** jalankan dari folder `indonesia-eyd-writing-skill`:
  ```sh
  python3 scripts/editorial/naskah.py peta <berkas>
  python3 scripts/editorial/naskah.py redundansi <berkas>
  python3 scripts/editorial/naskah.py check <berkas>
  python3 scripts/editorial/naskah.py inspect <berkas>
  python3 scripts/editorial/naskah.py referensi <berkas> [--bib <berkas.bib>] --online
  ```

### Ringkasan Dua Lensa Audit
1. **Lensa 1 — Struktural, Argumen, Anti-Redundansi, & Referensi:**
   - *Kerangka balik:* 1 kalimat ide pokok per paragraf dari teksnya saja.
   - *Deteksi redundansi agresif:* kalimat redundan intraparagraf, redundansi antarparagraf (bedakan rujukan singkat vs pengulangan ide), serta bab yang saling mengulang (Tinjauan Pustaka mengulang Latar Belakang; Pembahasan mengulang mentah Hasil).
   - *Batas bab (khusus riset):* Latar Belakang bocor detail metodologi, Rumusan Masalah berbentuk *how-to*, Hasil bercampur spekulasi Pembahasan.
   - *Benang merah & klaim–bukti:* `Gap → RQ → Tujuan → Metode/Metrik → Hasil → Kesimpulan`, konsistensi istilah kunci, kesetaraan klaim dengan data/sitasi, konsistensi angka antarbagian.
   - *Audit referensi anti-halusinasi:* cek sitasi yatim/tak dikutip, pastikan setiap referensi punya **DOI/tautan aktif yang dapat diakses**, cocokkan **judul, penulis, tahun, dan penerbit** dengan catatan resmi (Crossref/web) agar bebas halusinasi maupun salah tulis, serta periksa kesesuaian klaim dengan abstrak/isi bila terbuka. Nyatakan jujur status tiap referensi (jangan pernah mengaku sudah memeriksa daring bila tidak mengaksesnya).
2. **Lensa 2 — Kebahasaan 7 Lapisan:**
   - Anti-AI-slop & dramatisasi; arsitektur kalimat (jeda S–P, nominalisasi, kalimat kembar, rantai `yang`/`sehingga`, pembuka partisipial); kohesi Lama→Baru & rujukan ambigu; diksi/kalke/pleonasme/kebakuan; tanda baca berbasis klausa (`, sehingga`, `, karena`, `, yang` pembatas, `, namun`, titik dua setelah `yaitu:`); ketepatan modalitas & cakupan.

---

## 3. Tindak Lanjut Menurut Mode

### Jika Mode Tinjauan Saja (Tanpa Menyunting)
- Serahkan langsung laporan terstruktur sesuai format [auditor.md](../indonesia-eyd-writing-skill/agents/auditor.md): putusan singkat, peta kerangka balik (untuk naskah ≥4 paragraf), dan tabel temuan berbukti terurut dari dampak terbesar.
- Jangan menulis ulang naskah dan jangan menuduh teks dibuat AI.

### Jika Mode Audit & Perbaiki
1. **Pilah setiap temuan** dengan ukuran tegas—*bisakah dibetulkan hanya memakai bahan yang sudah ada di naskah?*
   - **Perbaiki langsung:** susunan, paragraf/kalimat redundan, batas bab yang bocor (pindahkan ke tempatnya), kalimat & ejaan, klaim di abstrak/judul/simpulan yang bertentangan dengan data di naskah itu sendiri, serta **salah ketik metadata referensi (tahun/ejaan judul/penulis) atau kelengkapan DOI yang terkonfirmasi 100% dari sumber resmi/Crossref** (sebut eksplisit di ringkasan perubahan).
   - **Catat sebagai keputusan penulis:** data atau sitasi yang kurang, **referensi yang tidak ditemukan / diduga halusinasi / tautannya mati** (jangan pernah mengarang referensi pengganti—tandai sebagai temuan merah wajib diganti penulis), serta posisi penulis yang belum didukung temuan.
2. **Perbaiki berurutan:** susunan & redundansi dulu → argumen & konsistensi klaim → kalimat & diksi → ejaan & tanda baca. Pertahankan suara penulis, istilah kunci, sitasi, angka, dan format sumber (Markdown/LaTeX). Jika berupa berkas yang bisa disunting, sunting langsung berkasnya.
3. **Verifikasi akhir:** jalankan `naskah.py compare <lama> <baru>` (untuk berkas) guna memastikan angka dan sitasi tidak hilang/berubah tanpa sengaja, lalu baca ulang sekali sebagai pembaca sasaran.
4. **Serahkan:**
   - naskah hasil perbaikan (atau konfirmasi berkas yang disunting),
   - **ringkasan perubahan per tingkat** (struktural/redundansi, argumen, kalimat, ejaan) dalam beberapa butir paling berdampak,
   - **daftar hal yang perlu keputusan penulis** dengan lokasi dan alasan.
