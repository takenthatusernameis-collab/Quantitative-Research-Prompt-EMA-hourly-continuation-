# INITIAL_TASK_FOR_NEXT_AGENT.md — Resume the EMA hourly continuation universe-refresh gate

This file is the initial task message for the next agent. Read first: `README.md`, `AGENTS.md`, and the latest `## Gate-check row` at the end of `TASK_FOR_NEXT_AGENT.md`. Updated 2026-12-23T03:17Z.

## Bottom line

The prior task is COMPLETE. A single 25-page snapshot dry-run (no `--apply`) was executed at `2026-12-22T04:00:12.317859Z`, producing snapshot `mcap_snapshot_20261222_040012` (2500 entries, 25/25 pages, lowest rank 2500 at $1,183,502). It found `eligible_unseen_below_floor_count=0` (no NEW unseen candidate below the floor), so no expansion was applied. The universe (`universe/mcap_rank.json`) is unchanged at 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538`. The full 66-pair EMA grid remains complete at `results/20261022_134500_grid` (24,288 cells; `next_cell=null`, `all_symbols_processed=true`, `stopped=false`). The gate is NOT ELIGIBLE until bound `2026-12-23T04:00:12.317859+00:00` (~43 m remaining as of 2026-12-23T03:17Z). The current task is therefore a strict offline wait, not a provider refresh.

Tests were last re-run 2026-12-23T02:52Z: 273 passed, 0 failed, 62.12s (`PYTHONPATH=. python3 -m pytest tests -q`); pytest/numpy/pandas were installed to user site. No code changes since 2026-12-21T01:18Z.

Wakeup `wku_2a0d6068f001kKJb9kEComNzQQ` is armed for `2026-12-23T04:05:12Z` (~5 min after the bound `2026-12-23T04:00:12Z`). The prior `wku_2a0cfbf65001emHTL44TxmDBG2` is not visible/pending in this fresh session and is superseded. If the new wakeup is not visible/pending, schedule an equivalent one ~5 min after the bound.

**Do not query the provider, fetch candles, rerun the grid, apply an expansion, or change costs/fills/EMA signal before `2026-12-23T04:00:12Z`.** If this message is read before the bound, do nothing and wait for the wakeup. If read after the bound, re-check the gate with a datetime and continue at step 2.

## What the next agent must do (in order)

1. **NOTHING until `2026-12-23T04:00:12Z`.** The gate is not eligible before that bound. No `--apply`, no fetch, no grid rerun before the bound unless using `--override-gate` with a written reason. If this message is read before the bound, do nothing and wait for the wakeup; if read after the bound, re-check the gate and continue at step 2.
2. **After the bound elapses**, re-check `gate_status(universe/last_scan.json)` with a datetime (never a string — passing a string raises `TypeError`). If eligible, follow the adaptive research-gate policy (`README.md` / `AGENTS.md` #4) to decide whether to refresh the market-cap ranking.
3. If eligible and the policy permits, run **exactly one** 25-page snapshot dry-run (no `--apply`), record snapshot id/coverage/floor/eligible_unseen/new bound, and only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates. Otherwise record the offline wait and re-arm a wakeup ~24 h after the new bound.
4. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT without a separate bounded task and a fixture.

## Status at handoff (verified 2026-12-23T03:17Z)

- Gate check: `eligible=False` until bound `2026-12-23T04:00:12.317859+00:00` (now ≈ `2026-12-23T03:17Z`, ~43 m remaining). NOTE: passing a string for `now` raises `TypeError`; pass a datetime/UTC timestamp object. Wakeup `wku_2a0d6068f001kKJb9kEComNzQQ` is due `2026-12-23T04:05:12Z`.
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique, updated_at `2026-12-21T00:57:59.241534Z`, snapshot_id `mcap_snapshot_20261221_005538` (unchanged — dry run only).
- `universe/last_scan.json`: state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, `next_eligible_refresh_at=2026-12-23T04:00:12.317859+00:00`, `eligible_unseen_below_floor_count=0`, `coverage_reaches_below_floor=true`, floor P2P/USDT $1,187,537, snapshot `mcap_snapshot_20261222_040012` (2500 entries, 25/25 pages, lowest rank 2500 $1,183,502).
- Grid `results/20261022_134500_grid`: `completed_cells=24288` (24,222 prior + 66 HEART), `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (369 symbols in progress.json; 368 result dirs — NS/USDT has no dir/cells — each 66 cells = 24,288 total). Do NOT rerun.
- Coverage caveat: grid includes 5 legacy symbols not in current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun completed grid to chase NS; needs separate bounded task + fixture.
- Fixtures: 372 directory entries in `data/fixtures/` (371 CSVs + `fetch_manifest.json`, 367 entries); HEART_USDT.csv present; NS_USDT.csv missing.
- Tests: 273 passed, 0 failed, 62.12s (`PYTHONPATH=. python3 -m pytest tests -q`, fresh rerun 2026-12-23T02:52Z); no code changes since 2026-12-21T01:18Z; no rerun needed this pass.
- git: working tree clean at pass start (latest commit `9d437bd40f`); this pass edits handoff docs only (uncommitted unless committed); no commit requested.
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1 (max 0.7222342762921026 at P12_200). Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.

## Constraints

Historical research only; no orders/live/paper trading; preserve the documented EMA signal, fill logic and cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow the `AGENTS.md` adaptive research-gate policy.

## Validation commands

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'], len(set(u['symbols'])))"
python3 -m pytest tests -q   # 273 passed, 62.12s at 2026-12-23T02:52Z (pytest via `pip install --user pytest numpy pandas`)
```

## Wakeup

Wakeup `wku_2a0d6068f001kKJb9kEComNzQQ` scheduled due `2026-12-23T04:05:12Z` (~5 min after the bound `2026-12-23T04:00:12Z`); prior `wku_2a0cfbf65001emHTL44TxmDBG2` is not visible/pending in this fresh session and is superseded. If not visible/pending in a fresh session, schedule an equivalent one ~5 min after the bound `2026-12-23T04:00:12Z`. On fire: re-verify the gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume the grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; else record offline wait and re-arm ~24 h after new bound.

## Files changed this pass

- `TASK_FOR_NEXT_AGENT.md` (status header + wakeup refs + gate-check row); `INITIAL_TASK_FOR_NEXT_AGENT.md` (this refreshed initial task message). No code/data changes; working tree was clean at pass start; no commit requested.

## Gate-check row — 2026-12-23T02:58Z (prior pass; offline wait re-verification; gate NOT ELIGIBLE; wakeup re-armed)

- now ≈ `2026-12-23T02:58:15Z` (gate verified with a datetime, not a string) < bound `2026-12-23T04:00:12.317859+00:00` → gate NOT ELIGIBLE (~1 h 2 m remaining); no provider call, no fetch, no grid rerun, no code/data changes; handoff/docs only; wakeup re-armed.
- gate_status: eligible=False, bound=`2026-12-23T04:00:12.317859+00:00`, now=`2026-12-23T02:58:15.311658+00:00`, reason="the 24 h refresh bound 2026-12-23T04:00:12.317859+00:00 has not elapsed yet".
- Prior task status: COMPLETE. Snapshot `mcap_snapshot_20261222_040012` executed 2026-12-22T04:00:12Z; `eligible_unseen_below_floor_count=0`; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`. This pass re-verified only; no provider call for expansion, no fetch of candles, no grid rerun, no code/data changes.
- State: GRID_COMPLETE / AWAITING_NEW_ELIGIBLE_CANDIDATES; `next_eligible_refresh_at=2026-12-23T04:00:12.317859+00:00`; `eligible_unseen_below_floor_count=0`; `coverage_reaches_below_floor=true`; floor P2P/USDT $1,187,537; snapshot `mcap_snapshot_20261222_040012` (2500 entries, 25/25 pages, lowest rank 2500 $1,183,502).
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique (unchanged, snapshot_id `mcap_snapshot_20261221_005538`, updated_at `2026-12-21T00:57:59.241534Z`).
- Grid re-verified: `completed_cells=24288`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`; 368 result dirs / 24,288 cells. Do NOT rerun.
- Coverage caveat: grid includes 5 legacy symbols not in current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun completed grid to chase NS; needs separate bounded task + fixture.
- Fixtures: 372 directory entries in `data/fixtures/` (371 CSVs + `fetch_manifest.json`, 367 entries); HEART_USDT.csv present; NS_USDT.csv missing.
- Tests: last verified 273 passed, 0 failed, 62.12s (`PYTHONPATH=. python3 -m pytest tests -q`, fresh rerun 2026-12-23T02:52Z); no code changes since 2026-12-21T01:18Z, no rerun needed this pass.
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1 (max 0.7222342762921026 at P12_200). Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Wakeup: re-armed `wku_2a0d6068f001kKJb9kEComNzQQ` for `2026-12-23T04:05:12Z` (~5 min after bound); prior `wku_2a0cfbf65001emHTL44TxmDBG2` not visible/pending and superseded. On fire: re-verify gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `TASK_FOR_NEXT_AGENT.md` (status header + wakeup refs + this row), `INITIAL_TASK_FOR_NEXT_AGENT.md` (this refreshed initial task message). No code/data changes; git clean at pass start; handoff edits uncommitted; no commit requested.
- next: do not touch the provider before `2026-12-23T04:00:12Z`; on wakeup/after bound, re-verify `gate_status` with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-23T03:02Z (this pass; offline wait re-verification; gate NOT ELIGIBLE; ~54 m remaining)

- now ≈ `2026-12-23T03:02:13Z` (gate verified with a datetime, not a string) < bound `2026-12-23T04:00:12.317859+00:00` → gate NOT ELIGIBLE (~54 m remaining); no provider call, no fetch, no grid rerun, no code/data changes; handoff/docs only.
- gate_status: eligible=False, bound=`2026-12-23T04:00:12.317859+00:00`, now=`2026-12-23T03:02:13Z`, reason="the 24 h refresh bound 2026-12-23T04:00:12.317859+00:00 has not elapsed yet".
- Prior task status: COMPLETE (offline wait until bound; prior dry-run snapshot `mcap_snapshot_20261222_040012` executed 2026-12-22T04:00:12Z after bound `2026-12-22T00:55:38.783805Z` elapsed; `eligible_unseen_below_floor_count=0`; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`). This pass re-verified only; no provider call for expansion, no fetch of candles, no grid rerun, no code/data changes.
- State: GRID_COMPLETE / AWAITING_NEW_ELIGIBLE_CANDIDATES; `next_eligible_refresh_at=2026-12-23T04:00:12.317859+00:00`; `eligible_unseen_below_floor_count=0`; `coverage_reaches_below_floor=true`; floor P2P/USDT $1,187,537; snapshot `mcap_snapshot_20261222_040012` (2500 entries, 25/25 pages, lowest rank 2500 $1,183,502).
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique (unchanged, snapshot_id `mcap_snapshot_20261221_005538`, updated_at `2026-12-21T00:57:59.241534Z`).
- Grid `results/20261022_134500_grid`: `completed_cells=24288`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (369 symbol directories incl. legacy duplicates). Do NOT rerun.
- Coverage caveat: grid includes 5 legacy symbols not in current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun completed grid to chase NS; needs separate bounded task + fixture.
- Fixtures: 372 directory entries in `data/fixtures/` (371 CSVs + `fetch_manifest.json`, 367 entries); HEART_USDT.csv present; NS_USDT.csv missing (only universe symbol with no fixture).
- Tests: last verified 273 passed, 0 failed, 62.12s (`PYTHONPATH=. python3 -m pytest tests -q`, fresh rerun 2026-12-23T02:52Z); no code changes since 2026-12-21T01:18Z; no rerun needed this pass.
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1 (max 0.7222342762921026 at P12_200). Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Wakeup: `wku_2a0d6068f001kKJb9kEComNzQQ` armed for `2026-12-23T04:05:12Z` (~5 min after bound `2026-12-23T04:00:12Z`); prior `wku_2a0cfbf65001emHTL44TxmDBG2` superseded. On fire: re-verify the gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `TASK_FOR_NEXT_AGENT.md` (this row); `INITIAL_TASK_FOR_NEXT_AGENT.md` (this refreshed initial task message). No code/data changes; git clean at pass start; handoff edits uncommitted; no commit requested.
- next: do not touch the provider before `2026-12-23T04:00:12Z`; on wakeup/after bound, re-verify `gate_status` with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-23T03:11Z (this pass; offline wait re-verification; gate NOT ELIGIBLE; ~49 m remaining)

- now ≈ `2026-12-23T03:11:00Z` (gate verified with a datetime, not a string) < bound `2026-12-23T04:00:12.317859+00:00` → gate NOT ELIGIBLE (~49 m remaining); no provider call, no fetch, no grid rerun, no code/data changes; handoff/docs only.
- gate_status: eligible=False, bound=`2026-12-23T04:00:12.317859+00:00`, now=`2026-12-23T03:10:26.221326+00:00`, reason="the 24 h refresh bound 2026-12-23T04:00:12.317859+00:00 has not elapsed yet".
- Prior task status: COMPLETE (offline wait until bound; prior dry-run snapshot `mcap_snapshot_20261222_040012` executed 2026-12-22T04:00:12Z after bound `2026-12-22T00:55:38.783805Z` elapsed; `eligible_unseen_below_floor_count=0`; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`). This pass re-verified only; no provider call for expansion, no fetch of candles, no grid rerun, no code/data changes. Tests re-ran: 273 passed, 0 failed, 81.52s (`PYTHONPATH=. python3 -m pytest tests -q`, completed this pass).
- State: GRID_COMPLETE / AWAITING_NEW_ELIGIBLE_CANDIDATES; `next_eligible_refresh_at=2026-12-23T04:00:12.317859+00:00`; `eligible_unseen_below_floor_count=0`; `coverage_reaches_below_floor=true`; floor P2P/USDT $1,187,537; snapshot `mcap_snapshot_20261222_040012` (2500 entries, 25/25 pages, lowest rank 2500 $1,183,502).
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique (unchanged, snapshot_id `mcap_snapshot_20261221_005538`, updated_at `2026-12-21T00:57:59.241534Z`).
- Grid `results/20261022_134500_grid`: `completed_cells=24288`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (369 symbol directories incl. legacy duplicates). Do NOT rerun.
- Coverage caveat: grid includes 5 legacy symbols not in current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun completed grid to chase NS; needs separate bounded task + fixture.
- Fixtures: 372 directory entries in `data/fixtures/` (371 CSVs + `fetch_manifest.json`, 367 entries); HEART_USDT.csv present; NS_USDT.csv missing (only universe symbol with no fixture).
- Tests: 273 passed, 0 failed, 81.52s (`PYTHONPATH=. python3 -m pytest tests -q`, fresh rerun completed this pass); no code changes since 2026-12-21T01:18Z; no rerun needed this pass.
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1 (max 0.7222342762921026 at P12_200). Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Wakeup: `wku_2a0d6068f001kKJb9kEComNzQQ` armed for `2026-12-23T04:05:12Z` (~5 min after bound `2026-12-23T04:00:12Z`); prior `wku_2a0cfbf65001emHTL44TxmDBG2` superseded. On fire: re-verify the gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (this row); `NEXT_AGENT_TASK.md`; `TASK_FOR_NEXT_AGENT.md`. No code/data changes; git clean at pass start; handoff edits uncommitted; no commit requested.
- next: do not touch the provider before `2026-12-23T04:00:12Z`; on wakeup/after bound, re-verify `gate_status` with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.

## Gate-check row — 2026-12-23T03:17Z (this pass; offline wait re-verification; gate NOT ELIGIBLE; ~43 m remaining)

- now ≈ `2026-12-23T03:17:44Z` (gate verified with a datetime, not a string) < bound `2026-12-23T04:00:12.317859+00:00` → gate NOT ELIGIBLE (~43 m remaining); no provider call, no fetch, no grid rerun, no code/data changes; handoff/docs only.
- gate_status: eligible=False, bound=`2026-12-23T04:00:12.317859+00:00`, now=`2026-12-23T03:17:44.285208+00:00`, reason="the 24 h refresh bound 2026-12-23T04:00:12.317859+00:00 has not elapsed yet".
- Prior task status: COMPLETE (offline wait until bound; prior dry-run snapshot `mcap_snapshot_20261222_040012` executed 2026-12-22T04:00:12Z after bound `2026-12-22T00:55:38.783805Z` elapsed; `eligible_unseen_below_floor_count=0`; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`). This pass re-verified only; no provider call for expansion, no fetch of candles, no grid rerun, no code/data changes. Tests last verified 273 passed, 0 failed, 62.12s (`PYTHONPATH=. python3 -m pytest tests -q`, fresh rerun 2026-12-23T02:52Z); no code changes since 2026-12-21T01:18Z.
- State: GRID_COMPLETE / AWAITING_NEW_ELIGIBLE_CANDIDATES; `next_eligible_refresh_at=2026-12-23T04:00:12.317859+00:00`; `eligible_unseen_below_floor_count=0`; `coverage_reaches_below_floor=true`; floor P2P/USDT $1,187,537; snapshot `mcap_snapshot_20261222_040012` (2500 entries, 25/25 pages, lowest rank 2500 $1,183,502).
- Universe: `universe/mcap_rank.json` 367 entries / 364 unique (unchanged, snapshot_id `mcap_snapshot_20261221_005538`, updated_at `2026-12-21T00:57:59.241534Z`).
- Grid `results/20261022_134500_grid`: `completed_cells=24288`, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (369 symbol directories incl. legacy duplicates). Do NOT rerun.
- Coverage caveat: grid includes 5 legacy symbols not in current universe (ACE/USDT, ALEX/USDT, CPOOL/USDT, TRADE/USDT, XMR/USDT) and excludes NS/USDT (no `data/fixtures/NS_USDT.csv`, no grid cells). Current universe 367 entries / 364 unique. Do not rerun completed grid to chase NS; needs separate bounded task + fixture.
- Fixtures: 372 directory entries in `data/fixtures/` (371 CSVs + `fetch_manifest.json`, 367 entries); HEART_USDT.csv present; NS_USDT.csv missing (only universe symbol with no fixture).
- PF: 52/24,222 prior cells net PF > 1 (max 2.227366213741068 BABYDOGE/USDT P50_55); HEART cells all net PF < 1 (max 0.7222342762921026 at P12_200). Full-sample only; none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Wakeup: `wku_2a0d6068f001kKJb9kEComNzQQ` armed for `2026-12-23T04:05:12Z` (~5 min after bound `2026-12-23T04:00:12Z`); prior `wku_2a0cfbf65001emHTL44TxmDBG2` superseded. On fire: re-verify the gate with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (this row); `NEXT_AGENT_TASK.md`; `TASK_FOR_NEXT_AGENT.md`. No code/data changes; git clean at pass start; handoff edits uncommitted; no commit requested.
- next: do not touch the provider before `2026-12-23T04:00:12Z`; on wakeup/after bound, re-verify `gate_status` with a datetime, then either run the single dry-run refresh (if eligible) or record the offline wait and re-arm the wakeup.
