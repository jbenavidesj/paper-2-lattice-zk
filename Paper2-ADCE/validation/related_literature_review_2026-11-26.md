# Related literature review — Paper 2 — 2026-11-26 (expanded)

## Scope and conclusion

This is a focused preliminary review, not an exhaustive systematic review and not a proof of priority. It covers the closest identified themes: sparse convolution, representation functions, additive energy, finite-field solution counts, and entropy.

The manuscript's direct matching step is related to fixed-target representation problems and sparse convolution. Hash-based matching and finite-field solution counting are established techniques. The paper does **not** claim a new general sparse-convolution algorithm, a new representation-function concept, or an asymptotic speedup over image aggregation.

The narrower contribution being developed is the combination of:
- weighted compatibility statistics for two finite integer difference supports under a fixed modular linear constraint;
- sufficient invertibility and support-width conditions for injective modular images and exact centered recovery;
- an equivalence result between image-class aggregation and direct enumeration under those conditions; and
- a finite, fully reconciled computational evaluation of the specified instance.

## Closest identified antecedent themes

1. **Finite-field linear-equation solution counts.** L. Reis, “Counting Solutions of Special Linear Equations over Finite Fields,” *Finite Fields and Their Applications*, vol. 68, Art. no. 101759, 2020, DOI: 10.1016/j.ffa.2020.101759. This is a direct precedent for counting solutions to structured linear equations over finite fields. The paper should distinguish its bounded integer-support and centered-lifting theorem from generic finite-field solution counting.

2. **Representation functions and roots of unity.** J. Zhuang, Q. Cheng, and J. Wen, “Solution Counts and Sums of Roots of Unity,” *Journal of Number Theory*, vol. 240, pp. 551–561, 2022, DOI: 10.1016/j.jnt.2022.02.008. This is relevant to arithmetic solution-counting techniques and modular congruence constraints.

3. **Bilinear forms and energy bounds.** C. Bagshaw and I. E. Shparlinski, “Energy Bounds, Bilinear Forms and Their Applications in Function Fields,” *Finite Fields and Their Applications*, vol. 82, Art. no. 102048, 2022, DOI: 10.1016/j.ffa.2022.102048. This supplies context for energy-type counts and bilinear arithmetic structures.

4. **Sparse convolution stability.** P. Walk, P. Jung, and G. E. Pfander, “On the Stability of Sparse Convolutions,” *Applied and Computational Harmonic Analysis*, vol. 42, no. 1, pp. 117–134, 2017, DOI: 10.1016/j.acha.2015.08.002. This concerns stability of sparse convolution on torsion-free discrete Abelian groups, a different setting from exact modular image aggregation and bounded centered lifting.

5. **Sparse nonnegative convolution.** K. Bringmann, N. Fischer, and V. Nakos, “Deterministic and Las Vegas Algorithms for Sparse Nonnegative Convolution,” SODA 2022, pp. 3069–3090, DOI: 10.1137/1.9781611977073.119. This is a relevant algorithmic antecedent for sparse convolution.

6. **Large-sieve methods for sparse convolution.** C. Jin and Y. Xu, “Shaving Logs via Large Sieve Inequality: Faster Algorithms for Sparse Convolution and More,” *SIAM Journal on Computing*, published online Nov. 6, 2026, DOI: 10.1137/24M1690229. This is a recent algorithmic development and reinforces that sparse convolution is a mature, active area.

7. **Entropy and sumsets.** I. Z. Ruzsa, “Sumsets and Entropy,” *Random Structures & Algorithms*, vol. 34, no. 1, pp. 1–10, 2009, DOI: 10.1002/rsa.20248. B. Green, F. Manners, and T. Tao, “Sumsets and Entropy Revisited,” *Random Structures & Algorithms*, vol. 66, no. 1, Art. no. e21252, 2025, DOI: 10.1002/rsa.21252. These works provide additive-combinatorial context for entropy, but do not make the paper's order-two entropy statistic novel.

## Defensible positioning

The contribution should be stated as a finite-support equivalence theorem for a particular weighted modular compatibility formulation: under invertibility of the channel matrices and the strict width condition (4R<q), reduction is injective on the relevant difference support and centered lifting recovers the exact integer representative. This allows image-class aggregation and direct enumeration to yield identical weighted statistics.

The novelty claim must remain conditional on these hypotheses. It should not imply a new general convolution algorithm, a new additive-energy invariant, or a cryptographic security result.

## Remaining prior-art work

Before submission, compare the exact theorem statements with:
- weighted representation functions and additive energy for non-identical supports;
- modular joins and fixed-target bilinear representation counts;
- bounded integer boxes embedded into finite fields;
- exact inverse-map enumeration algorithms under injective reduction.

A formal novelty claim should wait until those nearest formulations have been compared line by line.
