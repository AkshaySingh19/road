# Patch Manifest — Stage 3' minor-defect fixes (targeted patches)

- Base file: `paper/revised/draft_v2.md`
- SHA-256 before: `FD85FE1C025A87488C3A859119971C1E5CCC5FF19BAC385B699AE6D20530BECE`
- SHA-256 after:  `E3BBD3EF13E4B38A3E22D91961A1B8CE017A20DE345C004A5F3D83755CABA5D1`
- Scope: exactly the three defects reported by Stage 3'. No other draft text was edited. Derived outputs (`draft_v2.tex`, `draft_v2.html`, `draft_v2.pdf`) were regenerated from the patched Markdown.

| # | Section / location | Old text | New text |
|---|---|---|---|
| 1 | §4.3, Table B, row "Observation (local only)" | `| Observation (local only) \| 16-dim, no neighbour slots or downstream occupancy \| IDQN, ablation A1 \|` | `| Observation (local only) \| 19-dim, no neighbour slots or downstream occupancy \| IDQN, ablation A1 \|` |
| 2 | §4.3, Table B, row "Penalty" (composite) | `| Penalty \| composite (Eq. 4) \| proposed, ablations A1--A3, A5 \|` | `| Penalty \| composite (queue, stops, fairness, spillback) \| proposed, ablations A1--A3, A5 \|` |
| 3 | §5.3, paragraph after Table C | `Effect sizes and intervals are derived statistics computed from the per-seed means and standard deviations in \`results/summary.md\`; they are unstable at $n=3$ (the large $d$ values reflect the very small within-group SD of 1.09 s for the medium proposed group) and must not be read as population effect estimates.` | `Effect sizes and intervals are derived statistics computed from the per-seed means and standard deviations in \`results/summary.md\`; those summary SDs use the population convention (ddof = 0), whereas the Welch $p$-values are computed from the same seeds with the sample convention (ddof = 1), so the intervals are slightly narrower than a sample-SD recomputation (for example, medium versus actuated: $[12.00, 25.87]$ versus $[10.42, 27.44]$). They are unstable at $n=3$ (the large $d$ values reflect the very small within-group SD of 1.09 s for the medium proposed group) and must not be read as population effect estimates.` |

## R10 limitation wording (unchanged, verified)

- `* **Two or more training seeds for every ablation (R10).** Ablations use one training seed; their uncertainty is not replicated.*`
- `* **Completion/censoring counts and censoring-robust waiting time (R10).** Generated, arrived and unresolved vehicle counts were not recorded; no sensitivity check was run.*`

These state plainly what was not run; no partial results are implied. No new experiments were performed.
