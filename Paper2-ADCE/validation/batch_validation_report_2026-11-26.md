# Paper 2 — Batch validation and canonical CSV audit

**Date:** 2026-11-26  
**Repository:** `jbenavidesj/paper-2-lattice-zk`  
**Dataset:** `experiments/experiment_data.csv`

## 1. SageMathCell batch execution

The 28 unordered message pairs were evaluated in seven batches of four pairs each, with four configurations per pair.

| Batch | Pair range | Evaluations | SageMathCell result |
|---:|---:|---:|---|
| 1 | 1–4 | 16 | PASS |
| 2 | 5–8 | 16 | PASS |
| 3 | 9–12 | 16 | PASS |
| 4 | 13–16 | 16 | PASS |
| 5 | 17–20 | 16 | PASS |
| 6 | 21–24 | 16 | PASS |
| 7 | 25–28 | 16 | PASS |
| **Total** | **1–28** | **112** | **7/7 batches PASS** |

Each batch reported `BATCH VALIDATION ... 16 records — PASS`. The first and last record of each batch were included in the returned console excerpts.

## 2. Canonical CSV structural audit

The repository copy of `experiments/experiment_data.csv` was fetched and parsed with CSV quoting respected. The audit found:

- 112 data rows (excluding the header).
- 28 distinct pair indices.
- 28 records for each configuration: STAR, CONVENTIONAL, HYBRID_A, HYBRID_B.
- 112 distinct pair–configuration keys; no duplicate pair–configuration records.
- Every row carries the `DIRECT_IMAGE_MATCH` validation label.

**Structural audit: PASS.**

## 3. Cross-check against the returned batch excerpts

The first and last records shown in each of the seven SageMathCell batch outputs (14 endpoint records total) were located in the canonical CSV.

For all 14 endpoints, the integer-valued fields `M`, `Q`, `S`, and `mu_max` agree exactly. The `H2` values agree to the precision retained in the CSV; the small final-digit differences are decimal display/serialization precision only.

**Endpoint cross-check: 14/14 PASS.**

## 4. Scope and audit limitation

The returned console excerpts contain the first and last records of each batch, not all 16 records from every batch. Therefore this report does **not** claim an independent row-by-row comparison of all 112 newly computed batch outputs against the CSV. The complete CSV passes its structural audit and carries the existing `DIRECT_IMAGE_MATCH` labels; the 14 records actually exposed in the batch excerpts match the CSV as described above.

For a fully reproducible archival record of this particular seven-batch run, retain/export all 16 rows from each batch and compare the combined 112 rows with the canonical CSV.

## 5. Conclusion

The seven SageMathCell batches completed successfully (112 evaluations reported across seven PASS results). The canonical repository CSV independently passes the 112-row structural audit, and all 14 batch endpoints supplied in the console excerpts match their corresponding CSV records. The limitation in Section 4 should remain explicit until complete batch-level exports are archived.
