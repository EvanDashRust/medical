# Methods and independent review questions

## Scope

This targeted check follows the two mepolizumab citations identified in the [audit](README.md). The review compared each passage against the reference list, the original MIRRA report and its subgroup appendix, then checked for relevant analyses available before the guidelines appeared. It is not a systematic review of EGPA therapy. No patient records or unpublished analyses were available.

We checked the steroid cutoff against the publisher's correction and the original trial. For the endpoint of remission at both weeks 36 and 48, [Terrier et al., Table 2](https://doi.org/10.1002/acr2.11571) prints placebo first within each stratum. [counts.csv](counts.csv) puts mepolizumab first. Each cell records a participant count, with no recorded positive history kept distinct from a negative test at a particular visit.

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
