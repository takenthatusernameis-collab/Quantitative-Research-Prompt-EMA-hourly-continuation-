# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, and the latest `## Gate-check row` at the end of `TASK_FOR_NEXT_AGENT.md`. Updated 2026-12-21T15:47:38Z.

## Bottom line

The prior task is COMPLETE. The universe was expanded to include HEART/USDT and the full 66-pair EMA grid is complete (24,288 cells). The refresh gate is NOT ELIGIBLE until `2026-12-22T00:55:38.783805Z` (~9 h 8 m remaining from now 2026-12-21T15:47:38Z). **Do not query the provider, fetch candles, rerun the grid, apply an expansion, or change costs/fills/EMA signal before that bound.**

## Status at handoff (verified 2026-12-21T15:23:05Z)

**Prior task COMPLETE.** Gate was ELIGIBLE (bound `2026-12-20T23:40:45.089659Z` had elapsed). Ran exactly one 25-page snapshot dry-run (no `--apply`) → snapshot `mcap_snapshot_20261221_005538` (2500 entries, 25/25 pages, lowest rank 2500 $1,205,838). Floor GMEE/USDT $1,286,604. `eligible_unseen_below_floor_count=1`: HEART/USDT (Humans.ai), rank #2460, mcap $1,266,082. Fixture `data/fixtures/HEART_USDT.csv` exists. All expansion conditions met (`eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture coverage). Expansion applied via `--apply-from` + `--apply` (no provider call): `universe/mcap_rank.json` 366 → 367 entries / 364 unique (HEART/USDT appended; AERO/USDT, SAFE/USDT, ACT/USDT each appear twice). State is `EXPANSION_AVAILABLE`.

**Grid on HEART/USDT COMPLETE.** Full 66-pair EMA grid on HEART/USDT by resuming `results/20261022_134500_grid` (`--n 367`, no `--apply`, no fetch). Existing grid for prior symbols NOT rerun. `completed_cells=24288` (24,222 prior + 66 HEART), `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (369 symbol directories incl. legacy duplicates). HEART/USDT all 66 cells stored (P8_12 … P144_200). HEART net PF < 1 on every cell (max 0.7222342762921026 at P12_200) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.

- Gate check (this pass): `eligible=False`, bound `2026-12-22T00:55:38.783805+00:00`, now `2026-12-21T15:26:17.521753+00:00`. Reason: the 24 h refresh bound has not elapsed yet (~9 h 29 m remaining). NOTE: passing a string for `now` raises `TypeError`; pass a datetime/UTC timestamp object.
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538`.
- `universe/last_scan.json`: state `EXPANSION_AVAILABLE`, `next_eligible_refresh_at=2026-12-22T00:55:38.783805+00:00`, `eligible_unseen_below_floor_count=1` (HEART/USDT already expanded; no NEW unseen below floor), `coverage_reaches_below_floor=true`, floor GMEE/USDT $1,286,604.
- Grid `results/20261022_134500_grid`: `completed_cells=24288`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`. Do NOT rerun.
- Coverage caveat: grid includes 5 legacy symbols not in current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun completed grid to chase NS; needs separate bounded task + fixture.
- Fixtures: 372 directory entries (371 CSVs + `fetch_manifest.json`, 367 entries); HEART_USDT.csv exists; NS_USDT.csv missing.
- Tests: 273 passed, 0 failed, 81.94s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T15:23:05Z). pytest/numpy/pandas installed via `python3 -m pip install --user pytest numpy pandas` (no-cost, user site). No code changes since 2026-12-21T01:18Z.
- git clean at start of pass; handoff edits made this pass are uncommitted; no commit requested.
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1. Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.

## What the next agent must do

1. **NOTHING until `2026-12-22T00:55:38.783805Z`.** The gate is not eligible; the provider must not be queried before the bound. No `--apply`, no fetch, no grid rerun before the bound unless using `--override-gate` with a written reason.
2. **After the bound elapses**, re-check `gate_status(universe/last_scan.json)` with a datetime. If eligible, follow the adaptive research-gate policy (`README.md` / `AGENTS.md` #4) to decide whether to refresh the market-cap ranking.
3. If eligible and the policy permits, run **exactly one** 25-page snapshot dry-run (no `--apply`), record snapshot id/coverage/floor/eligible_unseen/new bound, and only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates. Otherwise record the offline wait and re-arm a wakeup ~24 h after the new bound.
4. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT without a separate bounded task and a fixture.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the `AGENTS.md` adaptive research-gate policy.

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'], len(set(u['symbols'])))"
python3 -m pytest tests -q   # 273 passed, 81.94s at 2026-12-21T15:23:05Z (pytest via `pip install --user pytest numpy pandas`)
```

## Wakeup

Wakeup scheduled in this session as `wku_29949e014001oDNNfLn837WpXp` due `2026-12-22T01:00:38Z` (~5 min after the bound `2026-12-22T00:55:38.783805Z`). If not visible/pending in a fresh session, schedule an equivalent wakeup for `2026-12-22T01:00:38Z`. On fire: re-verify the gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; else record the offline wait and re-arm a wakeup ~24 h after the new bound. Prior wakeups are superseded.

## Gate-check row — 2026-12-21T15:23:05Z (this pass)

- now ≈ `2026-12-21T15:23:05Z` < bound `2026-12-22T00:55:38.783805Z` → gate NOT ELIGIBLE (~9 h 30 m remaining); no provider call, no fetch, no grid rerun.
- gate_status: eligible=False, bound=`2026-12-22T00:55:38.783805+00:00`, now=`2026-12-21T15:26:17.521753+00:00`, reason="the 24 h refresh bound 2026-12-22T00:55:38.783805+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Expansion applied 2026-12-21T00:57:59.241534Z (+HEART/USDT, 367 entries / 364 unique), snapshot `mcap_snapshot_20261221_005538`; HEART/USDT grid complete. No provider call, no fetch, no grid rerun, no code/data changes this pass; handoff/docs only and tests rerun.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE; `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.
- Grid re-verified: progress completed_cells=24288, next_cell=null, all_symbols_processed=true, stopped=false. Tests 273 passed, 0 failed, 81.94s.
- next: do not touch the provider before `2026-12-22T00:55:38Z`; on wakeup/after bound, re-verify gate_status with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-21T15:39:32Z (this pass; verification only; tests not rerun)

- now ≈ `2026-12-21T15:39:32Z` < bound `2026-12-22T00:55:38.783805+00:00` → gate NOT ELIGIBLE (~9 h 16 m remaining); no provider call, no fetch, no grid rerun.
- gate_status: eligible=False, bound=`2026-12-22T00:55:38.783805+00:00`, now=`2026-12-21T15:39:32.545958+00:00`, reason="the 24 h refresh bound 2026-12-22T00:55:38.783805+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Expansion applied 2026-12-21T00:57:59.241534Z (+HEART/USDT, 367 entries / 364 unique), snapshot `mcap_snapshot_20261221_005538`; HEART/USDT grid complete. No provider call, no fetch, no grid rerun, no code/data changes this pass; handoff/docs only.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE; `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.
- Grid re-verified: progress completed_cells=24288, next_cell=null, all_symbols_processed=true, stopped=false.
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538`.
- Fixtures: HEART_USDT.csv exists; NS_USDT.csv missing (only universe symbol with no fixture).
- next: do not touch the provider before `2026-12-22T00:55:38Z`; on wakeup/after bound, re-verify gate_status with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-21T15:47:38Z (this pass; verification only; tests rerun)

- now ≈ `2026-12-21T15:47:38Z` (gate verified with a datetime, not a string) < bound `2026-12-22T00:55:38.783805+00:00` → gate NOT ELIGIBLE (~9 h 8 m remaining); no provider call, no fetch, no grid rerun.
- gate_status: eligible=False, bound=`2026-12-22T00:55:38.783805+00:00`, now=`2026-12-21T15:47:38.000000+00:00`, reason="the 24 h refresh bound 2026-12-22T00:55:38.783805+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Expansion applied 2026-12-21T00:57:59.241534Z (+HEART/USDT, 367 entries / 364 unique), snapshot `mcap_snapshot_20261221_005538`; HEART/USDT grid complete. No provider call, no fetch, no grid rerun, no code/data changes this pass; handoff/docs only and tests rerun.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE; `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.
- Grid re-verified: progress completed_cells=24288, next_cell=null, all_symbols_processed=true, stopped=false. Direct scan of 24,288 cell `summary.json` files (+root summary.json): 52 net PF > 1 (all prior; HEART 0), max 2.227366213741068 BABYDOGE/USDT P50_55; HEART 66/66 cells, max 0.7222342762921026 at P12_200, none >1. Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538`. `eligible_unseen_below_floor_count=1` but HEART/USDT already expanded — no NEW unseen below floor.
- Fixtures: HEART_USDT.csv exists; NS_USDT.csv missing (only universe symbol with no fixture).
- Tests: 273 passed, 0 failed, 81.84s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T15:46Z). pytest/numpy/pandas installed via `python3 -m pip install --user pytest numpy pandas` (no-cost, user site). No code changes since 2026-12-21T01:18Z.
- git clean; wakeup `wku_29949e014001oDNNfLn837WpXp` scheduled due `2026-12-22T01:00:38Z`; handoff edits uncommitted; no commit requested.
- next: do not touch the provider before `2026-12-22T00:55:38Z`; on wakeup/after bound, re-verify gate_status with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.
