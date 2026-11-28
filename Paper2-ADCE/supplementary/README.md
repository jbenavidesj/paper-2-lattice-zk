# Paper 2 — Supplementary Reproducibility Package

This directory documents the author-prepared supplementary package for the manuscript:

**Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions**

## Contents of the downloadable archive

- `experiments/experiment_data.csv`: canonical 112-row dataset (28 unordered message pairs × 4 configurations).
- `validation/experiment_support_counts_2026-11-26.csv`: support-count ledger used in the data audit.
- `experiments/run_experiments.sage`: canonical experiment runner.
- `experiments/sagecell_full_validation.sage`: self-contained SageMathCell validation script.
- `tests/unit_tests.sage`: lightweight unit tests.
- `model/matrices.sage` and `model/scalar_openings.sage`: frozen model definitions.
- `algorithms/image_aggregation.sage` and `algorithms/direct_enumeration.sage`: the two compared counting procedures.

The archive deliberately excludes the manuscript PDF and its LaTeX source; those are maintained as separate submission files.

## Reproduction

From the repository root, with SageMath installed:

```bash
sage Paper2-ADCE/tests/unit_tests.sage
sage Paper2-ADCE/experiments/run_experiments.sage
```

For the self-contained route, paste the complete contents of `experiments/sagecell_full_validation.sage` into a SageMathCell worksheet and evaluate it.

## Scope and interpretation

The canonical dataset covers the fixed finite instance (q=17), (R=2), eight three-bit messages, all 28 unordered message pairs, and four configurations. The runner checks agreement between direct enumeration and image aggregation for the 112 configuration–pair evaluations.

These materials support reproducibility of the reported finite-instance computations. They do not constitute a cryptographic security proof, an independent third-party replication, or a universal performance claim. No hardware benchmark or runtime/memory comparison is supplied.

## Integrity

The package workflow validates the CSV row count and the expected pair/configuration coverage before creating the archive. The workflow artifact is generated from the review branch and is intended for author inspection before any journal upload.
