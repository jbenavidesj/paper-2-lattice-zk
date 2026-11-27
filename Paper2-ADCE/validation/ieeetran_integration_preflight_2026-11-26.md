# IEEEtran integration and build preflight — 2026-11-27

## Scope
This record supersedes the earlier static-only preflight. It records the integrated master source and the successful GitHub Actions build at commit `8e6637675a9cdcc1ba7e530514e7b6aa317a55fc`. Later commits in the review branch have changed documentation and repository hygiene only; the manuscript source has not changed since that build.

## Source integration
- Master: `Paper2-ADCE/manuscript/Paper2_ADCE_main.tex`.
- Sections II–VI are included once and in order; Section V includes the canonical tables.
- Approved author block: `Juan Benavides J.`, `Independent Researcher — Cryptography & Cybersecurity`.
- Twelve citation keys match twelve bibliography entries.
- Title, abstract, keywords, author block, and references are present.
- The author/affiliation TODOs from the original preflight have been resolved.

## Build evidence
- GitHub Actions run: `46076378535`.
- Result: success.
- Built commit: `8e6637675a9cdcc1ba7e530514e7b6aa317a55fc`.
- Two `pdflatex` passes completed successfully.
- The second pass has no unresolved citation or cross-reference warnings and no overfull-box warnings.
- PDF: 10 pages, Letter, 10pt.
- The PDF, extracted text, logs, and metadata were downloaded from the artifact for that exact run and visually inspected. Pages 1 and 8–10 were inspected individually; the full-page contact sheet was also reviewed. No clipping, overlap, or illegible table content was identified.
- Residual underfull-box warnings are present but do not cause visible layout defects in the inspected PDF.

## Statistical verification
The paired contrasts and two-sided p-values were independently recomputed from the 112-row canonical CSV using 28 paired contrasts (df=27). Holm adjustment was independently recomputed across the three two-sided tests. No effect remains significant at the 5% family-wise level. The reported 95% confidence intervals are pointwise, not simultaneous.

## Repository/package hygiene
- Root and project README files now describe Paper 2 and its reproduction workflow.
- Generated LaTeX/SageMath build products are ignored by `.gitignore`.
- An unrelated RNS-BFV stability note was removed from this Paper 2 review branch.
- The default `main` branch was not modified.

## Remaining checks
- Run the SageMath unit and full validation scripts in a clean SageMath environment; SageMath was not available in the current local build environment during this repository audit.
- Run a fresh PDF build from the latest review-branch HEAD, even though manuscript sources have not changed since the verified 10-page build.
- Complete the final claim-scope/editorial review and journal-specific submission checklist.

This preflight is not a declaration that the manuscript is ready for submission.
