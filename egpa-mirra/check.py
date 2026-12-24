"""Check both MIRRA co-primary outcomes and two exploratory comparisons."""
import csv
from fractions import Fraction
from math import comb, exp, hypot, log
from pathlib import Path


def read_counts():
    with Path(__file__).with_name("counts.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != ["anca_history", "mepolizumab_remission", "mepolizumab_total",
                               "placebo_remission", "placebo_total"]:
        raise ValueError("Unexpected two-visit column order")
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


def check_duration(first, second):
    """Terrier Table 2, columns reordered to put mepolizumab first."""
    with Path(__file__).with_name("duration.csv").open(encoding="utf-8", newline="") as f:
        header, *rows = csv.reader(f)
    if header != ["weeks", "positive_mepolizumab", "positive_placebo",
                  "no_positive_documented_mepolizumab", "no_positive_documented_placebo"]:
        raise ValueError("Unexpected duration column order")
    bins = ["0", ">0 to <12", "12 to <24", "24 to <36", ">=36"]
    if [r[0] for r in rows] != bins:
        raise ValueError("Expected five ordered duration categories")
    counts = [tuple(map(int, r[1:])) for r in rows]
    if any(len(r) != 4 or min(r) < 0 for r in counts):
        raise ValueError("Invalid duration counts")
    sizes = tuple(map(sum, zip(*counts)))
    if sizes != (13, 13, 55, 55) or sizes != (first[1], first[3], second[1], second[3]):
        raise ValueError("Denominators disagree across endpoints")
    pooled = [(a + c, b + d) for a, b, c, d in counts]
    if pooled != [(32, 55), (8, 8), (9, 3), (10, 0), (9, 2)]:
        raise ValueError("Disagreement with Wechsler Table 2")
    print("Accrued weeks, pooled (mepolizumab, placebo):", list(zip(bins, pooled)))
    longer = tuple(map(sum, zip(*counts[3:])))
    print("At least 24 weeks, drug and placebo by history:",
          ", ".join(f"{k}/{n}" for k, n in zip(longer, sizes)))


def duration_sensitivity():
    """Approximation from rounded adjusted ORs and 95% CIs in Terrier Table 2."""
    yes = (21.06, 2.65, 167.18)
    no = (4.91, 2.04, 11.81)
    # Assumes independent estimates with approximately log-symmetric intervals.
    se_yes, se_no = [log(hi / lo) / (2 * 1.96) for _, lo, hi in (yes, no)]
    delta = log(yes[0] / no[0])
    half_width = 1.96 * hypot(se_yes, se_no)
    print(f"Duration OR ratio (positive history / no positive history): {exp(delta):.2f}, "
          f"approximate 95% CI {exp(delta - half_width):.2f} to {exp(delta + half_width):.2f}")


def main():
    first, second = read_counts()
    combined = tuple(a + b for a, b in zip(first, second))
    if combined != (22, 68, 2, 68):
        raise ValueError("Totals disagree with MIRRA at weeks 36 and 48")
    check_duration(first, second)
    duration_sensitivity()
    print("Remission at both visits (mepolizumab vs placebo)")
    d1 = summarize("Positive history", first)
    d2 = summarize("No positive history documented", second)
    summarize("Combined", combined)
    print(f"Descriptive contrast: {float(100 * (d1 - d2)):+.1f} percentage points")
    probs, p = conditional_test(first, second)
    ratios = {5: 4563, 6: 24310, 7: 20196}
    expected = {x: Fraction(w, sum(ratios.values())) for x, w in ratios.items()}
    if probs != expected or first[0] != max(probs):
        raise ValueError("Check conditional distribution and observed endpoint")
    for x, prob in probs.items():
        print(f"x={x}, probability={float(prob):.6f}")
    print(f"Exploratory common-odds-ratio test, two-sided p={float(p):.6f}")
    print(f"Upper-tail probability at observed maximum: {float(probs[max(probs)]):.6f}")
    print(f"Minimum attainable two-sided p: {float(min(probs.values())):.6f}")
    if p != expected[5] + expected[7]:
        raise ValueError("Recheck the Table 2 transcription and reported result")


if __name__ == "__main__":
    main()
