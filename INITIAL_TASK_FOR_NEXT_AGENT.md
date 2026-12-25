# Initial Task for Next Agent — EMA Hourly Continuation Universe Expansion

Pass: 2026-12-25T15:12Z. Prior task complete: gate NOT ELIGIBLE (bound 2026-12-25T15:54:30.405485Z, ~42m remaining at pass time; re-verified at 15:12:22Z); offline wait only, no provider call, no --apply, no grid rerun, no candle fetch, no code/data changes. Full suite re-run this pass: 273 passed, 0 failed, 61.02s (completed 2026-12-25T15:14Z); last earlier run 143.47s (2026-12-25T07:36Z); no code changes since 2026-12-21T01:18Z. Authoritative state remains the last Gate-check row and NEXT_AGENT_TASK.md. Fresh session had no pending wakeup, so this pass armed `wku_2adc4dcec001D4TPf8sL42zyMW` due 2026-12-25T15:59:30Z.

## Your single task

Wait for the refresh bound to elapse, then perform exactly one gated universe-refresh pass and report. Do NOT query the provider before the bound elapses.

1. Re-verify the gate with a datetime at/after the bound:
   PYTHONPATH=. python3 -c "
   from datetime import datetime, timezone
   import json
   from scripts.refresh_gate import gate_status
   with open('universe/last_scan.json') as f: state=json.load(f)
   print(gate_status(state, now=datetime(2026,12,25,15,59,30,tzinfo=timezone.utc)))
   "
   If eligible=False, re-arm a wakeup ~5 min after the bound and stop (offline wait).

2. If eligible=True, run exactly ONE 25-page dry-run (no --apply):
   PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10
   Record snapshot id, coverage (pages/entries), floor, eligible_unseen_below_floor_count, next_eligible_refresh_at.

3. Expand + resume the grid ONLY if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates:
   PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 --apply
   PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n <new_n> --max-cells 660
   Current candidate: RWA/USDT (rank 2470, $1,245,880) — but data/fixtures/RWA_USDT.csv is absent, so do not apply without a fixture task.

4. Otherwise (eligible_unseen=0 or incomplete coverage or missing fixture): state stays AWAITING_NEW_ELIGIBLE_CANDIDATES / EXPANSION_AVAILABLE; no --apply, no grid resume. Record the offline wait and re-arm ~24 h after the new bound.

## Constraints
- Historical research only; no orders/live trading; free public data only.
- Preserve EMA signal, fill logic, cost assumptions.
- Do not rerun the completed grid (24,288 cells, next_cell=null).
- Do not fetch candles for RWA/USDT or NS/USDT without a separate bounded task.
- Preserve negative/blocked results; do not promote candidates.

## Current state snapshot
- Bound: 2026-12-25T15:54:30.405485+00:00
- last_scan state: EXPANSION_AVAILABLE, eligible_unseen=1 (RWA/USDT), floor ZKJ/USDT $1,253,924, snapshot mcap_snapshot_20261224_155430, coverage 2500/25 pages reaches below floor.
- Universe: 367 entries / 364 unique, mcap_rank.json unchanged (snapshot_id mcap_snapshot_20261221_005538).
- Grid: results/20261022_134500_grid fully complete (24,288 cells, next_cell=null).
- Tests: 273 passed, 0 failed (last full run 61.02s, completed 2026-12-25T15:14Z; prior 143.47s at 07:36Z); pytest/numpy/pandas reinstalled to user site this session to run it.
- Wakeup to verify: `wku_2adc4dcec001D4TPf8sL42zyMW` due 2026-12-25T15:59:30Z (~5 min after the bound). This fresh session had no pending wakeup (`cron_list` empty); the prior `wku_2ac210972001L1qsPg07gQ84NH` was not visible/pending, so this one supersedes all prior wakeups. If the wakeup is not visible/pending when the next agent starts, schedule an equivalent one ~5 min after `2026-12-25T15:54:30Z`.
