"""compute_condition_metrics with the Exp 3 raw paths as defaults.

Usage:
    python scripts/compute_exp3_raw_metrics.py
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.compute_condition_metrics import run_compute


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute Experiment 3 raw-condition metrics from results.json."
    )
    parser.add_argument(
        "--results",
        default="experiments/exp3/raw/results.json",
        help="Path to results.json (default: experiments/exp3/raw/results.json)",
    )
    parser.add_argument(
        "--out",
        default="experiments/exp3/raw/metrics.json",
        help="Output path for metrics.json (default: experiments/exp3/raw/metrics.json)",
    )
    args = parser.parse_args()

    return run_compute(results_path=Path(args.results), out_path=Path(args.out))


if __name__ == "__main__":
    sys.exit(main())
