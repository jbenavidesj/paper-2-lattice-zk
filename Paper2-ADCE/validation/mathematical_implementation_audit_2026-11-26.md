# Mathematical and implementation audit — 2026-11-26

## Scope

This audit checks the mathematical definitions in Sections II–VI against the SageMath source files and the canonical experiment record. It is a source-level and independent spot-check audit; it is not a fresh execution of all 112 SageMath experiments in this audit session.

## Findings

### 1. Difference histogram construction

The source enumerates each valid opening as the original four-coordinate integer tuple
(z=(v_1,s_1,v_2,s_2)in D_R^4), applies the frozen centered-lift validity tests for (u_1,u_2), and forms every ordered cross-pair difference (z-z'inmathbb Z^4). This matches the model in Section II. It does not replace the four-coordinate opening by ((u_1,u_2)).

An independent Python enumeration of the frozen opening rule for all (tinmathbb F_{17}) reproduced the opening-count table
[
(329,310,262,197,130,73,35,13,3,3,13,35,73,130,197,262,310)
]
and total opening count 2375, matching the Sage unit-test assertions.

### 2. Image-class aggregation identities

For a compatible pair of image classes (a,b), the underlying supported pairs form the Cartesian product
[
{v:K_1v=a,
u_1(v)>0}	imes
{w:K_2w=b,
u_2(w)>0}.
]
The pair weight factors as (
u_1(v)
u_2(w)). Therefore:
- summing pair weights gives (A_{0,1}(a)A_{0,2}(b));
- summing squared pair weights gives (A_{1,1}(a)A_{1,2}(b));
- counting pairs gives (A_{2,1}(a)A_{2,2}(b));
- maximizing pair weights gives (A_{3,1}(a)A_{3,2}(b)).

Summing over all class pairs with (a+b=	au) yields exactly the four formulas in Section III. These identities do not require injectivity; they remain valid when an image class contains multiple supported integer vectors.

A separate synthetic collision example with non-injective reduction was checked directly: aggregation and explicit pair enumeration both returned ((M,Q,S,mu_{max})=(60,962,4,21)). This is a spot check of the classwise identities, not a substitute for the algebraic derivation above.

### 3. Direct enumeration

The direct algorithm solves the compatibility equation for one channel using the inverse of the other channel matrix. It traverses the smaller support, reducing the number of matrix-vector solves, and indexes the larger support, requiring (O(n_{max})) hash-table storage. This is a time-space tradeoff: indexing the smaller support would reduce table storage but require more matrix-vector solves.

Under invertibility and (4R<q), each supported difference vector has a unique modular image and lies in the centered residue box. Thus the modular solution's centered lift is exactly the original integer vector, and the support-membership lookup is unambiguous. The direct algorithm's one-candidate-per-residue implementation is therefore justified for the frozen regime (q=17,R=2).

### 4. Statistics and entropy

The direct code accumulates:
[
Mmathrel{+}=omega,quad Qmathrel{+}=omega^2,quad
Smathrel{+}=1,quad mu_{max}getsmax(mu_{max},omega),
]
where (omega=
u_1(v)
u_2(w)). This matches Section III.

For a nonempty compatible set, all weights are positive, so (M,Q>0), and
[
H_2=log_2(M^2/Q)
=-log_2sum p(v,w)^2.
]
For an empty set, (M=Q=S=mu_{max}=0), and (H_2) is undefined. The implementation follows this convention. Cauchy–Schwarz gives (M^2le SQ), while positivity gives (Qle M^2); hence (1le M^2/Qle S). Also (mu_{max}le M).

### 5. Parameter assignment and target

The source uses the frozen target (	au=-H(m-m')pmod {17}), computes each parameter vector as (Tm), uses the first coordinate of the first channel's parameter vector and the second coordinate of the second channel's parameter vector, and applies the four ordered configurations STAR, CONVENTIONAL, HYBRID_A, HYBRID_B. This agrees with Section II and the stated frozen convention.

### 6. Canonical computational evidence

The repository contains the completed seven-batch reconciliation: 112/112 rows agree between the exported SageMathCell runs and the canonical CSV, with no reported discrepancies. This is evidence of cross-implementation consistency for the finite instance, not independent third-party replication. The present audit did not rerun all 112 experiments.

## Editorial correction made during this audit

The earlier wording that traversing the smaller support while storing the larger histogram “minimizes auxiliary storage” was inaccurate. The manuscript now correctly states that this choice reduces the number of matrix-vector solves at the cost of (O(n_{max})) table storage. Storing the smaller support would reduce memory but require more solves. This correction was made in Sections IV and VI.

## Conclusion

No algebraic inconsistency was found in the definitions of (M,Q,S,mu_{max}), the collision entropy, or the direct algorithm for the frozen (q=17,R=2) instance. The image-class formulas are valid even without injectivity; the injectivity and centered-lift hypotheses justify the particular direct implementation. The finite computational record remains consistent with the stated formulas, subject to the scope limitation above.
