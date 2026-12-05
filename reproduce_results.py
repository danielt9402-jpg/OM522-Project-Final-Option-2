"""Regenerate deterministic comparisons and processing-time stress-test reports."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INSTANCES = ("hand_checkable", "development_small", "development_medium", "development_large")
STRESS_INSTANCES = ("development_medium", "development_large")

def run(script, *args):
    command = [sys.executable, str(ROOT / script), *map(str, args)]
    subprocess.run(command, cwd=ROOT, check=True)

def main():
    # Save all stress scenarios before running either planning method.
    for instance in STRESS_INSTANCES:
        run("make_scenarios.py", instance, 30)

    for instance in INSTANCES:
        run("compare.py", instance)
        run("compare_tw.py", instance, 1, 5)

    for instance in STRESS_INSTANCES:
        run("run_experiment.py", instance)
        run("analyze.py", instance)

if __name__ == "__main__":
    main()
