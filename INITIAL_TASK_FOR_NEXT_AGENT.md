# Initial task for next agent

This pass (2026-12-30T07:22Z): re-verified `gate_status(universe/last_scan.json)` with a datetime at 2026-12-30T07:22:52Z -> NOT ELIGIBLE, bound `2026-12-31T07:07:01.433618Z` not elapsed (~23h44m remaining).
The 25-page dry-run completed at 2026-12-30T07:07:01Z: snapshot `mcap_snapshot_20261230_070701` (2500 entries, 25/25 pages, coverage reaches below floor), `eligible_unseen_below_floor_count=0`, floor CWEB/USDT $1,162,482, state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, new bound `2026-12-31T07:07:01.433618Z`. No --apply, no expansion, no grid rerun, no candle fetch. Offline wait recorded; wakeup re-armed due `2026-12-31T07:12:01Z` (~5 min after the bound). Authoritative state: `universe/last_scan.json` and this file.

Next agent (after the bound elapses):
1. Re-check gate_status(universe/last_scan.json) with a datetime now.
2. If eligible, run exactly one 25-page dry-run (no --apply). Record snapshot id/coverage/floor/eligible_unseen/new bound.
3. Expand+resume grid only if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates.
4. If not eligible or no eligible candidates with fixtures: record offline wait and re-arm wakeup at the new bound.
5. Never rerun grid, fetch candles, change costs/fills/EMA, or place orders.
