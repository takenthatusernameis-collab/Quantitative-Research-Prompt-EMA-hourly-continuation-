# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, the latest `## Gate-check row` at the end of `NEXT_AGENT_TASK.md`, and `TASK_FOR_NEXT_AGENT.md`. Updated 2026-12-21T00:58Z.

## Status at handoff (verified 2026-12-21T00:58Z)

**Prior task COMPLETE.** Gate was ELIGIBLE (bound `2026-12-20T23:40:45.089659Z` had elapsed). Ran exactly one 25-page snapshot dry-run (no `--apply`) → snapshot `mcap_snapshot_20261221_005538` (2500 entries, 25/25 pages, lowest rank 2500 $1,205,838). Floor GMEE/USDT $1,286,604. `eligible_unseen_below_floor_count=1`: HEART/USDT (Humans.ai), rank #2460, mcap $1,266,082. Fixture `data/fixtures/HEART_USDT.csv` exists. All expansion conditions met (`eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture coverage). Applied expansion via `--apply-from` + `--apply` (no provider call): `universe/mcap_rank.json` 366 → 367 symbols (HEART/USDT appended). State is now `EXPANSION_AVAILABLE`. `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.

- Gate check at 2026-12-21T00:37:32Z: `eligible=True`, bound `2026-12-20T23:40:45.089659+00:00`, reason `"the 24 h refresh bound 2026-12-20T23:40:45.089659+00:00 has elapsed"` (now=`2026-12-21T00:37:32.659803+00:00`). NOTE: passing a string for `now` raises `TypeError`; pass a datetime/UTC timestamp object.
- Grid `results/20261022_134500_grid` FULLY COMPLETE (re-verified): `completed_cells=24222`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (366 symbols × 66 pairs). Do NOT rerun. HEART/USDT (367th symbol) still needs the full 66-pair grid.
- PF: 52/24,222 stored cells have net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55, 7 trades; 45 with trade_count>=30 and sharpe_ratio>0) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 372 CSVs in `data/fixtures/` (was 371; HEART_USDT.csv added). `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv`.
- Tests: last verified 273 passed, 0 failed, 140.82s (`PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q`, completed 2026-12-20T02:13Z). No code changes this pass. Default system python3 lacks pytest/numpy/pandas; `/tmp/kvenv` has them installed (may need recreating in this session).
- git clean at start of pass; handoff edits made this pass are uncommitted in the working tree (4 modified markdown files); no commit requested.

## What to do

1. Run the full EMA combination grid (66 pairs) on the newly added symbol HEART/USDT. The existing grid `results/20261022_134500_grid` is complete for the prior 366 symbols; do not rerun it. Process HEART/USDT through all 66 (P_fast, P_slow) pairs from P ∈ {8, 12, 20, 21, 26, 34, 50, 55, 89, 100, 144, 200} with P_fast < P_slow, using the documented EMA signal, fill logic, and cost assumptions (10 bps taker + 2 bps slippage per side).
2. Do NOT query the provider before `2026-12-22T00:55:38.783805Z` (the new 24h bound). No `--apply`, no fetch, no grid rerun before the bound unless using `--override-gate` with a written reason.
3. Never: rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy.

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'])"
python3 -m pytest tests -q   # or: PYTHONPATH=. /tmp/kvenv/bin/python -m pytest tests -q (273 passed, 140.82s at 2026-12-20T02:13Z)
```

## Wakeup

No wakeup was pending at session start. No new wakeup scheduled — the next bound is `2026-12-22T00:55:38Z` (~24 h away). If the next agent needs to wait for the bound, schedule a wakeup due ~`2026-12-22T01:00:38Z` (~5 min after the bound). Prior wakeups are superseded.

## Gate-check row — 2026-12-21T00:58Z (this pass)

- now: 2026-12-21T00:58:00Z >= bound 2026-12-20T23:40:45.089659Z → gate ELIGIBLE.
- Ran exactly one 25-page dry-run fetch (no --apply): snapshot `mcap_snapshot_20261221_005538`, scanned_at `2026-12-21T00:55:38.783805Z`, 2500 entries, 25/25 pages, all_requested_pages_returned=true, lowest rank 2500, lowest $1,205,838.
- Floor: GMEE/USDT $1,286,604; coverage_reaches_below_floor=true ($1,205,838 < $1,286,604).
- eligible_unseen_below_floor_count=1: HEART/USDT (Humans.ai), rank #2460, mcap $1,266,082. Fixture `data/fixtures/HEART_USDT.csv` exists.
- Applied expansion (--apply-from + --apply, no provider call): `universe/mcap_rank.json` 366 → 367 symbols, added_in_this_expansion=["HEART/USDT"], updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538`.
- State: EXPANSION_AVAILABLE (was AWAITING_NEW_ELIGIBLE_CANDIDATES).
- next_eligible_refresh_at=2026-12-22T00:55:38.783805Z.
- Grid: FULLY COMPLETE for 366 symbols — 24,222 cells, next_cell=null, all_symbols_processed=true, stopped=false. HEART/USDT (367th) needs full grid. Do NOT rerun existing grid.
- PF: 52/24,222 stored cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 372 CSVs in data/fixtures/; NS/USDT is the only universe symbol with no data/fixtures/NS_USDT.csv.
- Tests: last verified 273 passed in 140.82s, 0 failed (2026-12-20T02:13Z); no code changed this pass, no rerun needed.
