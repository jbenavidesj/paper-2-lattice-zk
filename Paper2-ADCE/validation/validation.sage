# Full cross-method validation entry point.
# Run from the repository root with:
#   sage Paper2-ADCE/validation/validation.sage

load("Paper2-ADCE/experiments/run_experiments.sage")
rows = run_canonical_experiments()
assert len(rows) == 112
assert set(row["validation"] for row in rows) == {"DIRECT_IMAGE_MATCH"}
assert all(row["M"] >= 0 and row["Q"] >= 0 and row["S"] >= 0
           and row["mu_max"] >= 0 for row in rows)
assert all(row["M"] == 0 or row["Q"] > 0 for row in rows)
print("FULL VALIDATION: PASS — 112/112 exact method matches.")
print("Opening counts:", opening_count_table())
