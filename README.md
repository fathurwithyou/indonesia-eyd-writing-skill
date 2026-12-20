# Plugin Multi-Skill Penulisan Bahasa Indonesia (`indonesia-eyd`)

Plugin multi-skill untuk membuat, menyunting, dan mengaudit tulisan bahasa Indonesia agar **lugas, alami, bebas gaya AI, bebas redundansi, kuat secara struktur riset, dan sesuai EYD V**.

Dirancang dengan arsitektur **1 Fondasi Kebahasaan + 6 Skill Intent + 1 Auditor Independen** (maksimal 1 hop bacaan) sehingga agent benar-benar membaca standar bahasa secara utuh—bukan tersesat di tumpukan file routing.

---

## Arsitektur Plugin

```text
skills/
├── indonesia-eyd-writing-skill/     # FONDASI TUNGGAL (7 lapisan bahasa, anti-AI, anti-redundansi)
│   ├── SKILL.md                     # ~145 baris — dibaca penuh 1 hop oleh skill spesialis
│   ├── references/eyd/            # Korpus modular EYD V: README peta + 4 berkas bab resmi
│   ├── agents/auditor.md            # Auditor & peninjau editorial independen berkonteks segar (2 lensa)
│   └── scripts/editorial/naskah.py  # Alat cek mekanis, peta paragraf, & deteksi redundansi (.md/.tex)
├── indonesia-eyd-tulis/SKILL.md     # Menulis lugas sehari-hari (kerja, populer, teknis)
├── indonesia-eyd-riset/SKILL.md     # Berpikir & menulis paper, skripsi, proposal (CARS, batas bab, Golden Thread)
├── indonesia-eyd-kreatif/SKILL.md   # Menulis & menyunting kreatif (lindungi suara, irama, dialog)
├── indonesia-eyd-sunting/SKILL.md   # Menyunting teks jadi (4 batas tegas: proofread -> rewrite)
├── indonesia-eyd-audit/SKILL.md     # Review (read-only) & Audit-Perbaiki 2 lensa + anti-redundansi
└── indonesia-eyd-kaidah/SKILL.md    # Tanya jawab kaidah EYD V & kebakuan
```

Arsip buku *Seri Penyuluhan Badan Bahasa* disimpan di `docs/sumber/` (di luar jalur runtime agar konteks agent tetap ramping).

### Peta Skill & Intent

| Skill | Dipakai Saat |
| --- | --- |
| `indonesia-eyd-writing-skill` | Fondasi bersama **7 Lapisan Kebahasaan** (anti-redundansi, anti-AI-slop, arsitektur kalimat *Gopen–Swan & Williams*, kohesi Lama→Baru, diksi/anti-kalke, tanda baca berbasis klausa EYD V, modalitas & jaga makna). Bisa dipakai langsung maupun dimuat oleh 6 skill spesialis. |
| `indonesia-eyd-tulis` | Menulis naskah baru sehari-hari yang *straightforward*: email kerja/dosen/klien, pesan tim/HRD, artikel blog, penjelasan awam, dokumentasi teknis, deskripsi produk, caption, kata sambutan. |
| `indonesia-eyd-riset` | Berpikir & menulis paper, proposal, latar belakang, rumusan masalah, tujuan, tinjauan pustaka, metode, abstrak, bab skripsi/tesis (Markdown & LaTeX) dengan batas bab ketat (Latar Belakang tidak membocorkan detail metodologi) dan benang merah utuh. |
| `indonesia-eyd-kreatif` | Menulis & menyunting cerpen, novel, puisi, dialog, narasi pribadi, *storytelling*, atau esai personal yang menjaga suara dan irama penulis. |
| `indonesia-eyd-sunting` | Menyunting teks yang sudah ada sesuai 4 batas tegas: *Proofread* (ejaan saja), *Line Edit* (kalimat & anti-AI, struktur tetap), *Structural Edit* (alur & hapus redundansi), atau *Rewrite*. |
| `indonesia-eyd-audit` | Menilai tanpa menyunting (*tinjauan saja*) atau **Audit & Perbaiki** paper/makalah/artikel lewat 2 lensa (Struktural + Kebahasaan) dengan fokus kuat pada deteksi redundansi memakai [auditor independen](skills/indonesia-eyd-writing-skill/agents/auditor.md). |
| `indonesia-eyd-kaidah` | Menjawab pertanyaan aturan EYD V (koma sebelum `yang`/`sehingga`/`tetapi`, `di`/`ke`, kapital, titik dua, angka, serapan) dari [korpus modular EYD V](skills/indonesia-eyd-writing-skill/references/eyd/README.md). |

---

## Memasang

### Skills CLI

```bash
npx skills add fathurwithyou/indonesia-eyd-writing-skill
```

Skills CLI memasang ketujuh skill di folder `skills/`. Jika memasang satu skill spesialis saja, sertakan juga `indonesia-eyd-writing-skill` karena semua skill spesialis merujuk fondasi bahasa di sana.

### Plugin Claude Code

```text
/plugin marketplace add fathurwithyou/indonesia-eyd-writing-skill
/plugin install indonesia-eyd-writing-skill@indonesia-eyd
```

### Pasang Manual

Salin seluruh folder di dalam `skills/` ke salah satu lokasi berikut:

| Aplikasi | Dalam proyek | Untuk semua proyek |
| --- | --- | --- |
| Codex / Antigravity | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

---

## Alat Lokal (`naskah.py`) untuk Berkas Panjang (`.md` / `.tex`)

Jalankan dari folder `skills/indonesia-eyd-writing-skill/` dengan Python 3.10+ (tanpa dependensi eksternal):

```sh
python3 scripts/editorial/naskah.py peta bab-1.tex
python3 scripts/editorial/naskah.py redundansi bab-1.tex
python3 scripts/editorial/naskah.py check bab-1.tex
python3 scripts/editorial/naskah.py inspect bab-1.tex
python3 scripts/editorial/naskah.py referensi bab-1.tex --bib pustaka.bib --online
python3 scripts/editorial/naskah.py compare draf-lama.md draf-baru.md
```

- **`peta`** — menampilkan kalimat pertama, jumlah kalimat, dan jumlah kata tiap paragraf untuk uji kerangka balik.
- **`redundansi`** — mendeteksi kandidat tumpang tindih antarparagraf, transisi pembuka berulang berturut-turut, dan pola awal kalimat kembar.
- **`check`** — mendeteksi kandidat pola lintas baris (Markdown & LaTeX) dengan label editorial alami: koma `, sehingga`/`, karena`/`, yang`/`, namun`, titik dua setelah `yaitu:`, kata depan tergabung (`diatas`/`didalam`), penghubung ganda, `di mana`/`yang mana`, rantai `yang`/`sehingga`, kalimat koma padat, pleonasme, bentuk tidak baku, frasa generik, dan dramatisasi.
- **`referensi`** — mengaudit sitasi dan daftar pustaka/BibTeX anti-halusinasi: menemukan sitasi yatim, entri tak dikutip, referensi tanpa DOI/tautan, serta (dengan `--online`) memverifikasi eksistensi DOI di Crossref, mencocokkan judul–penulis–tahun resmi, dan mengecek keteraksesan URL.
- **`inspect` & `compare`** — menginventarisasi dan membandingkan judul, angka, sitasi, tautan, serta penanda antara draf lama dan baru.

Semua temuan `check` dan `redundansi` adalah **kandidat**, bukan perbaikan otomatis; selalu tinjau dalam konteks.

---

## Evaluasi & Pemeliharaan

- Kasus uji perilaku ada di [evals/cases.json](evals/cases.json) (49 kasus), panduan penggunaan cepat di [docs/guide.md](docs/guide.md), dan protokol uji A/B di [evals/README.md](evals/README.md).
- Validasi struktur plugin, batas ukuran skill, tautan Markdown, serta detektor `naskah.py`:

```bash
python3 scripts/check_skill.py
```

Jika pola kesalahan bahasa yang sama berulang dua kali, perbaiki di akarnya: tambahkan aturan padat ke [SKILL.md](skills/indonesia-eyd-writing-skill/SKILL.md), tambahkan detektor mekanis ke `naskah.py` bila cocok, dan simpan kasus regresinya di `evals/cases.json`.

## Rujukan

- [EYD V — Badan Pengembangan dan Pembinaan Bahasa](https://ejaan.kemendikdasmen.go.id/eyd/) & *Tata Bahasa Baku Bahasa Indonesia (TBBBI)*
- [KBBI Daring](https://kbbi.kemendikdasmen.go.id/)
- Steven Pinker (*The Sense of Style*), Joseph M. Williams & Joseph Bizup (*Style: Lessons in Clarity and Grace*), Helen Sword (*Stylish Academic Writing*), William Zinsser (*On Writing Well*), Barbara Minto (*The Pyramid Principle*), George D. Gopen & Judith A. Swan (*The Science of Scientific Writing*), John Swales (*CARS Model*), Wayne Booth et al. (*The Craft of Research*), dan Brett Mensh & Konrad Kording (*Ten Simple Rules for Structuring Papers*).

## Lisensi

MIT untuk instruksi dan skrip asli repo. Dokumen Badan Bahasa (`eyd-v.md` dan arsip di `docs/sumber/`) tetap mengikuti hak dan lisensinya masing-masing.
