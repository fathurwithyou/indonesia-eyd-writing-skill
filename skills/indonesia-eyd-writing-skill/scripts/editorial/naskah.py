#!/usr/bin/env python3
"""Inventaris, perbandingan, dan pemeriksaan pola naskah UTF-8. Python 3.10+, pustaka standar."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request


MARKDOWN_HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")
LATEX_HEADING = re.compile(
    r"\\(?:chapter|section|subsection|subsubsection)\*?(?:\[[^\]]*\])?\{([^{}]+)\}"
)
CITATION = re.compile(
    r"\\(?:textcite|parencite|autocite|footcite|citep|citet|cite|nocite)"
    r"\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^{}]+)\}"
)
MARKDOWN_CITATION = re.compile(r"\[(?:[^\]\n]*?(?<!\w)@[\w:.-]+)[^\]\n]*\]")
URL = re.compile(r"https?://[^\s<>{}\[\]\\\"')]+")
NUMBER = re.compile(r"(?<![\w.,])[-−+]?\d+(?:[.,]\d+)*(?:[ \t]*\\?%)?(?![\w])")
PLACEHOLDER = re.compile(r"\[(?:TODO|TBD|ISI\b|PERLU\b)[^\]\n]*\]", re.IGNORECASE)
VERBATIM = re.compile(r"\\begin\{(verbatim\*?|lstlisting|minted)\}")
MATH_ENV = re.compile(r"\\begin\{(equation\*?|align\*?|gather\*?|eqnarray\*?|tikzpicture)\}")
LATEX_BLOCK_CMD = re.compile(
    r"^\s*\\(?:chapter|section|subsection|subsubsection|paragraph|begin|end|label|centering|includegraphics|toprule|midrule|bottomrule|caption|rowgap|bibliography|printbibliography|usepackage|documentclass|input|include)\b"
)
LIST_START = re.compile(r"^\s*(?:\\item\b|[-*+]\s+|\d+[.)]\s+)")
LATEX_CODE_SPAN = re.compile(
    r"\\(?:texttt|url|label|ref|eqref|pageref|cref|Cref|includegraphics)\*?(?:\[[^\]]*\])?\{[^{}]*\}"
)
LATEX_MATH_INLINE = re.compile(r"\\\([^)]*\\\)|\$(?!\$)[^$\n]+\$")

CHECK_HEADING = re.compile(r"^ {0,3}#{1,6}\s")
CHECK_BLOCKQUOTE = re.compile(r"^\s*>")
QUOTED = re.compile(r'"[^"\n]+"|“[^”\n]+”')
SENTENCE = re.compile(r"[^.!?]+[.!?]*")
YANG = re.compile(r"\byang\b", re.IGNORECASE)
SEHINGGA = re.compile(r"\bsehingga\b", re.IGNORECASE)
DI_MANA = re.compile(r"\b(di mana|yang mana|dimana|yangmana)\b", re.IGNORECASE)
SEHINGGA_AWAL = re.compile(r"^\s*Sehingga\b", re.IGNORECASE)
MISSING_SPACE_AFTER_DOT = re.compile(r"(?:\}|[a-z]{3})\.(?=[A-Z][a-z])")

LINE_CHECKS = [
    (
        "Tanda Baca — Koma sebelum anak kalimat",
        "kaidah",
        re.compile(
            r",\s+(?:karena|jika|kalau|apabila|bila|agar|supaya|walaupun|meskipun|sekalipun|ketika|saat|setelah|sebelum|bahwa)\b",
            re.IGNORECASE,
        ),
        "Koma sebelum anak kalimat yang mengiringi induk. EYD tidak memakai koma; hapus koma atau pecah kalimat.",
    ),
    (
        "Tanda Baca — Koma sebelum 'sehingga'",
        "kaidah",
        re.compile(r",\s+sehingga\b", re.IGNORECASE),
        "Koma sebelum 'sehingga' tidak dipakai jika induk kalimat mendahului anak kalimat. Hapus koma atau pecah kalimat.",
    ),
    (
        "Tanda Baca — Koma sebelum 'yang'",
        "periksa",
        re.compile(r",\s+yang\b", re.IGNORECASE),
        "Koma sebelum 'yang' hanya untuk keterangan tambahan. Jika klausanya membatasi rujukan, hapus koma.",
    ),
    (
        "Tanda Baca — Koma sebelum 'namun'",
        "saran",
        re.compile(r",\s+namun\b", re.IGNORECASE),
        "'namun' adalah penghubung antarkalimat. Ganti dengan 'tetapi' atau pecah kalimat.",
    ),
    (
        "Tanda Baca — Koma sebelum 'sementara'",
        "periksa",
        re.compile(r",\s+sementara\b", re.IGNORECASE),
        "Periksa makna 'sementara': jika 'sedangkan', koma boleh; jika 'ketika', hapus koma.",
    ),
]

PAIR_CHECKS = [
    (
        "Konjungsi — Penghubung ganda",
        "kaidah",
        re.compile(
            r"\b(?:walaupun|meskipun|sekalipun|biarpun)\b[^.!?]{0,200}\b(?:tetapi|tapi|namun)\b",
            re.IGNORECASE,
        ),
        "Pasangan walaupun/meskipun + tetapi/namun. Pilih satu konjungsi.",
    ),
    (
        "Konjungsi — Penghubung ganda",
        "saran",
        re.compile(
            r"\b(?:jika|kalau|apabila|bila|manakala)\b[^.!?]{0,200}\bmaka\b",
            re.IGNORECASE,
        ),
        "Hapus 'maka' pada pola jika ... maka; dalam tulis formal 'maka' umumnya mubazir.",
    ),
    (
        "Konjungsi — Penghubung ganda",
        "saran",
        re.compile(r"\b(?:karena|sebab)\b[^.!?]{0,200}\bmaka\b", re.IGNORECASE),
        "Hapus 'maka' pada pola karena ... maka.",
    ),
    (
        "Konjungsi — Penghubung ganda",
        "kaidah",
        re.compile(r"\bsehingga\b[^.!?]{0,200}\bmaka\b", re.IGNORECASE),
        "Hapus 'maka' pada pola sehingga ... maka.",
    ),
    (
        "Konjungsi — Penghubung ganda",
        "saran",
        re.compile(r"\b(?:agar|supaya)\b[^.!?]{0,200}\b(?:agar|supaya)\b", re.IGNORECASE),
        "Pilih 'agar' atau 'supaya'.",
    ),
]

PLEONASM_CHECKS = [
    (re.compile(r"\badalah\s+merupakan\b", re.IGNORECASE), "Pilih 'adalah' atau 'merupakan'."),
    (re.compile(r"\bagar\s+supaya\b", re.IGNORECASE), "Pilih 'agar' atau 'supaya'."),
    (re.compile(r"\bseperti\s+misalnya\b", re.IGNORECASE), "Pilih 'seperti' atau 'misalnya'."),
    (re.compile(r"\bcontohnya\s+seperti\b", re.IGNORECASE), "Pilih 'contohnya' atau 'seperti'."),
    (re.compile(r"\blalu\s+kemudian\b", re.IGNORECASE), "Pilih 'lalu' atau 'kemudian'."),
    (re.compile(r"\bkalau\s+seandainya\b", re.IGNORECASE), "Pilih 'kalau' atau 'seandainya'."),
    (re.compile(r"\bdemi\s+untuk\b", re.IGNORECASE), "Pilih 'demi' atau 'untuk'."),
    (re.compile(r"\bsangat\b[^.!?]{0,80}\bsekali\b", re.IGNORECASE), "Pilih 'sangat ...' atau '... sekali'."),
    (re.compile(r"\bhanya\b[^.!?]{0,80}\bsaja\b", re.IGNORECASE), "Pilih 'hanya ...' atau '... saja'."),
    (
        re.compile(r"\b(?:para|sejumlah|beberapa|seluruh|semua|berbagai)\s+(\w+)-\1\b", re.IGNORECASE),
        "Penanda jamak ganda; pilih salah satu.",
    ),
    (re.compile(r"\bpara\s+hadirin\b", re.IGNORECASE), "Gunakan 'hadirin' saja."),
    (re.compile(r"\bsaling\s+\w+-\w+\b", re.IGNORECASE), "Makna 'saling' ganda; pilih satu bentuk."),
    (re.compile(r"\bsaling\s+ber\w+an\b", re.IGNORECASE), "Makna 'saling' ganda; pilih satu bentuk."),
]

PREPOSITION_CHECKS = [
    (
        re.compile(r"\b(?:membahas|mendiskusikan|membicarakan)\s+tentang\b", re.IGNORECASE),
        "Hapus 'tentang'; verbanya sudah transitif.",
    ),
    (
        re.compile(r"\b(?:maksud|tujuan)\s+daripada\b", re.IGNORECASE),
        "Hapus 'daripada'; bukan perbandingan.",
    ),
    (re.compile(r"\bterbuat\s+daripada\b", re.IGNORECASE), "Gunakan 'terbuat dari'."),
    (re.compile(r"\bmengenai\s+tentang\b", re.IGNORECASE), "Pilih 'mengenai' atau 'tentang'."),
]

NONSTANDARD = re.compile(
    r"\b(?:akte|aktifitas|analisa|atlit|beaya|diagnosa|effektif|efektip|effisien|Pebruari|photo|hipotesa|ijin|jadual|Jum'at|karir|kwalitas|kwantitas|questioner|kwitansi|methode|metoda|Nopember|obyek|praktek|prosen|prosentase|produktifitas|Rabo|Rebo|resiko|sekedar|silahkan|sistim|standarisasi|subyek|tehnik|technik|terimakasih|jaman|merubah|merobah|dirubah|dirobah|perobahan)\b",
    re.IGNORECASE,
)

ATTACHED_PREPOSITION = re.compile(
    r"\b(?:diatas|dibawah|didalam|diluar|disini|disana|disitu|dimanapun|apapun|siapapun)\b",
    re.IGNORECASE,
)

COLON_AFTER_CONNECTOR = re.compile(
    r"\b(?:yaitu|yakni|adalah|merupakan)\s*:",
    re.IGNORECASE,
)

MORPHOLOGY_KTSP = re.compile(
    r"\b(?:mempengaruhi|menterjemahkan|mentaati|mengkaitkan|menterapkan|mengetrapkan|mengkonsumsi|mempesona|pengrajin|pengrusakan|penglepasan|menyabut|menyontoh|menyubit|berternak|memrotes|mengritik)\b",
    re.IGNORECASE,
)

BOUND_FORM_SPACED = re.compile(
    r"\b(?:pasca|pra|non|sub|antar|semi|multi|purna)\s+(?:sarjana|panen|perang|bayar|syarat|sejarah|formal|baku|dinas|migas|bab|bagian|sektor|sistem|kalimat|paragraf|kota|daerah|negara|final|permanen|profesional|bahasa|label|jual|tugas)\b",
    re.IGNORECASE,
)

SUBJECT_PREPOSITION = re.compile(
    r"(?:^\s*(?:Di\s+dalam|Dalam)\s+(?:penelitian|tulisan|makalah|kajian|pertemuan|debat|bab|bagian)\s+(?:ini|itu|tersebut)\s+(?:membahas|menjelaskan|menguraikan|meneliti|mengkaji|menunjukkan|menyajikan|memutuskan)\b|^\s*Menurut\s+[^,.!?]{2,60}\s+(?:menyatakan|mengatakan|menjelaskan|menyebutkan|mengungkapkan)\s+bahwa\b)",
    re.IGNORECASE,
)

GENERIC_PHRASES = [
    "dalam era digital",
    "di era digital",
    "seiring dengan perkembangan",
    "seiring perkembangan",
    "tidak dapat dipungkiri",
    "perlu diketahui bahwa",
    "pada dasarnya",
    "secara umum",
    "dapat disimpulkan bahwa",
]
GENERIC = re.compile("|".join(re.escape(phrase) for phrase in GENERIC_PHRASES), re.IGNORECASE)

DRAMATIC_PHRASES = [
    "dipertaruhkan",
    "tanpa mengorbankan",
    "berkembang seiring waktu",
    "dalam beberapa tahun terakhir",
    "untuk menjawab celah",
    "celah inilah",
    "memainkan peran penting",
    "berperan penting",
    "memberikan dampak signifikan",
    "sangat krusial",
    "secara dramatis",
    "mengubah segalanya",
    "lompatan besar",
    "persoalan mendasar",
    "pertanyaan mendasar",
    "jantung persoalan",
    "tanpa cacat",
    "berhasil tertangkap",
    "membanjiri operator",
    "merangkai seluruh",
    "menyingkap",
    "mengubah lanskap",
]
DRAMATIC = re.compile("|".join(re.escape(phrase) for phrase in DRAMATIC_PHRASES), re.IGNORECASE)

CALQUE_CHECKS = [
    (
        re.compile(r"\b(?:waktu\s+nyata|jam\s+dinding)\b", re.IGNORECASE),
        "Padanan paksa untuk 'real-time'/'wall-clock'; gunakan '*real-time*' atau 'waktu aktual'.",
    ),
    (
        re.compile(r"\bstempel\s+waktu\b", re.IGNORECASE),
        "Kalke harfiah untuk 'timestamp'; gunakan '*timestamp*' atau 'waktu pencatatan'.",
    ),
    (
        re.compile(r"\bgerbang\s+promosi\b", re.IGNORECASE),
        "Kalke harfiah untuk 'promotion gate'; gunakan '*gate* promosi' atau 'syarat promosi'.",
    ),
    (
        re.compile(r"\bkendala\s+(?:unik|duplikasi)\b", re.IGNORECASE),
        "'kendala' berarti hambatan (salah serap dari 'constraint'); gunakan 'aturan unik' atau 'risiko duplikasi'.",
    ),
    (
        re.compile(r"\bjuara\s+aktif\b", re.IGNORECASE),
        "Kalke harfiah untuk 'active champion'; gunakan 'model produksi aktif'.",
    ),
    (
        re.compile(r"\blarik\s+data\b", re.IGNORECASE),
        "Kalke kaku; gunakan '*array*' atau 'data kolumnar'.",
    ),
    (
        re.compile(r"\bamplop\s+JSON\b", re.IGNORECASE),
        "Kalke harfiah untuk 'JSON envelope'; gunakan 'format JSON' atau 'pesan JSON'.",
    ),
    (
        re.compile(r"\bantarmuka\s+web\b", re.IGNORECASE),
        "Padanan kaku di teks teknis; pertimbangkan '*web UI*' atau 'tampilan web'.",
    ),
    (
        re.compile(r"\b(?:masuk\s+log|klastering\s+daring|tingkat\s+kemenangan|tumpang\s+tindih\s+token)\b", re.IGNORECASE),
        "Padanan paksa/kalke istilah teknis; gunakan istilah lazimnya ('*login*', 'klastering bertahap (*online*)', '*win rate*', 'irisan token').",
    ),
    (
        re.compile(r"\banggaran\s+(?:maksimum\s+)?alert\b", re.IGNORECASE),
        "'anggaran' bermakna dana; gunakan 'batas/kuota maksimum *alert*'.",
    ),
]

EM_DASH = re.compile(r"—|(?<!-)---(?!-)")

TRANSITION_OPENER = re.compile(
    r"^(Selain itu|Oleh karena itu|Oleh sebab itu|Dengan demikian|Di sisi lain|Selanjutnya|Lebih lanjut|Di samping itu|Namun|Akan tetapi|Sebaliknya|Akibatnya),",
    re.IGNORECASE,
)

STOPWORDS_ID = {
    "yang", "dan", "dari", "pada", "untuk", "dengan", "dalam", "atau", "akan", "oleh",
    "juga", "tidak", "bukan", "dapat", "bisa", "telah", "sudah", "lebih", "sangat", "karena",
    "sehingga", "bahwa", "sebagai", "seperti", "antara", "ketika", "saat", "setelah", "sebelum",
    "adalah", "merupakan", "menjadi", "memiliki", "dilakukan", "digunakan", "tersebut", "yaitu",
    "yakni", "namun", "tetapi", "sedangkan", "melainkan", "walaupun", "meskipun", "jika", "kalau",
    "apabila", "agar", "supaya", "maka", "hanya", "masih", "belum", "harus", "perlu", "tentang",
    "terhadap", "kepada", "melalui", "berdasarkan", "secara", "selain", "lain", "semua", "setiap",
    "beberapa", "banyak", "satu", "dua", "tiga", "pertama", "kedua", "ketiga", "hasil", "penelitian",
}

SUMMARY_SECTIONS = {"abstrak", "abstract", "ringkasan", "kesimpulan", "simpulan", "conclusion"}


def latex_without_comment(line):
    """Remove the first percent sign preceded by an even number of backslashes."""
    slash_count = 0
    for index, char in enumerate(line):
        if char == "%" and slash_count % 2 == 0:
            return line[:index]
        slash_count = slash_count + 1 if char == "\\" else 0
    return line


def prose_lines(path):
    """Yield line numbers with common code and comment blocks excluded."""
    markdown = path.suffix.lower() in {".md", ".markdown"}
    latex = path.suffix.lower() in {".tex", ".latex"}
    fence = ""
    verbatim = ""
    for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if markdown:
            marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})(.*)$", line)
            if fence:
                if marker and marker[1].startswith(fence) and not marker[2].strip():
                    fence = ""
                continue
            if marker:
                fence = marker[1]
                continue
            line = re.sub(r"(\x60+)(?!\x60).*?(?<!\x60)\1(?!\x60)", "", line)
        elif latex:
            if verbatim:
                if "\\end{" + verbatim + "}" in line:
                    verbatim = ""
                continue
            line = latex_without_comment(line)
            if match := VERBATIM.search(line):
                if "\\end{" + match[1] + "}" not in line[match.end():]:
                    verbatim = match[1]
                line = line[:match.start()]
        yield number, line


def inspect(path):
    found = {name: [] for name in ("judul", "angka", "sitasi", "tautan", "penanda")}
    latex = path.suffix.lower() in {".tex", ".latex"}

    def add(kind, value, line):
        found[kind].append({"teks": value, "baris": line})

    for number, line in prose_lines(path):
        heading = LATEX_HEADING.search(line) if latex else MARKDOWN_HEADING.match(line)
        if heading:
            add("judul", heading[1], number)
        for match in PLACEHOLDER.finditer(line):
            add("penanda", match[0], number)
        for match in URL.finditer(line):
            add("tautan", match[0].rstrip(".,;:!?"), number)
        line = URL.sub("", line)
        if latex:
            for match in CITATION.finditer(line):
                for key in match[1].split(","):
                    if key.strip():
                        add("sitasi", key.strip(), number)
            line = CITATION.sub("", line)
            line = re.sub(r"\\(?:label|ref|eqref|pageref|cref|Cref)\{[^{}]*\}", "", line)
        else:
            for match in MARKDOWN_CITATION.finditer(line):
                for key in re.findall(r"(?<!\w)@([\w:.-]+)", match[0]):
                    add("sitasi", key.rstrip("."), number)
            line = MARKDOWN_CITATION.sub("", line)
            line = re.sub(r"\]\([^)]+\)", "]", line)
            line = re.sub(r"^ {0,3}\d+[.)]\s+", "", line)
        for match in NUMBER.finditer(line):
            value = re.sub(r"[ \t\\]", "", match[0]).replace("−", "-")
            add("angka", value, number)
    return found


def compare(before, after):
    changes = {}
    for kind in before:
        old = Counter(item["teks"] for item in before[kind])
        new = Counter(item["teks"] for item in after[kind])
        removed = old - new
        added = new - old
        if removed or added:
            changes[kind] = {
                "berkurang": dict(sorted(removed.items())),
                "bertambah": dict(sorted(added.items())),
            }
    return changes


def snippet(line, start, end):
    left = max(0, start - 35)
    right = min(len(line), end + 35)
    text = line[left:right].strip()
    if left > 0:
        text = "…" + text
    if right < len(line):
        text = text + "…"
    return text


def group_prose_blocks(lines):
    """Join wrapped consecutive prose lines into blocks while tracking original line numbers."""
    blocks = []
    current = []
    math_env = ""

    def flush():
        if not current:
            return
        parts = []
        spans = []
        cursor = 0
        for line_no, text in current:
            cleaned = text.strip()
            if parts:
                parts.append(" ")
                cursor += 1
            start = cursor
            parts.append(cleaned)
            cursor += len(cleaned)
            spans.append((start, cursor, line_no))
        blocks.append(("".join(parts), spans))
        current.clear()

    for number, raw_line in lines:
        stripped = raw_line.strip()
        if math_env:
            if "\\end{" + math_env + "}" in stripped:
                math_env = ""
            continue
        if not stripped:
            flush()
            continue
        if match := MATH_ENV.search(stripped):
            flush()
            if "\\end{" + match[1] + "}" not in stripped[match.end():]:
                math_env = match[1]
            continue
        if CHECK_HEADING.match(raw_line) or CHECK_BLOCKQUOTE.match(raw_line):
            flush()
            continue
        if LATEX_BLOCK_CMD.match(stripped):
            flush()
            continue
        if LIST_START.match(raw_line):
            flush()
            current.append((number, raw_line))
            continue
        if stripped.startswith("|") or stripped.endswith(r"\\") or r"\\ \rowgap" in stripped:
            flush()
            current.append((number, raw_line))
            flush()
            continue
        current.append((number, raw_line))
    flush()
    return blocks


def line_for_offset(spans, offset):
    for start, end, line_no in spans:
        if start <= offset <= end:
            return line_no
    return spans[-1][2] if spans else 1


def mask_non_prose(text):
    """Mask quotes, inline LaTeX code/math, and refs with spaces of equal length."""
    text = QUOTED.sub(lambda m: " " * len(m.group()), text)
    text = LATEX_CODE_SPAN.sub(lambda m: " " * len(m.group()), text)
    text = LATEX_MATH_INLINE.sub(lambda m: " " * len(m.group()), text)
    return text


def check_lines(lines):
    """Return candidate pattern findings for (line number, text) pairs."""
    findings = []
    seen = set()

    for block_text, spans in group_prose_blocks(lines):
        shown = URL.sub("", block_text)
        line = mask_non_prose(shown)

        def add(pola, status, start, end, saran):
            number = line_for_offset(spans, start)
            key = (pola, number, start)
            if key in seen:
                return
            seen.add(key)
            findings.append(
                {
                    "pola": pola,
                    "status": status,
                    "baris": number,
                    "cuplikan": snippet(shown, start, end),
                    "saran": saran,
                }
            )

        for pola, status, regex, saran in LINE_CHECKS:
            for match in regex.finditer(line):
                add(pola, status, match.start(), match.end(), saran)
        for pola, status, regex, saran in PAIR_CHECKS:
            for match in regex.finditer(line):
                add(pola, status, match.start(), match.end(), saran)
        for regex, saran in PLEONASM_CHECKS:
            for match in regex.finditer(line):
                add("Diksi — Pleonasme", "saran", match.start(), match.end(), saran)
        for regex, saran in PREPOSITION_CHECKS:
            for match in regex.finditer(line):
                add("Diksi — Preposisi berlebih", "saran", match.start(), match.end(), saran)
        for match in NONSTANDARD.finditer(line):
            add(
                "Ejaan — Bentuk tidak baku",
                "kaidah",
                match.start(),
                match.end(),
                "Bentuk tidak baku; gunakan bentuk baku.",
            )
        for match in ATTACHED_PREPOSITION.finditer(line):
            add(
                "Ejaan — Kata depan atau partikel tergabung",
                "kaidah",
                match.start(),
                match.end(),
                "Kata depan tempat atau partikel 'pun' harus ditulis terpisah (mis. 'di atas', 'di dalam', 'apa pun').",
            )
        for match in COLON_AFTER_CONNECTOR.finditer(line):
            add(
                "Tanda Baca — Titik dua setelah perangkai",
                "kaidah",
                match.start(),
                match.end(),
                "Jangan memakai titik dua setelah 'yaitu', 'yakni', 'adalah', atau 'merupakan'; cukup koma atau tanpa tanda baca.",
            )
        for match in MORPHOLOGY_KTSP.finditer(line):
            add(
                "Ejaan — Peluluhan K/P/S/T atau imbuhan tidak baku",
                "kaidah",
                match.start(),
                match.end(),
                "Bentuk imbuhan menyimpang dari kaidah peluluhan Badan Bahasa (mis. 'memengaruhi', 'menerjemahkan', 'perajin', 'mengkritik', 'beternak').",
            )
        for match in BOUND_FORM_SPACED.finditer(line):
            add(
                "Ejaan — Bentuk terikat dipisah spasi",
                "kaidah",
                match.start(),
                match.end(),
                "Bentuk terikat (pasca-, pra-, non-, sub-, antar-, semi-, multi-, purna-) ditulis serangkai dengan kata berikutnya (kecuali sebelum huruf kapital/singkatan).",
            )
        for match in GENERIC.finditer(line):
            add(
                "Ragam — Frasa generik",
                "saran",
                match.start(),
                match.end(),
                "Frasa generik; ganti dengan informasi konkret atau hapus.",
            )
        for match in DRAMATIC.finditer(line):
            add(
                "Ragam — Frasa dramatis atau retoris",
                "saran",
                match.start(),
                match.end(),
                "Frasa bernada dramatis atau retoris; nyatakan mekanisme, arah perubahan, atau fakta secara datar.",
            )
        for regex, saran in CALQUE_CHECKS:
            for match in regex.finditer(line):
                add(
                    "Diksi — Kalke atau padanan paksa",
                    "saran",
                    match.start(),
                    match.end(),
                    saran,
                )
        em_dashes = list(EM_DASH.finditer(line))
        if len(em_dashes) >= 3:
            match = em_dashes[2]
            add(
                "Tanda Baca — Tanda pisah berlebih",
                "saran",
                match.start(),
                match.end(),
                f"Satu paragraf memuat {len(em_dashes)} tanda pisah ('—'/'---'); kurangi pemakaian sisipan atau pecah menjadi kalimat baru.",
            )
        for match in MISSING_SPACE_AFTER_DOT.finditer(line):
            add(
                "Tanda Baca — Tanpa spasi setelah titik",
                "kaidah",
                match.start(),
                match.end(),
                "Tidak ada spasi setelah tanda titik sebelum kalimat baru.",
            )

        for sentence_match in SENTENCE.finditer(line):
            sentence = sentence_match.group(0)
            base = sentence_match.start()

            if "?" not in sentence:
                for match in DI_MANA.finditer(sentence):
                    form = match.group(1).lower()
                    if form in {"dimana", "yangmana"}:
                        saran = (
                            "Bentuk tidak baku; tulis 'di mana'/'yang mana', tetapi dalam kalimat berita "
                            "hindari sebagai perangkai."
                        )
                    else:
                        saran = (
                            "'di mana'/'yang mana' bukan perangkai dalam kalimat berita; ganti 'tempat', "
                            "'yang', 'dan', atau susun ulang."
                        )
                    add(
                        "Konjungsi — 'di mana'/'yang mana' dalam kalimat berita",
                        "saran",
                        base + match.start(),
                        base + match.end(),
                        saran,
                    )

            awal = SEHINGGA_AWAL.match(sentence)
            if awal:
                add(
                    "Konjungsi — 'Sehingga' di awal kalimat",
                    "saran",
                    base + awal.start(),
                    base + awal.end(),
                    "'Sehingga' di awal kalimat meninggalkan anak kalimat tanpa induk. Gabung atau gunakan 'Akibatnya,'.",
                )

            if subj_prep := SUBJECT_PREPOSITION.match(sentence):
                add(
                    "Kalimat — Subjek didahului preposisi",
                    "kaidah",
                    base + subj_prep.start(),
                    base + subj_prep.end(),
                    "Kata depan di awal mengubah Subjek menjadi Keterangan sehingga kalimat tak bersubjek. Hapus kata depan ('Penelitian ini membahas...', 'Santoso menyatakan bahwa...') atau pasifkan predikatnya.",
                )

            yang_matches = list(YANG.finditer(sentence))
            if len(yang_matches) >= 3:
                match = yang_matches[2]
                add(
                    "Kalimat — Rantai 'yang' beruntun",
                    "saran",
                    base + match.start(),
                    base + match.end(),
                    "Tiga 'yang' atau lebih dalam satu kalimat. Pecah atau ubah salah satu menjadi keterangan.",
                )

            sehingga_matches = list(SEHINGGA.finditer(sentence))
            if len(sehingga_matches) >= 2:
                match = sehingga_matches[1]
                add(
                    "Konjungsi — 'sehingga' beruntun",
                    "saran",
                    base + match.start(),
                    base + match.end(),
                    "Dua 'sehingga' atau lebih dalam satu kalimat. Pecah dan periksa hubungan sebab-akibatnya.",
                )

            comma_matches = list(re.finditer(r",", sentence))
            if len(comma_matches) >= 5:
                match = comma_matches[4]
                add(
                    "Kalimat — Terlalu banyak koma",
                    "periksa",
                    base + match.start(),
                    base + match.end(),
                    f"Satu kalimat memuat {len(comma_matches)} koma; periksa apakah kalimat terlalu bertumpuk dan perlu dipecah.",
                )

    findings.sort(key=lambda item: (item["baris"], item["pola"], item["cuplikan"]))
    return findings


def content_tokens(text):
    cleaned = mask_non_prose(URL.sub("", text))
    cleaned = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})?", " ", cleaned)
    words = re.findall(r"[a-zA-ZÀ-ÿ]{4,}", cleaned.lower())
    return {w for w in words if w not in STOPWORDS_ID}


def check_redundancy(lines):
    """Detect candidate paragraph overlap, repeated transition openers, and repeated sentence patterns."""
    paragraphs = []
    section = ""
    current = []
    math_env = ""

    def flush():
        if current:
            text = " ".join(part.strip() for _, part in current)
            paragraphs.append(
                {
                    "paragraf": len(paragraphs) + 1,
                    "baris": current[0][0],
                    "bagian": section,
                    "teks": text,
                    "kalimat": split_sentences(text),
                    "kata": len(text.split()),
                    "token": content_tokens(text),
                }
            )
            current.clear()

    for number, line in lines:
        stripped = line.strip()
        if math_env:
            if "\\end{" + math_env + "}" in stripped:
                math_env = ""
            continue
        if not stripped:
            flush()
        elif match := MATH_ENV.search(stripped):
            flush()
            if "\\end{" + match[1] + "}" not in stripped[match.end():]:
                math_env = match[1]
        elif CHECK_HEADING.match(line):
            flush()
            section = stripped.lstrip("#").strip()
        elif heading := LATEX_HEADING.search(stripped):
            flush()
            section = heading[1].strip()
        elif LATEX_BLOCK_CMD.match(stripped):
            flush()
        else:
            current.append((number, line))
    flush()

    findings = []

    # 1. Consecutive paragraphs starting with the exact same transition marker
    prev_opener = None
    prev_para = None
    for para in paragraphs:
        match = TRANSITION_OPENER.match(para["teks"])
        opener = match.group(1).lower() if match else None
        if opener and opener == prev_opener and prev_para is not None:
            findings.append(
                {
                    "pola": "Paragraf — Transisi pembuka berulang",
                    "status": "saran",
                    "paragraf": [prev_para["paragraf"], para["paragraf"]],
                    "baris": [prev_para["baris"], para["baris"]],
                    "cuplikan": f"P{prev_para['paragraf']} & P{para['paragraf']} sama-sama dibuka '{match.group(1)},'",
                    "saran": "Dua paragraf berturut-turut dibuka transisi yang sama; pastikan hubungannya memang setara atau variasikan/hapus.",
                }
            )
        prev_opener = opener
        prev_para = para

    # 2. Repeated sentence openers (3+ consecutive sentences sharing first 2 words)
    for para in paragraphs:
        sents = para["kalimat"]
        if len(sents) < 3:
            continue
        streak = 1
        prev_prefix = None
        for idx, sent in enumerate(sents):
            words = re.findall(r"[a-zA-ZÀ-ÿ]+", sent.lower())
            prefix = tuple(words[:2]) if len(words) >= 2 else None
            if prefix and prefix == prev_prefix:
                streak += 1
                if streak == 3:
                    findings.append(
                        {
                            "pola": "Kalimat — Pola pembuka berulang",
                            "status": "saran",
                            "paragraf": [para["paragraf"]],
                            "baris": [para["baris"]],
                            "cuplikan": f"P{para['paragraf']}: 3+ kalimat berurutan dimulai '{' '.join(prefix)}...'",
                            "saran": "Pola awal kalimat berulang berturut-turut terasa mekanis; gabungkan atau variasikan strukturnya.",
                        }
                    )
            else:
                streak = 1
                prev_prefix = prefix

    # 3. High content-word overlap between paragraphs (candidate redundancy)
    for i in range(len(paragraphs)):
        p1 = paragraphs[i]
        if p1["kata"] < 15 or len(p1["token"]) < 6:
            continue
        if p1["bagian"].lower() in SUMMARY_SECTIONS:
            continue
        for j in range(i + 1, len(paragraphs)):
            p2 = paragraphs[j]
            if p2["kata"] < 15 or len(p2["token"]) < 6:
                continue
            if p2["bagian"].lower() in SUMMARY_SECTIONS:
                continue
            shared = p1["token"] & p2["token"]
            if len(shared) < 5:
                continue
            union = p1["token"] | p2["token"]
            jaccard = len(shared) / len(union)
            overlap = len(shared) / min(len(p1["token"]), len(p2["token"]))
            if jaccard >= 0.30 or (overlap >= 0.45 and len(shared) >= 6):
                findings.append(
                    {
                        "pola": "Paragraf — Indikasi tumpang tindih",
                        "status": "periksa",
                        "paragraf": [p1["paragraf"], p2["paragraf"]],
                        "baris": [p1["baris"], p2["baris"]],
                        "kemiripan": {"jaccard": round(jaccard, 2), "irisan": round(overlap, 2)},
                        "kata_bersama": sorted(shared)[:10],
                        "saran": "Dua paragraf berbagi banyak kata kunci; periksa apakah isinya menjelaskan ulang gagasan yang sama (bukan sekadar merujuk singkat).",
                    }
                )

    return findings


ABBREVIATIONS = {
    "dr", "drs", "dra", "ir", "prof", "h", "hj", "kh", "st", "sdr", "sdri", "bpk", "yth", "no",
    "hlm", "dll", "dsb", "dst", "tsb", "mis", "kol", "jl", "tel", "a.n", "u.p", "s.d", "m.si", "s.t", "s.h", "s.e",
}
SENTENCE_END = re.compile(r"""[.!?]+["'”’)\]]*(?=\s+["'“‘(\[]?[A-Z0-9])""")


def split_sentences(text):
    """Split on . ! ? followed by a capital letter; skip common abbreviations and initials."""
    # ponytail: heuristic splitter, not a full Indonesian sentence tokenizer.
    sentences, start = [], 0
    for match in SENTENCE_END.finditer(text):
        word = text[start:match.start()].split()[-1:] or [""]
        token = word[0].lower().rstrip(".")
        if token in ABBREVIATIONS or (len(token) == 1 and token.isalpha()):
            continue
        sentences.append(text[start:match.end()].strip())
        start = match.end()
    tail = text[start:].strip()
    if tail:
        sentences.append(tail)
    return sentences


def paragraph_map(lines):
    """Group (line number, text) pairs into paragraphs; headings start a new section."""
    result, section, current = [], "", []
    math_env = ""

    def flush():
        if current:
            text = " ".join(part.strip() for _, part in current)
            sentences = split_sentences(text)
            result.append(
                {
                    "paragraf": len(result) + 1,
                    "baris": current[0][0],
                    "bagian": section,
                    "kalimat_pertama": sentences[0] if sentences else text,
                    "kalimat": len(sentences),
                    "kata": len(text.split()),
                }
            )
            current.clear()

    for number, line in lines:
        stripped = line.strip()
        if math_env:
            if "\\end{" + math_env + "}" in stripped:
                math_env = ""
            continue
        if not stripped:
            flush()
        elif match := MATH_ENV.search(stripped):
            flush()
            if "\\end{" + match[1] + "}" not in stripped[match.end():]:
                math_env = match[1]
        elif CHECK_HEADING.match(line):
            flush()
            section = stripped.lstrip("#").strip()
        elif heading := LATEX_HEADING.search(stripped):
            flush()
            section = heading[1].strip()
        elif LATEX_BLOCK_CMD.match(stripped):
            flush()
        else:
            current.append((number, line))
    flush()
    return result


def check(path):
    return check_lines(prose_lines(path))


DOI_PATTERN = re.compile(r"\b(?:https?://(?:dx\.)?doi\.org/|doi:\s*)?(10\.\d{4,9}/[^\s<>\"'\]\)}]+)", re.IGNORECASE)
DOI_VALID = re.compile(r"^10\.\d{4,9}/\S+$")
ARXIV_PATTERN = re.compile(r"\barXiv:\s*(\d{4}\.\d{4,5}(?:v\d+)?)\b", re.IGNORECASE)
YEAR_PATTERN = re.compile(r"\b((?:19|20)\d{2})[a-z]?\b")
REF_HEADING = re.compile(r"^(?:daftar pustaka|referensi|references|bibliography|pustaka)$", re.IGNORECASE)
USER_AGENT = "indonesia-eyd-writing-skill/4.1 (editorial reference verifier)"


def clean_doi(raw):
    if not raw:
        return ""
    val = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", raw.strip(), flags=re.IGNORECASE)
    return val.rstrip(".,;:")


def parse_bibtex(path):
    """Parse BibTeX entries into dicts with line numbers and normalized fields."""
    text = path.read_text(encoding="utf-8-sig")
    entries = []
    pos = 0
    entry_start = re.compile(r"@([a-zA-Z]+)\s*\{\s*([^,\s]+)\s*,")
    while match := entry_start.search(text, pos):
        kind = match.group(1).lower()
        key = match.group(2).strip()
        if kind in {"comment", "preamble", "string"}:
            pos = match.end()
            continue
        line_no = text.count("\n", 0, match.start()) + 1
        # Scan matching braces for this entry
        depth = 1
        cursor = match.end()
        while cursor < len(text) and depth > 0:
            ch = text[cursor]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            cursor += 1
        body = text[match.end():cursor - 1]
        pos = cursor

        fields = {}
        fpos = 0
        field_re = re.compile(r"([a-zA-Z][a-zA-Z0-9_-]*)\s*=\s*")
        while fmatch := field_re.search(body, fpos):
            fname = fmatch.group(1).lower()
            vstart = fmatch.end()
            while vstart < len(body) and body[vstart].isspace():
                vstart += 1
            if vstart >= len(body):
                break
            if body[vstart] == "{":
                fdepth = 1
                vend = vstart + 1
                while vend < len(body) and fdepth > 0:
                    if body[vend] == "{":
                        fdepth += 1
                    elif body[vend] == "}":
                        fdepth -= 1
                    vend += 1
                raw_val = body[vstart + 1:vend - 1]
                fpos = vend
            elif body[vstart] == '"':
                vend = vstart + 1
                while vend < len(body) and not (body[vend] == '"' and body[vend - 1] != "\\"):
                    vend += 1
                raw_val = body[vstart + 1:vend]
                fpos = vend + 1
            else:
                comma = body.find(",", vstart)
                vend = len(body) if comma == -1 else comma
                raw_val = body[vstart:vend]
                fpos = vend + 1
            cleaned = re.sub(r"\s+", " ", raw_val.replace("{", "").replace("}", "")).strip()
            fields[fname] = cleaned

        doi = clean_doi(fields.get("doi", ""))
        if not doi and (m := DOI_PATTERN.search(fields.get("url", ""))):
            doi = clean_doi(m.group(1))
        arxiv = fields.get("eprint", "")
        if arxiv and fields.get("archiveprefix", "").lower() != "arxiv" and not re.match(r"^\d{4}\.\d{4,5}", arxiv):
            arxiv = ""
        if not arxiv:
            for probe in (fields.get("url", ""), fields.get("journal", ""), fields.get("note", "")):
                if m := ARXIV_PATTERN.search(probe):
                    arxiv = m.group(1)
                    break
        entries.append(
            {
                "kunci": key,
                "jenis": kind,
                "baris": line_no,
                "penulis": fields.get("author", ""),
                "tahun": fields.get("year", ""),
                "judul": fields.get("title", ""),
                "doi": doi,
                "arxiv": arxiv,
                "url": fields.get("url", ""),
                "teks": f"{fields.get('author', '')} ({fields.get('year', '')}). {fields.get('title', '')}".strip(),
            }
        )
    return entries


def parse_markdown_references(lines):
    """Extract reference entries from a Daftar Pustaka / References section."""
    in_refs = False
    entries = []
    current = []

    def flush():
        if not current:
            return
        line_no = current[0][0]
        text = " ".join(part.strip() for _, part in current)
        text = re.sub(r"^\s*(?:[-*+]\s+|\[\d+\]\s+|\d+[.)]\s+)", "", text).strip()
        if not text:
            current.clear()
            return
        doi = ""
        if m := DOI_PATTERN.search(text):
            doi = clean_doi(m.group(1))
        arxiv = ""
        if m := ARXIV_PATTERN.search(text):
            arxiv = m.group(1)
        url = ""
        if m := URL.search(text):
            url = m.group(0).rstrip(".,;:!?")
        year = ""
        if m := YEAR_PATTERN.search(text):
            year = m.group(1)
        # Best-effort title extraction: quoted, italicized, or sentence after (year).
        title = ""
        if m := re.search(r'"([^"]{10,})"|“([^”]{10,})”', text):
            title = (m.group(1) or m.group(2)).strip().rstrip(".")
        elif m := re.search(r"\((?:19|20)\d{2}[a-z]?\)\.\s*([^.]{10,})\.", text):
            title = m.group(1).strip().strip("*")
        elif m := re.search(r"\*([^*]{10,})\*", text):
            title = m.group(1).strip().rstrip(".")
        author = text.split("(")[0].strip().rstrip(".,") if "(" in text[:120] else text.split(".")[0].strip()
        entries.append(
            {
                "kunci": f"ref-{len(entries) + 1}",
                "jenis": "pustaka",
                "baris": line_no,
                "penulis": author[:120],
                "tahun": year,
                "judul": title,
                "doi": doi,
                "arxiv": arxiv,
                "url": url,
                "teks": text,
            }
        )
        current.clear()

    for number, line in lines:
        stripped = line.strip()
        heading_match = CHECK_HEADING.match(line)
        latex_heading = LATEX_HEADING.search(stripped)
        if heading_match or latex_heading:
            flush()
            heading_text = (
                stripped.lstrip("#").strip() if heading_match else latex_heading.group(1).strip()
            )
            heading_clean = re.sub(r"^\d+(?:\.\d+)*\.?\s*", "", heading_text).strip()
            in_refs = bool(REF_HEADING.match(heading_clean))
            continue
        if not in_refs:
            continue
        if not stripped:
            flush()
        elif re.match(r"^\s*(?:[-*+]\s+|\[\d+\]\s+|\d+[.)]\s+)", line):
            flush()
            current.append((number, line))
        else:
            current.append((number, line))
    flush()
    return entries


def _norm_words(text):
    return set(re.findall(r"[a-z0-9]{3,}", (text or "").lower()))


def _http_json(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8", errors="replace"))


def _check_url_status(url, timeout=8):
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT}, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return {"dapat_diakses": 200 <= resp.status < 400, "status_http": resp.status, "url_akhir": resp.geturl()}
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in {403, 405, 501}:
                continue
            return {"dapat_diakses": False, "status_http": exc.code, "galat": str(exc.reason)}
        except Exception as exc:
            return {"dapat_diakses": False, "status_http": None, "galat": str(exc)}
    return {"dapat_diakses": False, "status_http": None, "galat": "Gagal memeriksa URL"}


def _verify_crossref_doi(entry):
    doi = entry["doi"]
    url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}"
    try:
        _, payload = _http_json(url)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {"status": "DOI tidak ditemukan (HTTP 404 — dugaan halusinasi)", "kode_http": 404}
        return {"status": f"Gagal menghubungi Crossref (HTTP {exc.code})", "kode_http": exc.code}
    except Exception as exc:
        return {"status": f"Gagal memeriksa daring ({exc})", "kode_http": None}

    msg = payload.get("message", {})
    official_title = (msg.get("title") or [""])[0]
    official_authors = [
        " ".join(p for p in (a.get("given", ""), a.get("family", "")) if p).strip()
        for a in (msg.get("author") or [])
    ]
    first_family = (msg.get("author") or [{}])[0].get("family", "")
    year_parts = (
        (msg.get("published-print") or {}).get("date-parts")
        or (msg.get("published-online") or {}).get("date-parts")
        or (msg.get("issued") or {}).get("date-parts")
        or [[None]]
    )
    official_year = str(year_parts[0][0]) if year_parts and year_parts[0] and year_parts[0][0] else ""

    mismatches = []
    ref_words = _norm_words(entry["judul"] or entry["teks"])
    off_words = _norm_words(official_title)
    overlap = (len(ref_words & off_words) / len(off_words)) if off_words else 1.0
    if off_words and overlap < 0.55:
        mismatches.append(f"judul berbeda (kecocokan kata {round(overlap * 100)}%)")
    if entry["tahun"] and official_year and entry["tahun"] != official_year:
        mismatches.append(f"tahun di naskah {entry['tahun']}, di Crossref {official_year}")
    if first_family and first_family.lower() not in (entry["penulis"] + " " + entry["teks"]).lower():
        mismatches.append(f"nama belakang penulis pertama Crossref '{first_family}' tidak muncul di naskah")

    return {
        "status": (
            "Salah tulis metadata (DOI aktif, tetapi tidak cocok)"
            if mismatches
            else "Terverifikasi (DOI aktif & metadata cocok)"
        ),
        "ketidakcocokan": mismatches,
        "metadata_resmi": {
            "judul": official_title,
            "penulis_pertama": official_authors[0] if official_authors else "",
            "tahun": official_year,
            "url_doi": f"https://doi.org/{doi}",
        },
    }


def _search_crossref_no_doi(entry):
    query = " ".join(part for part in (entry["judul"], entry["penulis"], entry["tahun"]) if part).strip() or entry["teks"]
    url = f"https://api.crossref.org/works?query.bibliographic={urllib.parse.quote(query[:300])}&rows=1"
    try:
        _, payload = _http_json(url)
    except Exception as exc:
        return {"status": f"Gagal mencari di Crossref ({exc})"}
    items = (payload.get("message") or {}).get("items") or []
    if not items:
        return {"status": "Tidak ditemukan di Crossref — periksa dugaan halusinasi"}
    top = items[0]
    off_title = (top.get("title") or [""])[0]
    ref_words = _norm_words(entry["judul"] or entry["teks"])
    off_words = _norm_words(off_title)
    overlap = (len(ref_words & off_words) / len(off_words)) if off_words else 0.0
    year_parts = (top.get("issued") or {}).get("date-parts") or [[None]]
    off_year = str(year_parts[0][0]) if year_parts and year_parts[0] and year_parts[0][0] else ""
    if overlap >= 0.60:
        return {
            "status": "Kandidat DOI ditemukan di Crossref — verifikasi lalu lengkapi DOI",
            "kandidat_resmi": {
                "doi": top.get("DOI", ""),
                "judul": off_title,
                "tahun": off_year,
                "kecocokan_judul": round(overlap, 2),
            },
        }
    return {
        "status": "Tidak ada kecocokan kuat di Crossref — periksa dugaan halusinasi atau buku non-DOI",
        "kandidat_terdekat": {"doi": top.get("DOI", ""), "judul": off_title, "kecocokan_judul": round(overlap, 2)},
    }


def audit_references(doc_path, bib_path=None, online=False):
    """Audit citations and bibliography entries for completeness, consistency, DOI validity, and optional online verification."""
    inv = inspect(doc_path)
    cited_keys = sorted({item["teks"] for item in inv["sitasi"]})
    entries = parse_bibtex(bib_path) if bib_path else parse_markdown_references(prose_lines(doc_path))

    issues = []
    if bib_path:
        bib_keys = {e["kunci"] for e in entries}
        for key in cited_keys:
            if key not in bib_keys:
                issues.append(
                    {
                        "kategori": "Referensi — Sitasi yatim",
                        "kunci": key,
                        "saran": f"Kunci sitasi '{key}' dikutip di naskah, tetapi tidak ditemukan pada berkas BibTeX.",
                    }
                )
        cited_set = set(cited_keys)
        for entry in entries:
            if entry["kunci"] not in cited_set:
                issues.append(
                    {
                        "kategori": "Referensi — Entri tidak dikutip",
                        "kunci": entry["kunci"],
                        "baris": entry["baris"],
                        "saran": f"Entri '{entry['kunci']}' ada di BibTeX, tetapi tidak pernah dikutip di naskah.",
                    }
                )

    audited = []
    for entry in entries:
        item = {
            "kunci": entry["kunci"],
            "baris": entry["baris"],
            "penulis": entry["penulis"],
            "tahun": entry["tahun"],
            "judul": entry["judul"],
            "doi": entry["doi"],
            "arxiv": entry["arxiv"],
            "url": entry["url"],
            "temuan_lokal": [],
        }
        if entry["doi"]:
            if not DOI_VALID.match(entry["doi"]):
                item["temuan_lokal"].append("Format DOI tidak valid")
        elif not entry["arxiv"] and not entry["url"]:
            item["temuan_lokal"].append("Tidak mencantumkan DOI, ID arXiv, atau tautan akses")

        if online:
            if entry["doi"] and DOI_VALID.match(entry["doi"]):
                item["verifikasi_daring"] = _verify_crossref_doi(entry)
            elif entry["url"]:
                item["verifikasi_daring"] = {
                    "cek_url": _check_url_status(entry["url"]),
                    "cari_crossref": _search_crossref_no_doi(entry),
                }
            else:
                item["verifikasi_daring"] = _search_crossref_no_doi(entry)
        else:
            item["verifikasi_daring"] = {"status": "Belum diperiksa daring (jalankan dengan --online)"}
        audited.append(item)

    return {
        "berkas": str(doc_path),
        "bib": str(bib_path) if bib_path else None,
        "mode_daring": online,
        "ringkasan": {
            "jumlah_sitasi_unik": len(cited_keys),
            "jumlah_referensi": len(entries),
            "tanpa_doi_atau_tautan": sum(1 for a in audited if "Tidak mencantumkan DOI, ID arXiv, atau tautan akses" in a["temuan_lokal"]),
            "masalah_silang": len(issues),
        },
        "masalah_silang": issues,
        "referensi": audited,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    inventory = commands.add_parser("inspect", help="Temukan judul, angka, sitasi, tautan, dan penanda.")
    inventory.add_argument("file", type=Path)
    difference = commands.add_parser("compare", help="Bandingkan inventaris dua versi naskah.")
    difference.add_argument("before", type=Path)
    difference.add_argument("after", type=Path)
    checker = commands.add_parser("check", help="Temukan kandidat pola bahasa dan tanda baca.")
    checker.add_argument("file", type=Path)
    mapper = commands.add_parser("peta", help="Tampilkan kalimat pertama tiap paragraf untuk mengecek ide pokok dan tumpang tindih.")
    mapper.add_argument("file", type=Path)
    redund = commands.add_parser("redundansi", help="Deteksi kandidat tumpang tindih antarparagraf, pembuka berulang, dan pola kalimat berulang.")
    redund.add_argument("file", type=Path)
    refs = commands.add_parser("referensi", help="Audit daftar pustaka/BibTeX: sitasi yatim, keberadaan DOI/tautan, serta verifikasi daring Crossref & akses URL.")
    refs.add_argument("file", type=Path)
    refs.add_argument("--bib", type=Path, default=None, help="Berkas BibTeX (.bib) pendamping untuk naskah LaTeX.")
    refs.add_argument("--online", action="store_true", help="Verifikasi DOI, kecocokan metadata (judul/penulis/tahun), dan keteraksesan URL secara daring.")
    args = parser.parse_args()
    try:
        if args.command == "inspect":
            result = {"berkas": str(args.file), "inventaris": inspect(args.file)}
        elif args.command == "compare":
            result = {
                "sebelum": str(args.before),
                "sesudah": str(args.after),
                "perubahan": compare(inspect(args.before), inspect(args.after)),
            }
        elif args.command == "peta":
            result = {"berkas": str(args.file), "paragraf": paragraph_map(prose_lines(args.file))}
        elif args.command == "redundansi":
            items = check_redundancy(prose_lines(args.file))
            result = {"berkas": str(args.file), "ringkasan": {"temuan": len(items)}, "temuan": items}
        elif args.command == "referensi":
            result = audit_references(args.file, bib_path=args.bib, online=args.online)
        else:
            findings = check(args.file)
            counts = Counter(item["pola"] for item in findings)
            result = {
                "berkas": str(args.file),
                "ringkasan": {"temuan": len(findings), "per_pola": dict(sorted(counts.items()))},
                "temuan": findings,
            }
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
