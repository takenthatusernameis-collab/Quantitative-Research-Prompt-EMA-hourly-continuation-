# TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

Mirror of `INITIAL_TASK_FOR_NEXT_AGENT.md` (updated 2026-12-19T23:43Z).

## Status at handoff (2026-12-19T23:43Z)

- **Prior task COMPLETE:** gate was eligible at bound `2026-12-19T22:47:37.804802Z` and exactly one 25-page dry-run fetch ran (no `--apply`): snapshot `mcap_snapshot_20261219_234045` fetched 2026-12-19T23:40:45.089659Z, 25/25 pages, 2500 entries, lowest rank 2500 ($1,229,288). Floor moved to GMEE/USDT $1,365,494 (was P2P/USDT $1,254,664); `coverage_reaches_below_floor=true`. `eligible_unseen_below_floor_count=0`, `eligible_unseen_below_floor=[]`, `batch_selected=[]` → no new eligible candidates; state stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`. Dry run only: `universe/mcap_rank.json` unchanged (366 symbols, updated_at 2026-12-14T05:17:09.192131Z, applied snapshot `mcap_snapshot_20261214_051432`). `next_eligible_refresh_at=2026-12-20T23:40:45.089659Z`.
- **This pass (2026-12-19T23:43Z) re-verified the gate with a datetime:** NOT ELIGIBLE, bound `2026-12-20T23:40:45.089659Z` (~24 h remaining); no provider call, no fetch, no grid rerun. Grid still fully complete: `completed_cells=24222`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`. Wakeup `wku_290b0da80001Yr1X9TOJo681kq` scheduled due 2026-12-20T23:45:45Z.

- **This pass (2026-12-19T23:47Z) re-verified the gate with a datetime:** NOT ELIGIBLE until bound `2026-12-20T23:40:45.089659Z` (~24 h remaining); no provider call, no fetch, no grid rerun. A new wakeup `wku_290b493a6001Q3e5l3XSeku2FF` is scheduled due ~`2026-12-20T23:45:45Z` (~5 min after the bound); prior-session `wku_290b0da80001Yr1X9TOJo681kq` is not pending in this session.
- **This pass (2026-12-20T02:02Z) re-verified the gate with a datetime:** NOT ELIGIBLE until bound `2026-12-20T23:40:45.089659Z` (~21.7 h remaining; now `2026-12-20T02:02:30.018299+00:00`); no provider call, no fetch, no grid rerun. State stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`. Scheduling a new wakeup due ~`2026-12-20T23:45:45Z`.

## What the next agent must do

1. Re-verify gate eligibility at start with a **datetime** (a string raises `TypeError`). If still not eligible (expected until `2026-12-20T23:40:45.089659Z`): append a new `## Gate-check row — <UTC>Z (this pass; offline wait)` to `NEXT_AGENT_TASK.md`, update `TASK_FOR_NEXT_AGENT.md` and `INITIAL_TASK_FOR_NEXT_AGENT.md`, ensure a wakeup due ~`2026-12-20T23:45:45Z` is pending (schedule `wku_290b0da80001Yr1X9TOJo681kq` if lost/expired), and make no provider calls.
2. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~24 min for the script's built-in 30s/page pacing and 429 retries — do not let a short shell timeout kill it). Record snapshot id, coverage, floor, eligible_unseen, and new bound. Do NOT apply without coverage. Expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture/grid coverage exists for new candidates. Do not retry more than once per bound.
3. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two independent data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -m pytest tests -q   # or: python3 -m venv /tmp/kvenv && /tmp/kvenv/bin/pip install pytest numpy pandas requests && /tmp/kvenv/bin/python -m pytest tests -q
```

## Wakeup

Wakeup due ~`2026-12-20T23:45:45Z` (`wku_290b0da80001Yr1X9TOJo681kq`), ~5 min after the bound `2026-12-20T23:40:45Z`. On fire, re-verify the gate with a datetime before any provider call. If still not eligible, append a new gate-check row and schedule the next wakeup due ~`2026-12-21T00:05:45Z`. If eligible, run exactly one 25-page dry-run fetch with no `--apply` and follow the gate rules above.