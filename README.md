# Medical literature reviews

**One audit of two guidelines and the trial they cite.** This page includes the complete analysis, methods, data and code for readers who cannot open individual files.

[Audit folder](egpa-mirra/) · [Methods](egpa-mirra/METHODS.md) · [Remission at both visits](egpa-mirra/counts.csv) · [Time in remission](egpa-mirra/duration.csv) · [Python script](egpa-mirra/check.py)

---

# What did MIRRA report about ANCA status and mepolizumab response?

**Citation audit · 24 December 2026 · Open for review**

Two guidelines cite the 2017 MIRRA trial report when they describe no observed difference in response to mepolizumab by ANCA status. Follow that reference to the fourth limitation and the investigators say they **did not analyze outcomes by ANCA status**.

There is a better citation. A [2022 abstract](https://ard.bmj.com/content/81/Suppl_1/709) and [2023 analysis, Table 2](https://doi.org/10.1002/acr2.11571) report both primary outcomes from the same participants, grouped by **any positive ANCA test at or before baseline**. Both outcomes favored mepolizumab in both groups. How much the benefit differs between groups remains uncertain.

**Suggested clarification**

Cite the subgroup analysis directly, name the test window and distinguish benefit in both groups from equal benefit. The citation gap gives no reason to doubt MIRRA’s overall results, infer misconduct or change treatment.

## Follow the citations

MIRRA studied relapsing or refractory eosinophilic granulomatosis with polyangiitis (EGPA). ANCA are antineutrophil cytoplasmic antibodies. The question is whether the benefit of mepolizumab over placebo varies with these antibodies.

| Source | Where to look | What the passage supports |
| --- | --- | --- |
| [Hellmich et al., EULAR 2022 update](https://doi.org/10.1136/ard-2022-223764) | [Recommendation 2, discussion of ANCA testing](https://ard.bmj.com/content/annrheumdis/83/1/30.full.pdf#page=5), refs. 77–78 | The sentence describes “no differences in response to treatment” by ANCA status across two trials. Reference 78 points to MIRRA. The rituximab claim in ref. 77 is outside this review. |
| [Emmi et al., Nature Reviews Rheumatology](https://doi.org/10.1038/s41584-023-00958-w) | [p. 386, Statement 7, remission induction](https://www.nature.com/articles/s41584-023-00958-w.pdf#page=9), ref. 20 | “ANCA status did not influence response” is followed by a caveat about the low proportion of ANCA-positive participants (10%). |
| Same guideline | [p. 389, Statement 14, special populations and phenotypes](https://www.nature.com/articles/s41584-023-00958-w.pdf#page=12), ref. 20 | This passage says MIRRA did “not reveal any significant difference in response to mepolizumab” and repeats the 10% caveat. Statement 14 itself takes a cautious position on the evidence for different treatment strategies. |
| [Wechsler et al., NEJM (2017)](https://doi.org/10.1056/NEJMoa1702079) | [Discussion, fourth limitation](https://www.nejm.org/doi/full/10.1056/NEJMoa1702079) and [supplement, Tables S3–S4](https://www.nejm.org/doi/suppl/10.1056/NEJMoa1702079/suppl_file/nejmoa1702079_appendix.pdf#page=17) | With fewer than 10% positive at baseline, “analyses of outcomes according to ANCA status were not performed.” Table S3 gives participant characteristics. Table S4 gives subgroup outcomes for other variables. |

The issue is in the **supporting discussion**. A guideline can reasonably conclude that ANCA alone provides too little evidence to choose a treatment. The [2020 international consensus](https://doi.org/10.1164/rccm.202005-1628SO) takes that position and [explicitly notes the missing analysis](https://cris.maastrichtuniversity.nl/ws/files/77352782/Damoiseaux_2020_International_consensus_on_antineutrophil_cytoplasm.pdf#page=10). A reader following references 78 and 20 still cannot verify the specific comparison in the cited report.

## What was public when the guidelines appeared?

- **2022.** [EULAR abstract POS0836](https://ard.bmj.com/content/81/Suppl_1/709) and an [August conference abstract](https://www.egms.de/static/de/meetings/dgrh2022/22dgrh203.shtml) describe the post hoc analysis by ANCA history. Benjamin Terrier, David Jayne and Bernhard Hellmich coauthored POS0836, the full paper and the EULAR update.
- **2023.** The [full paper’s publication history](https://pmc.ncbi.nlm.nih.gov/articles/PMC10349249/pdf/#page=1) records submission on January 25 and acceptance on May 1. EULAR appeared online March 16, Emmi on May 9 and [Terrier et al.](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr2.11571?af=R) on June 13.

The authors may have used the primary citation as shorthand for the trial. The abstract and shared authorship make that plausible. The journal accepted the full paper after EULAR appeared. These dates and author lists cannot tell us which evidence either group used.

## Which patients counted as positive?

| Definition | Participants | Source |
| --- | ---: | --- |
| Positive at screening as reported by Terrier | 7 of 136, across both arms | Results before Table 1, six MPO and one PR3 |
| Positive at baseline, visit 2 | 13 of 136, seven on mepolizumab and six on placebo | MIRRA Table S3, baseline laboratory data |
| Positive at or before baseline | 26 of 136, 13 per arm | Terrier Methods and Table 2, current or previous MPO-ANCA or PR3-ANCA positivity |

MPO and PR3 refer to the antibody targets myeloperoxidase and proteinase 3. A prior positive test can place someone in the third row even if their baseline test was negative. The other 110 had no documented positive history. The rows can overlap and should never be added. [Steinfeld et al., Table I](https://api.repository.cam.ac.uk/server/api/core/bitstreams/8c0fe137-3e42-4e06-bcbc-eec9e5143420/content#page=3) use a screening label for 13. The aggregate reports do not resolve that discrepancy. All counts below use Terrier’s **history** definition. The 10% in Emmi corresponds approximately to the baseline proportion, while the history group accounts for 19%.

## Both primary outcomes

[Terrier et al., Table 2 in the corrected article](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr2.11571?af=R) reuses MIRRA participants. This is a post hoc subgroup analysis of one trial. Remission required a Birmingham Vasculitis Activity Score (BVAS) of zero and an oral glucocorticoid dose of at most 4 mg/day in prednisone equivalents.

### 1. Total time in remission over 52 weeks

Each cell gives **mepolizumab / placebo** counts. The treatment columns are reversed from the published table for consistency across this review.

| Accrued weeks | Positive history (13 per arm) | No positive history documented (55 per arm) | Combined (68 per arm) |
| --- | ---: | ---: | ---: |
| 0 | 4 / 10 | 28 / 45 | 32 / 55 |
| More than 0 to under 12 | 0 / 2 | 8 / 6 | 8 / 8 |
| 12 to under 24 | 4 / 0 | 5 / 3 | 9 / 3 |
| 24 to under 36 | 2 / 0 | 8 / 0 | 10 / 0 |
| 36 or more | 3 / 1 | 6 / 1 | 9 / 2 |

All five pooled rows match [MIRRA Table 2](https://doi.org/10.1056/NEJMoa1702079). For example, 5/13 versus 1/13 accrued at least 24 weeks in the positive-history group, and 14/55 versus 1/55 in the other group.

Using **all five categories**, Terrier reports adjusted odds ratios for longer remission of **21.06** (95% CI 2.65–167.18) with a positive history and **4.91** (2.04–11.81) without one. Both favor mepolizumab. The positive-history estimate is especially imprecise. An [approximate comparison](egpa-mirra/METHODS.md) of these odds ratios allows for a smaller or a larger effect in the positive-history group.

### 2. Remission at both week 36 and week 48

A participant could meet this endpoint even if remission lapsed between visits.

| Positive ANCA test at or before baseline | Mepolizumab | Placebo | Unadjusted difference |
| --- | ---: | ---: | ---: |
| Yes | 7/13 (53.8%) | 0/13 (0.0%) | +53.8 percentage points |
| No positive test documented | 15/55 (27.3%) | 2/55 (3.6%) | +23.6 percentage points |
| **Combined** | **22/68 (32.4%)** | **2/68 (2.9%)** | **+29.4 percentage points** |

The two **absolute treatment differences** are 30.2 percentage points apart, calculated from the unrounded counts. Comparing only the two mepolizumab percentages (53.8% and 27.3%) leaves out the placebo groups.

A separate [exploratory exact test](egpa-mirra/METHODS.md) of **equal treatment odds ratios** gives a two-sided p of 0.505. That p-value does **not** test the 30.2-point gap. With just two placebo remitters and the margins held fixed, only three allocations are possible. The observed allocation is already the most extreme in its direction and has conditional probability 0.412 under equal odds ratios.

Terrier reports treatment interaction analyses for BVAS and the Vasculitis Damage Index (VDI). We found no corresponding ANCA-history interaction test in the main paper. Neither our calculations nor the two favorable within-group comparisons establish equal effects.

## Reproduce or challenge the audit

Run `python3 check.py` in the audit folder with Python 3.8 or newer. Save [counts.csv](egpa-mirra/counts.csv) and [duration.csv](egpa-mirra/duration.csv) alongside [check.py](egpa-mirra/check.py). See [methods, regulatory sources and open questions](egpa-mirra/METHODS.md).

This AI-assisted review uses published aggregate results and has not undergone peer review. A direct baseline-ANCA comparison, a reported interaction analysis or a correction would help refine it. Please include a link, page or table, test timing and endpoint. Keep personal medical details out of public issues.

---

# Methods and independent review questions

## Scope and source checks

This [audit](egpa-mirra/README.md) follows two guideline references to one trial, MIRRA (MEA115921, NCT02020889). It asks what the cited report actually contains and what evidence a reader can find elsewhere. We checked the guidance, reference lists, primary report, subgroup appendix and subsequent analyses. We also searched for corrections, letters and public regulatory material using the titles, identifiers, ANCA, EGPA and mepolizumab. This targeted review through December 24, 2026 cannot rule out other analyses or unpublished material.

| Source checked | Result and limits |
| --- | --- |
| [MIRRA supplement, Tables S3–S4](https://www.nejm.org/doi/suppl/10.1056/NEJMoa1702079/suppl_file/nejmoa1702079_appendix.pdf#page=17) | S3 separates diagnostic characteristics from visit 2 laboratory data. S4 breaks down accrued remission by region, age, sex, race, baseline immunosuppressive therapy, disease duration, baseline eosinophil count and baseline VDI. ANCA is absent from S4. |
| [Steinfeld et al. (2019)](https://pubmed.ncbi.nlm.nih.gov/30578883/) | Table I groups participants by eosinophil count. Efficacy analyses cover eosinophil count, oral steroid dose and weight. A row for ANCA in a characteristics table cannot establish a treatment comparison. |
| [EMA Nucala assessment, p. 80](https://www.ema.europa.eu/en/documents/variation-report/nucala-h-c-003860-ii-0036-g-epar-assessment-report-variation_en.pdf#page=80) | The regulator requested primary outcomes by ANCA status. The public discussion mentions 26 historically positive and 12 positive during the study. These are separate time windows. We found no treatment effect table by baseline ANCA in that report. What the sponsor supplied privately remains unknown. |
| [Drugs@FDA, application 125526, supplement 4, December 12, 2017](https://www.accessdata.fda.gov/scripts/cder/daf/index.cfm?ApplNo=125526&event=overview.process) | The [approval letter](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2017/125526Orig1s004ltr.pdf) and [label §14.2](https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/125526s004lbl.pdf#page=18) provide no such breakdown. We could not verify a separate FDA statistical or clinical review for this indication. |
| [Terrier et al., corrected article](https://acrjournals.onlinelibrary.wiley.com/doi/10.1002/acr2.11571?af=R) | The October 12, 2023 correction concerns the ≤4 mg/day threshold in the abstract and Figure 1 legend. Table 2 and the statistical methods are the basis here. The journal mentions a supplementary study-team list. We could not inspect Appendix S1 directly, so the observation about missing ANCA interaction tests applies to the main article. |
| [Jayne et al. (2024), Methods, pp. 2–3](https://doi.org/10.1183/23120541.00509-2023) | Their co-primary subgroup analyses use refractory disease, immunosuppressant use, disease duration, prior relapses and oral steroid dose. They do not provide the missing baseline ANCA comparison. |

We found no correction or correspondence specifically amending the two guideline citations in the PubMed and publisher records searched. An earlier abstract or later publication helps interpret the clinical evidence, while the reader still needs a direct reference to find it.

## Reproduction

Run `python3 check.py` from this folder. The script uses the Python standard library. It reads [duration.csv](egpa-mirra/duration.csv) for accrued weeks and [counts.csv](egpa-mirra/counts.csv) for remission at both visits. Both files put mepolizumab first within each history group. [Terrier Table 2](https://doi.org/10.1002/acr2.11571) prints placebo first.

The script checks each group’s denominator, all five pooled duration categories and the two pooled remitter counts against [Wechsler Table 2](https://doi.org/10.1056/NEJMoa1702079). Pooled totals alone cannot detect every possible transcription error within groups. The two outcomes come from the same participants. They provide no independent replication. No patient-level data were available.

## Time in remission

Terrier used a proportional odds model across all five ordered categories. For the history analysis the model includes treatment, baseline prednisone dose and baseline BVAS, omitting region. Its odds ratios describe the odds of reaching a higher category across cut points. The five categories retain more information than a single 24-week cutoff. We sum the last two rows only to illustrate the counts at that cutoff.

### Exploratory comparison from published summaries

The fitted odds ratios and 95% confidence limits come from Terrier Table 2. We cannot refit the adjusted models from counts. To illustrate precision, we apply the [Altman and Bland approach](https://doi.org/10.1136/bmj.326.7382.219) to the two published estimates. This calculation is ours.

1. Divide the odds ratio with a positive history by the odds ratio without one, 21.06 / 4.91 = **4.29**.
2. Approximate each log-scale standard error as `ln(upper / lower) / (2 × 1.96)` using 2.65–167.18 and 2.04–11.81.
3. For independent subgroup estimates, add the two variances and take the square root. Exponentiate the log ratio plus and minus 1.96 times that standard error.

The approximate **95% interval is 0.45 to 40.72**. It includes 1 and allows substantial differences in either direction. This illustration assumes independent fits to disjoint groups, comparable adjustment and approximately normal log estimates with symmetric log intervals. Shared fitted parameters could invalidate the independence assumption. Sparse counts and rounding also limit accuracy. A patient-level interaction model would be preferable.

## Remission at both visits

For each history group we subtract the placebo proportion from the mepolizumab proportion, then compare these crude differences using unrounded counts. The result is **+30.2 percentage points**. It is descriptive. The following test considers a different effect scale, the treatment odds ratio. Its p-value cannot be assigned to that absolute gap or to duration of remission.

### Exploratory exact calculation

[Zelen's exact test for equal odds ratios](https://doi.org/10.1093/biomet/58.1.129) conditions on each stratum's arm sizes and outcome totals, plus the combined number of remitters on mepolizumab. This lets us work with a zero cell without adding pseudo-counts. The null model assumes a common treatment odds ratio across strata, with independent participants and no other adjustment.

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

Under the common-odds-ratio model the shared odds factor has the same exponent (22) in each allocation, so it cancels when the weights are normalized. The [probability-ordered two-sided p-value](https://support.sas.com/documentation/onlinedoc/stat/141/freq.pdf#page=150) sums the probabilities no greater than that of the observed allocation. Using exact fractions for x = 5 and 7 gives **p = 0.504575** after rounding.

The integer weights reduce to 4563, 24310 and 20196 respectively. The observed x = 7 is the largest possible value. Its upper-tail probability is **0.411584**, the probability of that single allocation under the conditional null. The smallest attainable two-sided p-value, **0.092992**, occurs at the opposite end, x = 5. There the other group has zero placebo remitters. Even at x = 5, the positive-history group would still have more remitters on mepolizumab than placebo (5/13 versus 2/13). What reverses is the ordering of the two groups’ treatment odds ratios.

This test cannot reach 0.05 with these specific margins. That limitation does not extend to every analysis of MIRRA. It provides no evidence of equivalence. Both exploratory calculations are separate from the citation check.

## Questions for independent review

1. Can you locate a direct comparison by **baseline** ANCA? Identify the test window, outcome, interaction estimate and uncertainty. A count of positive tests alone cannot answer this.
2. Do the supplementary material, regulatory submissions, corrections or letters give a different account? Please provide the source, page and table.
3. Can you reconcile the screening and visit 2 labels, including the 7, 12, 13 and 26 counts across sources?
4. Verify the subgroup cells against Terrier before pooling. Check the order of treatment arms, both outcome totals and the three exact weights. Is there evidence that the adjusted duration estimates share fitted parameters?

---

# Reproduction files

Save the following three files in one directory and run `python3 check.py` there.

## counts.csv

```csv
anca_history,mepolizumab_remission,mepolizumab_total,placebo_remission,placebo_total
positive,7,13,0,13
no_positive_documented,15,55,2,55
```

## duration.csv

```csv
weeks,positive_mepolizumab,positive_placebo,no_positive_documented_mepolizumab,no_positive_documented_placebo
0,4,10,28,45
>0 to <12,0,2,8,6
12 to <24,4,0,5,3
24 to <36,2,0,8,0
>=36,3,1,6,1
```

## check.py

```python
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
```
