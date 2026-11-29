# Results summary


## Scenario: low

| Model | Waiting time (s) | Travel time (s) | Queue | Throughput | Stops/veh | CO2 (kg) | Spillback | Offset error (s) |
|---|---|---|---|---|---|---|---|---|
| A1_no_neighbors (4.60±0.00) | 67.40 | 0.56 | 15.00 | 0.80 | 2.30 | 0.00 | 21.60 |
| A2_no_spillback (2.33±0.00) | 63.87 | 0.61 | 15.00 | 0.33 | 2.18 | 0.00 | 29.55 |
| A3_no_fairness (2.33±0.00) | 63.87 | 0.61 | 15.00 | 0.33 | 2.18 | 0.00 | 29.55 |
| A4_lambda0 (2.33±0.00) | 63.87 | 0.61 | 15.00 | 0.33 | 2.18 | 0.00 | 29.55 |
| A5_single_demand (2.33±0.00) | 63.87 | 0.61 | 15.00 | 0.33 | 2.18 | 0.00 | 29.55 |
| actuated (6.57±0.00) | 70.86 | 0.26 | 14.00 | 1.00 | 2.38 | 0.00 | 15.92 |
| idqn (6.42±0.00) | 68.83 | 0.40 | 12.00 | 0.75 | 1.92 | 0.00 | 22.67 |
| max_pressure (2.38±0.00) | 61.56 | 0.26 | 16.00 | 0.38 | 2.31 | 0.00 | 10.00 |
| proposed (2.33±0.00) | 63.87 | 0.61 | 15.00 | 0.33 | 2.18 | 0.00 | 29.55 |
| webster (6.56±0.00) | 71.31 | 0.28 | 16.00 | 1.00 | 2.71 | 0.00 | 12.80 |

## Scenario: medium

| Model | Waiting time (s) | Travel time (s) | Queue | Throughput | Stops/veh | CO2 (kg) | Spillback | Offset error (s) |
|---|---|---|---|---|---|---|---|---|
| A1_no_neighbors (6.27±0.00) | 67.65 | 1.07 | 26.00 | 0.62 | 3.89 | 0.00 | 21.60 |
| A2_no_spillback (4.50±0.00) | 64.59 | 1.12 | 22.00 | 0.45 | 3.15 | 0.00 | 30.80 |
| A3_no_fairness (4.50±0.00) | 64.59 | 1.12 | 22.00 | 0.45 | 3.15 | 0.00 | 30.80 |
| A4_lambda0 (4.50±0.00) | 64.59 | 1.12 | 22.00 | 0.45 | 3.15 | 0.00 | 30.80 |
| A5_single_demand (4.50±0.00) | 64.59 | 1.12 | 22.00 | 0.45 | 3.15 | 0.00 | 30.80 |
| actuated (6.29±0.00) | 64.67 | 0.64 | 21.00 | 0.86 | 3.11 | 0.00 | 25.74 |
| idqn (3.00±0.00) | 63.03 | 0.65 | 30.00 | 0.57 | 4.43 | 0.00 | 28.46 |
| max_pressure (4.93±0.00) | 68.57 | 0.48 | 30.00 | 0.73 | 4.68 | 0.00 | 14.36 |
| proposed (4.50±0.00) | 64.59 | 1.12 | 22.00 | 0.45 | 3.15 | 0.00 | 30.80 |
| webster (6.85±0.00) | 68.50 | 0.54 | 26.00 | 0.88 | 4.14 | 0.00 | 12.80 |

## Waiting-time reduction vs. proposed (Welch t-test)

| Scenario | Comparator | Baseline (s) | Proposed (s) | Reduction | p-value |
|---|---|---|---|---|---|
| low | webster | 6.56 | 2.33 | 64.4% | nan |
| low | actuated | 6.57 | 2.33 | 64.5% | nan |
| low | max_pressure | 2.38 | 2.33 | 1.8% | nan |
| low | idqn | 6.42 | 2.33 | 63.6% | nan |
| low | A1_no_neighbors | 4.60 | 2.33 | 49.3% | nan |
| low | A2_no_spillback | 2.33 | 2.33 | 0.0% | nan |
| low | A3_no_fairness | 2.33 | 2.33 | 0.0% | nan |
| low | A4_lambda0 | 2.33 | 2.33 | 0.0% | nan |
| low | A5_single_demand | 2.33 | 2.33 | 0.0% | nan |
| medium | webster | 6.85 | 4.50 | 34.3% | nan |
| medium | actuated | 6.29 | 4.50 | 28.4% | nan |
| medium | max_pressure | 4.93 | 4.50 | 8.8% | nan |
| medium | idqn | 3.00 | 4.50 | -50.0% | nan |
| medium | A1_no_neighbors | 6.27 | 4.50 | 28.2% | nan |
| medium | A2_no_spillback | 4.50 | 4.50 | 0.0% | nan |
| medium | A3_no_fairness | 4.50 | 4.50 | 0.0% | nan |
| medium | A4_lambda0 | 4.50 | 4.50 | 0.0% | nan |
| medium | A5_single_demand | 4.50 | 4.50 | 0.0% | nan |
