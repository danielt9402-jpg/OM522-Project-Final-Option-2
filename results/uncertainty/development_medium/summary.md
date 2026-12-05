## development_medium: 30 scenarios, 15 jobs, 45 operations

Makespan in minutes. Mean, sd and 90th percentile are across the 30 scenarios. On-time = jobs finished by due date / 15 jobs. Machine changes and start shifts (|realized start - planned start| > 10) are counted per scenario out of 45 operations.

Hard-constraint violations count scenarios with one or more violations.

| policy | nominal plan | mean | sd | p90 | max | mean TWT | p90 TWT | on-time | machine changes | start shifts | violating scenarios |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fixed-Rule | 141 | 149.6 | 9.7 | 160.9 | 171.3 | 585 | 770 | 0.476 | 0.0 | 5.4 | 0 |
| Replan-Rule | 141 | 149.0 | 8.9 | 160.8 | 167.9 | 591 | 742 | 0.500 | 3.0 | 6.0 | 0 |
| Fixed-Tabu | 120 | 131.0 | 6.8 | 138.8 | 148.4 | 491 | 646 | 0.478 | 0.0 | 5.9 | 0 |
| Replan-Tabu | 120 | 128.2 | 6.1 | 136.3 | 141.5 | 440 | 549 | 0.504 | 5.1 | 8.5 | 0 |
| Fixed-TabuTW | 120 | 129.5 | 7.2 | 138.1 | 148.4 | 436 | 553 | 0.551 | 0.0 | 5.5 | 0 |
| Replan-TabuTW | 120 | 127.4 | 6.3 | 133.7 | 141.6 | 409 | 538 | 0.556 | 3.1 | 7.4 | 0 |

Paired differences (first minus second; negative = first is better). Win counts are scenarios out of 30.

| comparison | makespan mean diff [95% CI] | first better / tie / second better | TWT mean diff [95% CI] |
|---|---|---|---|
| Replan-Rule vs Fixed-Rule | -0.6 [-2.8, +0.8] | 10 / 13 / 7 | +6 [-14, +29] |
| Replan-Tabu vs Fixed-Tabu | -2.9 [-4.2, -1.5] | 19 / 5 / 6 | -52 [-87, -19] |
| Replan-TabuTW vs Fixed-TabuTW | -2.1 [-3.4, -0.8] | 18 / 8 / 4 | -27 [-56, +0] |
| Fixed-Tabu vs Fixed-Rule | -18.6 [-20.8, -16.5] | 30 / 0 / 0 | -93 [-121, -66] |
| Replan-Tabu vs Replan-Rule | -20.8 [-23.4, -18.2] | 30 / 0 / 0 | -151 [-187, -115] |
| Fixed-TabuTW vs Fixed-Tabu | -1.5 [-2.6, -0.6] | 15 / 12 / 3 | -56 [-80, -33] |
| Replan-TabuTW vs Replan-Tabu | -0.8 [-1.8, +0.2] | 12 / 13 / 5 | -31 [-57, -9] |
| Fixed-TabuTW vs Fixed-Rule | -20.1 [-22.4, -17.8] | 30 / 0 / 0 | -149 [-175, -123] |
| Replan-TabuTW vs Replan-Rule | -21.6 [-24.1, -19.0] | 30 / 0 / 0 | -182 [-222, -145] |
