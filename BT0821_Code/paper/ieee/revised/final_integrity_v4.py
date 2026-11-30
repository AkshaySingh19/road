"""Stage 4.5 final integrity checks for the v4 manuscript (read-only)."""
from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

import pandas as pd
from docx import Document
from scipy import stats

ROOT = Path(__file__).resolve().parents[3]
V4 = ROOT / "paper/ieee/revised/paper_v4_ieee.md"
DOCX = ROOT / "paper/ieee/revised/paper_v4.docx"
PDF = ROOT / "paper/ieee/revised/paper_v4.pdf"
BIB = ROOT / "paper/ieee/revised/paper_v3.bib"
md = V4.read_text(encoding="utf-8")
bib = BIB.read_text(encoding="utf-8")
means = pd.read_csv(ROOT / "results/tables/means.csv")
eval_ = pd.read_csv(ROOT / "results/eval.csv")
w = pd.read_csv(ROOT / "results/tables/welch_tests.csv")
coord = pd.read_csv(ROOT / "results_pair/coordination.csv")

fails = []


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"{'PASS' if ok else 'FAIL'} | {name}" + (f" | {detail}" if detail else ""))
    if not ok:
        fails.append(name)


print("=== CHECK 1: NUMBERS / TABLES / FIGURES ===")
# Table 1: every published cell against means.csv
t1 = {"proposed": [31.83, 46.78, 79.16, 61.57], "webster": [31.30, 47.50, 78.76, 75.09],
      "actuated": [37.08, 65.72, 105.44, 94.39], "max_pressure": [28.62, 47.99, 77.03, 71.13],
      "idqn": [35.76, 55.81, 76.88, 67.62]}
bad = []
for model, vals in t1.items():
    got = [means[(means.scenario == s) & (means.model == m)].avg_wait_s.iloc[0]
           for s, m in zip(["low", "medium", "high", "surge"], [model] * 4)]
    if any(abs(a - b) > 0.02 for a, b in zip(got, vals)):
        bad.append(model)
check("Table 1 (20 cells)", not bad, f"mismatches: {bad}")

# Table C: all 12 rows recomputed
rows = re.findall(r"^\| (Medium|Surge|High) \| ([A-Za-z ]+) \| (-?[\d.]+) \| \[(-?[\d.]+), (-?[\d.]+)\] \| (-?[\d.]+) \| (-?[\d.]+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+|—) \| ([\d.]+) \| \[(-?[\d.]+), (-?[\d.]+)\] \|", md, re.M)
check("Table C row count = 12", len(rows) == 12, f"found {len(rows)}")
comp_map = {"Actuated": "actuated", "Webster": "webster", "IDQN": "idqn", "Max Pressure": "max_pressure"}
bad_c = []
for r in rows:
    scen, comp_s, red, lo, hi, d, g, df, p, a8, a16, l1, l2 = r
    comp = comp_map[comp_s]
    scen_l = scen.lower()
    a = eval_[(eval_.model == "proposed") & (eval_.scenario == scen_l)].avg_wait_s.values
    b = eval_[(eval_.model == comp) & (eval_.scenario == scen_l)].avg_wait_s.values
    pv = w[(w.scenario == scen_l) & (w.comparator == comp)].p_value.iloc[0]
    diff = b.mean() - a.mean()
    if abs(diff - float(red)) > 0.02 or abs(pv - float(p)) > 0.0002:
        bad_c.append(f"{scen}/{comp}")
    if a16 != "—" and abs(min(pv * 16, 1) - float(a16)) > 0.001:
        bad_c.append(f"{scen}/{comp} adj16")
check("Table C reductions and p-values", not bad_c, f"mismatches: {bad_c}")
check("16-family minimum 0.0126 present", "0.0126" in md and "| High | Actuated | 26.29 |" in md)

# Table F
for _, r in coord.iterrows():
    vals = [f"{r.avg_wait_s:.2f}", str(int(r.throughput)), f"{r.spillback_frac:.2f}", f"{r.offset_error_s:.2f}"]
    for v in vals:
        if v not in md:
            fails.append(f"Table F value missing {v}")
check("Table F values vs coordination.csv", not [f for f in fails if f.startswith("Table F")])

# Figures exist
for fp in ["results/figures/ablations.png", "results_pair/phase_timeline.png"]:
    check(f"figure {fp}", (ROOT / fp).exists())

print("\n=== CHECK 2: CITATIONS ===")
entries = re.findall(r"^@(\w+)\{([^,]+),", bib, re.M)
check("bib entries = 17", len(entries) == 17, f"found {len(entries)}")
refs = re.findall(r"^\[(\d+)\] ", md, re.M)
check("numeric refs sequential 1..17", refs == [str(i) for i in range(1, 18)], f"found {len(refs)}")
check("no unresolved @keys", re.search(r"@[A-Za-z]", md) is None)
for key in ["colight2019", "fang2024fairness"]:
    check(f"new key {key}", key in bib)

print("\n=== CHECK 3: CLAIM BOUNDS ===")
present = ["not a new learning algorithm", "does not support a claim of uniform superiority",
           "no causal coordination mechanism is established", "cannot be excluded",
           "lane-balance regulariser", "not a verified queue-count implementation",
           "a completion-rate explanation of the medium and surge delay gaps"]
for s in present:
    check(f"bound present: {s[:45]}", s in md)
absent = ["reaches conventional significance", "no corrected primary comparison is significant",
          "16-dim", "Eq. 4", "Algorithm is identical", "for scale checks"]
for s in absent:
    check(f"phrase absent: {s}", s not in md)

print("\n=== CHECK 4: OUTPUT CONSISTENCY ===")
d = Document(DOCX)
txt = "\n".join(p.text for p in d.paragraphs) + "\n" + "\n".join(c.text for t in d.tables for r in t.rows for c in r.cells)
check("docx styles 16/14/12 TNR", (d.styles["Title"].font.size.pt == 16 and
      d.styles["Heading 1"].font.size.pt == 14 and d.styles["Normal"].font.size.pt == 12 and
      d.styles["Normal"].font.name == "Times New Roman"))
check("docx 17 references", sum(1 for p in d.paragraphs if re.match(r"^\[\d+\] ", p.text)) == 17)
check("docx has 4 high rows in Table C", sum(1 for t in d.tables for r in t.rows if r.cells[0].text.strip() == "High") == 4)
pdf = PDF.read_bytes()
pdf_text = pdf.decode("latin-1").replace("\x00", "")
check("PDF generated by Word", "/Producer" in pdf_text and "Microsoft" in pdf_text)
for p in [V4, DOCX, PDF, BIB]:
    print("HASH", hashlib.sha256(p.read_bytes()).hexdigest()[:16], p.name)

print("\nOVERALL:", "PASS" if not fails else f"FAIL ({len(fails)}): {fails}")
