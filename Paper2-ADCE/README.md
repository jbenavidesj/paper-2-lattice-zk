# Paper 2 — ADCE experiments

This directory contains the canonical experimental materials for Paper 2.

## Scope

- Prime: q = 17
- Integration regime: R = 2
- Message set: the eight three-bit vectors in {0,1}^3
- Unordered message pairs: 28
- Configurations: STAR, CONVENTIONAL, HYBRID_A, HYBRID_B
- Configuration–pair records: 112

The canonical data were cross-checked using direct compatibility enumeration and image aggregation. Both procedures agreed on M, Q, S, mu_max, and H2 for all 112 configuration–pair records. Earlier exploratory data are excluded from this canonical dataset.

## Contents

- `manuscript/Paper2_Section_V_revised.tex`: experimental evaluation.
- `manuscript/Paper2_Section_VI_revised.tex`: mathematical and computational validation.
- `manuscript/Paper2_canonical_tables.tex`: four LaTeX tables referenced by Section V.
- `experiments/experiment_data.csv`: canonical 112-record dataset. The message vectors are stored as three-character binary strings (for example, `010`).
- `experiments/sagecell_full_validation.sage`: self-contained validation script for SageMathCell; it embeds the frozen model and both algorithms, so no separate files are required in the worksheet.

## LaTeX integration

Place the two section files and the table file in the same manuscript source directory. Include Section V with:

```latex
\input{Paper2_Section_V_revised.tex}
```

Include Section VI with:

```latex
\input{Paper2_Section_VI_revised.tex}
```

The main manuscript must provide the IEEEtran document class and any packages required by its other sections. This directory is a component package, not yet a complete standalone manuscript.

## Data fields

The CSV contains:

- `pair`: index of the unordered message pair (1–28).
- `message_1`, `message_2`: three-bit message vectors.
- `configuration`: one of the four configurations.
- `parameters`: four scalar parameters used for the record.
- `M`: compatible-pair mass.
- `Q`: sum of squared compatible weights.
- `S`: number of compatible pairs.
- `mu_max`: maximum compatible weight.
- `H2`: collision entropy, computed as log2(M^2/Q).
- `support1`, `support2`: support sizes when supplied in the source record; blank entries are intentionally left blank.
- `validation`: cross-method validation label.

The experiments are finite-instance evaluations. They are not, by themselves, a cryptographic security proof or a universal performance claim.

## Reproducing the computation in SageMathCell

The repository is private during development, so SageMathCell cannot fetch its files anonymously from GitHub. Open `experiments/sagecell_full_validation.sage`, copy the complete source into one SageMathCell worksheet, and evaluate it. The script is self-contained and does not call GitHub or require Actions.

The expected final confirmation is:

```text
VALIDATION: 112 records; 28 pairs; 4 configurations — PASS
```

The script also prints the opening-count vector and two endpoint records as quick diagnostics. This execution has not been claimed as completed until its output is returned and checked.

For a local SageMath installation, load the modular files in dependency order using the `load(...)` commands in `experiments/run_experiments.sage`, then call `run_canonical_experiments()`. To write a newly computed CSV, call `write_experiment_csv(rows)`.

## Validation record

The seven-batch execution summary and canonical CSV structural audit are documented in `validation/batch_validation_report_2026-11-26.md`. The report distinguishes the successful batch PASS outputs and structural CSV checks from the still-pending independent row-by-row comparison of all 112 batch outputs.
