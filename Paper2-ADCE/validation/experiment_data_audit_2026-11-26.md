# Experimental data and statistical audit — 2026-11-26

## Scope and method

The canonical CSV `experiments/experiment_data.csv` was fetched from the repository and parsed independently. All reported statistics were recomputed from its 112 rows. This audit did not rerun the SageMath experiment engine; it verifies internal arithmetic, table summaries, and consistency of the statistical summaries with the canonical CSV.

## Structural checks

- 112 data rows, exactly 28 message pairs and four configurations.
- Exactly one row for each pair/configuration combination (112 unique keys).
- 28 rows per configuration.
- All rows carry `DIRECT_IMAGE_MATCH`.
- The support-count supplement contains 112 rows and one matching pair/configuration key for each canonical record. For pairs 1–14 the support counts are sourced from the seven SageMathCell batch exports; for pairs 15–28 they match both the canonical CSV and batch exports.
- The canonical CSV intentionally has 56 blank support-count cells (both support fields for pairs 1–14). This is documented and is not a missing-result error; the supplement preserves the recovered values without altering the canonical dataset.

## Recomputed H2 and inequalities

For every row, recomputed
[
H_2^{*}=log_2(M^2/Q)
]
agrees with the CSV H2 to within (10^{-12}). Every row also satisfies
[
1le M^2/Qle S,qquad mu_{max}le M.
]
No invalid zero-mass row occurs in this data set. All 112 H2 values are defined and all 112 rows satisfy the inequalities.

## Recomputed descriptive summaries

Sample standard deviations (denominator (n-1)) and medians were used.

| Configuration | H2 mean | Median | Sample SD | Min | Max |
|---|---:|---:|---:|---:|---:|
| STAR | 4.997113 | 5.053102 | 0.386353 | 4.227841 | 5.553066 |
| CONVENTIONAL | 4.777406 | 4.890392 | 0.593685 | 3.386680 | 5.685840 |
| HYBRID_A | 4.899172 | 4.890392 | 0.417215 | 4.153684 | 5.687208 |
| HYBRID_B | 4.890102 | 5.105213 | 0.558865 | 3.572922 | 5.540994 |

The H2 summaries match the manuscript table to the displayed precision. The means and other displayed summaries of M, Q, S, and mu_max in the canonical table were also recomputed from the same 28 rows and agree to the displayed precision.

## Recomputed factorial effects

For each pair, using the manuscript's coding (h_{00}=mathrm{CONVENTIONAL}), (h_{11}=mathrm{STAR}), (h_{10}=mathrm{HYBRID_A}), and (h_{01}=mathrm{HYBRID_B}), the contrasts were recalculated. The results are:

| Effect | Mean | Median | Sample SD | Min | Max | Positive/Negative/Zero |
|---|---:|---:|---:|---:|---:|---:|
| E1 | 0.114389 | 0.000000 | 0.271693 | -0.238086 | 0.888883 | 13/8/7 |
| E2 | 0.105319 | 0.079074 | 0.242166 | -0.246932 | 0.580306 | 16/11/1 |
| E12 | -0.007377 | 0.000000 | 0.022172 | -0.059638 | 0.039230 | 7/13/8 |

The 95% one-sample t confidence intervals recompute to:
- E1: [0.009037, 0.219740]
- E2: [0.011417, 0.199221]
- E12: [-0.015975, 0.001220]

These agree with the manuscript table.

## Rank, top-place, and pairwise summaries

Using average ranks for exact ties:
- Mean ranks: STAR 2.2143; HYBRID_A 2.3929; HYBRID_B 2.6071; CONVENTIONAL 2.7857.
- Unique first places: STAR 8; CONVENTIONAL 2; HYBRID_A 5; HYBRID_B 5.
- Top-place appearances including ties: STAR 12; CONVENTIONAL 6; HYBRID_A 10; HYBRID_B 8.
- 20 pairs have a unique first place and eight have a shared first place.
- All six pairwise win/loss/tie counts match the manuscript table.

Spearman correlations, recomputed as Pearson correlations of average ranks, are:
| | STAR | CONVENTIONAL | HYBRID_A | HYBRID_B |
|---|---:|---:|---:|---:|
| STAR | 1.000000 | 0.804494 | 0.827965 | 0.955867 |
| CONVENTIONAL | 0.804494 | 1.000000 | 0.947152 | 0.847091 |
| HYBRID_A | 0.827965 | 0.947152 | 1.000000 | 0.799069 |
| HYBRID_B | 0.955867 | 0.847091 | 0.799069 | 1.000000 |

The mean of the six off-diagonal correlations is 0.863606. These values agree with the manuscript table.

## Inferential statistics limitation

The CSV and manuscript table contain Holm-adjusted p-values 0.087973, 0.087973, and 0.089627 for E1, E2, and E12, respectively. The corresponding unadjusted p-values are recorded in the project analysis notes as 0.034417, 0.029324, and 0.089627. The present audit independently recomputed the effects, sample standard deviations, and t confidence intervals, but did not independently recompute the t-test p-values and Holm adjustment in this run. Thus, the p-value entries remain consistent with the prior analysis record but are not newly independently verified here. The manuscript's conservative conclusion—no effect significant after Holm correction at family-wise 0.05—should be retained.

## Manuscript correction

The main manuscript contained four doubled LaTeX escapes in the introduction: one `\\\\tau` and three `\\\\cite` command forms. They have been corrected to standard single-backslash LaTeX commands and the updated file was fetched from GitHub for verification.

## Conclusion

No arithmetic inconsistency was found in the 112 canonical rows, H2 values, stated inequalities, descriptive summaries, factorial effect summaries, confidence intervals, mean ranks, tie-aware first-place counts, pairwise comparisons, or Spearman correlations. The p-values have not been independently recomputed in this audit and should remain explicitly qualified as inherited from the previous analysis. The audit validates the internal consistency of the finite experiment record, not the generality of the scientific conclusions.
