#!/usr/bin/env python3
"""Validate plugin architecture, metadata, links, size budgets, and naskah.py checkers."""
import json
import re
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CORE = SKILLS_DIR / "indonesia-eyd-writing-skill"

sys.path.insert(0, str(CORE / "scripts"))
from editorial.naskah import audit_references, check_lines, check_redundancy, paragraph_map

SPECIALIZED_SKILLS = (
    "indonesia-eyd-tulis",
    "indonesia-eyd-riset",
    "indonesia-eyd-kreatif",
    "indonesia-eyd-sunting",
    "indonesia-eyd-audit",
    "indonesia-eyd-kaidah",
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parse_frontmatter(path):
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    require(len(parts) == 3 and not parts[0].strip(), f"Missing frontmatter: {path}")
    data = yaml.safe_load(parts[1])
    require(isinstance(data, dict) and set(data) == {"name", "description"}, f"Expected name & description: {path}")
    require(isinstance(data["description"], str) and 40 <= len(data["description"]) <= 1024, f"Invalid description: {path}")
    return data, text


def check_core():
    skill_md = CORE / "SKILL.md"
    data, text = parse_frontmatter(skill_md)
    require(data["name"] == "indonesia-eyd-writing-skill", "Unexpected core skill name")
    line_count = len(text.splitlines())
    require(line_count <= 260, f"Core SKILL.md should stay compact (<=260 lines), got {line_count}")

    eyd_dir = CORE / "references/eyd"
    eyd_files = (
        "README.md",
        "bab-1-penggunaan-huruf.md",
        "bab-2-penulisan-kata.md",
        "bab-3-tanda-baca.md",
        "bab-4-unsur-serapan.md",
    )
    for name in eyd_files:
        require((eyd_dir / name).is_file(), f"Missing modular EYD V file: references/eyd/{name}")
    require(not (CORE / "references/eyd-v.md").exists(), "Monolithic eyd-v.md should be replaced by modular references/eyd/")
    require((CORE / "agents/auditor.md").is_file(), "Missing independent auditor agent")
    require((CORE / "scripts/editorial/naskah.py").is_file(), "Missing editorial tool naskah.py")

    # Ensure bulky non-runtime corpus stays out of runtime skill references
    require(not (CORE / "references/seri-penyuluhan").exists(), "Seri penyuluhan must live in docs/sumber/, not runtime references/")
    require((ROOT / "docs/sumber").is_dir() and any((ROOT / "docs/sumber").glob("*.md")), "Expected archived Badan Bahasa books in docs/sumber/")

    interface = yaml.safe_load((CORE / "agents/openai.yaml").read_text(encoding="utf-8"))["interface"]
    require(25 <= len(interface["short_description"]) <= 64, "Invalid UI blurb length")
    require("$" + data["name"] in interface["default_prompt"], "Default prompt must mention core skill")


def check_specialized_skills():
    found = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()} - {"indonesia-eyd-writing-skill"}
    require(found == set(SPECIALIZED_SKILLS), f"Unexpected specialized skills: {sorted(found ^ set(SPECIALIZED_SKILLS))}")

    for name in SPECIALIZED_SKILLS:
        base = SKILLS_DIR / name
        skill_md = base / "SKILL.md"
        data, text = parse_frontmatter(skill_md)
        require(data["name"] == name, f"Skill name must match folder: {name}")
        lines = len(text.splitlines())
        require(lines <= 160, f"Specialized skill {name} is too large ({lines} lines; keep <=160)")

        links = re.findall(r"\]\((\.\./indonesia-eyd-writing-skill/[^)#]+)(?:#[^)]*)?\)", text)
        require(links, f"Specialized skill {name} must link to core foundation")
        for link in links:
            require((base / link).resolve().is_file(), f"Broken core link in {name}: {link}")


def check_markdown_links():
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts or path.is_relative_to(ROOT / "docs/releases") or path.is_relative_to(ROOT / "docs/sumber"):
            continue
        for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", path.read_text(encoding="utf-8")):
            if link.startswith(("http://", "https://", "mailto:")):
                continue
            require((path.parent / link).resolve().exists(), f"Broken link in {path.relative_to(ROOT)}: {link}")


def check_patterns():
    sample = [
        (1, "Sistem menyimpan indeks, sehingga pencarian cepat."),
        (2, "Laporan itu, yang terbit pada 2020, sudah usang."),
        (3, "Walaupun data lengkap, tetapi analisis belum jalan."),
        (4, "Generasi muda adalah merupakan penerus bangsa."),
        (5, "Ia berkunjung ke Yogyakarta di mana ia kuliah."),
        (6, "Sistem yang dikembangkan tim yang berfokus pada retrieval yang efisien menyimpan indeks."),
        (7, "Ada dua masalah didalam praktek, yaitu: data terlambat."),
        (8, "Sistem pertama, yang lama, lambat, berat, mahal, dan rumit, tetap dipakai."),
        (9, "Dalam penelitian ini membahas sub bab yang mempengaruhi pengrajin pasca sarjana."),
    ]
    found = {item["pola"] for item in check_lines(sample)}
    expected = {
        "Tanda Baca — Koma sebelum 'sehingga'",
        "Tanda Baca — Koma sebelum 'yang'",
        "Konjungsi — Penghubung ganda",
        "Diksi — Pleonasme",
        "Konjungsi — 'di mana'/'yang mana' dalam kalimat berita",
        "Kalimat — Rantai 'yang' beruntun",
        "Ejaan — Kata depan atau partikel tergabung",
        "Ejaan — Bentuk tidak baku",
        "Tanda Baca — Titik dua setelah perangkai",
        "Kalimat — Terlalu banyak koma",
        "Kalimat — Subjek didahului preposisi",
        "Ejaan — Peluluhan K/P/S/T atau imbuhan tidak baku",
        "Ejaan — Bentuk terikat dipisah spasi",
    }
    missing = expected - found
    require(not missing, f"Pattern checker missed: {sorted(missing)}")

    clean = [
        (
            1,
            "Siswa yang lulus diterima. Dia pergi, tetapi saya tinggal. "
            "Mereka terlambat sehingga tidak ikut. Di mana lokasi kantor? "
            "Dalam praktik di dalam kelas, ada dua hal, yaitu teori dan latihan.",
        )
    ]
    clean_hits = check_lines(clean)
    require(not clean_hits, f"False positive on clean text: {clean_hits}")

    peta = paragraph_map([(1, "# Bab"), (2, "Biaya naik 20%. Tim cemas."), (3, ""), (4, "Karena itu, rapat dipangkas.")])
    require(
        [(p["paragraf"], p["bagian"], p["kalimat_pertama"], p["kalimat"]) for p in peta]
        == [(1, "Bab", "Biaya naik 20%.", 2), (2, "Bab", "Karena itu, rapat dipangkas.", 1)],
        "Paragraph map is wrong",
    )

    tricky = paragraph_map([(1, 'Uji pada dr. Ani dan Prof. Budi selesai. Budi berkata, "Saya datang." Nilai naik 3.5 poin.')])
    require(tricky[0]["kalimat"] == 3 and tricky[0]["kalimat_pertama"].endswith("selesai."), "Sentence splitter broke")

    multiline = check_lines([
        (1, "Sistem menyimpan indeks,"),
        (2, "yang baru dibuat."),
        (3, ""),
        (4, "Model memproses data"),
        (5, "sehingga hasil cepat."),
        (6, ""),
        (7, r"Proses selesai \parencite{manning2008ir}.Corpus2Skill mulai berjalan."),
        (8, ""),
        (9, "Ketepatan jawaban ikut dipertaruhkan tanpa mengorbankan akurasi."),
        (10, ""),
        (11, "Data diputar 60 kali lebih cepat dari waktu nyata dengan stempel waktu dan gerbang promosi—tanpa jeda—serta kendala unik—di basis data."),
    ])
    multiline_pola = {item["pola"] for item in multiline}
    require(
        {
            "Tanda Baca — Koma sebelum 'yang'",
            "Tanda Baca — Tanpa spasi setelah titik",
            "Ragam — Frasa dramatis atau retoris",
            "Diksi — Kalke atau padanan paksa",
            "Tanda Baca — Tanda pisah berlebih",
        } <= multiline_pola,
        f"Multiline/dramatic/calque checker missed patterns: {sorted(multiline_pola)}",
    )
    require("Konjungsi — 'Sehingga' di awal kalimat" not in multiline_pola, "False positive sehingga-awal on wrapped line")

    tex_peta = paragraph_map([
        (1, r"\section{Latar Belakang}"),
        (2, "Kalimat pertama"),
        (3, "bersambung di baris kedua."),
    ])
    require(
        len(tex_peta) == 1 and tex_peta[0]["bagian"] == "Latar Belakang" and tex_peta[0]["kalimat"] == 1,
        "LaTeX paragraph map is wrong",
    )

    redund_sample = [
        (1, "# Pendahuluan"),
        (2, "Selain itu, sistem rekomendasi buku mengalami kendala besar ketika buku terbitan baru belum memiliki ulasan pengguna dan riwayat penilaian pembaca."),
        (3, ""),
        (4, "Selain itu, sistem rekomendasi buku masih menghadapi kendala ketika buku terbitan baru belum memiliki ulasan pengguna maupun riwayat penilaian pembaca."),
        (5, ""),
        (6, "Metode ini cepat. Metode ini murah. Metode ini ringan."),
    ]
    redund_pola = {item["pola"] for item in check_redundancy(redund_sample)}
    require(
        {
            "Paragraf — Transisi pembuka berulang",
            "Paragraf — Indikasi tumpang tindih",
            "Kalimat — Pola pembuka berulang",
        } <= redund_pola,
        f"Redundancy checker missed patterns: {sorted(redund_pola)}",
    )

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        tex = td_path / "paper.tex"
        bib = td_path / "refs.bib"
        tex.write_text(r"Metode ini diuji pada studi sebelumnya \parencite{mensh2017,hilang2024}.", encoding="utf-8")
        bib.write_text(
            "@article{mensh2017,\n  author = {Mensh, Brett and Kording, Konrad},\n  title = {Ten simple rules for structuring papers},\n  year = {2017},\n  doi = {10.1371/journal.pcbi.1005619}\n}\n"
            "@book{tidakdikutip2020,\n  author = {Anonim},\n  title = {Buku Tanpa DOI},\n  year = {2020}\n}\n",
            encoding="utf-8",
        )
        ref_res = audit_references(tex, bib_path=bib, online=False)
        cats = {(m["kategori"], m["kunci"]) for m in ref_res["masalah_silang"]}
        require(("Referensi — Sitasi yatim", "hilang2024") in cats, f"Missed orphan citation: {cats}")
        require(("Referensi — Entri tidak dikutip", "tidakdikutip2020") in cats, f"Missed uncited bib entry: {cats}")
        require(ref_res["ringkasan"]["tanpa_doi_atau_tautan"] == 1, f"Missed missing-DOI count: {ref_res['ringkasan']}")

        md = td_path / "makalah.md"
        md.write_text(
            "# Makalah\n\nTeks biasa.\n\n## Daftar Pustaka\n\n"
            "Mensh, B., & Kording, K. (2017). Ten simple rules for structuring papers. https://doi.org/10.1371/journal.pcbi.1005619\n\n"
            "Penulis, A. (2022). Buku Tanpa Tautan. Jakarta: Penerbit.\n",
            encoding="utf-8",
        )
        md_res = audit_references(md, online=False)
        require(md_res["ringkasan"]["jumlah_referensi"] == 2, f"Expected 2 markdown refs, got {md_res['ringkasan']}")
        require(md_res["referensi"][0]["doi"] == "10.1371/journal.pcbi.1005619", "Failed to extract DOI from markdown")
        require(md_res["ringkasan"]["tanpa_doi_atau_tautan"] == 1, "Expected 1 markdown ref without DOI/URL")


def main():
    check_core()
    require(not (ROOT / "SKILL.md").exists(), "Core skill must live only in skills/, not repo root")
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))["plugins"][0]
    require(plugin["name"] == market["name"] == "indonesia-eyd-writing-skill", "Plugin name mismatch")
    require(plugin["version"] == market["version"], "Plugin version mismatch")
    require(market["source"] == "./", "Unexpected plugin source")

    cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
    require(len(cases) >= 45, "Expected full evaluation coverage")
    require(len({c["id"] for c in cases}) == len(cases), "Duplicate case IDs")
    for case in cases:
        require(case["prompt"] and case["criteria"], f"Incomplete case: {case['id']}")

    check_specialized_skills()
    check_markdown_links()
    check_patterns()
    print(
        f"PASS: core 7-layer foundation, {len(SPECIALIZED_SKILLS)} specialized skills, "
        f"independent auditor, pattern & redundancy checkers, manifests, {len(cases)} eval cases."
    )


if __name__ == "__main__":
    main()
