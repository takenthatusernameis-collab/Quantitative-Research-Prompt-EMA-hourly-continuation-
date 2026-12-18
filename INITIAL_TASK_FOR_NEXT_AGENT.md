# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-18T13:59Z`), and this file.

## Current state (gate verified 2026-12-18T14:03Z; prior dry-run fetch complete 2026-12-17T22:23Z)
- Gate bound `next_eligible_refresh_at` = `2026-12-18T22:23:14.338437+00:00`. NOT ELIGIBLE until then (~8h19m remaining at 14:03Z). No provider calls, no `--apply`, no grid work until the bound elapses.
- This pass (handoff row 2026-12-18T14:03Z; gate verified 14:03:24.642271Z): gate NOT ELIGIBLE at `2026-12-18T14:03:24.642271+00:00`; offline-only check, no provider call, no `--apply`, no grid work (~8h19m remaining). The prior task (2026-12-17T22:23Z) is COMPLETE: gate was eligible at `2026-12-17T18:55:32.584114+00:00`, exactly one 25-page dry-run fetch (no `--apply`) ran → snapshot `mcap_snapshot_20261217_222314` fetched `2026-12-17T22:23:14.338437+00:00`, eligible_unseen=0, state stays `AWAITING_NEW_ELIGIBLE_CANDIDATES`, `universe/mcap_rank.json` unchanged (366 symbols). Handoff updated with the next bound and the new wakeup id.
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0, batch_selected=[] (per `universe/last_scan.json`, recorded `2026-12-17T22:23:14.894743Z`).
- Latest scan `mcap_snapshot_20261217_222314`, snapshot_path `universe/mcap_snapshot_20261217_222314.json`, scanned_at `2026-12-17T22:23:14.338437+00:00`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1194702, coverage_reaches_below_floor=true ($1,194,702 < floor $1,194,984).
- Floor: NUM/USDT $1,194,984 (moved from CWEB/USDT $1,171,778 — floor is re-read from the fresh snapshot).
- Eligible unseen below floor: 0. **No new eligible candidates; state stays AWAITING.**
- Universe n=366 (`universe/mcap_rank.json` updated_at=2026-12-14T05:17:09.192131Z, snapshot_id=`mcap_snapshot_20261214_051432`). Last 5: TT/USDT, NUM/USDT, NS/USDT, CERE/USDT, CWEB/USDT.
- Dry run only (no `--apply`): `universe/mcap_rank.json` unchanged (366 symbols). Do NOT apply — eligible_unseen=0.
- Baseline grid `results/20261022_134500_grid` complete: progress.json completed_cells=24222, next_cell=null, all_symbols_processed=true, stopped=false (n_symbols=368 invocation list includes duplicates; invocation_symbols=366). No resume needed unless universe expands. Do NOT rerun grids.
- PF re-verified (direct scan of 24,222 `results/*/P*/summary.json`): 52 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed in 137.99s, 0 failed (`PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q`, fresh rerun 2026-12-17T18:33Z; /tmp/kvenv has pytest 9.2.0/numpy 2.5.5/pandas 3.1.2/requests). Default system python3 lacks pytest/numpy/pandas/requests — create a venv and install them to rerun. No code changes since 13:33Z (git clean at 2026-12-18T01:30Z; checkpoint commits only), so no rerun was required.

## What to do
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-18T22:23:14.338437+00:00`). Pass a **datetime** to `gate_status`, not a string.
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md` (append a new `## Gate-check row — <UTC>Z (this pass)`), update `TASK_FOR_NEXT_AGENT.md` and this handoff, and await/reschedule the scheduler wakeup (~5 min after the bound) if no wakeup is pending. No provider calls. A wakeup is scheduled (`wku_289747d6f001E2h8XlLaKE5FtW`, due `2026-12-18T22:28:14Z`), superseding stale `wku_2896e4327001nQFBHAxWOS9hL6` (not pending in this session).
3. If eligible: run at most one 25-page snapshot dry-run (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor AND fixture/grid coverage exists. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

**Constraints:** historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy (three distinct failed attempts across two data/source approaches or a documented structural limit → stop repeating and do the next bounded no-cost exploratory/source-independent task).

**Validation commands:**
```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q   # or: python3 -m venv /tmp/kvenv && /tmp/kvenv/bin/pip install pytest numpy pandas requests
```

**Wakeup:** scheduled `wku_289747d6f001E2h8XlLaKE5FtW` due `2026-12-18T22:28:14Z` (~5 min after the bound `2026-12-18T22:23:14Z`), superseding stale `wku_2896e4327001nQFBHAxWOS9hL6`. If no wakeup is pending when you start (e.g. a fresh session), re-check the gate first and schedule one. On fire, re-verify the gate before any provider call.
