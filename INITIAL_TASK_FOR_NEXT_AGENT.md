# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-17T13:33Z`).

## Current state (verified 2026-12-17T13:33:13Z via `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=2026-12-17T13:34:08.253760+00:00)`)
- Gate bound `next_eligible_refresh_at` = `2026-12-17T18:55:32.584114+00:00`. NOT ELIGIBLE until then (~5h22m at 13:33Z). No provider calls, no `--apply`, no grid work until the bound elapses.
- This pass (2026-12-17T13:33:13Z): offline gate re-check only; gate NOT ELIGIBLE until `2026-12-17T18:55:32.584114+00:00` (~5h22m remaining); no provider call, no `--apply`, no grid work; state unchanged (`AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0). Wakeup `wku_284269c80001JlPUTRKDQKmNSm` is scheduled due `2026-12-17T19:00:32Z` (~5 min after bound); on fire, re-verify the gate before any provider call.
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0, batch_selected=[] (per `universe/last_scan.json`, recorded 2026-12-16T18:55:33.149527Z).
- Latest scan `mcap_snapshot_20261216_185532`, snapshot_path `universe/mcap_snapshot_20261216_185532.json`, scanned_at `2026-12-16T18:55:32.584114+00:00`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1148730, coverage_reaches_below_floor=true ($1,148,730 < floor $1,171,778).
- Floor: CWEB/USDT $1,171,778 (moved from NUM/USDT $1,198,385 — floor is re-read from the fresh snapshot).
- Eligible unseen below floor: 0. **No new eligible candidates; state stays AWAITING.**
- Universe n=366 (`universe/mcap_rank.json` updated_at=2026-12-14T05:17:09.192131Z, snapshot_id=`mcap_snapshot_20261214_051432`). Last 5: TT/USDT, NUM/USDT, NS/USDT, CERE/USDT, CWEB/USDT.
- Dry run only (no `--apply`): `universe/mcap_rank.json` unchanged (366 symbols). Do NOT apply — eligible_unseen=0.
- Baseline grid `results/20261022_134500_grid` complete: progress.json completed_cells=24222, next_cell=null, all_symbols_processed=true, stopped=false (n_symbols=368 invocation list includes duplicates; invocation_symbols=366). No resume needed unless universe expands. Do NOT rerun grids.
- PF re-verified (direct scan of 24,222 `results/*/P*/summary.json`): 52 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed in 68.28s, 0 failed (`PYTHONPATH=. python3 -m pytest tests -q`, verified 2026-12-17T13:33Z); no code changed since (only handoff-document checkpoint commits), no rerun needed unless code changes.

## What to do
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-17T18:55:32.584114+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md` (append a new `## Gate-check row — <UTC>Z (this pass)`), update `TASK_FOR_NEXT_AGENT.md` and this handoff, and await/reschedule the scheduler wakeup (~5 min after the bound) if no wakeup is pending. No provider calls.
3. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor AND fixture/grid coverage exists. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

**Constraints:** historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

**Validation commands:**
```bash
PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
PYTHONPATH=. python3 -m pytest tests -q
```

**Wakeup:** `wku_284269c80001JlPUTRKDQKmNSm` due `2026-12-17T19:00:32Z` (~5 min after the bound). If it is not pending when you start (e.g. a fresh session), re-check the gate first and schedule a wakeup due ~`2026-12-17T19:00:32Z`. On fire, re-verify the gate before any provider call.