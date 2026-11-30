# Final Deliverables — IEEE v4 package

Final manuscript: *Neighbour-Aware Multi-Agent Double DQN with a Composite Reward for Coordinated Traffic Signal Control* (Avi, Harshita Singh). Generated from the Round-1 review, the v3 revision, the Stage 3 prime verification and the v4 residual fixes.

## Files

| File | Purpose | SHA-256 |
|---|---|---|
| \paper_v4_source.md\ | Authoritative v4 source with @key citations | \341e7d8717247c9c43ab01983b576b34600f83fffaad59d8f0611a2b07a2f3f5\ |
| \paper_v3.bib\ | 17-entry bibliography (15 originals + CoLight + fairness-aware MARL) | \7aa6998e73c60daeeeae147af3b30536fc4f2efa1b5956d51aa61c78db0c3bb6\ |
| \paper_v4_ieee.md\ | IEEE-styled markdown with numeric citations and rebuilt references | \794bc49b636a23ab6d14a177376d1a8d8c8764a9a68b63e9b6318e23e2675121\ |
| \paper_v4.docx\ | Editable Word version (Times New Roman 16/14/12) | \56f1fb55f947e2f1a9cc92ece5ceaad455bc6845ad23b03637f29a4c82c25d62\ |
| \paper_v4.pdf\ | Submission PDF (22 pages, exported from Word) | \93f27b2c1519c4ea163df87ce14d37a85ac11390fbc6c32e56112041c353dcfd\ |
| \response_to_reviewers.md\ | Point-by-point responses incl. v4 addendum | \d195d4d4090ffe8bd8d7be12dc51bd286d68a8276cfec4477cc9c020ce4135a1\ |
| \integrity_final_v4.md\ | Stage 4.5 final integrity report (4/4 PASS) | \38edb29f18887116ccc5fb8bb9f30833688c4c840b7bf3a68997893281499bda\ |

## Verification

- Stage 4.5 final integrity: **PASS — 4/4 checks** (Numbers/Tables/Figures, Citations, Claim Bounds, Output Consistency); zero blocking failure modes.
- Stage 3 prime verification: Major Revision; all four identified residuals patched in v4 and re-verified.
- Review package: ../review/ (five Round-1 reports, editorial decision, author letter, re-review).

## Disclosed limitations

- Data-dependent must-fix items (training-seed replication, censoring counts, communication robustness, matched IDQN, queue-count Max Pressure, weight sweep, per-km emissions, hybrid controller) remain pending and are stated as such in §7/§8.
- Contract checker, author-adjudication sidecar, revision-evidence bundle and figure/table trace were unavailable; Stage 3 prime used a manual closed-rule derivation.
- PDF pagination/visual layout was not rendered; the two new bibliography entries were sourced from the project research report without a live lookup in this environment.
