# TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

Mirror of `INITIAL_TASK_FOR_NEXT_AGENT.md` (updated 2026-12-20T18:25Z).

## Status at handoff (2026-12-20T18:25Z)

- **Prior task COMPLETE (offline wait):** this pass (2026-12-20T18:25Z) re-verified the gate with a datetime; NOT ELIGIBLE until bound `2026-12-20T23:40:45.089659Z` (~5 h 15 m remaining); no provider call, no fetch, no grid rerun; state stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`; handoff docs updated (this file, `INITIAL_TASK_FOR_NEXT_AGENT.md`, and new `## Gate-check row — 2026-12-20T18:25Z` row in `NEXT_AGENT_TASK.md`). Wakeup is NOT currently pending in a fresh session (`cancel_wakeup list`: none); scheduled NEW wakeup `wku_294b319c6001W0ll4lblkB4g6v` due `2026-12-20T23:45:45Z` (~5 min after the bound `2026-12-20T23:40:45.089659Z`). Prior ids (`wku_293c0d899001SPnKcTE9D4OomB`, `wku_293ca82db001OnyY6NEHt8MJL2`, `wku_294a82d00001MgOUN2vl6VRtxC`, `wku_294c9f9c0001nI7kQpXm2vL5Rt`) are superseded and not visible in this session.
- Last fetch (2026-12-19T23:40Z, prior pass): snapshot `mcap_snapshot_20261219_234045`, 2500 entries / 25/25 pages, floor GMEE/USDT $1,365,494, `eligible_unseen_below_floor_count=0`, `batch_selected=[]`; `universe/mcap_rank.json` unchanged (366 symbols, updated_at 2026-12-14T05:17:09.192131Z, applied snapshot `mcap_snapshot_20261214_051432`).
- Grid `results/20261022_134500_grid` FULLY COMPLETE: `completed_cells=24222`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (366 symbols × 66 pairs; invocation list includes duplicates). Do NOT rerun; no resume needed unless the universe expands.
- PF: 52/24,222 stored cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55, 7 trades; 45 with trade_count>=30 and sharpe_ratio>0) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed, 0 failed, 140.82s (completed 2026-12-20T02:13Z); default system python3 lacks pytest/numpy/pandas; use `/tmp/kvenv`. No code changes this pass, so no reruns needed.
- git clean at start of pass; handoff edits uncommitted in the working tree (3 modified markdown files); no commit was requested.
- Gate-check rows at the end of `NEXT_AGENT_TASK.md` are the authoritative append-only log (2026-12-19T23:40Z through 2026-12-20T18:25Z).

## What the next agent must do

1. Re-verify gate eligibility at start with a **datetime** to `gate_status` (NOT ELIGIBLE until `2026-12-20T23:40:45.089659Z`; a string raises `TypeError`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md` (append a new `## Gate-check row — <UTC>Z (this pass; offline wait)`), update `TASK_FOR_NEXT_AGENT.md` and `INITIAL_TASK_FOR_NEXT_AGENT.md`, and ensure a wakeup due ~`2026-12-20T23:45:45Z` is pending. In a fresh session `cancel_wakeup list` returns none, so schedule a new one (do not assume the id from the prior pass persists). No provider calls.
3. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~24 min for the script's built-in 30s/page pacing and 429 retries — do not let a short shell timeout kill it). Record snapshot id, coverage, floor, eligible_unseen, and new bound. Do NOT apply without coverage. Expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture/grid coverage exists for new candidates. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two independent data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -m pytest tests -q   # or: PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q
```

## Wakeup

No wakeup is pending in a fresh session (`cancel_wakeup list`: none). Scheduled wakeup `wku_294b319c6001W0ll4lblkB4g6v` due ~`2026-12-20T23:45:45Z` (~5 min after the bound `2026-12-20T23:40:45.089659Z`). On fire, re-verify the gate with a datetime before any provider call. If still not eligible, append a new gate-check row and schedule the next wakeup due ~`2026-12-21T00:05:45Z`. If eligible, run exactly one 25-page dry-run fetch with no `--apply` and follow the gate rules above. Prior wakeup ids (`wku_293c0d899001SPnKcTE9D4OomB`, `wku_293ca82db001OnyY6NEHt8MJL2`, `wku_294a82d00001MgOUN2vl6VRtxC`, `wku_294ae02da001Iiy4MQYdxsD3cK`, `wku_294c9f9c0001nI7kQpXm2vL5Rt`) are superseded and not visible in this session.