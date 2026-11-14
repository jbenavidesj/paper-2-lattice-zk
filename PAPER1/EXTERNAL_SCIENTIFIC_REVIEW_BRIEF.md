# External Scientific Review Brief — Paper 1

## Manuscript

**An Experimental RNS-BFV Implementation with Exact Integer-Lift Multiplication and Reproducible Correctness Audits**

**Author:** Juan Benavides J.  
Independent Researcher — Cryptography & Cybersecurity

**Repository:** `jbenavidesj/lattice-fhe-ppml`  
**Review branch:** `paper1-validation-corrections`

## Purpose of this request

This brief accompanies the manuscript for an independent technical assessment. The work is an experimental implementation and a reproducibility/correctness study. It does **not** propose a new BFV scheme, claim a new RNS multiplication algorithm, establish a concrete security level, or claim production readiness.

The reviewer is asked to assess the mathematical and implementation claims independently, identify errors or missing assumptions, and give a candid view of whether the contribution is sufficiently distinct for a research publication. A negative or qualified assessment is useful.

## Materials to inspect

1. `PAPER1/IEEE_MANUSCRIPT_DRAFT.md` — manuscript source.
2. `PAPER1/RNS_BFV_MULTIPLICATION_NOISE_PROOF.md` — detailed one-operation correctness derivation.
3. `PAPER1/EVALUATION_KEY_SECURITY_ANALYSIS.md` — algebraic structure and preliminary cryptanalytic diagnostics for the joint public/evaluation-key transcript.
4. `PAPER1/SECURITY_ESTIMATION_RESULTS.md` — bounded scalar unstructured-LWE proxy and its limitations.
5. `src/rns.rs`, `src/keygen.rs` — implementation.
6. `scripts/audit_rns_bfv_noise.py` and the related parameter, transcript, and toy-search audit scripts — executable checks.

The review should use the source and equations, not treat passing tests or generated reports as proof by themselves.

## A. Mathematical correctness: multiplication and relinearization

Please independently derive or check the following.

1. **Ciphertext phase and sampler assumptions.** Are the equations
   `b=-as+e`, `c0=bu+e1+Delta*m`, and `c1=au+e2`
   consistent with the implementation's sign convention? Does the resulting phase error `eu+e1+e2*s` follow exactly? Are the stated coefficient supports and norm bounds valid for the implemented ternary and centered-binomial samplers?

2. **Centered-lift quotient.** Given centered lifts of the two ciphertext components, is the decomposition
   `x = Delta*M + E`, with `M=m+t*k` and `E=epsilon+r*k`, exact? Independently verify the bound `||k||_infinity <= 4097`, including the strict inequality used immediately before taking the integer bound.

3. **Tensor-product expansion.** Does the derivation correctly expand the exact integer negacyclic product `(t/Q)*x1*x2` into plaintext quotient/carry, scale-bias, mixed plaintext/error, and error-product terms? Are all coefficientwise negacyclic-product inequalities applied with the correct norms and factors of `N`?

4. **Scale-and-round residuals.** Are the three componentwise rounding residuals bounded correctly after convolution with `1`, `s`, and `s^2`? In particular, verify the use of `||s||_1 <= N` and `||s^2||_1 <= N^2`.

5. **Gadget decomposition and key switching.** Does the signed base-`B` decomposition exactly reconstruct the centered third component? Is the bound `L(B-1)2N` valid for the implemented evaluation-key error distribution and the actual digit convention?

6. **Decoding margin.** Independently verify the final strict decoding inequality, including the offset caused by `Q=t*Delta+r` and the worst centered plaintext representative. Is the reported total error ceiling strictly below the minimum decoding margin?

7. **Scope.** Does the proof establish only one multiplication followed by one relinearization, as stated? Are there any implicit assumptions about input ciphertext validity, parameter generation, or decryption conventions that should be made explicit?

## B. Exact arithmetic and implementation correspondence

1. Does the code really compute negacyclic products of centered integer lifts before coefficientwise `t/Q` rounding, without prematurely reducing the tensor products modulo `Q`?
2. Are the auxiliary NTT primes prime, congruent to `1 mod 2N`, and paired with roots of exact order `2N`?
3. Is the auxiliary CRT product sufficient for each individual signed convolution under the stated coefficient bound? Check that the two cross products are reconstructed separately before their exact BigInt addition.
4. Are forward/inverse NTT conventions, negacyclic twists, CRT reconstruction, signed centering, and rounding tie behavior mutually consistent?
5. Do the tests independently exercise the relevant arithmetic, or do any tests compare two code paths that share the same potentially faulty primitive?

Please report any discrepancy between the mathematical reference path and the actual Rust implementation.

## C. Joint public/evaluation-key transcript and cryptanalysis

The public key and evaluation key share the secret (s); the evaluation-key targets are related to (s^2). The manuscript explicitly avoids counting the evaluation-key equations as independent ordinary RLWE samples.

1. Is the complete transcript distribution modeled correctly, including the public-key equation, common secret, related target (s^2), ring structure, and error law?
2. For the adjacent-level transformation, is the mask-difference vector jointly uniform as claimed? Are the transformed errors' marginal distribution, covariance, support, and adjacent-level dependence correctly derived?
3. Are centered modular representatives and possible wraparound handled rigorously for the parameter-specific relations and weighted combinations?
4. Do the LLL relation searches, candidate filters, exhaustive enumeration, and MITM routines test exactly the stated constraints? Are their candidate-set comparisons genuinely equivalent to exhaustive enumeration for the tested toy instances?
5. Are the limitations of toy dimensions and moduli stated accurately? Does any interpretation inadvertently suggest scalable key recovery?
6. What concrete attack families should be analyzed next for this transcript? If an attack appears plausible, please specify its input distribution, algorithm, and defensible time/memory model rather than infer a security level from a scalar proxy.

**Important:** No practical attack on the production parameters, security reduction, or concrete scheme-level security estimate is claimed. The scalar unstructured-LWE proxy is not a Ring-LWE estimate and does not model the joint related-target transcript.

## D. Novelty and publication suitability

1. Which parts are already established by FV/BFV and prior full-RNS implementations such as BEHZ/HPS?
2. Is the exact integer-lift plus auxiliary NTT/CRT plus BigInt route clearly framed as a correctness-reference implementation choice rather than a new multiplication algorithm?
3. Is the source-linked, parameter-specific correctness audit and finite transcript diagnostics a sufficiently distinct research contribution for a journal or conference?
4. What additional theorem, comparison, experiment, or external analysis would be necessary to make the contribution publishable?
5. Which venue scope would be appropriate: implementation/reproducibility, applied cryptography, or a more specialized cryptographic engineering venue?

Please distinguish technical correctness from novelty and venue fit. A correct implementation does not automatically imply a publishable research contribution.

## E. Performance and reproducibility

1. Are the reported measurements traceable to the stated single virtualized CI session?
2. Are the comparisons appropriately limited, especially where the reference path is intentionally not optimized?
3. Are benchmark conclusions descriptive rather than claims of speedup or competitiveness?
4. Can a third party reproduce the stated validation from the pinned dependencies, scripts, and workflow?

## Requested review format

A concise report is sufficient if it addresses:

- **Major correctness issues:** equations, bounds, implementation mismatches, or missing assumptions.
- **Major cryptanalytic concerns:** transcript modeling and plausible attack avenues.
- **Minor corrections:** notation, exposition, references, or reproducibility.
- **Novelty/publication assessment:** what is new, what is prior art, and whether the contribution clears a publication threshold.
- **Recommendation:** suitable for submission after revisions / major revision / not yet suitable, with reasons.

Please state which checks you performed directly and which conclusions remain tentative. The author welcomes critical findings and does not seek endorsement of any security claim.

## Current validation status and explicit limitations

The repository's automated validation workflow has passed for the current review branch, including Rust tests and benchmark-target compilation, Python arithmetic audits, the pinned SageMath diagnostic, and IEEEtran typesetting. This confirms reproducibility of the configured checks only.

The following remain open and are not represented as completed:

- independent mathematical review of the full correctness derivation;
- specialist cryptanalysis of the joint public/evaluation-key transcript;
- independent assessment of novelty against prior full-RNS BFV work;
- external publication/venue assessment.

The prototype is not claimed to be constant-time, side-channel resistant, production-ready, or secure at 128 bits (or any other concrete level).
