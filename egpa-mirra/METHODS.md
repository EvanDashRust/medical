# Methods and independent review questions

## Scope and source checks

This [audit](README.md) follows two guideline references to one trial, MIRRA (MEA115921, NCT02020889). It asks what the cited report actually contains and what evidence a reader can find elsewhere. We checked the guidance, reference lists, primary report, subgroup appendix and subsequent analyses. We also searched for corrections, letters and public regulatory material using the titles, identifiers, ANCA, EGPA and mepolizumab. This targeted review through December 24, 2026 cannot rule out other analyses or unpublished material.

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

Run `python3 check.py` from this folder. The script uses the Python standard library. It reads [duration.csv](duration.csv) for accrued weeks and [counts.csv](counts.csv) for remission at both visits. Both files put mepolizumab first within each history group. [Terrier Table 2](https://doi.org/10.1002/acr2.11571) prints placebo first.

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
