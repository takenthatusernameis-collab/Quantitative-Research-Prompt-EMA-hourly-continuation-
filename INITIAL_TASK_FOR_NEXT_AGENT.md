# Initial Task for Next Agent — EMA Hourly Continuation Universe Refresh

Pass: 2026-12-25T15:17Z. Prior task complete: the 2026-12-25T15:12Z pass re-verified the gate NOT ELIGIBLE and armed `wku_2adc4dcec001D4TPf8sL42zyMW`; this fresh session had no pending wakeup (`cron_list` empty), so it re-verified NOT ELIGIBLE at 15:17:39Z and armed `wku_2adca55b9001SPdDbT8EK6grje` due 2026-12-25T15:59:30Z (~5 min after the bound). No provider call, no `--apply`, no grid rerun, no candle fetch, no code/data changes. Full suite last run: 273 passed, 0 failed, 61.02s (completed 2026-12-25T15:14Z); no code changes since 2026-12-21T01:18Z. Authoritative state remains the last `## Gate-check row` and this file.

## Your single task

Perform exactly ONE gated universe-refresh pass after the 24 h bound elapses, with a duplicate guard, then update the handoff and write a clear initial task for the next agent. Do NOT query the provider before the bound elapses.

Current bound: `2026-12-25T15:54:30.405485+00:00`. The gate is NOT ELIGIBLE before it.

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

- **If now < bound:** do nothing else. Re-arm a wakeup ~5 min after the bound and stop (offline wait). No provider call, no `--apply`, no grid rerun, no candle fetch, no code/data changes.
- **If now >= bound:** continue to step 3.

### Step 3 — Duplicate guard (avoid a second provider pass)

Before any fetch, check whether a post-bound dry-run already exists:
- `universe/last_scan.json` `recorded_at` > bound, OR
- newest `universe/mcap_snapshot_*` timestamp/fetched_at > bound.

If one exists: do NOT re-run the provider. Record the existing snapshot id/coverage/floor/eligible_unseen/new bound in the handoff and stop. If none exists, continue.

### Step 4 — Run exactly one 25-page dry-run (no `--apply`)

```
PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10
```

Expect ~17-24 min with 30s paging pauses / 429 retries. Record: snapshot id, coverage (pages/entries, all_requested_pages_returned, lowest rank/cap), floor, `eligible_unseen_below_floor_count`, `batch_selected`, and the new `next_eligible_refresh_at`.

### Step 5 — Expand + resume the grid ONLY if all conditions hold

Expand/resume only if ALL of:
1. `eligible_unseen > 0`, AND
2. `coverage_reaches_below_floor == true`, AND
3. a fixture exists for every new candidate.

If so:
```
PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 --apply
PYTHONPATH=. python3 scripts/run_grid.py --resume results/20261022_134500_grid --n <new_n> --max-cells 660
```

Current candidate is RWA/USDT (rank 2470, $1,245,880), but `data/fixtures/RWA_USDT.csv` is absent. If RWA/USDT is the only eligible candidate and still lacks a fixture: do NOT apply/resume; record the offline wait and re-arm a wakeup ~24 h after the new bound. Do not fetch candles for RWA/USDT or NS/USDT without a separate bounded task.

If not eligible, or no new eligible candidate has a fixture: record the offline wait and re-arm ~24 h after the new bound.

## Constraints

- Historical research only; no orders/live/paper trading; free public data only; no-cost tooling.
- Preserve the documented EMA signal, fill logic, and cost assumptions (10 bps taker + 2 bps slippage per side) unless a new, versioned experiment explicitly changes them.
- Never describe fixtures as market evidence.
- Keep confirmatory strictly separate from exploratory; never label a current-universe snapshot as point-in-time historical truth.
- Do not silently reduce frozen history, sample, execution, or cost requirements.
- Preserve all negative/blocked results; do not select a winner on the final holdout or claim profitability without auditable net-of-cost results, provenance, and independent checks.
- Never rerun the completed 24,288-cell grid to chase NS/USDT or RWA/USDT without a separate bounded task and a fixture.

## Current state snapshot (re-verified 2026-12-25T15:17:39Z)

- Gate: NOT ELIGIBLE until bound `2026-12-25T15:54:30.405485+00:00` (~37m remaining at 15:17:39Z). `last_scan.json`: state `EXPANSION_AVAILABLE`, `eligible_unseen_below_floor_count=1` (RWA/USDT rank 2470 $1,245,880), `coverage_reaches_below_floor=true`, floor ZKJ/USDT $1,253,924, snapshot `mcap_snapshot_20261224_155430` (2500 entries, 25/25 pages, lowest rank 2500 $1,203,470).
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538` (unchanged — dry run only, no `--apply`).
- Grid: `results/20261022_134500_grid` fully complete, 24,288 cells, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`. Do NOT rerun.
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 entries; HEART_USDT.csv present; NS_USDT.csv and RWA_USDT.csv missing.
- Tests: 273 passed, 0 failed, 61.02s (completed 2026-12-25T15:14Z); no code changes since 2026-12-21T01:18Z.
- Wakeup: `wku_2adca55b9001SPdDbT8EK6grje` due `2026-12-25T15:59:30Z`; this fresh session had no pending wakeup, so it armed this one, superseding all prior wakeups. If not visible/pending in a fresh session, schedule an equivalent one ~5 min after the bound.

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'], len(set(u['symbols'])))"
python3 -m pytest tests -q   # 273 passed, 61.02s at 2026-12-25T15:14Z (pytest/numpy/pandas via `pip install --user`)
```

Note: passing a string as `now` raises `TypeError`; pass a `datetime`/`timezone.utc` object.

## Files changed this pass

- `TASK_FOR_NEXT_AGENT.md` (appended `## Gate-check row — 2026-12-25T15:17Z`; header/current-pass/status/tests/git/wakeup updates).
- `NEXT_AGENT_TASK.md` (appended the same gate-check row and refreshed the current-handoff/latest-pass text).
- `INITIAL_TASK_FOR_NEXT_AGENT.md` (this rewrite: explicit pre-bound vs post-bound steps, duplicate guard, current-state snapshot, validation commands).
- No code/data changes; handoff edits uncommitted; no commit requested.

## Next

After the bound, follow steps 1-5 above with the duplicate guard. RWA/USDT remains the only eligible unseen candidate and still lacks a fixture; do not fetch candles or rerun the grid to chase it without a separate bounded task.