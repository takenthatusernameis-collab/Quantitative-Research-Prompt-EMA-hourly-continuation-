# Fixture Data-Integrity Validation — EMA Hourly Continuation

**Fixture base:** `data/fixtures`
**Generated:** 2026-12-04T23:36Z
**Script:** `scripts/validate_fixtures.py --all`
**Raw output:** `results/20261204_fixture_validation/fixture_validation.json`

## Result

| Quantity | Value |
|---|---|
| Fixtures checked | 288 |
| Valid | 288 |
| Invalid | 0 |
| Fixtures with gaps | 0 |
| Max gap (hours) | 0.0 |
| Duplicate timestamps | 0 |
| NaN rows | 0 |
| Invalid OHLC rows | 0 |
| Raw rows | 6,251,446 |
| Loaded rows | 6,251,446 |
| Dropped rows | 0 |
| Median cost-to-move multiple | 24.12 |

Every fixture is a contiguous 1 h grid with no missing hours, no duplicate
timestamps, no NaN rows and no impossible OHLC geometry; the data loader drops
zero rows, so every grid result is computed on the complete series. This is a
source-independent data-provenance check (local fixtures only, no provider
calls, no grid rerun) and complements the grid reproducibility audit by
confirming the underlying data layer is pristine.