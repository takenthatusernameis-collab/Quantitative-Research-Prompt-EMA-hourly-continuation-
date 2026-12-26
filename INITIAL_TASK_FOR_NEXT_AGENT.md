# Initial Task for Next Agent — EMA Hourly Continuation Universe Refresh

Pass: 2026-12-26T00:41Z (prior agent task COMPLETE). Gate was ELIGIBLE at 2026-12-26T00:21:28Z (bound 2026-12-25T15:54:30.405485Z elapsed). Duplicate guard: no post-bound dry-run existed (last_scan recorded_at 2026-12-24T15:54:30, newest snapshot 2026-12-24). Ran exactly one 25-page dry-run (no --apply): snapshot `mcap_snapshot_20261226_004141` (2500 entries, 25/25 pages, all_requested_pages_returned=true, lowest rank 2500 $1,205,042). `eligible_unseen_below_floor_count=0`, `coverage_reaches_below_floor=true` (lowest $1,205,042 < floor ZKJ/USDT $1,253,924), state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, new bound `2026-12-27T00:41:41.410821+00:00`. No expansion/resume (no eligible unseen candidates). universe/mcap_rank.json unchanged (367 entries / 364 unique). Grid complete (24,288 cells). No code/data changes.

This session (2026-12-26T00:42Z): re-verified `gate_status(universe/last_scan.json)` with a datetime at `2026-12-26T00:43:25Z` → NOT ELIGIBLE (~23h58m remaining until bound `2026-12-27T00:41:41.410821+00:00`). No provider call, no --apply, no grid rerun, no candle fetch, no code/data changes. Full suite re-ran as verification: 273 passed, 0 failed, 82.43s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-26T00:42Z); pytest/numpy/pandas installed to user site this session. No code changes since 2026-12-21T01:18Z. Working tree clean (HEAD `02e7b226b8`). Authoritative state: last_scan.json recorded_at `2026-12-26T00:41:41.934581+00:00`, bound `2026-12-27T00:41:41.410821+00:00`.

## Your single task

Perform exactly ONE gated universe-refresh pass after the 24 h bound elapses (2026-12-27T00:41:41.410821Z), with duplicate guard, then update the handoff and write a clear initial task for the next agent. Do NOT query the provider before the bound elapses.

Current bound: `2026-12-27T00:41:41.410821+00:00`. The gate is NOT ELIGIBLE before it.

### Step 1 — Re-verify the gate (always with a real datetime, never a string)

```
PYTHONPATH=. python3 -c "
from datetime import datetime, timezone
import json
from scripts.refresh_gate import gate_status
with open('universe/last_scan.json') as f: state=json.load(f)
print(gate_status(state, now=datetime.now(timezone.utc)))
"
```

### Step 2 — Decide by time

- If now < bound: do nothing else. Re-arm a wakeup ~5 min after the bound and stop (offline wait). No provider call, no --apply, no grid rerun, no candle fetch, no code/data changes.
- If now >= bound: continue to step 3.

### Step 3 — Duplicate guard

Before any fetch, check whether a post-bound dry-run already exists:
- universe/last_scan.json recorded_at > bound, OR
- newest universe/mcap_snapshot_* timestamp/fetched_at > bound.

If one exists: do NOT re-run the provider. Record the existing snapshot id/coverage/floor/eligible_unseen/new bound in the handoff and stop. If none exists, continue.

### Step 4 — Run exactly one 25-page dry-run (no --apply)

```
PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10
```

Expect ~17-24 min. Record: snapshot id, coverage (pages/entries, all_requested_pages_returned, lowest rank/cap), floor, eligible_unseen_below_floor_count, batch_selected, and new next_eligible_refresh_at.

### Step 5 — Expand + resume the grid ONLY if all conditions hold

Expand/resume only if ALL of:
1. eligible_unseen > 0, AND
2. coverage_reaches_below_floor == true, AND
3. a fixture exists for every new candidate.

If so:
```
PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 --apply
PYTHONPATH=. python3 scripts/run_grid.py --resume results/20261022_134500_grid --n <new_n> --max-cells 660
```

If not eligible, or no new eligible candidate has a fixture: record the offline wait and re-arm ~24 h after the new bound.

## Constraints

- Historical research only; no orders/live/paper trading; free public data only; no-cost tooling.
- Preserve the documented EMA signal, fill logic, and cost assumptions (10 bps taker + 2 bps slippage per side) unless a new, versioned experiment explicitly changes them.
- Never describe fixtures as market evidence.
- Keep confirmatory strictly separate from exploratory; never label a current-universe snapshot as point-in-time historical truth.
- Do not silently reduce frozen history, sample, execution, or cost requirements.
- Preserve all negative/blocked results; do not select a winner on the final holdout or claim profitability without auditable net-of-cost results, provenance, and independent checks.
- Never rerun the completed 24,288-cell grid to chase NS/USDT or RWA/USDT without a separate bounded task and a fixture.

## Current state snapshot (re-verified 2026-12-26T00:41Z)

- Gate: NOT ELIGIBLE until bound `2026-12-27T00:41:41.410821+00:00`. last_scan.json: state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, `eligible_unseen_below_floor_count=0`, `coverage_reaches_below_floor=true`, floor ZKJ/USDT $1,253,924, snapshot `mcap_snapshot_20261226_004141` (2500 entries, 25/25 pages, lowest rank 2500 $1,205,042).
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538` (unchanged — dry run only, no --apply).
- Grid: `results/20261022_134500_grid` fully complete, 24,288 cells, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`. Do NOT rerun.
- Fixtures: 371 CSVs + fetch_manifest.json (367 entries) = 372 entries; HEART_USDT.csv present; NS_USDT.csv and RWA_USDT.csv missing.
- Tests: 273 passed, 0 failed, 82.43s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-26T00:42Z); no code changes since 2026-12-21T01:18Z; pytest/numpy/pandas installed to user site this session.
