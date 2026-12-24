"""Reproduce one MIRRA endpoint and a conditional sensitivity analysis."""
import csv
from fractions import Fraction
from math import comb
from pathlib import Path


def read_counts():
    with Path(__file__).with_name("counts.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if [r[0] for r in rows[1:]] != ["positive", "no_positive_documented"]:
        raise ValueError("Expected two ANCA-history strata in Table 2 order")
    data = [tuple(map(int, row[1:])) for row in rows[1:]]
    for a, n, b, m in data:
        if not (0 <= a <= n and 0 <= b <= m and n > 0 and m > 0):
            raise ValueError("Invalid event or arm size")
    return data


def summarize(label, row):
    a, n, b, m = row
    t, c = Fraction(a, n), Fraction(b, m)
    print(f"{label}: {a}/{n} ({float(t):.1%}) vs {b}/{m} ({float(c):.1%}), "
          f"{float(100 * (t - c)):+.1f} percentage points")
    return t - c


def options(row):
    """Treated remitters and combinatorial weights with fixed stratum margins."""
    a, n, b, m = row
    k = a + b
    return {x: comb(n, x) * comb(m, k - x)
            for x in range(max(0, k - m), min(n, k) + 1)}


def conditional_test(first, second):
    """Zelen probability ordering. Condition on total treated remitters too."""
    total = first[0] + second[0]
    other = options(second)
    weights = {x: weight * other[total - x] for x, weight in options(first).items()
               if total - x in other}
    observed = weights[first[0]]
    probs = {x: Fraction(w, sum(weights.values())) for x, w in weights.items()}
    p = sum(q for x, q in probs.items() if weights[x] <= observed)
    return probs, p


def main():
    first, second = read_counts()
    combined = tuple(a + b for a, b in zip(first, second))
    if combined != (22, 68, 2, 68):
        raise ValueError("Totals disagree with MIRRA at weeks 36 and 48")
    d1 = summarize("Positive history", first)
    d2 = summarize("No positive history documented", second)
    summarize("Combined", combined)
    print(f"Descriptive contrast: {float(100 * (d1 - d2)):+.1f} percentage points")
    probs, p = conditional_test(first, second)
    if sum(probs.values()) != 1 or set(probs) != {5, 6, 7}:
        raise ValueError("Unexpected conditional distribution")
    for x, prob in probs.items():
        print(f"x={x}, probability={float(prob):.6f}")
    print(f"Exploratory common-odds-ratio test, two-sided p={float(p):.6f}")
    if round(float(p), 6) != 0.504575:
        raise ValueError("Recheck the Table 2 transcription and reported result")


if __name__ == "__main__":
    main()
