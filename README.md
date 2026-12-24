# Medical literature reviews

**One audit covering two guideline passages and the clinical trial they cite.** Open for independent review. The full text, methods, data and code appear below so reviewers can check the work from this page alone.

[Audit folder](egpa-mirra/) · [Methods](egpa-mirra/METHODS.md) · [Data](egpa-mirra/counts.csv) · [Python script](egpa-mirra/check.py)

---

# What did MIRRA report about ANCA status and mepolizumab response?

**Citation audit · 24 December 2026 · Open for review**

Two guidelines discuss whether people with eosinophilic granulomatosis with polyangiitis (EGPA) respond differently to mepolizumab depending on their antibody status. Both describe no observed difference and cite the same 2017 clinical trial report. In its fourth limitation, that report says the investigators **did not analyze outcomes by ANCA status**.

A separate analysis of the same trial later reported results by *history* of a positive test. Both groups appeared to benefit. How much the treatment effect differs between groups remains uncertain.

This finding concerns what the citations support. The trial found an overall benefit. The audit supplies no reason to change treatment or infer misconduct.

## Follow the citations

ANCA stands for antineutrophil cytoplasmic antibodies. The question here is whether antibody status helps predict how much more often remission occurs on mepolizumab than on placebo.

| Source | Where to look | What the source says |
| --- | --- | --- |
| [Emmi et al., Nature Reviews Rheumatology (2023)](https://doi.org/10.1038/s41584-023-00958-w) | [PDF p. 9](https://www.siaaic.org/wp-content/uploads/2023/05/Evidence-based-guideline-EGPA_NRR_090523.pdf#page=9) and [p. 12, discussion of Statement 14](https://www.siaaic.org/wp-content/uploads/2023/05/Evidence-based-guideline-EGPA_NRR_090523.pdf#page=12), reference 20 | “ANCA status did not influence response” on p. 9. On p. 12 the authors describe no significant difference between subgroups and acknowledge the small number who tested positive. |
| [Hellmich et al., EULAR 2022 update](https://doi.org/10.1136/ard-2022-223764) | [Discussion under Recommendation 2](https://ard.bmj.com/content/early/2023/03/16/ard-2022-223764), references 77 and 78 | The authors describe no observed difference by ANCA status across two trials. Reference 78 is the mepolizumab trial. This audit excludes the separate rituximab claim. |
| [Wechsler et al., NEJM (2017), MIRRA](https://doi.org/10.1056/NEJMoa1702079) | [Discussion, fourth limitation](https://www.nejm.org/doi/full/10.1056/NEJMoa1702079) and [supplement, Tables S3–S4](https://www.nejm.org/doi/suppl/10.1056/NEJMoa1702079/suppl_file/nejmoa1702079_appendix.pdf) | “Fourth, because less than 10% of the participants were ANCA-positive at baseline, analyses of outcomes according to ANCA status were not performed.” Table S4 reports other subgroups. |

A guideline can reasonably say that current evidence is insufficient to choose different treatments on the basis of ANCA alone. The [2020 international consensus](https://doi.org/10.1164/rccm.202005-1628SO) took that position while explicitly recognizing the missing analysis ([PDF p. 10](https://cris.maastrichtuniversity.nl/ws/files/77352782/Damoiseaux_2020_International_consensus_on_antineutrophil_cytoplasm.pdf#page=10)). Statement 14 itself cautiously describes insufficient evidence to require different approaches. The question concerns its supporting discussion and the supporting text for EULAR Recommendation 2. The references may serve as shorthand for the trial as a whole. A reader following either citation to the 2017 publication cannot verify the subgroup comparison there.

## What other evidence was available?

**2017 supplementary appendix.** Table S3 includes ANCA counts. Table S4 breaks down accrued remission by region, age, sex, race, baseline immunosuppressive therapy, disease duration and baseline eosinophil count. It supplies no ANCA-specific treatment comparison.

**2019 secondary analysis.** [Steinfeld et al.](https://pubmed.ncbi.nlm.nih.gov/30578883/) list ANCA in [the characteristics table on PDF p. 3](https://api.repository.cam.ac.uk/server/api/core/bitstreams/8c0fe137-3e42-4e06-bcbc-eec9e5143420/content#page=3). The table columns group patients by blood eosinophil count. The efficacy analyses examine eosinophil count, oral steroid dose and weight. We found no comparison of mepolizumab versus placebo by ANCA status in that article.

**Test timing.** Steinfeld’s table footnote describes screening for the count of 13. The original supplement places 13 under visit 2 baseline characteristics. Terrier reports seven positive at screening. We cannot reconcile those labels from aggregate reports alone. We use each source’s own definitions and take all outcome counts directly from Terrier’s Table 2.

A [conference abstract published 31 August 2022](https://www.egms.de/static/de/meetings/dgrh2022/22dgrh203.shtml) described a post hoc analysis before both guidelines appeared. The authors may have had the wider MIRRA evidence in mind. The citations alone cannot establish what they consulted.

[Terrier et al., ACR Open Rheumatology (2023)](https://doi.org/10.1002/acr2.11571) reported the analysis in detail. The definitions matter.

- **At baseline** (MIRRA Table S3, visit 2), 13 of 136 participants tested positive, 7 on mepolizumab and 6 on placebo.
- **At or before baseline** (Terrier et al., Methods and Table 2), 26 of 136 had a positive MPO-ANCA or PR3-ANCA test on record, 13 in each arm. A participant with a previous positive test could test negative at baseline.

The later paper reuses the same trial participants, so its results cannot count as an independent replication.

## Reconstructing the outcome

The endpoint requires remission at **both week 36 and week 48**. Each visit required a Birmingham Vasculitis Activity Score of zero and an oral glucocorticoid dose of at most 4 mg/day in prednisone equivalents. The endpoint does not require continuous remission between visits.

| Positive ANCA test at or before baseline | Mepolizumab | Placebo | Unadjusted difference |
| --- | ---: | ---: | ---: |
| Yes | 7/13 (53.8%) | 0/13 (0.0%) | +53.8 percentage points |
| No positive test documented | 15/55 (27.3%) | 2/55 (3.6%) | +23.6 percentage points |
| **Combined** | **22/68 (32.4%)** | **2/68 (2.9%)** | **+29.4 percentage points** |

The [corrected journal version, Table 2](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr2.11571?af=R) supplies these counts. Differences use counts before rounding. Combined percentages round to the 32% and 3% reported in MIRRA. The journal corrected the steroid threshold in the abstract and Figure 1 legend on 12 October 2023.

Both observed differences favor mepolizumab. The 30.2 percentage point gap between them is descriptive. Only 13 participants per arm had a positive history, with zero placebo remissions in that group. The authors describe treatment interaction tests for disease activity and damage scores (BVAS and VDI). We found no corresponding test for ANCA history in the published analysis.

An [exploratory calculation](egpa-mirra/METHODS.md) illustrates the uncertainty. With these margins, one exact test of equal treatment odds ratios has only three possible outcomes. Even the smallest possible p-value exceeds 0.05. That tells us how little this particular test can resolve here. It cannot establish equivalence.

## Suggested clarification

> The original MIRRA report did not analyze outcomes by ANCA status. A subsequent exploratory analysis observed more remissions with mepolizumab than with placebo in both ANCA-history groups. Whether the magnitude of benefit differs by ANCA status remains uncertain.

## Reproduce or challenge the audit

From the `egpa-mirra` folder, run `python3 check.py` with Python 3.8 or newer. The script reads [counts.csv](egpa-mirra/counts.csv) and needs no network or third-party libraries. See [methods and review questions](egpa-mirra/METHODS.md).

This AI-assisted review used public papers and aggregate results. It has not undergone peer review. Corrections are welcome, especially a source that directly reports a treatment-by-ANCA comparison in MIRRA. Please include a stable link, page or table, ANCA definition and endpoint. Keep personal medical details out of public issues.

---

# Methods and independent review questions

## Scope

This targeted check follows the two mepolizumab citations identified in the [audit](egpa-mirra/README.md). The review compared each passage against the reference list, the original MIRRA report and its subgroup appendix, then checked for relevant analyses available before the guidelines appeared. It is not a systematic review of EGPA therapy. No patient records or unpublished analyses were available.

We checked the steroid cutoff against the publisher's correction and the original trial. For the endpoint of remission at both weeks 36 and 48, [Terrier et al., Table 2](https://doi.org/10.1002/acr2.11571) prints placebo first within each stratum. [counts.csv](egpa-mirra/counts.csv) puts mepolizumab first. Each cell records a participant count, with no recorded positive history kept distinct from a negative test at a particular visit.

The check sums across strata and compares the totals with [Wechsler et al., Table 2](https://doi.org/10.1056/NEJMoa1702079). For each stratum it subtracts the placebo proportion from the mepolizumab proportion before rounding. These are crude differences. The paper also gives adjusted estimates and a separate ordinal endpoint for time in remission. Neither enters these calculations.

## An exploratory check of statistical resolution

The calculation below is original to this audit. It asks whether the crude treatment odds ratios for the binary endpoint differ by ANCA history. It does **not** test equality of absolute percentage point differences. The citation finding is independent of the statistical result.

[Zelen's exact test for equal odds ratios](https://support.sas.com/documentation/onlinedoc/stat/121/freq.pdf#page=130) conditions on each stratum's arm sizes and outcome totals, plus the combined number of remitters on mepolizumab. This lets us work with a zero cell without adding pseudo-counts. The null model assumes a common treatment odds ratio across strata, with independent participants and no other adjustment.

There are 7 remitters in the positive-history stratum and 17 in the other stratum. Of the 24 remitters, 22 received mepolizumab. Let x be the number of those 22 in the positive-history stratum. With only two placebo remitters, x can only be 5, 6 or 7.

| x | Positive history, drug / placebo remitters | No positive history, drug / placebo remitters | Conditional probability |
| ---: | ---: | ---: | ---: |
| 5 | 5 / 2 | 17 / 0 | 0.092992 |
| 6 | 6 / 1 | 16 / 1 | 0.495425 |
| 7 (observed) | 7 / 0 | 15 / 2 | 0.411584 |

For each allocation, count the ways of selecting remitters from the four arms. Here C(n,k) denotes a binomial coefficient.

```text
weight(x) = C(13,x) × C(13,7−x) × C(55,22−x) × C(55,x−5)
```

Under the common-odds-ratio model the shared odds factor has the same exponent (22) in each allocation, so it cancels when the weights are normalized. The probability-ordered two-sided p-value sums the probabilities no greater than that of the observed allocation. Using exact fractions for x = 5 and 7 gives **p = 0.504575** after rounding.

The smallest attainable p-value with these margins is 0.092992. Even if both placebo remitters had been in the other group relative to the observed allocation, this test could not have crossed 0.05. Other tests or different margins can have different resolution. This exercise cannot establish equivalence or rule out clinically important differences.

Run `python3 check.py` from this directory. The script uses only the Python standard library. All inputs are published aggregate counts.

## Questions for independent review

1. Check the published versions of both guidelines. Does either cite another source directly supporting its mepolizumab comparison? Distinguish the wording of recommendations from supporting discussion.
2. Find the fourth limitation and Tables S3–S4 of MIRRA. Is there a trial report or regulatory analysis with a direct comparison by **baseline** ANCA? Record the population, test timing, endpoint and effect scale.
3. Check the conference evidence and corrected Terrier article. Identify any reported treatment-by-ANCA interaction, including supplementary results. Distinguish this from two within-group comparisons.
4. Recompute the four cells from Table 2 before reading the script. Verify the placebo column order, the 22 and 2 totals, and the exact conditional probabilities. Explain which conclusions change if the odds and absolute scales disagree.
5. Look for published corrections or correspondence. A correction should identify the specific passage affected and link the version that supersedes it.

## Input data — counts.csv

```csv
anca_history,mepolizumab_remission,mepolizumab_total,placebo_remission,placebo_total
positive,7,13,0,13
no_positive_documented,15,55,2,55
```

## Reproduction script — check.py

```python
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
```
