# Formal theorem comparison — Paper 2 — 2026-11-26

## Executive assessment

The current mathematical result is correct under its stated hypotheses, but its novelty must be framed narrowly. The equivalence theorem is a direct bijection argument once (i) each channel map is injective on its finite integer support and (ii) the implementation recovers the supported integer representatives exactly. The injectivity and centered-lift statements are elementary sufficient-condition lemmas. They should not be advertised as a new general principle in finite-field counting.

The strongest defensible contribution is the explicit weighted, two-channel, bounded-integer-difference formulation; the exact conditions connecting its modular image representation to its integer-support representation; the direct implementation; and the reproducible finite-instance audit. Whether this combination is sufficiently novel for the target journal remains unestablished pending a more exhaustive prior-art search.

## Objects and hypotheses in the present paper

For finite supports V_1,V_2 contained in [-2R,2R]^d intersect Z^d, positive multiplicity functions nu_1,nu_2, invertible matrices K_1,K_2 over F_q, and a fixed target tau, define

P(tau) = {(v,w) in V_1 x V_2 : K_1 v + K_2 w = tau mod q}.

The pair weight is omega(v,w)=nu_1(v)nu_2(w). The paper reports M=sum omega, Q=sum omega^2, S=|P(tau)|, mu_max=max omega, and H_2=log_2(M^2/Q) when P(tau) is nonempty.

The sufficient box-width condition 4R<q implies:
1. each map v -> K_i v mod q is injective on V_i, since K_i is invertible and any coordinate of v-v' lies in [-4R,4R];
2. every supported coordinate in [-2R,2R] is already in the centered residue interval, so centered lifting returns the original integer vector.

The support-specific injectivity condition is weaker:
(V_i - V_i) intersect (q Z)^d = {0}.
This does not, by itself, guarantee centered lifting is exact if the support extends outside the centered residue box. In that case the implementation must retain original representatives in residue-keyed dictionaries.

## Theorem-by-theorem comparison

| Present result | Mathematical content | Relationship to established methods | Defensible positioning |
|---|---|---|---|
| Theorem 1: support injectivity | Invertibility plus 4R<q makes reduction injective on the bounded support. | Elementary consequence of invertibility and the coordinate width bound; related to injective embeddings of bounded integer sets into finite groups. | A useful explicit sufficient condition, not a deep standalone theorem. |
| Theorem 2: centered recovery | 4R<q places every supported coordinate in the centered residue interval. | Direct property of the centered representative system. | An implementation-relevant recovery lemma. Distinguish it from injectivity: the two properties are related but not identical in general. |
| Theorem 3: equivalence | A bijection between supported integer pairs and compatible image pairs preserves M,Q,S,mu_max and derived H_2. | A standard bijective transport-of-sums argument; finite-field representation counting and weighted representation functions are established antecedents. | State it as an exact equivalence proposition under explicit hypotheses, not as a new general counting principle. |
| Direct algorithm | Solve for one channel using the inverse matrix, lift, and query the other support. | Standard hash-based fixed-target matching / sparse join pattern. | Its value is an explicit implementation of this formulation and reduced intermediate image summaries, not a claimed asymptotic speedup. |
| Finite experiment | 112 records agree between two implementations. | Computational reproducibility evidence for one fixed parameter instance. | Evidence of implementation agreement for q=17,R=2 and the selected matrices/configurations; not independent replication or a general theorem. |

## Closest identified literature

1. **Zhuang, Cheng, and Wen (2022), “Solution Counts and Sums of Roots of Unity,” Journal of Number Theory 240, 551–561, DOI 10.1016/j.jnt.2022.02.008.** This is a close antecedent for finite-field representation and linear-equation solution-counting questions. It must be compared carefully with the present fixed-target count S. The present paper's distinction is not that it counts modular solutions, but that its original objects are two weighted integer difference supports, transformed by separate invertible matrices, with exact centered recovery and four multiplicity-derived statistics.

2. **Reis (2020), “Counting Solutions of Special Linear Equations over Finite Fields,” Finite Fields and Their Applications 68, Art. 101759, DOI 10.1016/j.ffa.2020.101759.** This concerns a structured class of linearized-polynomial equations over finite-field extensions. It is relevant background for exact solution counts, but it is not the same bounded integer-support setup.

3. **Bagshaw and Shparlinski (2022), “Energy Bounds, Bilinear Forms and Their Applications in Function Fields,” Finite Fields and Their Applications 82, Art. 102048, DOI 10.1016/j.ffa.2022.102048.** This supplies context for energy and bilinear-form estimates. It does not, on the evidence reviewed so far, establish the same algorithmic equivalence.

4. **Walk, Jung, and Pfander (2017), “On the Stability of Sparse Convolutions,” Applied and Computational Harmonic Analysis 42(1), 117–134, DOI 10.1016/j.acha.2015.08.002.** This studies stability of sparse convolution in a different group and analytic setting; it is adjacent rather than a direct theorem match.

5. **Bringmann, Fischer, and Nakos (SODA 2022)** and **Jin and Xu (SIAM Journal on Computing, online 2026)** provide algorithmic antecedents for sparse convolution. The present paper explicitly makes no general sparse-convolution novelty or asymptotic superiority claim.

## Important distinction: M, Q, S, and mu_max

The aggregation identities are valid even when image classes contain multiple integer representatives:
- M factors as products of class sums A_0;
- Q factors as products of within-class squared-multiplicity sums A_1;
- S factors as products of class support counts A_2;
- the maximum compatible pair weight for a class pair is the product of the two class maxima A_3.

Thus the formulas in Section III are classwise identities. Injectivity is not needed for those aggregation formulas themselves. Injectivity and exact recovery are needed for the stated direct algorithm, which assumes one centered-lifted integer candidate per modular residue, to enumerate the original integer support without ambiguity. This distinction should be preserved in the manuscript.

## Recommended manuscript wording

Use wording along these lines:

“Under invertibility and a bounded-support width condition, the modular image representation is injective and centered lifting recovers the original integer difference vectors. Consequently, the image-class aggregation and direct support-enumeration procedures are exactly equivalent for the four weighted compatibility statistics considered here. The equivalence is a bijective correspondence under the stated hypotheses; the algorithmic contribution is the explicit direct implementation and its reproducible evaluation, not a new general sparse-convolution method.”

Avoid:
- “first-ever” or “novel finite-field counting theorem”;
- implying 4R<q is necessary (it is sufficient for the full box);
- claiming an asymptotic speedup over image aggregation;
- treating the 112-record audit as independent third-party replication;
- interpreting H_2 as a cryptographic security proof.

## Remaining work before a novelty claim

A further search and line-by-line comparison is still required for:
- weighted representation functions on two non-identical subsets of F_q^d;
- fixed-target joins of the form K_1 V_1 + K_2 V_2 = tau;
- injective embeddings of bounded integer boxes into finite abelian groups;
- direct inverse-map/hash algorithms for modular bilinear or affine matching.

No formal priority or exhaustive novelty conclusion is made in this report.
