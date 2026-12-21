# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, the latest `## Gate-check row` at the end of `NEXT_AGENT_TASK.md`, and `TASK_FOR_NEXT_AGENT.md`. Updated 2026-12-21T01:18Z.

## Status at handoff (verified 2026-12-21T01:18Z)

**Prior task COMPLETE.** Gate was ELIGIBLE (bound `2026-12-20T23:40:45.089659Z` had elapsed). Ran exactly one 25-page snapshot dry-run (no `--apply`) → snapshot `mcap_snapshot_20261221_005538` (2500 entries, 25/25 pages, lowest rank 2500 $1,205,838). Floor GMEE/USDT $1,286,604. `eligible_unseen_below_floor_count=1`: HEART/USDT (Humans.ai), rank #2460, mcap $1,266,082. Fixture `data/fixtures/HEART_USDT.csv` exists. All expansion conditions met (`eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture coverage). Applied expansion via `--apply-from` + `--apply` (no provider call): `universe/mcap_rank.json` 366 → 367 symbols (HEART/USDT appended). State is now `EXPANSION_AVAILABLE`.

**Grid on HEART/USDT COMPLETE.** Ran the full 66-pair EMA grid on HEART/USDT by resuming `results/20261022_134500_grid` (`--n 367`, no `--apply`, no fetch). Existing grid for the prior 366 symbols was NOT rerun. `completed_cells=24288` (24,222 prior + 66 HEART), `next_cell=null`, `all_symbols_processed=true`, `stopped=false`. HEART/USDT all 66 cells stored (P8_12 … P144_200). HEART net PF is < 1 on every cell (max 0.7222 at P12_200) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.

- Gate check: `eligible=False`, bound `2026-12-22T00:55:38.783805+00:00` (now≈`2026-12-21T01:13:29+00:00`). Reason: the 24 h refresh bound has not elapsed yet. NOTE: passing a string for `now` raises `TypeError`; pass a datetime/UTC timestamp object.
- Grid `results/20261022_134500_grid` FULLY COMPLETE: `completed_cells=24288`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`. Do NOT rerun. HEART/USDT (367th symbol) grid is now done too.
- Fixtures: 372 CSVs in `data/fixtures/` (was 371; HEART_USDT.csv added). `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv`.
- Tests: 273 passed, 0 failed, 82.00s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T01:18Z). No code changes this pass. Default system python3 lacks pytest/numpy/pandas; installed to user site-packages for this session (`/tmp/kvenv` does not exist).
- git clean at start of pass; handoff edits made this pass are uncommitted in the working tree (4 modified markdown files); no commit requested.

## What to do

1. NOTHING until `2026-12-22T00:55:38.783805Z` — the gate is not eligible and the provider must not be queried before the bound. No `--apply`, no fetch, no grid rerun before the bound unless using `--override-gate` with a written reason.
2. After the bound elapses, re-check `gate_status(universe/last_scan.json)`. If eligible, follow the adaptive research-gate policy (README.md / AGENTS.md #4) to decide whether to refresh the market-cap ranking. Any refresh is a separate, explicitly bounded step; do not conflate it with this grid completion.
3. Never: rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the AGENTS.md adaptive research-gate policy.

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'])"
python3 -m pytest tests -q   # 273 passed, 82.00s at 2026-12-21T01:18Z
```

## Wakeup

No wakeup was pending at session start. No new wakeup scheduled — the next bound is `2026-12-22T00:55:38Z` (~24 h away). If the next agent needs to wait for the bound, schedule a wakeup due ~`2026-12-22T01:00:38Z` (~5 min after the bound). Prior wakeups are superseded.

## Gate-check row — 2026-12-21T01:18Z (this pass)

- now ≈ `2026-12-21T01:13:29Z` < bound `2026-12-22T00:55:38.783805Z` → gate NOT ELIGIBLE.
- Expansion already applied this pass: `universe/mcap_rank.json` 366 → 367 symbols, added_in_this_expansion=["HEART/USDT"], updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538`.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE (was AWAITING_NEW_ELIGIBLE_CANDIDATES). next_eligible_refresh_at=`2026-12-22T00:55:38.783805Z`.
- Grid: FULLY COMPLETE — 24,288 cells (24,222 prior + 66 HEART/USDT), next_cell=null, all_symbols_processed=true, stopped=false. Do NOT rerun existing grid. HEART/USDT grid now complete.
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1 (max 0.7222). Full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 372 CSVs in data/fixtures/; NS/USDT is the only universe symbol with no data/fixtures/NS_USDT.csv.
- Tests: 273 passed in 82.00s, 0 failed (2026-12-21T01:18Z); no code changed this pass.
