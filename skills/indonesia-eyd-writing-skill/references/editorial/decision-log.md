# Log Keputusan Editorial

Gunakan untuk naskah panjang, revisi banyak bagian, atau saat pengguna meminta jejak audit. Untuk tugas pendek, catatan singkat di akhir sudah cukup.

## Format

Satu berkas TSV, satu baris per keputusan. Sel tetap satu baris. Bukti berupa penunjuk, bukan paragraf.

```text
waktu	bagian	keputusan	alasan	bukti	hasil
```

Kolom:

- **waktu** — stempel waktu singkat.
- **bagian** — bab, paragraf, atau bagian yang berubah.
- **keputusan** — apa yang dipilih atau diubah, satu baris.
- **alasan** — mengapa, dengan kata biasa.
- **bukti** — baris, sumber, atau aturan yang mendukung.
- **hasil** — keadaan akhir: `selesai`, `perlu data`, `dibatalkan`, `dipertahankan`.

Contoh:

```text
waktu	bagian	keputusan	alasan	bukti	hasil
2026-12-02 10.15	Pendahuluan	menghapus klaim "meningkatkan hasil"	membandingkan dengan data: hanya korelasi, bukan sebab-akibat	tabel 2; catatan metode	diganti "berkaitan dengan"
2026-12-02 10.40	Paragraf 3	menggabung dua paragraf	satu gagasan yang sama, transisi berulang	baris 41-52	selesai
2026-12-02 11.05	Abstrak	menyelaraskan angka dengan tabel 4	abstrak masih memakai angka draf lama	tabel 4	selesai
```

## Aturan

- Catat keputusan yang mengubah isi, struktur, atau klaim; jangan catat setiap koma.
- Jangan mengarang bukti. Jika belum ada, tulis `perlu verifikasi`.
- Jangan menghapus baris lama; tambahkan baris baru jika keputusan berubah.
- Log bukan pengganti naskah. Jangan menyerahkan log sebagai hasil utama.
