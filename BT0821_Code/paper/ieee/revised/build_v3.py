"""Convert the revised markdown source into IEEE-style markdown for pandoc."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_ieee as b  # noqa: E402

SRC = HERE / "paper_v3_source.md"
BIB = HERE / "paper_v3.bib"
OUT = HERE / "paper_v3_ieee.md"
REF = HERE / "reference_doc.docx"

entries = b.parse_bib(BIB)
md, order = b.transform_markdown(SRC.read_text(encoding="utf-8"), entries)
OUT.write_text(md, encoding="utf-8")
b.REF_DOC = REF
b.build_reference_doc()
print(f"references in citation order ({len(order)}): {', '.join(order)}")
print(f"wrote {OUT}")
print(f"wrote {REF}")
