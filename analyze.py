"""python analyze.py <instance>  -> results/uncertainty/<instance>/summary.json, summary.md, policies.png
Observation = one scenario (n = number of scenario files).  Percentiles: numpy 'linear' across the n scenarios.
Paired differences use identical scenarios; the 95% interval is a percentile bootstrap over scenarios
(10,000 resamples, seed 7)."""
import json
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fjs.loader import load_instance

name = sys.argv[1]
d = f"results/uncertainty/{name}"
rows = [json.loads(l) for l in open(f"{d}/results.jsonl")]
rows.sort(key=lambda r: r["scenario_id"])
plans = json.load(open(f"{d}/plans.json"))["nominal"]
inst = load_instance(f"data/{name}")
n_jobs, n_ops = len(inst.job_ids), len(inst.op_ids)
n = len(rows)
POL = ["Fixed-Rule", "Replan-Rule", "Fixed-Tabu", "Replan-Tabu", "Fixed-TabuTW", "Replan-TabuTW"]
def col(p, k): return np.array([r[p][k] for r in rows], dtype=float)

summ = {}
for p in POL:
    mk, tw, ot = col(p, "makespan"), col(p, "twt"), col(p, "on_time")
    base = p.split("-")[1]
    summ[p] = {"makespan_mean": mk.mean(), "makespan_sd": mk.std(ddof=1), "makespan_p90": np.percentile(mk, 90),
               "makespan_max": mk.max(), "nominal_makespan": plans[base]["makespan"],
               "twt_mean": tw.mean(), "twt_p90": np.percentile(tw, 90),
               "on_time_mean": ot.mean(), "machine_changes_mean": col(p, "machine_changes").mean(),
               "scenarios_with_hard_constraint_violations": sum(
                   r.get(p, {}).get("hard_constraint_violations", 0) > 0 for r in rows),
               "start_shifts_mean": col(p, "start_shifts").mean(), "replans_mean": col(p, "replans").mean(),
               "replan_failures_total": int(col(p, "replan_failures").sum()),
               "planner_seconds_mean": col(p, "planner_s").mean()}

rng = np.random.default_rng(7)
def paired(a, b, key="makespan"):
    """mean of (a - b) over scenarios; negative = a better (smaller) for makespan/twt."""
    x = col(a, key) - col(b, key)
    idx = rng.integers(0, n, size=(10000, n))
    bm = x[idx].mean(axis=1)
    return {"mean_diff": x.mean(), "ci95": [float(np.percentile(bm, 2.5)), float(np.percentile(bm, 97.5))],
            "a_better": int((x < -1e-6).sum()), "tie": int((abs(x) <= 1e-6).sum()), "b_better": int((x > 1e-6).sum())}
PAIRS = [("Replan-Rule", "Fixed-Rule"), ("Replan-Tabu", "Fixed-Tabu"), ("Replan-TabuTW", "Fixed-TabuTW"),
         ("Fixed-Tabu", "Fixed-Rule"), ("Replan-Tabu", "Replan-Rule"), ("Fixed-TabuTW", "Fixed-Tabu"),
         ("Replan-TabuTW", "Replan-Tabu"), ("Fixed-TabuTW", "Fixed-Rule"), ("Replan-TabuTW", "Replan-Rule")]
cmp = {f"{a} vs {b}": {"makespan": paired(a, b), "twt": paired(a, b, "twt")} for a, b in PAIRS}
json.dump({"instance": name, "scenarios": n, "jobs": n_jobs, "operations": n_ops, "policies": summ, "paired": cmp},
          open(f"{d}/summary.json", "w"), indent=1, default=float)

L = [f"## {name}: {n} scenarios, {n_jobs} jobs, {n_ops} operations\n",
     "Makespan in minutes. Mean, sd and 90th percentile are across the %d scenarios. On-time = jobs finished by due date / %d jobs. "
     "Machine changes and start shifts (|realized start - planned start| > 10) are counted per scenario out of %d operations.\n" % (n, n_jobs, n_ops),
     "Hard-constraint violations count scenarios with one or more violations.\n",
     "| policy | nominal plan | mean | sd | p90 | max | mean TWT | p90 TWT | on-time | machine changes | start shifts | violating scenarios |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for p in POL:
    s = summ[p]
    L.append(f"| {p} | {s['nominal_makespan']:.0f} | {s['makespan_mean']:.1f} | {s['makespan_sd']:.1f} | {s['makespan_p90']:.1f} | "
             f"{s['makespan_max']:.1f} | {s['twt_mean']:.0f} | {s['twt_p90']:.0f} | {s['on_time_mean']:.3f} | "
             f"{s['machine_changes_mean']:.1f} | {s['start_shifts_mean']:.1f} | "
             f"{s['scenarios_with_hard_constraint_violations']} |")
L += ["\nPaired differences (first minus second; negative = first is better). Win counts are scenarios out of %d.\n" % n,
      "| comparison | makespan mean diff [95% CI] | first better / tie / second better | TWT mean diff [95% CI] |", "|---|---|---|---|"]
for k, v in cmp.items():
    m, t = v["makespan"], v["twt"]
    L.append(f"| {k} | {m['mean_diff']:+.1f} [{m['ci95'][0]:+.1f}, {m['ci95'][1]:+.1f}] | {m['a_better']} / {m['tie']} / {m['b_better']} | "
             f"{t['mean_diff']:+.0f} [{t['ci95'][0]:+.0f}, {t['ci95'][1]:+.0f}] |")
open(f"{d}/summary.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))

# ---- stakeholder plot: paired fixed plans, with the same scenarios on both measures
colors = {"Fixed-Rule": "#c0392b", "Fixed-TabuTW": "#1e8449"}
fig, ax = plt.subplots(1, 2, figsize=(13, 5))
order = np.argsort(col("Fixed-Rule", "makespan"))
x = np.arange(n)
for axis, key, title, ylabel in (
    (ax[0], "makespan", "Completion time by scenario", "Makespan (minutes)"),
    (ax[1], "twt", "Weighted tardiness by scenario", "Total weighted tardiness"),
):
    for policy, color in colors.items():
        axis.plot(x, col(policy, key)[order], marker="o", ms=4, lw=1, color=color, label=policy)
    axis.set_xlabel("Scenario (sorted by baseline completion time)")
    axis.set_ylabel(ylabel)
    axis.set_title(title)
    axis.grid(alpha=0.25)
    axis.legend()
fig.suptitle(f"{name}: fixed plans face the same {n} processing-time scenarios (CV 0.2)")
fig.tight_layout()
fig.savefig(f"{d}/policies.png", dpi=130)
