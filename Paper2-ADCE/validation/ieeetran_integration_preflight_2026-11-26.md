# IEEEtran integration and build preflight — 2026-11-27

## Scope
This record supersedes the 2026-11-26 static-only preflight. It reflects the integrated master source and the GitHub Actions build at commit `8e6637675a9cdcc1ba7e530514e7b6aa317a55fc`.

## Source integration
- The master source is `manuscript/Paper2_ADCE_main.tex`.
- Sections II, III, IV, V, and VI are included once and in order.
- Section V includes the canonical tables source.
- The author block is present as:
  `Juan Benavides J.`, `Independent Researcher — Cryptography & Cybersecurity`.
- Twelve citation keys have matching bibliography entries; no missing or uncited entries were found in the source audit.
- The approved title and abstract are present in the master source.
- The author/affiliation TODOs described in the earlier preflight have been resolved.

## Build evidence
- GitHub Actions run: `46076378535`.
- Result: success.
- Built commit: `8e6637675a9cdcc1ba7e530514e7b6aa317a55fc`.
- Two `pdflatex` passes completed successfully.
- The second pass has no unresolved citation or cross-reference warnings and no overfull-box warnings.
- PDF: 10 pages, Letter, 10pt.
- The PDF and its extracted text, logs, and metadata were downloaded from the artifact for that exact run and visually inspected. Pages 1 and 8–10 were inspected individually; the full-page contact sheet was also reviewed. No clipping, overlap, or illegible table content was identified.
- Residual underfull-box warnings are present but do not cause visible layout defects in the inspected PDF.

## Statistical verification
The inferential contrasts and two-sided p-values were independently recomputed from the 112-row canonical CSV using 28 paired contrasts (df = 27). Holm adjustment was independently checked for the three tests. No effect remains significant at the 5% family-wise level. Confidence intervals reported are pointwise, not simultaneous.

## Remaining checks
- Complete repository/package hygiene review (README alignment, stale files, ignore rules, artifact policy, and reproduction instructions).
- Final editorial pass over abstract, introduction, results discussion, and conclusion to ensure claims remain within the finite experimental evidence.
- Final journal-specific submission checklist and final PDF build after any subsequent source edits.

This preflight is not a declaration that the manuscript is ready for submission.
