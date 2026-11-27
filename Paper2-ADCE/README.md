# Paper 2 — ADCE research package

This directory contains the source and reproducibility materials for **Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions**.

## Frozen experiment

- Prime modulus: (q=17)
- Opening bound: (R=2)
- Message set: all eight three-bit vectors
- Unordered message pairs: 28
- Configurations: STAR, CONVENTIONAL, HYBRID_A, HYBRID_B
- Total records: 112

The canonical dataset is `experiments/experiment_data.csv`. It records the 112 configuration–pair evaluations. The two implementations (direct enumeration and image-class aggregation) agree on every reported record. The supplemental file `validation/experiment_support_counts_2026-11-26.csv` preserves support sizes for all records, including entries intentionally blank in the canonical CSV.

## Directory map

- `manuscript/Paper2_ADCE_main.tex`: integrated IEEEtran master source.
- `manuscript/Paper2_Section_II_system_model.tex` through Sections III–VI: section sources included by the master.
- `manuscript/Paper2_canonical_tables.tex`: canonical LaTeX tables.
- `model/`: frozen matrices and scalar-opening definitions.
- `algorithms/`: direct enumeration and image aggregation.
- `experiments/experiment_data.csv`: canonical 112-row dataset.
- `experiments/run_experiments.sage`: local reproducibility runner.
- `experiments/sagecell_full_validation.sage`: self-contained SageMathCell validation.
- `tests/unit_tests.sage`: lightweight model and algorithm tests.
- `validation/`: dated audit reports and supplemental support-count ledger.

## Reproduction

From the repository root, with SageMath installed:

```bash
sage Paper2-ADCE/tests/unit_tests.sage
sage Paper2-ADCE/experiments/run_experiments.sage
```

The experiment runner computes all 112 records and checks equality of the direct and image-aggregation statistics before returning the rows. To export a newly computed dataset, call `write_experiment_csv(rows)` in SageMath. This writes a separate file by default and does not overwrite the canonical CSV.

For SageMathCell, copy the complete contents of `experiments/sagecell_full_validation.sage` into one worksheet and evaluate it. The script is self-contained.

## Compile the IEEEtran manuscript

From `Paper2-ADCE/manuscript/`:

```bash
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
```

The repository workflow performs the two-pass build and uploads the PDF, extracted text, and logs as an Actions artifact. The generated PDF is intentionally not committed as a source file; use the artifact corresponding to the exact branch commit.

## Validation and interpretation

The validation reports document mathematical conditions, implementation correspondence, batch-export reconciliation, manuscript consistency, statistical analysis, and literature positioning. The experiment is exhaustive only for the stated finite instance. It is not an independent third-party replication, a cryptographic security proof, or evidence of universal performance superiority.

The manuscript's current build and review status must be taken from the latest GitHub Actions run and commit, not from older preflight notes.
