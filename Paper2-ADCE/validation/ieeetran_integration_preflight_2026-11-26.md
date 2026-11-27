# IEEEtran integration preflight — 2026-11-26

## Scope
Reviewed the IEEEtran master source, Sections II–VI, and the canonical tables source directly from the repository. This is a static source-level preflight, not a successful PDF build.

## Verified structure
- The master includes Sections II, III, IV, V, and VI exactly once and in order.
- Section V includes the canonical tables source.
- All 12 unique labels are defined exactly once.
- All 7 unique cross-references resolve to labels in the inspected source set.
- All 12 citation keys used by the manuscript have matching bibliography entries in the master.
- No missing citation keys, missing cross-reference labels, or duplicate labels were found.
- The source-level `\begin`/`\end` counts balance in the inspected section files.
- Section IV now uses the `algpseudocode` command names (`\Require`, `\Ensure`, `\State`, `\If`, `\ForAll`, `\EndIf`, `\EndFor`, `\Return`).
- The malformed doubled backslash in the Section IV storage-complexity prose was corrected.

## Remaining blockers
- A complete `pdflatex` build and visual PDF inspection have **not** been performed. The source files are in a private GitHub repository and were not staged together in a local TeX build environment during this preflight.
- Author identity/affiliation and corresponding-author details remain TODO in the master.
- Final title and abstract approval remain pending.
- Independently recompute the one-sample p-values and Holm adjustment before treating the inferential table as fully audited.

## Local build procedure
Clone the private repository using the user's authenticated GitHub session, then run:

```sh
cd Paper2-ADCE/manuscript
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
pdflatex -interaction=nonstopmode -halt-on-error Paper2_ADCE_main.tex
```

Keep all six section/master/table files together. Inspect the resulting `.log` for undefined references, citation warnings, overfull boxes, and float-placement warnings; then inspect the PDF visually. The second pass resolves cross-references.

## Resource note
No GitHub Actions workflow was run as part of this preflight.
