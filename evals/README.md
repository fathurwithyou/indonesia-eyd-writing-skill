# Protokol Evaluasi

Eval dipakai untuk menguji perubahan skill, bukan untuk menilai tulisan pengguna. Tujuannya mengetahui apakah versi baru lebih baik tanpa menambah regresi.

## Kapan dijalankan

- Sebelum menaikkan versi.
- Setelah mengubah `SKILL.md`, playbook, prinsip, atau pola.
- Setelah menambah pemeriksaan di `naskah.py check`.
- Setelah pengguna mengoreksi pola yang sama dua kali.

## Langkah

1. **Pilih kasus.** Ambil 3-6 kasus dari `cases.json`, termasuk minimal satu kasus `pola-no-overcorrection`. Tambahkan kasus baru jika perubahan menyentuh perilaku yang belum tercakup.
2. **Siapkan dua versi.** Jalankan versi lama dan versi baru pada prompt yang sama, di direktori terpisah. Jangan beri tahu kandidat versi mana yang diuji.
3. **Sembunyikan label.** Ganti nama keluaran dengan label netral (A, B, C). Juri tidak boleh melihat nama versi atau model.
4. **Siapkan rubric.** Tulis 3-6 kriteria yang bisa dinilai dari teks, misalnya:
   - kesesuaian dengan tugas dan pembaca;
   - kesetiaan makna, angka, nama, dan sitasi;
   - kepatuhan pada pola dan kaidah;
   - kealamian suara dan register;
   - tidak mengedit berlebihan;
   - kejujuran sumber dan batas klaim.
5. **Nilai buta.** Juri menilai semua keluaran dalam satu putaran dengan rubric yang sama. Jangan memberi tahu mana versi lama dan baru. Jika tersedia, gunakan penilai dari keluarga model lain agar bias satu model tidak dominan.
6. **Baca sendiri.** Baca setiap keluaran dari awal sampai akhir. Bandingkan dengan penilaian juri. Ketidaksepakatan berarti rubric kabur atau ada bias; catat dan perbaiki.
7. **Putuskan.** Pertahankan versi baru jika menang atau seri tanpa regresi. Jika kalah pada satu kriteria penting, perbaiki dulu.
8. **Simpan regresi.** Setiap kegagalan menjadi kasus baru di `cases.json`. Jangan menghapus kasus lama hanya karena versi baru lulus.

## Yang tidak boleh dilakukan

- Menilai dari ringkasan agen, bukan dari naskah.
- Memberi tahu kandidat bahwa ia sedang diuji.
- Memakai rubric yang hanya berisi "lebih bagus".
- Mengabaikan kasus no-overcorrection.
- Menganggap satu keluaran sebagai bukti umum.

## Menambah kasus

Format `cases.json`:

```json
{
  "id": "pola-contoh",
  "prompt": "Perintah yang wajar, tanpa menyebut pola yang diuji.",
  "criteria": [
    "Hal yang harus diperbaiki.",
    "Hal yang harus dipertahankan.",
    "Hal yang tidak boleh ditambahkan."
  ]
}
```

Gunakan prompt yang wajar. Jangan menulis "uji apakah kamu menghapus koma sebelum yang"; itu membocorkan jawaban. Sertakan kriteria yang bisa diperiksa dari teks.

## Batas

Eval ini kualitatif. Tidak ada penilai independen, tidak ada benchmark publik, dan tidak ada klaim bahwa hasilnya berlaku untuk semua penulis. Sebutkan batas itu jika melaporkan hasil.
