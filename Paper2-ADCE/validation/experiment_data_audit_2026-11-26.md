# Experimental data and statistical audit — 2026-11-27

## Scope and method

The canonical CSV `experiments/experiment_data.csv` was independently parsed and all reported arithmetic and inferential summaries were recomputed from its 112 rows. This audit verifies internal arithmetic, table summaries, and statistical calculations. It does not rerun the SageMath experiment engine.

## Structural checks

- 112 data rows, exactly 28 message pairs and four configurations.
- Exactly one row for each pair/configuration combination (112 unique keys).
- 28 rows per configuration.
- All rows carry `DIRECT_IMAGE_MATCH`.
- The support-count supplement contains 112 rows and one matching pair/configuration key for each canonical record.
- The canonical CSV intentionally has 56 blank support-count cells (both support fields for pairs 1–14). The supplement preserves recovered values without altering the canonical dataset.

## Recomputed H2 and inequalities

For every row, recomputed (H_2=\log_2(M^2/Q)) agrees with CSV H2 to within (10^{-12}). Every row satisfies (1\le M^2/Q\le S) and (mu_{\max}\le M). No zero-mass row occurs; all 112 entropies are defined.

## Recomputed descriptive summaries

Sample standard deviations (denominator (n-1)) and medians were used.

| Configuration | H2 mean | Median | Sample SD | Min | Max |
|---|---:|---:|---:|---:|---:|
| STAR | 4.997113 | 5.053102 | 0.386353 | 4.227841 | 5.553066 |
| CONVENTIONAL | 4.777406 | 4.890392 | 0.593685 | 3.386680 | 5.685840 |
| HYBRID_A | 4.899172 | 4.890392 | 0.417215 | 4.153684 | 5.687208 |
| HYBRID_B | 4.890102 | 5.105213 | 0.558865 | 3.572922 | 5.540994 |

The H2 summaries and the displayed summaries of M, Q, S, and mu_max agree with the manuscript tables to displayed precision.

## Recomputed factorial effects and paired tests

For each of the 28 unordered message pairs, the manuscript's coding was used: (h_{00}=\mathrm{CONVENTIONAL}), (h_{11}=\mathrm{STAR}), (h_{10}=\mathrm{HYBRID\_A}), and (h_{01}=\mathrm{HYBRID\_B}). Each factorial contrast is therefore based on 28 paired values, not 112 independent observations; the one-sample tests have (df=27).

| Effect | Mean | Sample SD | t | Two-sided p | Holm-adjusted p |
|---|---:|---:|---:|---:|---:|
| E1 | 0.114389 | 0.271693 | 2.227833 | 0.034417 | 0.087973 |
| E2 | 0.105319 | 0.242166 | 2.301294 | 0.029324 | 0.087973 |
| E12 | -0.007377 | 0.022172 | -1.760621 | 0.089627 | 0.089627 |

The two-sided p-values were recomputed from the paired-contrast t statistics with 27 degrees of freedom. Holm adjustment was recomputed across the three two-sided tests. None is significant at the 5% family-wise level.

Pointwise 95% one-sample t confidence intervals (not simultaneous intervals) are:
- E1: [0.009037, 0.219740]
- E2: [0.011417, 0.199221]
- E12: [-0.015975, 0.001220]

These agree with the manuscript table. Holm controls the family-wise error rate for the three tests; the pointwise confidence intervals are not Holm-adjusted simultaneous intervals.

## Rank, top-place, and pairwise summaries

Using average ranks for exact ties:
- Mean ranks: STAR 2.2143; HYBRID_A 2.3929; HYBRID_B 2.6071; CONVENTIONAL 2.7857.
- Unique first places: STAR 8; CONVENTIONAL 2; HYBRID_A 5; HYBRID_B 5.
- Top-place appearances including ties: STAR 12; CONVENTIONAL 6; HYBRID_A 10; HYBRID_B 8.
- 20 pairs have a unique first place and eight have a shared first place.
- All six pairwise win/loss/tie counts match the manuscript table.

Spearman correlations, computed as Pearson correlations of average ranks, are:
| | STAR | CONVENTIONAL | HYBRID_A | HYBRID_B |
|---|---:|---:|---:|---:|
| STAR | 1.000000 | 0.804494 | 0.827965 | 0.955867 |
| CONVENTIONAL | 0.804494 | 1.000000 | 0.947152 | 0.847091 |
| HYBRID_A | 0.827965 | 0.947152 | 1.000000 | 0.799069 |
| HYBRID_B | 0.955867 | 0.847091 | 0.799069 | 1.000000 |

The mean of the six off-diagonal correlations is 0.863606. The Friedman statistic is 3.31818 with p=0.34512 and Kendall's W=0.03950. These values agree with the manuscript tables.

## Interpretation and scope

The numerical results are descriptive for the specified fixed finite instance. The paired contrasts show nominal unadjusted p-values below 0.05 for E1 and E2, but neither remains significant after Holm correction. The audit validates arithmetic and internal consistency; it does not establish a general performance advantage, a cryptographic security property, or independent third-party replication.

## Conclusion

No arithmetic inconsistency was found in the canonical rows, entropy values, inequalities, descriptive summaries, factorial contrasts, p-values, Holm adjustment, confidence intervals, ranks, pairwise comparisons, or Spearman correlations. The inferential conclusion remains: no factorial effect is statistically significant after Holm correction at the 5% family-wise level.
