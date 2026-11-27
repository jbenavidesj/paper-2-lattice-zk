# Related literature review — Paper 2 — 2026-11-26

## Scope and conclusion

This is a focused preliminary review of literature relevant to the manuscript's current claims. It is not an exhaustive systematic review, and it does not establish priority or novelty against every related work.

The manuscript's direct matching step is related to sparse convolution and fixed-target representation problems. Hash-based matching and sparse convolution are established algorithmic techniques. The paper therefore does **not** claim a new general sparse-convolution algorithm or an asymptotic speedup over image aggregation.

The narrower contribution being developed is the combination of:
- weighted compatibility statistics for two finite integer difference supports under a fixed modular linear constraint;
- sufficient invertibility and support-width conditions for injective modular images and exact centered recovery;
- an equivalence result between image-class aggregation and direct enumeration under those conditions; and
- a finite, fully reconciled computational evaluation of the specified instance.

These claims must remain conditional on the stated hypotheses and the finite experimental scope.

## Relevant literature reviewed

1. **Sparse nonnegative convolution.** K. Bringmann, N. Fischer, and V. Nakos, “Deterministic and Las Vegas Algorithms for Sparse Nonnegative Convolution,” SODA 2022, pp. 3069–3090, DOI: 10.1137/1.9781611977073.119. This work gives deterministic and randomized output-sensitive algorithms for sparse nonnegative convolution. It is a relevant algorithmic antecedent, but its objective is broader convolution computation, not the specific weighted fixed-target compatibility statistics studied here.

2. **Large-sieve methods for sparse convolution.** C. Jin and Y. Xu, “Shaving Logs via Large Sieve Inequality: Faster Algorithms for Sparse Convolution and More,” SIAM Journal on Computing, published online Nov. 6, 2026, DOI: 10.1137/24M1690229. The paper studies improved algorithms for sparse convolution and related problems. It reinforces that sparse convolution is an active, mature area; it should be acknowledged when delimiting the algorithmic contribution.

3. **Entropy and sumsets.** I. Z. Ruzsa, “Sumsets and Entropy,” Random Structures & Algorithms, vol. 34, no. 1, pp. 1–10, 2009, DOI: 10.1002/rsa.20248. This establishes connections between sumset cardinality inequalities and entropy inequalities.

4. **Modern entropic additive combinatorics.** B. Green, F. Manners, and T. Tao, “Sumsets and Entropy Revisited,” Random Structures & Algorithms, vol. 66, no. 1, Art. no. e21252, 2025, DOI: 10.1002/rsa.21252 (first published online July 31, 2024). This develops entropic doubling and related additive-combinatorial results. It is conceptual context; the paper's order-two entropy of normalized compatible-pair weights is not claimed as a new entropy concept.

5. **Order-two Rényi entropy.** A. Rényi, “On Measures of Entropy and Information,” Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability, vol. 1, 1961, pp. 547–561. This supports the standard interpretation of the collision entropy used in the manuscript.

6. **Multiple testing and rank correlation.** Holm (1979) and Spearman (1904) are method references for the statistical analysis, not algorithmic novelty claims.

## Positioning and remaining review

The defensible novelty statement should emphasize the finite-support equivalence theorem and the specific weighted compatibility formulation, not hashing, generic sparse convolution, or Rényi entropy in isolation.

Before submission, a further search should cover:
- modular representation functions and weighted additive energy;
- fixed-target joins under invertible linear maps over finite fields;
- injectivity and centered-lift recovery for bounded integer boxes;
- exact algorithms for sparse bilinear forms and modular matching.

The manuscript should only claim novelty after this comparison is complete and the exact theorem statements have been checked against the closest results.
