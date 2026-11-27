# Paper 2 — Batch validation and canonical CSV audit

**Date:** 2026-11-26  
**Repository:** `jbenavidesj/paper-2-lattice-zk`  
**Dataset:** `Paper2-ADCE/experiments/experiment_data.csv`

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

## 2. Canonical CSV structural audit

The canonical CSV was parsed with CSV quoting respected. It contains 112 data rows, 28 distinct unordered message pairs, 28 rows per configuration, 112 unique pair–configuration keys, and the `DIRECT_IMAGE_MATCH` label on every row.

## 3. Full batch-export reconciliation

The later archival reconciliation report, `full_batch_export_reconciliation_2026-11-26.md`, records comparison of all seven complete batch exports against the canonical dataset, not merely the first and last records. It reports 16/16 records matched in each batch and 112/112 overall. Integer-valued fields (`M`, `Q`, `S`, `mu_max`) matched exactly; `H2` matched to the precision represented in the CSV. Pair/configuration identity, message pair, and parameter tuple were also reconciled.

The supplemental support-count ledger preserves `support1` and `support2` for all 112 records. The canonical CSV intentionally leaves these fields blank for pairs 1–14; this is documented provenance, not a failed result.

## 4. Reconciliation scope and limitation

The 112/112 result is a cross-check of archived SageMathCell batch exports against the canonical CSV. It is not an independent third-party replication, and it does not replace the mathematical proofs or a fresh execution from a clean local SageMath installation. The source-level audit and unit-test script provide separate checks, but this report does not claim a new execution of all 112 cases in the current audit session.

## 5. Conclusion

The archived seven-batch record reports 7/7 successful batches and 112/112 rows reconciled with zero discrepancies. This supports computational data integrity for the specified finite instance only; it is not a cryptographic security proof or a universal performance claim.
