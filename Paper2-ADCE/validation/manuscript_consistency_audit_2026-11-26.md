# Paper 2 manuscript consistency audit — 2026-11-27

## Scope

This audit covers the integrated IEEEtran master, Sections II–VI, canonical tables, frozen SageMath model, both implementations, experiment runner, and canonical CSV in the review branch.

## Checks completed

1. **Model and parameters:** manuscript and SageMath source agree on q=17, R=2, D_R, centered lift, eight lexicographically ordered messages, four ordered configurations, and frozen matrices T_*, T_c, K_1, K_2, H.
2. **Scalar openings:** both descriptions use z=(v_1,s_1,v_2,s_2), the same validity equations for u_1,u_2, and difference histograms formed from z-z' in Z^4.
3. **Parameter assignment:** channel 1 uses the first coordinate of T_1 m; channel 2 uses the second coordinate of T_2 m.
4. **Target:** the convention tau=-H(m-m') mod 17 is consistent.
5. **Statistics:** definitions of M, Q, S, mu_max, H_2, effective support, image-class summaries, and bounds agree with the implementation.
6. **Direct algorithm:** inverse-matrix branches, centered recovery, support lookup, accumulated statistics, and expected complexity agree with the source. The manuscript does not claim an asymptotic improvement over image aggregation.
7. **Factorial design:** h_00=CONVENTIONAL, h_11=STAR, h_10=HYBRID_A, h_01=HYBRID_B; all three 2^2 contrasts are defined in Section V.
8. **Results:** descriptive summaries, paired contrasts, pointwise confidence intervals, Holm-adjusted interpretation, ranks, tie-aware counts, pairwise comparisons, and Spearman correlations agree with the canonical data and updated statistical audit.
9. **Proof scope:** injectivity and centered-lift recovery use the sufficient strict condition 4R<q. The support-specific condition and classwise aggregation identities are distinguished correctly.
10. **Data reconciliation:** the archived seven-batch exports were reconciled against the canonical CSV for 112/112 pair-configuration records, with no discrepancies. Support counts for pairs 1–14 are preserved in the supplemental CSV.

## Corrections and integration completed

- Explicit factorial contrast equations were added to Section V.
- A duplicated dataset sentence was removed from Section V.
- Sections II, III, and IV were integrated with Sections V and VI in the IEEEtran master.
- The approved title, abstract, keywords, author block, and 12 references are present.
- A successful two-pass PDF build was recorded in the 2026-11-27 IEEEtran preflight.

## Remaining checks

- Execute SageMath unit and full validation scripts in a clean SageMath environment; this runtime did not have SageMath installed during the current package audit.
- Perform a fresh build and visual inspection from the latest review-branch HEAD.
- Complete the final editorial claim-scope review and the journal-specific submission checklist.

## Status

**Source-level model, algorithm, manuscript, and canonical-table consistency: PASS.** This is not yet a submission-readiness declaration; the clean SageMath rerun, fresh latest-HEAD PDF build, final editorial review, and journal-specific checklist remain outstanding.
