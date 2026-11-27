# Paper 2 manuscript consistency audit — 2026-11-26 (updated)

## Scope

This audit covers the manuscript source files now present under `Paper2-ADCE/manuscript/`:

- `Paper2_Section_II_system_model.tex`
- `Paper2_Section_III_compatible_statistics.tex`
- `Paper2_Section_IV_characterization_algorithm.tex`
- `Paper2_Section_V_revised.tex`
- `Paper2_Section_VI_revised.tex`
- `Paper2_canonical_tables.tex`

The audit also inspected the frozen SageMath model, both implementations, the experiment runner, and the canonical CSV.

## Checks completed

1. **Section II / model:** the manuscript and SageMath source agree on the prime field, (q=17), (R=2), (D_R), the centered-lift convention, the eight lexicographically ordered messages, the four ordered configurations, and the frozen matrices (T_*,T_c,K_1,K_2,H).
2. **Scalar openings:** both descriptions use the original four-coordinate opening (z=(v_1,s_1,v_2,s_2)), the same frozen equations for (u_1,u_2), and difference histograms formed from (z-z') in (mathbb Z^4), not from a reduced two-coordinate representation.
3. **Parameter-to-channel assignment:** the runner uses the first coordinate of (T_1m) for channel 1 and the second coordinate of (T_2m) for channel 2, matching Section II.
4. **Target convention:** the source and manuscript consistently use (	au=-H(m-m')pmod {17}). The sign convention is preserved.
5. **Section III / statistics:** the compatible set, weights, (M,Q,S,mu_{max}), (H_2), effective support, image-class summaries, and Cauchy--Schwarz bounds are consistent with the implementations.
6. **Section IV / algorithm:** the two inverse-matrix branches, centered recovery, exact support lookup, accumulated statistics, and expected complexity agree with the direct-enumeration source. The manuscript correctly avoids claiming an asymptotic improvement over hash-based image aggregation.
7. **Section V / factorial design:** the four configuration labels map consistently to (h_{00}) (CONVENTIONAL), (h_{11}) (STAR), (h_{10}) (HYBRID_A), and (h_{01}) (HYBRID_B). The three (2^2) contrasts are now explicitly defined in Section V. Their means recomputed from the canonical CSV are (0.114389), (0.105319), and (-0.007377), matching the table to its displayed precision.
8. **Section V / results and tables:** the reported descriptive summaries, Holm-adjusted interpretation, rank correlations, unique-first counts, tie-inclusive top-place appearances, mean ranks, and pairwise win/tie counts match the canonical results previously reconciled against the seven exports.
9. **Section VI / proofs:** the injectivity and centered-lift recovery arguments correctly use the strict condition (4R<q). The equivalence theorem and its scope are consistent with the finite-support setting.
10. **Record reconciliation:** the seven SageMathCell batch exports were reconciled against the canonical CSV for all 112 pair-configuration records, with no discrepancies. Support counts recovered for pairs 1--14 remain in the separate supplemental CSV.

## Corrections made during this audit

- Added the missing explicit (2^2) factorial contrast equations to Section V. The previous prose referred to contrasts as defined in Section IV, but Section IV is devoted to the direct algorithm and did not contain those definitions.
- Removed a duplicated sentence about the canonical dataset in Section V.
- Added Sections II, III, and IV to the manuscript directory and fetched them back from GitHub for verification.

## Remaining integration work

The five substantive sections and the tables are now present and internally consistent with the computational source. A complete submission package still requires:
- a main IEEEtran file that inputs Sections II--VI and the table source in the correct order;
- finalized title, abstract, keywords, author/affiliation block, and references;
- a LaTeX compilation pass to detect package, cross-reference, and layout issues.

No LaTeX compilation or GitHub Actions run was performed in this audit. The computational validation is not a cryptographic security proof or an independent third-party replication.

## Status

**Internal consistency audit of Sections II--VI and canonical tables: PASS, subject to the remaining full-document integration and LaTeX compilation steps.**
