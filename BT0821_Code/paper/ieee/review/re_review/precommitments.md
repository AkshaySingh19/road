# Phase 1 — Pre-committed criteria (revision-blind)

Source: Round-1 Editorial Decision Package (immutable), revision roadmap acceptance criteria and frozen Round-1 cards. No revised-manuscript content is used to derive these operationalizations.

## must_fix

| Ref | Inherited criterion (acceptance) | Fully addressed | Partially addressed | Made worse discriminator | Expected surface |
|---|---|---|---|---|---|
| R1 | Every headline percentage in Abstract and §6.1 is accompanied by its adjusted p-value and the statement that no primary comparison survives correction. | Both raw and adjusted p-values are in the same sentences for all headline reductions in both locations, with explicit statement of the failed family. | Adjusted p appears only in one of the two locations, or in a separate paragraph rather than the same sentence. | Adjusted p removed or replaced by raw p only. | Abstract, §6.1 |
| R2 | Ablation significance wording is consistent: either removed everywhere or a declared adjusted family with replicated seeds. | No "significance"/"conventional significance" claim for ablations in Abstract, §6.2, §7, §8; p=0.017 labelled exploratory. | Wording removed in some but not all four surfaces. | A new confirmatory significance claim is added. | Abstract, §6.2, §7, §8 |
| R3 | Coordination claim restricted to observed metrics; explicit statement that a causal mechanism is not isolated; A4 contrary values foregrounded. | All three elements present in Abstract, §1, §7 and §8. | Two of three elements present, or present in only part of the surfaces. | Claim strengthened to causal coordination. | Title, Abstract, §1, §7, §8 |
| R4 | Analysed unit and family rule explicit; 8- and 16-comparison adjustments reported; df and leave-one-out sensitivity reported; no confirmatory language if no retraining. | All four elements present in §5.3/Table C and confirmatory language removed from Abstract, §6.1, §8. | Some elements present; confirmatory language remains in one surface. | New confirmatory claim added on the same tests. | §5.3, Table C, Abstract, §6.1, §8 |
| R5 | Censoring counts released and a censoring-robust check reported, OR the delay claims qualified with the untestability of a completion-rate explanation. | Counts/robustness result reported; if not, explicit qualification of medium and surge claims in §7 and §8. | Qualification present in only one of §7/§8, or vague. | Claim of censoring robustness without counts. | §7, §8, artifacts |
| R6 | Max Pressure proxy calibrated/bounded or explicitly qualified; conclusions conditioned on it. | §2.1/§5.2 state no turn-ratio/saturation-flow weighting and no count mapping; §6.1/§6.2 refer to an occupancy-difference proxy rather than a verified algorithm. | Qualification present in one location only. | Claim that the comparator is Varaiya's algorithm is strengthened. | §2.1, §5.2, §6.1, §6.2 |
| R7 | Every reward term and observation field has a source/cadence and explicit simulated-only or unresolved label for unmeasurable terms. | Table A extended with reward signals; stops term explicitly simulator state with field-source unresolved; detector proxy for neighbour fields marked unvalidated. | Reward signals added but stops/detector-proxy caveat missing. | New claim that all terms are directly detector-measurable. | Table A, §3.2, §3.4 |
| R8 | Latency/packet-loss/detector-failure sweep reported, OR explicit statement that none was run and the neighbour-message value is unknown under impairment. | Explicit no-sweep statement plus "value unknown under impaired communication" in §3.2 and §7; A1 non-significance noted. | Statement present in one location only. | Claim of robustness without a sweep. | §3.2, §7 |
| R9 | Fairness term not presented as equity outcome; "network-wide traveller delay" wording narrowed; explicit no-equity-claim or non-vehicle proxy. | Lane-balance renaming in §3.4/abstract/§7/§8; motor-vehicle-only wording in §3.1; explicit no-equity-claim in §7. | Two of three elements present. | New equity or multi-modal benefit claim. | §3.1, §3.4, §7, §8 |
| R10 | Matched IDQN comparator re-run, OR no causal attribution of the gap to the composition; comparison explicitly characterized. | §4.3 states IDQN differs in observation, penalty, sharing and tuning; gap called descriptive with no causal attribution. | Caveat present but causal wording remains elsewhere. | New causal attribution added. | §4.3, §6.1, §8 |

## should_fix

| Ref | Fully addressed |
|---|---|
| S1 | §2.3 discusses nearest learned composite-reward and neighbour/graph coordination work, places them in the gap categories, with verifiable references. |
| S2 | Weight-sensitivity sweep reported, OR explicit statement that the composition is one untested configuration and not a validated optimum. |
| S3 | CI/effect-size convention standardised or dual-reported; small-sample instability flagged in Table C. |
| S4 | Corridor travel time released or removed from the recorded-metric list, or explicitly flagged as unresolved. |
| S5 | Per-vehicle-kilometre emissions reported, or the existing no-data disclosure retained without an emissions efficiency claim. |
| S6 | Hybrid policy evaluated, or retained as explicitly untested future work with no performance claim. |
| S7 | Copyedit set: figure captions, reference formatting, digest placement, smoke-test relabel, softened NumPy equivalence claim. |

`[CONTRACT-ACKNOWLEDGED]`
