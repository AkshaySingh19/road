"""Build an IEEE-styled (Times New Roman 16/14/12) version of the final paper.

Inputs : ../final/paper.md  and  ../final/paper.bib
Outputs: paper_ieee.md (intermediate), build/reference_doc.docx (style template),
         paper_ieee.docx, and (via Word COM) paper_ieee.pdf.
"""
from __future__ import annotations

import os
import re
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

HERE = Path(__file__).resolve().parent
FINAL = HERE.parent / "final"
SRC_MD = FINAL / "paper.md"
SRC_BIB = FINAL / "paper.bib"
OUT_MD = HERE / "paper_ieee.md"
REF_DOC = HERE / "reference_doc.docx"
OUT_DOCX = HERE / "paper_ieee.docx"
OUT_PDF = HERE / "paper_ieee.pdf"

ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII", 8: "VIII", 9: "IX", 10: "X"}


# ---------------------------------------------------------------- bib parsing
def balanced_braces(text: str, start: int) -> tuple[str, int]:
    """Return content of {...} beginning at `start` and index after closing brace."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[start + 1 : i], i + 1
    raise ValueError("unbalanced braces in bib entry")


def parse_bib(path: Path) -> dict[str, dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?m)^\s*%.*$", "", text)  # strip comments
    entries: dict[str, dict[str, str]] = {}
    for m in re.finditer(r"@(\w+)\s*\{", text):
        typ = m.group(1).lower()
        key_start = m.end()
        key_end = text.find(",", key_start)
        key = text[key_start:key_end].strip()
        pos = key_end + 1
        fields: dict[str, str] = {}
        while pos < len(text):
            fm = re.search(r"(\w+)\s*=\s*\{", text[pos:])
            if not fm:
                break
            field = fm.group(1).lower()
            content, end = balanced_braces(text, pos + fm.end() - 1)
            fields[field] = content.strip()
            pos = end
            comma = text.find(",", pos)
            if comma == -1 or text[pos:comma].strip():
                break
            pos = comma + 1
        entries[key] = {"type": typ, **fields}
    return entries


ACCENTS = {
    ("`", "a"): "à", ("`", "e"): "è", ("`", "i"): "ì", ("`", "o"): "ò", ("`", "u"): "ù", ("`", "n"): "ñ",
    ("'", "a"): "á", ("'", "e"): "é", ("'", "i"): "í", ("'", "o"): "ó", ("'", "u"): "ú", ("'", "c"): "ć",
    ("'", "n"): "ń", ("'", "s"): "ś", ("'", "z"): "ź",
    ('"', "a"): "ä", ('"', "e"): "ë", ('"', "i"): "ï", ('"', "o"): "ö", ('"', "u"): "ü",
    ("^", "a"): "â", ("^", "e"): "ê", ("^", "o"): "ô", ("~", "n"): "ñ", ("~", "a"): "ã",
}


def clean(value: str) -> str:
    """Turn BibTeX field text into markdown-safe plain text."""
    value = value.replace("{\\H{o}}", "ő").replace("{\\H{u}}", "ű")
    value = value.replace("{\\ss}", "ß").replace("{\\L}", "Ł").replace("{\\l}", "ł")

    def accent_sub(m: re.Match) -> str:
        return ACCENTS.get((m.group(1), m.group(2)), m.group(2))

    value = re.sub(r"\{\\([\w'\"`\^~])\{?([A-Za-z])\}?\}", accent_sub, value)
    value = re.sub(r"\\url\{([^}]*)\}", r"\1", value)  # unwrap \url{...}
    value = re.sub(r"\\([A-Za-z])", r"\1", value)  # drop remaining latex commands
    value = value.replace("{", "").replace("}", "")
    value = re.sub(r"(?<!\\)_", r"\\_", value)  # protect unescaped underscores
    return value.strip()


def fmt_author(raw: str) -> str:
    raw = clean(raw)
    if raw.lower() in ("others", "et al"):
        return "et al."
    if "," in raw:
        last, first = raw.split(",", 1)
        initials = " ".join(w[0].upper() + "." for w in first.split() if w)
        return (initials + " " + last).strip()
    parts = raw.split()
    if len(parts) == 1:
        return raw
    initials = " ".join(w[0].upper() + "." for w in parts[:-1] if w)
    return initials + " " + parts[-1]


def fmt_authors(raw: str) -> str:
    authors = [fmt_author(a) for a in re.split(r"\s+and\s+", raw)]
    if len(authors) == 1:
        return authors[0]
    if authors[-1] == "et al.":
        return ", ".join(authors[:-1]) + ", et al."
    if len(authors) == 2:
        return authors[0] + " and " + authors[1]
    return ", ".join(authors[:-1]) + ", and " + authors[-1]


def format_ref(key: str, e: dict[str, str]) -> str:
    authors = fmt_authors(e.get("author", ""))
    title = clean(e.get("title", ""))
    typ = e["type"]
    if typ == "article":
        journal = clean(e.get("journal", ""))
        s = f'{authors}, "{title}," *{journal}*'
        if e.get("volume"):
            s += f", vol. {clean(e['volume'])}"
        if e.get("number"):
            s += f", no. {clean(e['number'])}"
        if e.get("pages"):
            s += f", pp. {clean(e['pages'])}"
        if e.get("year"):
            s += f", {clean(e['year'])}"
    elif typ == "inproceedings":
        book = clean(e.get("booktitle", ""))
        s = f'{authors}, "{title}," in *{book}*'
        if e.get("pages"):
            s += f", pp. {clean(e['pages'])}"
        if e.get("year"):
            s += f", {clean(e['year'])}"
    elif typ == "techreport":
        inst = clean(e.get("institution", ""))
        s = f'{authors}, "{title}," {inst}'
        if e.get("number"):
            s += f", no. {clean(e['number'])}"
        if e.get("year"):
            s += f", {clean(e['year'])}"
    else:  # misc
        s = f'{authors}, "{title}"'
        if e.get("howpublished"):
            s += f", {clean(e['howpublished'])}"
        if e.get("note"):
            s += f", {clean(e['note'])}"
        if e.get("year"):
            s += f", {clean(e['year'])}"
    return s + "."


# ------------------------------------------------------------- md transform
def transform_markdown(text: str, entries: dict[str, dict[str, str]]) -> tuple[str, list[str]]:
    lines = text.splitlines()

    # drop YAML fields that only matter for the old pandoc/citeproc pipeline
    lines = [
        ln for ln in lines
        if not re.match(r"^(bibliography|link-citations|geometry|fontsize):", ln)
        and not ln.strip().startswith("<!--")
    ]

    # drop internal pipeline metadata at the end
    for i, ln in enumerate(lines):
        if ln.strip() == "### Draft Metadata":
            start = max(0, i - 2)
            lines = lines[:start]
            break

    # split off the References section (rebuilt below)
    ref_idx = next((i for i, ln in enumerate(lines) if ln.strip() == "# References"), None)
    if ref_idx is None:
        raise ValueError("no References heading found")
    body = lines[:ref_idx]

    # number citations on first appearance
    order: list[str] = []

    def replace_citations(m: re.Match) -> str:
        raw = m.group(1)
        keys = re.findall(r"@([\w-]+)", raw)
        nums: list[str] = []
        for k in keys:
            if k not in entries:
                raise ValueError(f"unknown citation key: {k}")
            if k not in order:
                order.append(k)
            nums.append(str(order.index(k) + 1))
        return "[" + ", ".join(nums) + "]"

    body = [re.sub(r"\[([^\]\n]*@[^\]\n]+)\]", replace_citations, ln) for ln in body]

    # IEEE section / subsection headings
    out: list[str] = []
    section_no = 0
    subsection_no = 0
    for ln in body:
        m1 = re.match(r"^#\s+(\d+)\.\s*(.*)$", ln)
        if m1:
            section_no = int(m1.group(1))
            subsection_no = 0
            out.append(f"# {ROMAN.get(section_no, str(section_no))}. {m1.group(2).upper()}")
            continue
        m2 = re.match(r"^##\s+(\d+)\.(\d+)\s+(.*)$", ln)
        if m2:
            subsection_no += 1
            letter = chr(64 + subsection_no)
            out.append(f"## {letter}. {m2.group(3)}")
            continue
        mt = re.match(r"^###\s+(Table\s+[A-F])\s+—\s*(.*)$", ln)
        if mt:
            out.append(f"**{mt.group(1).upper()} — {mt.group(2).strip()}**")
            continue
        if ln.strip() == "### Acknowledged Limitations and pending work":
            out.append("## A. Acknowledged limitations and pending work")
            continue
        out.append(ln)

    # rebuild references in IEEE numeric style
    refs = ["# REFERENCES", ""]
    for i, key in enumerate(order, 1):
        refs.append(f"[{i}] {format_ref(key, entries[key])}")
        refs.append("")
    return "\n".join(out + refs).rstrip() + "\n", order


# --------------------------------------------------- reference doc / styles
def build_reference_doc() -> None:
    doc = Document()

    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Inches(1)
    sec.left_margin = sec.right_margin = Inches(1)

    def font(style, size: float, bold=False, italic=False, name="Times New Roman",
             align=None, before=0, after=0, spacing=1.15):
        st = doc.styles[style] if style in [s.name for s in doc.styles] else doc.styles.add_style(style, WD_STYLE_TYPE.PARAGRAPH)
        st.font.name = name
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.italic = italic
        rpr = st.element.get_or_add_rPr()
        rfonts = rpr.get_or_add_rFonts()
        for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
            rfonts.set(qn("w:" + attr), name)
        pf = st.paragraph_format
        if align is not None:
            pf.alignment = align
        pf.space_before = Pt(before)
        pf.space_after = Pt(after)
        pf.line_spacing = spacing
        return st

    font("Normal", 12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=6)
    font("Body Text", 12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=6)
    font("First Paragraph", 12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=6)
    font("Compact", 12, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=3)
    font("Title", 16, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=10, spacing=1.0)
    font("Subtitle", 14, align=WD_ALIGN_PARAGRAPH.CENTER, after=8)
    font("Author", 12, align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
    font("Date", 12, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    font("Heading 1", 14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, before=12, after=6, spacing=1.0)
    font("Heading 2", 12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, before=10, after=4, spacing=1.0)
    font("Heading 3", 12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, before=8, after=3, spacing=1.0)
    font("Caption", 11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
    font("Table Caption", 11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
    font("Figure Caption", 11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
    font("Image Caption", 11, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
    font("Quote", 12, italic=True, after=6)
    font("Verbatim", 10, name="Courier New", after=6, spacing=1.0)
    font("Source Code", 10, name="Courier New", after=6, spacing=1.0)

    # document defaults -> Times New Roman everywhere
    styles_el = doc.styles.element
    doc_defaults = styles_el.find(qn("w:docDefaults"))
    if doc_defaults is None:
        doc_defaults = styles_el.makeelement(qn("w:docDefaults"), {})
        styles_el.insert(0, doc_defaults)
    rpr = doc_defaults.find(qn("w:rPrDefault"))
    if rpr is None:
        rpr = doc_defaults.makeelement(qn("w:rPrDefault"), {})
        doc_defaults.insert(0, rpr)
    rpr = rpr.find(qn("w:rPr"))
    if rpr is None:
        rpr = doc_defaults.makeelement(qn("w:rPr"), {})
        doc_defaults.find(qn("w:rPrDefault")).append(rpr)
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.insert(0, rfonts)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn("w:" + attr), "Times New Roman")
    sz = rpr.find(qn("w:sz"))
    if sz is None:
        sz = rpr.makeelement(qn("w:sz"), {})
        rpr.append(sz)
    sz.set(qn("w:val"), "24")  # half-points -> 12 pt

    doc.save(REF_DOC)


def main() -> None:
    entries = parse_bib(SRC_BIB)
    md, order = transform_markdown(SRC_MD.read_text(encoding="utf-8"), entries)
    OUT_MD.write_text(md, encoding="utf-8")
    build_reference_doc()
    print(f"citation keys in order ({len(order)}): {', '.join(order)}")
    print(f"wrote {OUT_MD}")
    print(f"wrote {REF_DOC}")


if __name__ == "__main__":
    main()
