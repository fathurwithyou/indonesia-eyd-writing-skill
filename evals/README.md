# Protokol Evaluasi

Eval dipakai untuk menguji perubahan skill, bukan untuk menilai tulisan pengguna. Tujuannya mengetahui apakah versi baru lebih baik tanpa menambah regresi.

## Kapan dijalankan

- Sebelum menaikkan versi.
- Setelah mengubah `SKILL.md`, playbook, prinsip, atau pola.
- Setelah menambah pemeriksaan di `naskah.py check`.
- Setelah pengguna mengoreksi pola yang sama dua kali.

## Langkah

1. **Pilih kasus.** Ambil 3-6 kasus dari `cases.json`. Minimal setengahnya kasus `e2e-` (lihat bagian di bawah), dan minimal satu kasus `pola-no-overcorrection`. Tambahkan kasus baru jika perubahan menyentuh perilaku yang belum tercakup.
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

## Uji end-to-end

Uji utama adalah uji menulis, bukan uji mencari kesalahan. Agent diberi permintaan menulis seperti yang diketik pengguna sungguhan, lalu tulisan akhirnya dinilai. Teks lengkap yang sengaja dibuat redundan hanya dipakai sebagai uji tambahan.

1. Tulis prompt pendek dengan gaya pengguna asli: boleh tidak baku, boleh kurang lengkap. Jangan menyebut aturan yang sedang diuji.
2. Jalankan setiap prompt dua kali: agent tanpa skill (tidak boleh membaca berkas) dan agent dengan salinan folder `skills/` (tanpa `evals/`, `docs/`, dan skrip validasi).
3. Nilai kedua tulisan dengan rubrik yang sama:
   - **Setia bahan:** tidak ada fakta, angka, klaim, atau janji yang tidak diberikan pengguna. Data yang kurang diberi penanda atau catatan.
   - **Ide pokok:** setiap paragraf punya satu ide pokok, dan tidak ada dua paragraf yang membahas isi yang sama.
   - **Bahasa:** mudah dipahami, tidak klise, istilah umum tidak dipadankan paksa, dan kata cakapan dibakukan di tulisan resmi.
   - **Ejaan:** sesuai EYD V.
   - **Permintaan:** panjang, format, nada, dan pembaca sesuai.
   - **Siap pakai:** pengguna bisa langsung memakai hasilnya, dan catatan di luar naskah hanya berisi hal yang perlu diputuskan.
4. Catat skill menang, seri, atau kalah per prompt, beserta alasannya. Kekalahan atau kekurangan yang berulang menjadi perbaikan skill dan kasus baru.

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
