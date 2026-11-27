# Paper 2 — ADCE experiments

This directory contains the canonical experimental materials for Paper 2.

## Scope

- Prime: q = 17
- Integration regime: R = 2
- Message set: the eight three-bit vectors in {0,1}^3
- Unordered message pairs: 28
- Configurations: STAR, CONVENTIONAL, HYBRID_A, HYBRID_B
- Configuration–pair records: 112

The canonical data were cross-checked using direct compatibility enumeration and image aggregation. Both procedures agreed on M, Q, S, mu_max, and H2 for all 112 configuration–pair records. The seven SageMathCell batch exports (four pairs per batch) were then reconciled row by row against the canonical CSV: 112/112 records matched, with zero discrepancies. Earlier exploratory data are excluded from this canonical dataset.

## Contents

- `manuscript/Paper2_Section_V_revised.tex`: experimental evaluation.
- `manuscript/Paper2_Section_VI_revised.tex`: mathematical and computational validation.
- `manuscript/Paper2_canonical_tables.tex`: four LaTeX tables referenced by Section V.
- `experiments/experiment_data.csv`: canonical 112-record dataset. The message vectors are stored as three-character binary strings (for example, `010`). This file remains the authoritative source for the reported experimental metrics.
- `validation/experiment_support_counts_2026-11-26.csv`: supplemental 112-record ledger of `support1` and `support2`. For pairs 1–14, support counts were recovered from the corresponding SageMathCell batch exports; for pairs 15–28, they were taken from the canonical CSV and matched against the batch exports. This supplement does not replace or modify the canonical dataset.
- `experiments/sagecell_full_validation.sage`: self-contained validation script for SageMathCell; it embeds the frozen model and both algorithms, so no separate files are required in the worksheet.
- `validation/full_batch_export_reconciliation_2026-11-26.md`: row-by-row reconciliation report for all seven batch exports.

## Related literature review

A preliminary literature review and novelty-positioning note is maintained at `validation/related_literature_review_2026-11-26.md`. It covers sparse convolution, additive combinatorics, entropy, and the scope of the current contribution. This review is preliminary and is not a claim of exhaustive prior-art coverage.

## Expanded finite-field and additive-energy review

The literature review now includes Lucas Reis on structured linear-equation solution counts over finite fields; Zhuang, Cheng, and Wen on representation counts for linear equations over prime finite fields; Bagshaw and Shparlinski on energy bounds and bilinear forms; and Walk, Jung, and Pfander on sparse-convolution stability. See `validation/related_literature_review_2026-11-26.md`. The closest conceptual comparison is to finite-field representation counts, but the present paper's distinction is bounded integer difference supports plus exact centered-lift recovery and equivalence of two weighted-statistic computations.

## Experimental data and statistical audit

The independent arithmetic audit is recorded in `validation/experiment_data_audit_2026-11-26.md`. It recomputes H2, the Cauchy–Schwarz bounds, descriptive statistics, factorial effects and confidence intervals, tie-aware rankings, pairwise comparisons, and Spearman correlations from all 112 canonical rows. It confirms the manuscript tables to displayed precision. The p-values and Holm adjustment were not independently recomputed in this audit and remain qualified as inherited from the prior analysis.

## Mathematical and implementation audit

The source-level audit is recorded in `validation/mathematical_implementation_audit_2026-11-26.md`. It checks the opening-difference construction, the four image-class aggregation identities, the direct enumeration conditions, entropy conventions, parameter assignment, and the scope of the 112-record reconciliation. It also corrects the direct algorithm's time-space tradeoff wording in Sections IV and VI. The audit did not rerun all 112 experiments.

## LaTeX integration

The integrated IEEEtran master draft is `manuscript/Paper2_ADCE_main.tex`. It inputs Sections II–VI in order; Section V inputs `Paper2_canonical_tables.tex`. Keep all these files in the same manuscript directory.

Compile locally from `Paper2-ADCE/manuscript/` with two LaTeX passes:

```bash
pdflatex Paper2_ADCE_main.tex
pdflatex Paper2_ADCE_main.tex
```

The master file is an integration draft, not yet a submission-ready source. It contains explicit TODO markers for author/affiliation, final editorial review of title and abstract, and final IEEE formatting. Twelve bibliographic entries are now included in the master file, covering Rényi entropy, Holm adjustment, Spearman rank correlation, hash-table analysis, sparse convolution, additive combinatorics, and finite-field solution-counting antecedents. A LaTeX compilation has not yet been run.

## Data fields

The canonical CSV contains:

- `pair`: index of the unordered message pair (1–28).
- `message_1`, `message_2`: three-bit message vectors.
- `configuration`: one of the four configurations.
- `parameters`: four scalar parameters used for the record.
- `M`: compatible-pair mass.
- `Q`: sum of squared compatible weights.
- `S`: number of compatible pairs.
- `mu_max`: maximum compatible weight.
- `H2`: collision entropy, computed as log2(M^2/Q).
- `support1`, `support2`: support sizes where recorded in the canonical source; blank entries are intentionally left blank. The supplemental support-count ledger provides support sizes for all 112 records.
- `validation`: cross-method validation label.

The experiments are finite-instance evaluations. They are not, by themselves, a cryptographic security proof or a universal performance claim.

## Reproducing the computation in SageMathCell

The repository is private during development, so SageMathCell cannot fetch its files anonymously from GitHub. Open `experiments/sagecell_full_validation.sage`, copy the complete source into one SageMathCell worksheet, and evaluate it. The script is self-contained and does not call GitHub or require Actions.

The full computation was completed in seven batches of four message pairs (16 evaluations per batch). Each batch returned a PASS result, and the seven exported datasets were reconciled against the canonical CSV with 112/112 records matching and zero discrepancies. The reconciliation report records the fields compared and the support-count provenance.

For a local SageMath installation, load the modular files in dependency order using the `load(...)` commands in `experiments/run_experiments.sage`, then call `run_canonical_experiments()`. To write a newly computed CSV, call `write_experiment_csv(rows)`.

## Validation record and scope

The report `validation/full_batch_export_reconciliation_2026-11-26.md` documents the seven completed batches and the row-by-row comparison against the canonical CSV. All 112 records carry the `DIRECT_IMAGE_MATCH` validation label. Integer fields were compared exactly; H2 values matched to the precision represented in the CSV. Support counts for pairs 15–28 were also compared and matched; counts for pairs 1–14 were recovered from the batch exports and preserved in the supplemental ledger.

This establishes computational reproducibility and data consistency for the specified finite instance and implementation. It is not an independent third-party replication, nor does it prove broader mathematical or cryptographic claims.
