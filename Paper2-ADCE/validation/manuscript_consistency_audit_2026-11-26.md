# Paper 2 manuscript consistency audit — 2026-11-26

## Scope

This audit inspected the manuscript assets currently present under `Paper2-ADCE/manuscript/`, the canonical tables, and the SageMath model and algorithm source files.

Available manuscript assets:
- `Paper2_Section_V_revised.tex`
- `Paper2_Section_VI_revised.tex`
- `Paper2_canonical_tables.tex`

Sections II–IV and an integrated IEEEtran root manuscript are not currently present in this manuscript directory. Consequently, this is a consistency audit of the available Sections V–VI and their computational definitions, not a complete end-to-end audit of the paper.

## Checks completed

1. **Model constants:** the SageMath source specifies (q=17), (R=2), the frozen (K_1,K_2,H,T_*,T_c) matrices, the eight binary messages, and the four configurations.
2. **Scalar openings:** the source enumerates the original four-coordinate opening (z=(v_1,s_1,v_2,s_2)), applies the frozen centered-lift equations for (u_1,u_2), and forms difference histograms from (z-z') in (mathbb Z^4).
3. **Target convention:** the source implements (	au=-H(m-m')pmod{17}), consistent with the frozen sign convention.
4. **Algorithm definitions:** image aggregation uses the four class summaries (A_0,ldots,A_3); direct enumeration solves the complementary modular vector using the inverse matrix, centered-lifts it, checks the supported range, and retrieves its histogram multiplicity.
5. **Mathematical conditions:** the manuscript's sufficient injectivity condition (4R<q), centered recovery condition, equivalence argument, and stated limitations are consistent with the specified finite-support model.
6. **Experimental design:** Section V describes 28 unordered message pairs and four configurations, giving 112 records. It uses the canonical dataset and correctly limits conclusions to the stated finite experiment.
7. **Tables and narrative:** the descriptive values, factorial-effect values and Holm-adjusted interpretation, rank-correlation summary, unique-first counts, tie-inclusive top-place appearances, and pairwise win/tie counts are consistent with the canonical results already reconciled against the experiment exports.
8. **Record reconciliation:** the seven SageMathCell batch exports were reconciled against the canonical CSV for all 112 pair-configuration records, with no discrepancies. The detailed reconciliation and support-count supplement are separately archived in this directory.

## Editorial and mathematical cautions

- The proof of Theorem 1 relies on invertibility over (mathbb F_q) and the coordinate bound on (V_i-V_i); retain the strict inequality (4R<q).
- The centered-lift recovery statement is stronger than injectivity alone only because the supported coordinates lie inside the centered residue interval. The manuscript correctly states this distinction.
- The direct method should not be described as an asymptotic speedup over hash-based image aggregation. Section VI appropriately states expected linear matching complexity for fixed dimension and describes the benefit as avoiding intermediate image-aggregation structures.
- The computational audit is not a cryptographic security proof or an independent third-party replication. Keep this qualification.
- The current available manuscript sources do not establish consistency of Sections II–IV with V–VI, because those sections have not yet been added to this directory. Cross-reference labels and notation across the complete paper therefore remain to be checked after integration.

## Status

**Partial audit: PASS for the inspected model, algorithms, Sections V–VI, and canonical tables.**

**Full-manuscript audit: PENDING** until Sections II–IV and the IEEEtran root file are present and can be checked together. No numerical data or mathematical model constants were changed during this audit.
