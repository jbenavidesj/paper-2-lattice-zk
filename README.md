# Paper 2 — Direct Enumeration of Compatible Modular Differences

This private repository contains the manuscript, mathematical model, SageMath implementation, canonical finite-instance data, and validation records for:

**Direct Enumeration of Compatible Modular Differences under Finite-Support Conditions**

## Project layout

- `Paper2-ADCE/manuscript/` — IEEEtran master source, Sections II–VI, and canonical tables.
- `Paper2-ADCE/model/` — frozen matrices and scalar-opening model.
- `Paper2-ADCE/algorithms/` — direct enumeration and image-class aggregation.
- `Paper2-ADCE/experiments/` — canonical CSV and reproducible SageMath runners.
- `Paper2-ADCE/tests/` — unit tests.
- `Paper2-ADCE/validation/` — mathematical, statistical, implementation, literature, and data-audit records.
- `.github/workflows/paper2-ieee-typeset.yml` — automated IEEEtran PDF build for the review branch.

## Reproduce the experiment

From the repository root, with SageMath installed:

```bash
sage Paper2-ADCE/tests/unit_tests.sage
sage Paper2-ADCE/experiments/run_experiments.sage
```

The experiment runner checks agreement between direct enumeration and image aggregation across the 112 canonical configuration–pair records. It can write a newly computed CSV; the committed `experiments/experiment_data.csv` remains the canonical reported dataset.

For a self-contained SageMathCell validation, open `Paper2-ADCE/experiments/sagecell_full_validation.sage` and evaluate its contents in a worksheet.

## Compile the manuscript

From `Paper2-ADCE/manuscript/`:

```bash
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
```

The GitHub Actions workflow performs this two-pass build and uploads the PDF, extracted text, and logs as a workflow artifact. Build products are not committed to the source tree.

## Frozen experimental scope

The canonical experiment uses (q=17), (R=2), eight three-bit messages, all 28 unordered message pairs, and four configurations (112 records). Results are specific to this finite instance. They are not a cryptographic security proof, an independent third-party replication, or a universal performance claim.

## Development status

The review branch is the active working line for Paper 2. The default `main` branch is kept separate from the manuscript review work. Consult the dated reports in `Paper2-ADCE/validation/` for the scope and results of each audit.
