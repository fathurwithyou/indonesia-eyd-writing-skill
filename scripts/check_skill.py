#!/usr/bin/env python3
"""Validate routing, metadata, packaging, and the pattern checker; does not grade writing quality."""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "skills" / "indonesia-eyd-writing-skill"

sys.path.insert(0, str(CORE / "scripts"))
from editorial.naskah import check_lines, paragraph_map


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_package(base):
    text = (base / "SKILL.md").read_text()
    parts = text.split("---", 2)
    require(len(parts) == 3 and not parts[0].strip(), f"Missing frontmatter: {base}")
    data = yaml.safe_load(parts[1])
    require(isinstance(data, dict) and set(data) == {"name", "description"}, "Expected name and description")
    require(data["name"] == "indonesia-eyd-writing-skill", "Unexpected skill name")
    require(isinstance(data["description"], str) and 0 < len(data["description"]) <= 1024, "Invalid description")
    require(len(text.splitlines()) < 500, "Main skill is too large")
    links = re.findall(r"\]\((references/[^)#]+)(?:#[^)]*)?\)", text)
    require(len(links) >= 8, "Expected profile and editorial routing links")
    for link in links:
        require((base / link).is_file(), f"Missing routing target: {link}")
    require("references/pola/README.md" in links, "Missing pattern guidance link")
    require("references/playbooks/README.md" in links or any(link.startswith("references/playbooks/") for link in links), "Missing playbook link")
    require("references/principles/README.md" in links or any(link.startswith("references/principles/") for link in links), "Missing principle link")
    require("references/research/profile.md" in links, "Missing research profile link")
    require("references/README.md" in links, "Missing reference map link")

    require(len(list((base / "references/profiles").glob("*.md"))) == 4, "Expected four non-research profiles")
    for folder in ("eyd", "seri-penyuluhan", "editorial", "pola", "playbooks", "principles", "research"):
        require(any((base / "references" / folder).glob("*.md")), f"Missing references: {folder}")
    require((base / "references/eyd/eyd-edisi-v-2022.md").is_file(), "Missing primary EYD source")
    require((base / "references/README.md").is_file(), "Missing reference map")
    require((base / "references/pola/README.md").is_file(), "Missing pattern index")
    require((base / "references/playbooks/README.md").is_file(), "Missing playbook index")
    require((base / "references/principles/README.md").is_file(), "Missing principle index")
    require((base / "references/research/profile.md").is_file(), "Missing research profile")
    require((base / "references/research/argument.md").is_file(), "Missing research argument guide")
    require(not (base / "references/highlights").exists(), "Exam highlights should be removed")
    require(not (base / "references/profiles/research.md").exists(), "Research profile should live in references/research/")
    require(not (base / "references/editorial/research-argument.md").exists(), "Research argument should live in references/research/")
    require((base / "scripts/editorial/naskah.py").is_file(), "Missing editorial tool")

    interface = yaml.safe_load((base / "agents/openai.yaml").read_text())["interface"]
    require(25 <= len(interface["short_description"]) <= 64, "Invalid UI blurb length")
    require("$" + data["name"] in interface["default_prompt"], "Default prompt must mention skill")


USE_CASE_SKILLS = (
    "indonesia-eyd-menulis",
    "indonesia-eyd-menyunting",
    "indonesia-eyd-riset",
    "indonesia-eyd-audit-perbaiki",
    "indonesia-eyd-review",
    "indonesia-eyd-jelaskan-kaidah",
)


def check_use_case_skills():
    skills = ROOT / "skills"
    found = {p.name for p in skills.iterdir() if p.is_dir()} - {"indonesia-eyd-writing-skill"}
    require(found == set(USE_CASE_SKILLS), f"Unexpected use-case skills: {sorted(found ^ set(USE_CASE_SKILLS))}")
    for name in USE_CASE_SKILLS:
        base = skills / name
        text = (base / "SKILL.md").read_text()
        parts = text.split("---", 2)
        require(len(parts) == 3 and not parts[0].strip(), f"Missing frontmatter: {name}")
        data = yaml.safe_load(parts[1])
        require(isinstance(data, dict) and set(data) == {"name", "description"}, f"Expected name and description: {name}")
        require(data["name"] == name, f"Skill name must match folder: {name}")
        require(isinstance(data["description"], str) and 40 <= len(data["description"]) <= 1024, f"Invalid description: {name}")
        require(len(text.split()) < 450, f"Use-case skill is too large: {name}")
        links = re.findall(r"\]\((\.\./indonesia-eyd-writing-skill/[^)#]*)(?:#[^)]*)?\)", text)
        require(links, f"No link to the core skill: {name}")
        for link in links:
            require((base / link).resolve().is_file(), f"Broken link in {name}: {link}")


def check_markdown_links():
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", path.read_text()):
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
    ]
    found = {item["pola"] for item in check_lines(sample)}
    expected = {
        "tanda-baca/koma-sehingga",
        "tanda-baca/koma-yang",
        "konjungsi/pasangan",
        "kata/pleonasme",
        "konjungsi/di-mana",
        "kalimat/yang-beruntun",
    }
    missing = expected - found
    require(not missing, f"Pattern checker missed: {sorted(missing)}")
    clean = [
        (
            1,
            "Siswa yang lulus diterima. Dia pergi, tetapi saya tinggal. "
            "Mereka terlambat sehingga tidak ikut. Di mana lokasi kantor?",
        )
    ]
    require(not check_lines(clean), "Pattern checker produced a false positive on clean text")
    peta = paragraph_map([(1, "# Bab"), (2, "Biaya naik 20%. Tim cemas."), (3, ""), (4, "Karena itu, rapat dipangkas.")])
    require(
        [(p["paragraf"], p["bagian"], p["kalimat_pertama"], p["kalimat"]) for p in peta]
        == [(1, "Bab", "Biaya naik 20%.", 2), (2, "Bab", "Karena itu, rapat dipangkas.", 1)],
        "Paragraph map is wrong",
    )
    tricky = paragraph_map([(1, 'Uji pada dr. Ani dan Prof. Budi selesai. Budi berkata, "Saya datang." Nilai naik 3.5 poin.')])
    require(tricky[0]["kalimat"] == 3 and tricky[0]["kalimat_pertama"].endswith("selesai."), "Sentence splitter broke on abbreviations or quotes")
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
    ])
    multiline_pola = {item["pola"] for item in multiline}
    require(
        {"tanda-baca/koma-yang", "tanda-baca/tanpa-spasi", "ragam/dramatisasi"} <= multiline_pola,
        f"Multiline/dramatic checker missed patterns: {sorted(multiline_pola)}",
    )
    require("konjungsi/sehingga-awal" not in multiline_pola, "False positive sehingga-awal on wrapped line")
    tex_peta = paragraph_map([
        (1, r"\section{Latar Belakang}"),
        (2, "Kalimat pertama"),
        (3, "bersambung di baris kedua."),
    ])
    require(
        len(tex_peta) == 1 and tex_peta[0]["bagian"] == "Latar Belakang" and tex_peta[0]["kalimat"] == 1,
        "LaTeX paragraph map is wrong",
    )


def main():
    check_package(CORE)
    require(not (ROOT / "SKILL.md").exists(), "Core skill must live only in skills/, not the repo root")
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"][0]
    require(plugin["name"] == market["name"] == "indonesia-eyd-writing-skill", "Plugin name mismatch")
    require(plugin["version"] == market["version"], "Plugin version mismatch")
    require(market["source"] == "./", "Unexpected plugin source")
    cases = json.loads((ROOT / "evals/cases.json").read_text())
    require(len(cases) >= 8, "Expected behavioral coverage")
    require(len({c["id"] for c in cases}) == len(cases), "Duplicate case IDs")
    for case in cases:
        require(case["prompt"] and case["criteria"], f"Incomplete case: {case['id']}")
    require(any(c["id"].startswith("pola-") for c in cases), "Expected pattern evaluation cases")
    check_use_case_skills()
    check_markdown_links()
    check_patterns()
    print(
        f"PASS: core skill, {len(USE_CASE_SKILLS)} use-case skills, four profiles, pattern checker, "
        f"manifests, {len(cases)} evaluation cases."
    )


if __name__ == "__main__":
    main()
