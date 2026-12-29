"""Measure signed subtitle timing errors in milliseconds."""
import argparse
import csv
from math import isfinite
from statistics import median


def analyze(rows):
    if len(rows) < 3:
        raise ValueError("Provide at least three time pairs")
    previous = (-1, -1)
    offsets = []
    for ref, cue in rows:
        if not (isfinite(ref) and isfinite(cue) and ref >= 0 and cue >= 0
                and ref > previous[0] and cue > previous[1]):
            raise ValueError("Use finite nonnegative times in increasing order")
        offsets.append(cue - ref)
        previous = ref, cue
    shift = -median(offsets)
    return shift, [d + shift for d in offsets]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as source:
            rows = [(float(r["reference_ms"]), float(r["subtitle_ms"]))
                    for r in csv.DictReader(source)]
        shift, residuals = analyze(rows)
    except (OSError, KeyError, TypeError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    print(f"Suggested shift (ms): {shift:+.2f}")
    for n, residual in enumerate(residuals, 1):
        print(f"Point {n} after shift (ms): {residual:+.2f}")
    print(f"Worst remaining error (ms): {max(map(abs, residuals)):.2f}")


if __name__ == "__main__":
    main()
