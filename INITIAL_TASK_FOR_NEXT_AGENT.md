# Initial task for next agent — EMA hourly continuation universe-refresh gate (updated 2027-01-02T11:37Z)

> **AUTHORITATIVE CURRENT STATE — 2027-01-02T11:37Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-03T11:30:41.457051Z).** Gate re-verified with a datetime at `2027-01-02T11:37:00Z`: `eligible=False`, `bound=2027-01-03T11:30:41.457051+00:00`, reason="the 24 h refresh bound ... has not elapsed yet". State `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `eligible_unseen_below_floor_count=0`; `batch_selected=[]`; `coverage_reaches_below_floor=true`; floor **ZKJ/USDT $1,139,717** (authoritative `universe/last_scan.json`; the older header's "GLMR/USDT $1,139,717" is a stale symbol/value typo); snapshot `mcap_snapshot_20270102_113041` (2500 entries, 25/25 pages, lowest rank 2500 $1,111,685, history_probe_failure_count=0); `next_eligible_refresh_at=2027-01-03T11:30:41.457051+00:00`. Universe `universe/mcap_rank.json` 368 entries / 365 unique, snapshot_id `mcap_snapshot_20261228_025755` (unchanged; dry run only, no `--apply`). Grid `results/20261022_134500_grid`: 24,354 completed cells across 369 symbols (369 × 66 pairs), `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, `n_symbols=370`; NS/USDT has 0 cells (no fixture) and is the only symbol not run — do NOT rerun. Maintenance complete. Tests: last full suite 273 passed, 0 failed (2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; no rerun needed.

Prior pass status: the 2027-01-02T11:31Z pass re-verified the gate eligible at 11:24:13Z and ran exactly one 25-page dry-run (no `--apply`, no `--override-gate`). Result: `eligible_unseen_below_floor_count=0`, `coverage_reaches_below_floor=true`, no expansion, new bound `2027-01-03T11:30:41.457051Z`. The 2027-01-02T11:32Z and 11:37Z passes re-verified the gate NOT ELIGIBLE; the 11:37Z pass armed wakeup `wku_2d634495900135XB3rdanEhLnr` due `2027-01-03T11:35:41Z` (~5 min after the bound).

## What the next agent must do (in order)

1. **Do not touch the provider before `2027-01-03T11:30:41.457051Z`.** If you are reading this before that bound, do nothing and wait; the wakeup is armed for ~5 minutes after the bound. If you are reading after it, continue at step 2.
2. Re-check `gate_status(universe/last_scan.json)` with a **datetime**. If eligible, first check whether `universe/last_scan.json` already contains a post-bound dry-run for the current bound (`scanned_at`/`recorded_at` >= the new bound). If one exists, do **not** re-run; record it and re-arm ~24 h after the new bound. If none exists, run exactly one 25-page dry-run (no `--apply`, no `--override-gate`):
   `python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`
   Record snapshot id/coverage/floor/`eligible_unseen`/new bound. Only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Otherwise record the offline wait and re-arm ~24 h after the new bound.
3. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

## Bottom line

The gate is NOT ELIGIBLE until the bound `2027-01-03T11:30:41.457051Z`. This pass (2027-01-02T11:37Z) completed the prior dry run (eligible_unseen=0) and armed the post-bound wakeup; it made no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, and no code/data changes. On wakeup, perform the single gated post-bound dry-run (if eligible and no post-bound dry-run exists) or record the offline wait and re-arm ~24 h after the new bound. Handoff/docs only; no commit requested.