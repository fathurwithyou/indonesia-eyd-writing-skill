# Catatan Riset: pstack

Dokumen ini mencatat apa yang dipelajari dari [pstack](https://github.com/cursor/plugins/tree/main/pstack) dan apa yang diadopsi ke skill ini. Untuk pemelihara, bukan untuk runtime.

## Yang dipelajari

- **Router + playbook.** Satu mode masuk memilih playbook berdasarkan jenis tugas, lalu menyalin langkahnya ke todo list.
- **Prinsip bernama.** Aturan pendek, satu berkas per aturan, diindeks inline dan dipakai untuk mengarahkan agen di tengah tugas.
- **Subagen dengan mandat sempit.** Reviewer read-only, temuan berbukti, tidak menulis ulang.
- **Eval buta.** Prompt organik, label disembunyikan, rubric, juri dari keluarga model lain, dan pemeriksaan dari transkrip.
- **Correct/reflect.** Kesalahan berulang diperbaiki di level tertinggi: arsitektur, tipe, lint, tes, dokumen terakhir.
- **Show me your work.** Log keputusan TSV: waktu, fase, keputusan, alasan, bukti, hasil.
- **Unslop.** Katalog pola tulisan AI dengan ID stabil.
- **Benchmark checklist dan blast radius.** Daftar periksa angka dan dampak perubahan.
- **Technical writing.** Diátaxis, gaya Google, STE, dan Global English.

## Yang diadopsi

| pstack | Di skill ini |
| --- | --- |
| Mode + playbook | `references/playbooks/` + tabel di `SKILL.md` |
| Prinsip bernama | `references/principles/` + indeks inline |
| Reviewer subagen | `agents/reviewer.md` + `playbooks/review.md` |
| Eval buta | `evals/README.md` |
| Correct/reflect | Bagian pemeliharaan di `README.md` + prinsip `ubah-aturan-jadi-alat` |
| Show me your work | `references/editorial/decision-log.md` |
| Unslop | Katalog `ragam/` di `references/pola/ragam.md` |
| Benchmark checklist | Daftar periksa klaim di `references/playbooks/research-write.md` |
| Blast radius | Dampak suntingan di `playbooks/structural-edit.md` |
| Technical writing | Standar di `references/profiles/technical.md` (diringkas) |
| In your own words / sharpen | `playbooks/brief.md` + langkah restatement di `SKILL.md` |

## Yang tidak diadopsi

- Routing model dan setup Cursor: terikat pada harness.
- Automations, arena/swarm, worktree, PR/shipping: terlalu berat atau khusus kode.
- Formal verification dan statechart: tidak relevan untuk penulisan.
- Persona `comment-sicko`: strukturnya diambil (reviewer read-only, pengecualian, temuan saja), nadanya tidak.

## Prinsip desain yang dibawa

1. **Progressive disclosure.** `SKILL.md` tetap pendek; detail ada di berkas yang dibaca saat dibutuhkan.
2. **Satu aturan, satu nama.** Prinsip pendek dan bisa disitir.
3. **Kriteria selesai.** Setiap langkah playbook punya kondisi selesai.
4. **Bukti, bukan opini.** Temuan review menyebut baris/kutipan dan aturan.
5. **Ubah aturan berulang menjadi alat.** Script, pola, dan eval, bukan hanya prosa.
6. **Jangan menyalin mentah.** Semua contoh ditulis ulang untuk bahasa Indonesia; tidak ada routing model atau workflow kode.

## Sumber

- [README pstack](https://github.com/cursor/plugins/blob/main/pstack/README.md)
- [poteto-mode](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md)
- [playbook eval](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
- [playbook authoring](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md)
- [unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md)
- [correct](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md)
- [show-me-your-work](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
- [blast-radius](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md)
- [benchmark-checklist](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md)
- [technical-writing](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md)
