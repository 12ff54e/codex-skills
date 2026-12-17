"""Summarize matched baseline and candidate durations for a single workload."""

import argparse
import csv
import json
import math
import random
from statistics import median, quantiles


def read_pairs(stream):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != ["baseline", "candidate"]:
        raise ValueError("expected CSV header baseline,candidate")
    pairs = []
    for row in rows:
        try:
            baseline, candidate = map(float, row)
            if not all(math.isfinite(t) and t > 0 for t in (baseline, candidate)):
                raise ValueError
        except ValueError:
            raise ValueError(f"line {rows.line_num} needs two finite positive times") from None
        pairs.append((baseline, candidate))
    if len(pairs) < 2:
        raise ValueError("supply at least two matched pairs from repeated runs")
    return pairs


def times(values):
    center = median(values)
    return {
        "median": center,
        "mad": median(abs(t - center) for t in values),
        "p95": quantiles(values, n=100, method="inclusive")[94],
    }


def summarize(pairs, unit):
    baseline, candidate = zip(*pairs)
    ratio = median(after / before for before, after in pairs)
    reductions = [(before - after) / before * 100 for before, after in pairs]
    if ratio <= 0 or not all(map(math.isfinite, reductions)):
        raise ValueError("time ratio outside floating-point range")
    result = {
        "pairs": len(pairs),
        "unit": unit,
        "baseline": times(baseline),
        "candidate": times(candidate),
        "paired_reduction_percent": median(reductions),
        "speedup_from_median_ratio": 1 / ratio,
        "bootstrap_ci95_reduction_percent": None,
    }
    if len(pairs) >= 5:
        # Resample whole pairs. This preserves shared clock and load effects.
        seed, draws = 20260909, 20000
        rng = random.Random(seed)
        samples = (
            median(rng.choices(reductions, k=len(pairs))) for _ in range(draws)
        )
        cuts = quantiles(samples, n=40, method="inclusive")
        result["bootstrap_ci95_reduction_percent"] = [cuts[0], cuts[-1]]
        result["bootstrap"] = {"method": "paired percentile", "draws": draws, "seed": seed}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="CSV with header baseline,candidate")
    parser.add_argument("--unit", required=True, choices=["s", "ms", "us", "ns"])
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            pairs = read_pairs(stream)
        print(json.dumps(summarize(pairs, args.unit), indent=2, allow_nan=False))
    except (OSError, csv.Error, ValueError, OverflowError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
