## development_large: 30 scenarios, 40 jobs, 128 operations

Makespan in minutes. Mean, sd and 90th percentile are across the 30 scenarios. On-time = jobs finished by due date / 40 jobs. Machine changes and start shifts (|realized start - planned start| > 10) are counted per scenario out of 128 operations.

Hard-constraint violations count scenarios with one or more violations.

| policy | nominal plan | mean | sd | p90 | max | mean TWT | p90 TWT | on-time | machine changes | start shifts | violating scenarios |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fixed-Rule | 339 | 355.9 | 11.2 | 371.3 | 382.0 | 4430 | 4800 | 0.516 | 0.0 | 39.0 | 0 |
| Replan-Rule | 339 | 344.9 | 13.9 | 358.5 | 369.5 | 4259 | 4858 | 0.497 | 11.9 | 40.0 | 0 |
| Fixed-Tabu | 290 | 306.0 | 9.1 | 314.9 | 323.7 | 9572 | 10432 | 0.162 | 0.0 | 29.4 | 0 |
| Replan-Tabu | 290 | 298.7 | 6.2 | 305.1 | 308.8 | 8498 | 9479 | 0.157 | 15.5 | 41.1 | 0 |
| Fixed-TabuTW | 290 | 303.0 | 7.8 | 311.2 | 317.7 | 3877 | 4506 | 0.381 | 0.0 | 32.6 | 0 |
| Replan-TabuTW | 290 | 296.0 | 8.2 | 307.4 | 316.0 | 3953 | 5102 | 0.355 | 15.1 | 45.3 | 0 |

Paired differences (first minus second; negative = first is better). Win counts are scenarios out of 30.

| comparison | makespan mean diff [95% CI] | first better / tie / second better | TWT mean diff [95% CI] |
|---|---|---|---|
| Replan-Rule vs Fixed-Rule | -11.0 [-15.7, -6.2] | 21 / 2 / 7 | -171 [-315, -28] |
| Replan-Tabu vs Fixed-Tabu | -7.2 [-10.4, -4.2] | 22 / 4 / 4 | -1074 [-1473, -720] |
| Replan-TabuTW vs Fixed-TabuTW | -7.0 [-10.4, -3.5] | 21 / 3 / 6 | +76 [-111, +273] |
| Fixed-Tabu vs Fixed-Rule | -49.9 [-54.7, -45.3] | 30 / 0 / 0 | +5142 [+4908, +5371] |
| Replan-Tabu vs Replan-Rule | -46.2 [-51.0, -40.9] | 30 / 0 / 0 | +4239 [+3835, +4642] |
| Fixed-TabuTW vs Fixed-Tabu | -2.9 [-5.9, +0.3] | 20 / 2 / 8 | -5695 [-5903, -5480] |
| Replan-TabuTW vs Replan-Tabu | -2.7 [-6.0, +0.8] | 17 / 0 / 13 | -4545 [-4899, -4145] |
| Fixed-TabuTW vs Fixed-Rule | -52.8 [-57.7, -48.1] | 30 / 0 / 0 | -553 [-707, -393] |
| Replan-TabuTW vs Replan-Rule | -48.8 [-53.8, -43.7] | 30 / 0 / 0 | -305 [-546, -58] |
