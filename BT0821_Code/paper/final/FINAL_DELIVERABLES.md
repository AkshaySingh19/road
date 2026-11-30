# Final Paper Package — Stage 5 FINALIZE

Final manuscript: *Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control* (Avi, Harshita Singh).

## Files

| File | Purpose | SHA-256 (first 16 hex) |
|---|---|---|
| `paper.md` | Authoritative Markdown source (patched final, hash matches `E3BBD3EF…`) | `e3bbd3ef13e4b38a` |
| `paper.bib` | 15-entry bibliography (13 originals + PressLight and Li et al.) | `2744884d0e982e0b` |
| `paper.tex` | LaTeX source generated from `paper.md` with citeproc | `7ea17877325a43f1` |
| `paper.html` | Self-contained HTML rendering | `bc3cb019bfc5d0c3` |
| `paper.pdf` | Final PDF for reading/submission | `4e1e1dadac791d6d` |
| `paper.docx` | Word version generated with Pandoc | `44bdc617aea60b58` |

## Format decisions
- Citation style: current pandoc/BibTeX style retained (no journal target was declared).
- Output formats: Markdown, BibTeX, LaTeX, HTML, PDF and DOCX all produced.
- `paper.md` is the source of truth; regenerate other formats from it if the text changes.

## Verification status
- Stage 4.5 FINAL INTEGRITY: **GO** — 4/4 checks PASS, zero blocking failure modes, zero issues (`paper/pipeline/integrity_final.md`).
- All three Stage 3' defect fixes are present in `.md`, `.tex`, `.html`, `.pdf` and `.docx`: 19-dim local observation, no dangling "Eq. 4", and the explicit ddof=0/ddof=1 convention note for Table C.
- Every reported number reconciles with `results/` or `results_pair/`; all 15 citation keys resolve in `paper.bib`.

## Disclosed limitations retained in the paper
- Results from a scaled 2x2 protocol with three evaluation seeds; no claim of uniform superiority.
- None of the eight pre-specified comparisons survives Bonferroni correction.
- Objective and metrics cover motor-vehicle delay only.
- R10 gaps: at least two training seeds per ablation and completion/censoring counts were **not run**; no partial results are implied.
- Contributions framed as a lightweight MA2C-style integration, not a new learning algorithm.
