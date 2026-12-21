# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, and the latest `## Gate-check row` at the end of `TASK_FOR_NEXT_AGENT.md`. Updated 2026-12-21T06:29Z.

## Bottom line

The prior task is COMPLETE. The universe was expanded to include HEART/USDT and the full 66-pair EMA grid is complete (24,288 cells). The refresh gate is NOT ELIGIBLE until `2026-12-22T00:55:38.783805Z` (≈18 h 26 m from the 2026-12-21T06:29Z verification). **Do not query the provider, fetch candles, rerun the grid, apply an expansion, or change costs/fills/EMA signal before that bound.** A wakeup (`wku_29749eb44001sXWsztq56waMRL`) is scheduled for `2026-12-22T01:00:38Z` to re-check the gate after it elapses (the prior `wku_29743ddd8001BEVCQBummeJjMk` is not visible/pending in a fresh session and is superseded).

## Status at handoff (verified 2026-12-21T06:29Z)

**Prior task COMPLETE.** Gate was ELIGIBLE (bound `2026-12-20T23:40:45.089659Z` had elapsed). Ran exactly one 25-page snapshot dry-run (no `--apply`) → snapshot `mcap_snapshot_20261221_005538` (2500 entries, 25/25 pages, lowest rank 2500 $1,205,838). Floor GMEE/USDT $1,286,604. `eligible_unseen_below_floor_count=1`: HEART/USDT (Humans.ai), rank #2460, mcap $1,266,082. Fixture `data/fixtures/HEART_USDT.csv` exists. All expansion conditions met (`eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixture coverage). Applied expansion via `--apply-from` + `--apply` (no provider call): `universe/mcap_rank.json` 366 → 367 entries / 364 unique (HEART/USDT appended; AERO/USDT, SAFE/USDT, ACT/USDT each appear twice). State is now `EXPANSION_AVAILABLE`.

**Grid on HEART/USDT COMPLETE.** Ran the full 66-pair EMA grid on HEART/USDT by resuming `results/20261022_134500_grid` (`--n 367`, no `--apply`, no fetch). Existing grid for the prior symbols was NOT rerun. `completed_cells=24288` (24,222 prior + 66 HEART), `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, across 368 symbol directories. HEART/USDT all 66 cells stored (P8_12 … P144_200). HEART net PF is < 1 on every cell (max 0.7222342762921026 at P12_200) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.

Re-verified 2026-12-21T06:29Z (and 06:22Z) by direct scan of all 24,288 cell `summary.json` files: 52 cells net PF > 1 overall (all in the prior 24,222; HEART 0), max 2.227366213741068 BABYDOGE/USDT P50_55 (7 trades). Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote.

- Gate check: `eligible=False`, bound `2026-12-22T00:55:38.783805+00:00` (earliest check now≈`2026-12-21T06:24:37Z`; verified again at ≈`2026-12-21T06:29Z`). Reason: the 24 h refresh bound has not elapsed yet. NOTE: passing a string for `now` raises `TypeError`; pass a datetime/UTC timestamp object.
- Coverage caveat: the grid includes 5 legacy symbols not in the current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT, the only universe symbol with no `data/fixtures/NS_USDT.csv` (so NS has no grid cells). Current universe is 367 entries / 364 unique. Do not rerun the completed grid to chase NS; that needs a separate bounded task and a fixture first.
- Fixtures: 371 CSV files + `fetch_manifest.json` (367 entries) = 372 directory entries in `data/fixtures/`; NS/USDT is the only universe symbol with no fixture.
- Tests: 273 passed, 0 failed, 89.85s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T06:29Z). System python3 lacks pytest/numpy/pandas by default; installed with `python3 -m pip install --user pytest numpy pandas` (no-cost, user site). No code changes since the 2026-12-21T01:18Z verification.
- git clean at start of pass; handoff edits made this pass are uncommitted in the working tree; no commit requested.

## What the next agent must do

1. **NOTHING until `2026-12-22T00:55:38.783805Z`.** The gate is not eligible; the provider must not be queried before the bound. No `--apply`, no fetch, no grid rerun before the bound unless using `--override-gate` with a written reason.
2. **After the bound elapses**, re-check `gate_status(universe/last_scan.json)` with a datetime. If eligible, follow the adaptive research-gate policy (`README.md` / `AGENTS.md` #4) to decide whether to refresh the market-cap ranking. Any refresh is a separate, explicitly bounded step; do not conflate it with the grid completion.
3. If eligible and the policy permits, run **exactly one** 25-page snapshot dry-run (no `--apply`), record snapshot id/coverage/floor/eligible_unseen/new bound, and only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates. Otherwise record the offline wait and re-arm a wakeup ~24 h after the new bound.
4. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT without a separate bounded task and a fixture.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the `AGENTS.md` adaptive research-gate policy.

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'], len(set(u['symbols'])))"
python3 -m pytest tests -q   # 273 passed, 89.85s at 2026-12-21T06:29Z
```

## Wakeup

Wakeup re-armed in this session as `wku_29749eb44001sXWsztq56waMRL` due `2026-12-22T01:00:38Z` (~5 min after the bound `2026-12-22T00:55:38.783805Z`); the prior `wku_29743ddd8001BEVCQBummeJjMk` is not visible/pending in a fresh session and is superseded. On fire: re-verify the gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; allow ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume the grid only if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates; else record the offline wait and re-arm a wakeup ~24 h after the new bound. If the wakeup is not visible/pending in a fresh session, schedule an equivalent one for `2026-12-22T01:00:38Z`.

## Gate-check row — 2026-12-21T06:22Z (this pass; verification only; tests rerun)

- now ≈ `2026-12-21T06:22:22Z` (gate verified with a datetime, not a string) < bound `2026-12-22T00:55:38.783805+00:00` → gate NOT ELIGIBLE (~18 h 33 m remaining); no provider call, no fetch, no grid rerun.
- gate_status: eligible=False, bound=`2026-12-22T00:55:38.783805+00:00`, now=`2026-12-21T06:22:00.707412+00:00`, reason="the 24 h refresh bound 2026-12-22T00:55:38.783805+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Expansion applied 2026-12-21T00:57:59.241534Z (+HEART/USDT, 367 entries / 364 unique; AERO/USDT, SAFE/USDT, ACT/USDT duplicated), snapshot `mcap_snapshot_20261221_005538`; HEART/USDT grid complete. No provider call, no fetch, no grid rerun, no code/data changes this pass; handoff/docs only.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE; `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.
- Grid re-verified 2026-12-21T06:22Z: progress completed_cells=24288, next_cell=null, all_symbols_processed=true, stopped=false; 368 symbol directories. Direct scan of all 24,288 cell summaries: 52 net PF > 1 (all prior; HEART 0), max 2.227366213741068 BABYDOGE/USDT P50_55; HEART 66 cells, max 0.7222342762921026 at P12_200, none >1. Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Coverage caveat: grid includes 5 legacy symbols not in the current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun the completed grid to chase NS; separate bounded task + fixture first.
- Fixtures: 371 CSV files + `fetch_manifest.json` (367 entries) = 372 directory entries; NS/USDT is the only universe symbol with no fixture.
- Tests: 273 passed, 0 failed, 85.13s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T06:22Z). System python3 lacked pytest/numpy/pandas; installed with `python3 -m pip install --user pytest numpy pandas`. No code changes since 01:18Z.
- Wakeup: scheduled `wku_29743ddd8001BEVCQBummeJjMk` due `2026-12-22T01:00:38Z` (~5 min after bound). On fire: re-verify gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates; else record offline wait and re-arm ~24h after new bound. Prior wakeups superseded.
- Files changed this pass: NEXT_AGENT_TASK.md, TASK_FOR_NEXT_AGENT.md, INITIAL_TASK_FOR_NEXT_AGENT.md (handoff/docs only). No code/data changes; git status clean at pass start, then uncommitted handoff edits; no commit requested.
- next: do not touch the provider before `2026-12-22T00:55:38Z`; on wakeup/after bound, re-verify gate_status with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-21T06:29Z (this pass; verification only; tests rerun)

- now ≈ `2026-12-21T06:29:10Z` (gate verified with a datetime, not a string; earliest check this pass at `2026-12-21T06:24:37Z`) < bound `2026-12-22T00:55:38.783805+00:00` → gate NOT ELIGIBLE (~18 h 26 m remaining); no provider call, no fetch, no grid rerun.
- gate_status: eligible=False, bound=`2026-12-22T00:55:38.783805+00:00`, reason="the 24 h refresh bound 2026-12-22T00:55:38.783805+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Expansion applied 2026-12-21T00:57:59.241534Z (+HEART/USDT, 367 entries / 364 unique), snapshot `mcap_snapshot_20261221_005538`; HEART/USDT grid complete. No provider call, no fetch, no grid rerun, no code/data changes this pass; handoff/docs only and this session's wakeup.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE; `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.
- Grid re-verified 2026-12-21T06:29Z: progress completed_cells=24288, next_cell=null, all_symbols_processed=true, stopped=false; 368 symbol directories / 24,288 cell summaries. Direct scan: 52 net PF > 1 overall (all prior; HEART 0), max 2.227366213741068 BABYDOGE/USDT P50_55; HEART/USDT 66/66 cells, max 0.7222342762921026 at P12_200, none >1. Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Coverage caveat: grid includes 5 legacy symbols not in the current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun the completed grid to chase NS; separate bounded task + fixture first.
- Fixtures: 371 CSV files + `fetch_manifest.json` (367 entries) = 372 directory entries; NS/USDT is the only universe symbol with no fixture (re-checked 2026-12-21T06:29Z).
- Tests: 273 passed, 0 failed, 89.85s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T06:29Z). No code changes; system python3 has pytest/numpy/pandas via `python3 -m pip install --user`.
- Wakeup: this session had no pending wakeup at start; re-armed `wku_29749eb44001sXWsztq56waMRL` due `2026-12-22T01:00:38Z` (~5 min after bound). On fire: re-verify gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates; else record offline wait and re-arm ~24h after new bound. Prior wakeups superseded.
- Files changed this pass: TASK_FOR_NEXT_AGENT.md, NEXT_AGENT_TASK.md, INITIAL_TASK_FOR_NEXT_AGENT.md (handoff/docs only). No code/data changes; git status clean at pass start, then uncommitted handoff edits; no commit requested.
- next: do not touch the provider before `2026-12-22T00:55:38Z`; on wakeup/after bound, re-verify gate_status with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-21T06:31Z (this pass; verification only; tests not rerun)

- now ≈ `2026-12-21T06:31:48Z` (gate verified with a datetime, not a string) < bound `2026-12-22T00:55:38.783805+00:00` → gate NOT ELIGIBLE (~18 h 24 m remaining); no provider call, no fetch, no grid rerun.
- gate_status: eligible=False, bound=`2026-12-22T00:55:38.783805+00:00`, now=`2026-12-21T06:31:48.191962+00:00`, reason="the 24 h refresh bound 2026-12-22T00:55:38.783805+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Expansion applied 2026-12-21T00:57:59.241534Z (+HEART/USDT, 367 entries / 364 unique; AERO/USDT, SAFE/USDT, ACT/USDT duplicated), snapshot `mcap_snapshot_20261221_005538`; HEART/USDT grid complete. No provider call, no fetch, no grid rerun, no code/data changes this pass; handoff/docs only.
- State: GRID_COMPLETE / EXPANSION_AVAILABLE; `next_eligible_refresh_at=2026-12-22T00:55:38.783805Z`.
- Grid re-verified 2026-12-21T06:31Z: progress completed_cells=24288, next_cell=null, all_symbols_processed=true, stopped=false; 368 symbol directories / 24,288 cell `summary.json` files. Direct scan: 52 net PF > 1 overall (all prior; HEART 0), max 2.227366213741068 BABYDOGE/USDT P50_55 (7 trades); HEART/USDT 66/66 cells, max 0.7222342762921026 at P12_200, none >1. Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Coverage caveat: grid includes 5 legacy symbols not in the current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun the completed grid to chase NS; separate bounded task + fixture first.
- Fixtures: 371 CSV files + `fetch_manifest.json` (367 entries) = 372 directory entries; NS/USDT is the only universe symbol with no fixture.
- Tests: last verified 273 passed, 0 failed, 89.85s (`PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-21T06:29Z); no code changes this pass, no rerun needed.
- Wakeup: re-armed `wku_29749eb44001sXWsztq56waMRL` due `2026-12-22T01:00:38Z` (~5 min after bound); prior `wku_29743ddd8001BEVCQBummeJjMk` is not visible/pending in a fresh session and is superseded. On fire: re-verify gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates; else record offline wait and re-arm ~24 h after new bound. If the wakeup is not visible/pending in a fresh session, schedule an equivalent one for `2026-12-22T01:00:38Z`.
- Files changed this pass: INITIAL_TASK_FOR_NEXT_AGENT.md, TASK_FOR_NEXT_AGENT.md, NEXT_AGENT_TASK.md (handoff/docs only). No code/data changes; git status clean at pass start, then uncommitted handoff edits; no commit requested.
- next: do not touch the provider before `2026-12-22T00:55:38Z`; on wakeup/after bound, re-verify gate_status with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.