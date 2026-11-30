"""Apply the four re-review residuals to the v3 source and write the v4 source."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REVISED = ROOT / "paper/ieee/revised"
SRC = REVISED / "paper_v3_source.md"
OUT = REVISED / "paper_v4_source.md"

text = SRC.read_text(encoding="utf-8")
failures: list[str] = []


def rep(old: str, new: str) -> None:
    global text
    n = text.count(old)
    if n != 1:
        failures.append(f"expected 1, found {n}: {old[:90]!r}")
        return
    text = text.replace(old, new)


# R1 — adjusted p next to the 18.0% headline in both committed surfaces
rep(
    "and a non-significant 13.52 s (18.0%) reduction versus a nominal-demand Webster plan ($p=0.2862$).",
    "and a non-significant 13.52 s (18.0%) reduction versus a nominal-demand Webster plan (raw $p=0.2862$, Bonferroni-adjusted $p=1.000$).",
)
rep(
    "but not significantly on Webster (18.0%, $p=0.2862$)",
    "but not significantly on Webster (18.0%; raw $p=0.2862$, adjusted $p=1.000$)",
)

# R6 — qualifier on the §6.2 surface required by the committed criterion
rep(
    "Figure 1 (`results/figures/ablations.png`) and Table 3 quantify the contribution of each component on the pooled sample.",
    "The Max Pressure comparator used in §6.1 is the occupancy-difference proxy described in §2.1, not a verified queue-count implementation of Varaiya's algorithm; the five ablations below are internal to the proposed controller and are unaffected by that proxy. Figure 1 (`results/figures/ablations.png`) and Table 3 quantify the contribution of each component on the pooled sample.",
)

# S4 — corridor travel time explicitly marked unresolved
rep(
    "we record per-vehicle waiting time and travel time, average queue, throughput, stops per vehicle, corridor travel time and CO2 emissions from SUMO's tripinfo and HBEFA emissions output.",
    "we record per-vehicle waiting time and travel time, average queue, throughput, stops per vehicle and CO2 emissions from SUMO's tripinfo and HBEFA emissions output. Corridor travel time was requested but is `nan` for all released evaluation rows; it is therefore not reported and no claim is made for it.",
)

# New regression issue — Table C must contain the high-demand rows behind the 16-family claim
rep(
    "| Surge | IDQN | 6.05 | [-19.73, 31.83] | 0.67 | 0.44 | 3.77 | 0.5430 | 1.000 | 1.000 | [0.416, 0.771] |",
    "| Surge | IDQN | 6.05 | [-19.73, 31.83] | 0.67 | 0.44 | 3.77 | 0.5430 | 1.000 | 1.000 | [0.416, 0.771] |\n| High | Webster | -0.39 | [-12.35, 11.56] | -0.10 | -0.07 | 3.05 | 0.9239 | — | 1.000 | [0.148, 0.838] |\n| High | Actuated | 26.29 | [18.52, 34.06] | 9.50 | 6.21 | 3.89 | 0.0008 | — | 0.0126 | [0.001, 0.027] |\n| High | Max Pressure | -2.13 | [-12.57, 8.32] | -0.62 | -0.40 | 3.29 | 0.5775 | — | 1.000 | [0.450, 0.645] |\n| High | IDQN | -2.27 | [-9.39, 4.84] | -0.89 | -0.58 | 4.00 | 0.4249 | — | 1.000 | [0.247, 0.908] |",
)
rep(
    "*Table C: Reductions are comparator minus proposed, so positive values favour the proposed controller.",
    "*Table C: Reductions are comparator minus proposed, so positive values favour the proposed controller. The eight-comparison adjustment applies only to the medium and surge rows; the high-demand rows lie outside that family and are marked with an em dash in that column.*",
)
rep(
    "The evidence therefore does not support a claim of uniform superiority, and no corrected primary comparison is significant.",
    "The evidence therefore does not support a claim of uniform superiority: no comparison in the eight-comparison family survives correction, and the only comparison that survives the outcome-independent 16-comparison family is high demand versus actuated control (adjusted $p=0.0126$), a regime in which the proposed controller is worse than Webster, A4 and IDQN.",
)
rep(
    "The eight pre-specified primary comparisons were Bonferroni-adjusted, and none remains significant at 0.05; the remaining comparisons are exploratory.",
    "The eight-comparison family was Bonferroni-adjusted, and none of its comparisons remains significant at 0.05; the remaining comparisons are exploratory. Under the outcome-independent 16-comparison family, only high demand versus actuated control reaches adjusted $p=0.0126$, a regime in which the proposed controller is worse than Webster, A4 and IDQN; Table C reports all four high-demand rows.",
)

# Consistency: abstract component list uses the renamed term
rep(
    "receives a composite local penalty combining queue, stops, lane-level fairness and downstream spillback",
    "receives a composite local penalty combining queue, stops, lane balance and downstream spillback",
)

if failures:
    print("FAILURES:")
    for f in failures:
        print(" -", f)
    raise SystemExit(1)

OUT.write_text(text, encoding="utf-8")
print(f"wrote {OUT}")
