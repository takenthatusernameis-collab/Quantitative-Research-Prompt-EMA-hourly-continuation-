# Baseline Integrity & Grid-Completeness Audit — EMA Hourly Continuation

**Grid run:** `results/20261019_135940_grid`
**Universe:** `universe/mcap_rank.json` (286 symbols)
**Generated:** 2026-12-05T13:58:18.294376+00:00
**Source:** `scripts/audit_baseline_integrity.py`

## Result

| Check | Value |
|---|---|
| Config-defaults consistency | PASS |
| Period-set & grid completeness | PASS |
| Universe integrity | PASS |
| Cost-line uniformity | PASS |
| Progress consistency | PASS |
| **Overall** | **PASS** |

## Detail

- Config engine-default mismatches: 0
- Engine periods: [8, 12, 20, 21, 26, 34, 50, 55, 89, 100, 144, 200] -> 66 pairs (expected 66)
- Grid cells on disk: 18876 (expected 18876); missing symbols: 0, extra symbols: 0, symbols with missing cells: 0, symbols with extra cells: 0
- Universe unique: 286/286; missing fixtures: 0
- Cost-line cells checked: 18876; mismatches: 0
- Progress completed_cells: 18876 (expected 18876)

## Notes

- Historical research only; local files only; no provider calls, no fixture re-fetch, no grid re-run, no stored cell modified.
- EMA signal / fill / cost assumptions unchanged; this audit only confirms the frozen baseline and the mandatory grid are intact.
- Artifact: `results/20261205_baseline_integrity_audit/summary.json`
