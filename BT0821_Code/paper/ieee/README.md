# IEEE-style version of the final paper

Generated from `../final/paper.md` and `../final/paper.bib`. The scientific content,
numbers, tables and limitations are **unchanged**; only formatting and citation style differ.

## Formatting applied

| Element | Format |
|---|---|
| Font | Times New Roman throughout (code blocks: Courier New 10 pt) |
| Title | 16 pt, bold, centred |
| Section headings | 14 pt, bold, centred, IEEE Roman numerals (`I. INTRODUCTION`, …, `VIII. CONCLUSION`) |
| Subsection headings | 12 pt, bold, left-aligned, IEEE letters (`A.`, `B.`, …) |
| Body text | 12 pt, justified, 1.15 line spacing |
| Table/figure captions | 11 pt, italic, centred |
| Page layout | A4/Letter, 1 inch margins, single column |

## IEEE conventions applied

- In-text citations converted from pandoc `@key` form to numeric `[n]`, numbered by order
  of first appearance (15 references, all keys resolved).
- Numbered `REFERENCES` section at the end, formatted in IEEE style (author initials,
  italic venue names, `vol.`, `no.`, `pp.`, year).
- Section headings use IEEE Roman numerals and subsection letters.
- Internal pipeline metadata (draft metadata table, generator notes, HTML comments) removed
  from the submission copy.

**Note:** "IEEE format" is interpreted here as IEEE-style structure and numeric referencing
with the requested Times New Roman 16/14/12 size rule (single column). A two-column
`IEEEtran`-layout variant can be produced on request.

## Files

- `paper_ieee.md` — intermediate markdown with numeric citations and rebuilt references
- `reference_doc.docx` — Word style template defining the 16/14/12 rule
- `paper_ieee.docx` — editable IEEE-styled paper
- `paper_ieee.pdf` — submission PDF (19 pages, exported from Word)
- `build_ieee.py` — reproducible build script

## Round-2 revision (v3)

After the Round-1 reviewer panel returned **Major Revision**, a revised manuscript was produced in `revised/`:

- `paper_v3_source.md` — revised source with all claim-calibration, inference, comparator, sensing and stakeholder repairs
- `paper_v3.bib` — 17 entries (two verified additions: CoLight, fairness-aware MARL)
- `paper_v3_ieee.md` / `paper_v3.docx` / `paper_v3.pdf` — IEEE-styled revision (21 pages)
- `response_to_reviewers.md` — point-by-point response; items needing new simulation runs are marked pending
- `reanalyze.py` — recomputes the 16-comparison family, Welch df, leave-one-seed-out p-values, ddof=1 CIs and Hedges' g from the released CSVs

A Stage 3′ re-review verified 8/10 must-fix items as fully addressed and found four residuals; these were patched into `paper_v4_source.md` and delivered as `paper_v4.docx` / `paper_v4.pdf` (22 pages). The verification package is in `review/re_review/`.

The review package is in `review/`: five reports, `editorial_decision.md` and `author_letter.md`.

## Rebuild

```powershell
cd D:\harshitaCapstone\BT0821_Code\paper\ieee
python build_ieee.py
pandoc paper_ieee.md --from=markdown+raw_tex --to=docx --reference-doc=reference_doc.docx --wrap=none --output=paper_ieee.docx
# then open/export paper_ieee.docx to PDF in Word (ExportAsFixedFormat, format 17)
```
