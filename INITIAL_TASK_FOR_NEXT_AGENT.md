# Initial task for next agent — EMA hourly continuation universe-refresh gate (updated 2027-01-02T11:31Z)

> **CURRENT PASS — 2027-01-02T11:31Z (offline wait; gate re-verified ELIGIBLE at 11:24:13Z; one 25-page dry-run completed; result: eligible_unseen=0, coverage_reaches_below_floor=true).** Dry-run `mcap_snapshot_20270102_113041` (2500 entries, lowest $1,111,685, below floor GLMR/USDT $1,139,717). No eligible unseen candidates below floor; no expansion. New bound `2027-01-03T11:30:41.457051Z`. Wakeup to be armed ~5 min after new bound. Authoritative current state: this header, `TASK_FOR_NEXT_AGENT.md`, `NEXT_AGENT_TASK.md`, and `universe/last_scan.json`.

Read first: `README.md`, `AGENTS.md`, and this file. This file is the clear authoritative initial task message; `TASK_FOR_NEXT_AGENT.md` and `NEXT_AGENT_TASK.md` are the append-only handoff history, and `universe/last_scan.json` is the machine-readable current state.

## Current pass — 2027-01-02T11:31Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-03T11:30:41.457051Z)

- gate_status: eligible=False after dry-run; bound=`2027-01-03T11:30:41.457051+00:00`; reason="the 24 h refresh bound ... has not elapsed yet".
- State: `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `next_eligible_refresh_at=2027-01-03T11:30:41.457051+00:00`; `eligible_unseen_below_floor_count=0`; `eligible_unseen_below_floor=[]`; `batch_selected=[]`; `coverage_reaches_below_floor=true`; floor GLMR/USDT $1,139,717; snapshot `mcap_snapshot_20270102_113041` (2500 entries, 25/25 pages, lowest rank 2500 $1,111,685, history_probe_failure_count=0).
- Pass 2027-01-02T11:33Z: re-verified gate not eligible (bound 2027-01-03T11:30:41.457051Z); no dry-run; no expansion; wakeup armed 2027-01-03T11:38:49.921Z.
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, updated_at `2026-12-28T03:00:58.958271Z`, snapshot_id `mcap_snapshot_20261228_025755` (unchanged — dry run only, no `--apply`).
- Grid `results/20261022_134500_grid`: `completed_cells=24354` across 369 symbols (369 × 66 pairs); `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, `n_symbols=370`; NS/USDT is listed but has 0 completed cells (no fixture) and is the only symbol not run. Do NOT rerun.
- Maintenance: complete. No outstanding mutation work.
- Tests: last full suite 273 passed, 0 failed (last run 2026-12-30T15:09Z); no code changes.

## What the next agent must do (in order)

1. **NOTHING until `2027-01-03T11:30:41.457051Z`.** If this message is read before the bound, do nothing and wait for the wakeup. If read after the bound, re-check the gate and continue at step 2.
2. After the bound elapses, re-check `gate_status(universe/last_scan.json)` with a **datetime**. If eligible, first check whether `universe/last_scan.json` already contains a post-bound dry-run for the current bound (`scanned_at`/`recorded_at` >= the new bound). If one exists, do **not** re-run; record and re-arm ~24 h after the new bound. If none exists, run exactly one 25-page dry-run (no `--apply`, no `--override-gate`):
   `python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`
   Record snapshot id/coverage/floor/`eligible_unseen`/new bound. Only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Otherwise record the offline wait and re-arm ~24 h after the new bound.
3. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

## Bottom line

The gate is NOT ELIGIBLE until the bound `2027-01-03T11:30:41.457051Z`. Current task is a strict offline wait until then, then one gated dry-run refresh (if eligible and no post-bound dry-run exists) or another offline wait, and a re-arm ~24 h after the new bound. This pass (2027-01-02T11:31Z) completed the prior offline wait: re-verified gate eligible at 11:24:13Z, ran exactly one 25-page dry-run (no --apply), result eligible_unseen=0, coverage_reaches_below_floor=true, no expansion; new bound 2027-01-03T11:30:41.457051Z. Handoff/docs only; no code/data changes; no commit requested.
