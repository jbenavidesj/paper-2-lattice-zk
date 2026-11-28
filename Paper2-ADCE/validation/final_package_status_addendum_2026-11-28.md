# Paper 2 — Final package status addendum (2026-11-28)

## Scope
This addendum records the latest editorial changes and fresh typesetting evidence for the review branch. It supplements, and does not overwrite, the dated preflight and consistency-audit records. No manuscript mathematics, experiment data, or SageMath implementation was changed in this pass.

## Controlled branch and commit
- Repository: `jbenavidesj/paper-2-lattice-zk`
- Review branch: `paper2-12page-review-2026-11-26`
- Manuscript source commit used for the PDF build: `86445873f0a87e8d730ce7fc97c433239069a96d`.
- Review branch head after supplementary-package validation: `f54b87b23b66dbc326b255bcb55e85e1546dabd0` (subsequent changes were confined to supplementary documentation and workflow files; the manuscript source files were unchanged).
- The default `main` branch was not modified.

## Editorial changes in this pass
1. Rewrote the abstract to remove mathematical notation and align with IEEE Computer Society abstract guidance. The source abstract contains 162 words.
2. Reordered the 12 bibliography entries by first appearance of their citations in the manuscript. A cross-file check found 12 cited keys, 12 bibliography entries, no uncited entries, and no missing bibliography entries. DOI and publication metadata were retained.
3. No author name or affiliation details were changed.

## Fresh IEEEtran build
- Workflow: [Paper 2 IEEEtran typesetting](https://github.com/jbenavidesj/paper-2-lattice-zk/actions/runs/46088994044)
- Run ID: `46088994044`
- Result: SUCCESS
- Built commit: `86445873f0a87e8d730ce7fc97c433239069a96d`
- Artifact ID: `15240367510`
- PDF: 11 pages, US Letter (612 × 792 pt), 10 pt IEEEtran source.
- PDF SHA-256: `e702b466fa471b8db1e14c5ac4fc5ac6006fb290170e34be6d79f1e388c761a2` (recomputed from the PDF extracted from artifact `15240367510`).
- The PDF was inspected visually on pages 1, 10, and 11. The title, author/affiliation block, abstract, index terms, conclusion, and bibliography are present; no clipping or overlap was observed.
- The first bibliography entry appears at the end of page 10 and the remaining entries continue on page 11. This is a column/page-flow observation, not a missing-reference defect.
- The second-pass log contains no Overfull boxes and no unresolved citation/reference warnings. It retains three Underfull spacing warnings (one hbox and two vbox warnings); these are non-fatal and did not cause visible clipping in the inspected pages.

## Previously completed evidence retained
- SageMath reproducibility workflow run `46084094064`: SUCCESS for the canonical 112-row reproduction and comparison.
- Earlier IEEEtran run `46085613477`: SUCCESS, 11-page build before the abstract and bibliography-order changes.
- Earlier algorithm-layout check run `46084535916`: SUCCESS; the algorithm return statement was visually corrected.
- Canonical experiment data and support ledger were previously reconciled at 112 records, with no duplicate keys or mismatches among populated support counts.

## Remaining before submission
This addendum does **not** declare the paper ready for submission. Complete a final author-side submission checklist against the live IEEE Transactions on Computers submission portal and current journal-specific instructions, including:
- verify all required author metadata and corresponding-author contact details (do not infer or invent missing details);
- confirm the journal's current manuscript, supplementary-file, and submission-form requirements;
- confirm whether a cover letter or optional disclosures are requested by the portal;
- assemble the final source and supplementary package only after those requirements are confirmed;
- perform one final full-PDF read-through, beyond the page-level layout checks recorded above.

The dated preflight and consistency-audit files remain historical records. Their earlier page counts and pending-check lists are superseded where this addendum records later successful evidence.


## Full-PDF editorial and visual pass (2026-11-28)

A full-page visual pass was completed on all 11 pages of the PDF from run `46088994044`, together with a page-by-page text extraction review.

- Page count, Letter page size, title, author block, abstract, index terms, section sequence, algorithm, four tables, displayed equations, conclusion, and 12-entry bibliography were checked.
- The algorithm on page 5 has distinct, correctly displayed `end if` and `return` lines.
- Tables I–IV are present, legible at page scale, and not clipped. Table II's compact heading and column labels remain readable.
- The conclusion begins on page 10; the bibliography begins on page 10 and continues on page 11. The partial use of page 11 is not a missing-content or overflow defect.
- All 11 pages render. No blank, rotated, clipped, overlapping, or visibly corrupted page was found.
- The second-pass LaTeX log has no unresolved citations/references and no Overfull box warnings. It retains three non-fatal Underfull spacing warnings: one hbox (badness 5533) and two vbox warnings (badness 10000 and 1092). No visible defect corresponding to these warnings was found in the visual pass.
- Fonts reported by `pdffonts` are embedded and subsetted.
- PDF SHA-256 independently rechecked against artifact `15240367510`: `e702b466fa471b8db1e14c5ac4fc5ac6006fb290170e34be6d79f1e388c761a2`. This replaces the earlier hash recorded in this addendum, which did not match the downloaded artifact bytes.

This closes the full-PDF layout/readability pass for the current build. It does not replace the remaining author-metadata, live journal-portal, and submission-package checks listed above, nor does visual inspection constitute a new independent mathematical or third-party scientific review.


## Supplementary package and final cross-file reconciliation (2026-11-28)

- Supplementary workflow run [46091061447](https://github.com/jbenavidesj/paper-2-lattice-zk/actions/runs/46091061447): SUCCESS on review branch commit `f54b87b23b66dbc326b255bcb55e85e1546dabd0`.
- Unit tests: PASS. Canonical experiment regeneration: 112 rows. Record-level reconciliation: PASS for all 112 identities and all compared fields, with numerical tolerance for H2. Support-count ledger reconciliation: PASS for both support counts across all 112 records.
- Downloaded and independently inspected the nested supplementary archive: ZIP integrity PASS; 11 expected files; canonical CSV, regenerated CSV, and support-count ledger each contain 112 rows with identical record keys; no field mismatches were found. The 56 intentionally blank support-count cells in the canonical CSV remain blank and are supplemented by the separate ledger.
- Supplementary archive SHA-256: `5abcfb13122cb3ce3125f4de139ff4a9e7c798a886b54bbbe21513785f32d7b6`.
- The supplementary archive excludes the manuscript PDF and LaTeX source, as documented in its README; the manuscript remains a separate submission file.
- A repository compare between the PDF build commit and the validated supplementary branch head showed changes only to the supplementary workflow, supplementary README, and this status addendum. The manuscript source files were unchanged after the PDF build.

## Remaining before submission

The PDF and supplementary data package now have successful build/reconciliation evidence. Submission is still not authorized or declared ready. Remaining items are author-side metadata and corresponding-author contact verification, current live journal-portal requirements, required/optional disclosures and cover letter decisions, final source-file assembly, and the actual portal preflight. No submission has been made.


## IEEE Computer Society author-instruction refresh (checked 2026-11-28)

The current IEEE Computer Society general author-guidance page and the current IEEE Transactions on Computers general-submission page were rechecked.

- TC general submissions are directed to the IEEE Author Portal. The manuscript type should be the regular-paper category for this non-special-issue submission, subject to the live portal's exact available label.
- The journal's current general call confirms the 12-page full-paper limit. The 11-page manuscript is within that stated limit.
- IEEE Computer Society journal submissions require an ORCID associated with the author account. The author has supplied an ORCID identifier in the working conversation; the account association and profile details still need author-side confirmation.
- The Computer Society guidance requires accurate author name, postal address, and email in the submission account. The corresponding-author email and address must be supplied/confirmed by the author; neither is inferred from the manuscript.
- The submission system requests taxonomy-driven ACM Computing Classification keywords and recommends at least three. The six manuscript Index Terms are not a substitute for selecting the taxonomy entries in the portal.
- TC does not offer double-anonymous review; the named author block is therefore not to be anonymized.
- IEEE requires single-journal-at-a-time submission and disclosure/copying of relevant prior or derivative versions where applicable. The author must confirm the originality and submission-status declarations at the point of submission.
- The general guidance does not establish a universal mandatory cover-letter requirement for every regular TC submission. Follow the live portal's requirements if a cover letter or disclosure upload is requested.

References checked:
- IEEE Computer Society, “How to Get Published: Author Guidelines”: https://www.computer.org/publications/author-resources
- IEEE Computer Society, “Call for Papers: General Submissions” (IEEE Transactions on Computers): https://www.computer.org/digital-library/journals/tc/call-for-papers-general-submissions
- IEEE Author Center, “The IEEE Article Submission Process”: https://journals.ieeeauthorcenter.ieee.org/submit-your-article-for-peer-review/the-ieee-article-submission-process/

This is a requirements refresh, not a portal inspection. No account was accessed, no files were uploaded, and no submission was started or sent.


## Submission taxonomy shortlist (editorial recommendation; not yet entered in portal)

Based on the manuscript's actual content and the IEEE Computer Society instruction to select specific ACM-taxonomy keywords (minimum three recommended), the following are the candidate concepts to look for in the journal's live controlled list:

1. Algorithms / design and analysis of algorithms.
2. Discrete mathematics.
3. Finite fields and modular arithmetic (or the closest available taxonomy wording).
4. Data structures / hash-based membership (if available as a distinct selectable term).
5. Algorithmic complexity / complexity analysis (if available as a distinct selectable term).

Select at least three, prioritizing the first three if the controlled list offers them. Use the portal's exact displayed labels rather than copying these working descriptions. The six manuscript Index Terms remain unchanged. Do not select cryptographic protocols, cryptographic security, or security proofs merely because the work uses modular arithmetic and cites cryptography literature: the manuscript explicitly makes no cryptographic security claim.

## Live submission entry point

The current journal landing page is the IEEE Computer Society Digital Library page for Transactions on Computers: https://www.computer.org/csdl/journal/tc. Its “Submit Manuscript” route is the authoritative route to the active journal submission system. A currently indexed TC submission endpoint is https://ieee.atyponrex.com/journal/tc-cs; verify the redirect and journal identity before entering credentials. No credentials were entered and no draft submission was created during this audit.

The IEEE Computer Society author-guidance page still describes ScholarOne profile fields and notes the migration to the IEEE Author Portal, while IEEE's general publishing workflow says publications use the IEEE Author Portal. Treat the live “Submit Manuscript” route and its current on-screen instructions as authoritative for the actual account and submission workflow. Do not create duplicate accounts or assume that a legacy ScholarOne login is interchangeable with an IEEE Account.

Sources checked 2026-11-28:
- IEEE Computer Society author guidelines: https://www.computer.org/publications/author-resources
- IEEE Transactions on Computers journal page: https://www.computer.org/csdl/journal/tc
- IEEE Article Submission Process: https://journals.ieeeauthorcenter.ieee.org/submit-your-article-for-peer-review/the-ieee-article-submission-process/
- IEEE publishing workflow: https://open.ieee.org/for-authors/ieee-open-access-author-workflow/
