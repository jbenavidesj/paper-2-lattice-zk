# Paper 2 — Full Batch Export Reconciliation (2026-11-26)

## Result

**PASS — 112/112 records reconciled across all 28 message pairs and four configurations.**

The seven SageMathCell batch exports were checked against the committed canonical dataset:

- `Paper2-ADCE/experiments/experiment_data.csv`
- Branch: `main`
- Repository: `jbenavidesj/paper-2-lattice-zk`

## Batch ledger

| Batch | Pair range | Expected records | Export result | Reconciliation |
|---:|---:|---:|---|---|
| 1 | 1–4 | 16 | PASS | 16/16 |
| 2 | 5–8 | 16 | PASS | 16/16 |
| 3 | 9–12 | 16 | PASS | 16/16 |
| 4 | 13–16 | 16 | PASS | 16/16 |
| 5 | 17–20 | 16 | PASS | 16/16 |
| 6 | 21–24 | 16 | PASS | 16/16 |
| 7 | 25–28 | 16 | PASS | 16/16 |
| **Total** | **1–28** | **112** | **PASS** | **112/112** |

Each pair was evaluated under STAR, CONVENTIONAL, HYBRID_A, and HYBRID_B.

## Reconciled fields

For every record, the export was reconciled by pair identity, message pair, configuration, parameter tuple, and the numerical outputs:

- `M`
- `Q`
- `S`
- `mu_max`
- `H2`

Integer-valued fields matched exactly. The floating-point `H2` values matched to the precision represented in the CSV exports.

All batch records reported `DIRECT_IMAGE_MATCH`.

## Support-count handling

The SageMathCell exports include `support1` and `support2` for all 112 records.

In the pre-existing canonical CSV, these fields are blank for pairs 1–14 and populated for pairs 15–28. Therefore:

- Pairs 15–28: support counts were compared with the populated canonical fields and matched.
- Pairs 1–14: support counts were recovered from the complete batch exports; the blank canonical fields are missing values, not discrepancies.

The canonical CSV was not modified as part of this reconciliation.

## Scope and interpretation

This audit establishes agreement between the complete batch exports and the committed canonical dataset for all 112 evaluations. It also confirms that the seven batch runs completed with their reported `DIRECT_IMAGE_MATCH` status.

This is a computational reproducibility and data-integrity check. It is not, by itself, a proof of the paper's broader mathematical claims or an independent third-party replication.

## Reproducibility record

- Date: 2026-11-26
- Prime: q = 17
- Integration regime: R = 2
- Pair count: 28
- Configurations per pair: 4
- Total evaluations: 112
- Batch size: 4 pairs / 16 evaluations
- Discrepancies found: 0
