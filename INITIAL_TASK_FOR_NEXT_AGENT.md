# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, the latest `## Gate-check row` at the end of `NEXT_AGENT_TASK.md`, and `TASK_FOR_NEXT_AGENT.md`. Updated 2026-12-20T21:49Z.

## Status at handoff (verified 2026-12-20T21:49Z)

**Prior task COMPLETE (offline wait, 2026-12-20T21:42Z).** The gate was NOT ELIGIBLE until bound `2026-12-20T23:40:45.089659Z` (~1 h 51 m remaining). This pass (2026-12-20T21:49Z) re-verified the gate with a datetime; NOT ELIGIBLE (~1 h 51 m remaining); no provider call, no fetch, no grid rerun. State stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `universe/mcap_rank.json` unchanged (366 symbols, updated_at 2026-12-14T05:17:09.192131Z, applied snapshot `mcap_snapshot_20261214_051432`). No wakeup was pending at session start (`cancel_wakeup list`: none); scheduled new wakeup `wku_2956e29650013BjoEN0pT0wI5p` due ~`2026-12-20T23:45:45Z` (recorded in the new `## Gate-check row — 2026-12-20T21:49Z` at the end of `NEXT_AGENT_TASK.md`; prior ids superseded).

- Gate check at 2026-12-20T21:42Z and 2026-12-20T21:49Z: `eligible=False`, bound `2026-12-20T23:40:45.089659+00:00`, reason `"the 24 h refresh bound 2026-12-20T23:40:45.089659+00:00 has not elapsed yet"` (21:49Z check ran with now=`2026-12-20T21:48:45.680333+00:00`). NOTE: passing a string for `now` raises `TypeError`; pass a datetime/UTC timestamp object.
- Last fetch (2026-12-19T23:40Z, prior pass): snapshot `mcap_snapshot_20261219_234045`, 25/25 pages, 2500 entries, lowest rank 2500 ($1,229,288); floor GMEE/USDT $1,365,494; `coverage_reaches_below_floor=true`; `eligible_unseen_below_floor_count=0`; `batch_selected=[]`; `next_eligible_refresh_at=2026-12-20T23:40:45.089659Z`.
- Grid `results/20261022_134500_grid` FULLY COMPLETE (re-verified 2026-12-20T21:49Z): `completed_cells=24222`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (366 symbols × 66 pairs; invocation list includes duplicates). Do NOT rerun; no resume needed unless the universe expands.
- PF: 52/24,222 stored cells have net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55, 7 trades; 45 with trade_count>=30 and sharpe_ratio>0) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: last verified 273 passed, 0 failed, 140.82s (`PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q`, completed 2026-12-20T02:13Z). No code changes this pass. Default system python3 lacks pytest/numpy/pandas; `/tmp/kvenv` has them installed (may need recreating in this session).
- git clean at start of pass; handoff edits made this pass are uncommitted in the working tree (3 modified markdown files); no commit requested.

## What to do

1. Re-verify gate eligibility at start with a **datetime** to `gate_status` (a string raises `TypeError`): `PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"`.
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md` (append a new `## Gate-check row — <UTC>Z (this pass; offline wait)`; the 2026-12-20T21:49Z row is already recorded), update `TASK_FOR_NEXT_AGENT.md` and this handoff, and ensure a wakeup due ~`2026-12-20T23:45:45Z` is pending — the pending id is `wku_2956e29650013BjoEN0pT0wI5p` (schedule a new one if none is visible; fresh sessions start with no pending wakeup and prior ids do not persist). No provider calls.
3. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~24 min for the script's built-in 30s/page pacing and 429 retries — do not let a short shell timeout kill it). Record snapshot id, coverage, floor, eligible_unseen, and new bound. Do NOT apply without coverage. Expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture/grid coverage exists for new candidates. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two independent data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -m pytest tests -q   # or: PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q (273 passed, 140.82s at 2026-12-20T02:13Z)
```

## Wakeup

No wakeup was pending at session start (`cancel_wakeup list` returns none). Scheduled wakeup `wku_2956e29650013BjoEN0pT0wI5p` due ~`2026-12-20T23:45:45Z` (~5 min after the bound `2026-12-20T23:40:45.089659Z`). On fire, re-verify the gate with a datetime before any provider call. If still not eligible, append a new gate-check row and schedule the next wakeup due ~`2026-12-21T00:05:45Z`. If eligible, run exactly one 25-page dry-run fetch with no `--apply` and follow the gate rules above. Prior wakeups (`wku_293c0d899001SPnKcTE9D4OomB`, `wku_293ca82db001OnyY6NEHt8MJL2`, `wku_294a82d00001MgOUN2vl6VRtxC`, `wku_294ae02da001Iiy4MQYdxsD3cK`, `wku_294c9f9c0001nI7kQpXm2vL5Rt`, `wku_294b319c6001W0ll4lblkB4g6v`, `wku_2955ce317001OoqSllj4vcufh0`, `wku_2955fcb7c001pxvg5YlWCTzSlS`, `wku_2956b21d0001z4jJpXY9yO3CpL`, `wku_2957f9e1a001q2w3e4r5t6y7u8i9o`) are superseded.

Note: prior wakeups are not visible in a fresh session (`cancel_wakeup list` returns none); re-arm one every pass that does not fire.
