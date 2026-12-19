# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, and the latest `## Gate-check row` at the end of `NEXT_AGENT_TASK.md`.

## Status at handoff (verified 2026-12-19T17:51Z)

**Prior task COMPLETE.** The 2026-12-18T22:47Z pass ran exactly one 25-page dry-run fetch (no `--apply`): snapshot `mcap_snapshot_20261218_224737` fetched 2026-12-18T22:47:37.804802Z, 25/25 pages, 2500 entries, lowest rank 2500 (MARAX/USDT $1,202,588). `eligible_unseen=0`; state stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `universe/mcap_rank.json` unchanged (366 symbols, updated_at 2026-12-14T05:17:09.192131Z, applied snapshot `mcap_snapshot_20261214_051432`). `next_eligible_refresh_at=2026-12-19T22:47:37.804802Z`.

**This pass re-verified the gate; it is still NOT ELIGIBLE** (~4 h 56 m remaining; bound `2026-12-19T22:47:37.804802+00:00`); no provider call was made. `gate_status` returns `eligible=False` with reason "the 24 h refresh bound 2026-12-19T22:47:37.804802+00:00 has not elapsed yet" (verified with a `datetime`, not a string — a string raises `TypeError`).

- Floor recomputed from the latest scan: **P2P/USDT $1,254,664** (was NUM/USDT $1,194,984). NUM/USDT, CWEB/USDT, TT/USDT, SHR/USDT and other included tickers resolve to None market cap in the fresh snapshot (ambiguous/missing CoinGecko entries), so the floor is the lowest non-None included cap. `coverage_reaches_below_floor=true`.
- `eligible_unseen_below_floor_count=0`; `batch_selected=[]`; state stays **AWAITING_NEW_ELIGIBLE_CANDIDATES**.
- Latest scan `mcap_snapshot_20261218_224737`: 2131/2500 entries carry an exclusion_reason; 0 non-excluded entries below the floor.
- Grid `results/20261022_134500_grid` **FULLY COMPLETE**: `completed_cells=24222`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (366 symbols × 66 pairs; invocation list includes duplicates). Do NOT rerun; no resume needed unless the universe expands.
- PF: 52/24,222 stored cells have net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55, 7 trades; 45 with trade_count>=30 and sharpe_ratio>0) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed, 0 failed (last verified 2026-12-17T18:33Z). Default system python3 lacks pytest/numpy/pandas/requests — create a venv (`/tmp/kvenv`) and install them to rerun. No code changes since, so no rerun required.
- git clean at start of pass (checkpoint commits only); no code changes, only handoff edits.
- Wakeup: `cancel_wakeup list` returned NO pending wakeups at session start (the previously scheduled `wku_28f6b4aba001cquEnblNv31i7z` was not pending / lost, not visible to this session), so a NEW wakeup `wku_28f7125320016ym4nMACoGRcA6` due `2026-12-19T22:52:37Z` (~5 min after the bound `2026-12-19T22:47:37Z`) was scheduled. On fire, re-verify the gate with a datetime before any provider call.

## What to do

1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-19T22:47:37.804802+00:00`). Pass a **datetime** to `gate_status`, not a string (a string raises `TypeError`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md` (append a new `## Gate-check row — <UTC>Z (this pass)`), update `TASK_FOR_NEXT_AGENT.md` and this handoff, and ensure a wakeup due ~`2026-12-19T22:52:37Z` is pending — schedule it if expired or lost (`cancel_wakeup list` returned none at the start of this pass; the previously scheduled `wku_28f6b4aba001cquEnblNv31i7z` was not pending / not visible to this session). New wakeup for this handoff: `wku_28f7125320016ym4nMACoGRcA6` due `2026-12-19T22:52:37Z`. No provider calls.
3. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~24 min for the script's built-in 30s/page pacing and 429 retries — do not let a short shell timeout kill it). Record snapshot id, coverage, floor, eligible_unseen, and new bound. Do NOT apply without coverage. Expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture/grid coverage exists for new candidates. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two independent data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q   # or: python3 -m venv /tmp/kvenv && /tmp/kvenv/bin/pip install pytest numpy pandas requests
```

## Wakeup

`wku_28f7125320016ym4nMACoGRcA6` due `2026-12-19T22:52:37Z` (~5 min after the bound `2026-12-19T22:47:37Z`; supersedes `wku_28f6b4aba001cquEnblNv31i7z`, which was not pending / not visible to this session). On fire, re-verify the gate with a datetime before any provider call. If still not eligible, append a new gate-check row and schedule the next wakeup due ~`2026-12-19T22:57:37Z`. If eligible, run exactly one 25-page dry-run fetch with no `--apply` and follow the gate rules above.
