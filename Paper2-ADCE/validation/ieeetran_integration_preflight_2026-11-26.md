# IEEEtran integration preflight — 2026-11-26

## Scope
Reviewed the main IEEEtran source, Sections II–VI, and the canonical tables source directly from the repository. This is a source-level preflight, not a successful PDF build.

## Checks completed
- Main file includes Sections II–VI in order and includes the canonical tables through Section V.
- The six section labels and the table labels referenced in Section V are present in the inspected sources.
- The main file has 12 bibliography items; citations used in the inspected manuscript have corresponding bibliography keys.
- The fixed model parameters and sign convention in Section II are consistent with the frozen project specification.
- The algorithm in Section IV was corrected to use the command capitalization expected by `algpseudocode` (`\Require`, `\Ensure`, `\State`, `\If`, `\ForAll`, `\EndIf`, `\EndFor`, `\Return`).
- A malformed doubled backslash in the Section IV storage-complexity prose was corrected to `n_{\max}`.

## Outstanding items
- A complete `pdflatex` build and visual PDF inspection have **not** been performed. The source files are in a private GitHub repository and were not staged together in the local TeX build environment during this preflight.
- Author identity/affiliation and corresponding-author details remain TODO in the main file.
- The final title and abstract still require author approval.
- Re-run the build twice after staging the complete manuscript directory, then inspect overfull boxes, float placement, bibliography/citation resolution, and page breaks.
- Independently recompute the one-sample p-values and Holm adjustment before treating the inferential table as fully audited.

## Reproducible build command
From `Paper2-ADCE/manuscript/`:

```sh
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
```

The second pass resolves cross-references. Preserve the resulting `.log` file with the PDF for review.
