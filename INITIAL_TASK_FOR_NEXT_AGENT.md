# Initial task for next agent — EMA hourly continuation universe-refresh gate (updated 2027-01-01T23:57Z)

## Current state (re-verified 2027-01-01T23:57:30Z)

- Gate: **NOT ELIGIBLE** until bound `2027-01-02T10:49:29.847343Z` (~10h52m remaining). `eligible=False`, reason=24h refresh bound not elapsed. No provider call, no `--apply`.
- Wakeup: armed `wku_2d3b02e65001RKH0DLIvCD5Zm5` due `2027-01-02T10:54:48Z` (~5 min after bound). No wakeup was pending in this fresh session.
- No code/data changes this pass; handoff/docs only.

## What the next agent must do

1. **NOTHING until `2027-01-02T10:49:29.847343Z`.** If read before the bound, wait for the wakeup. If read after, re-check the gate and continue at step 2.
2. After the bound elapses, re-check `gate_status(universe/last_scan.json)` with a datetime. If eligible and no post-bound dry-run exists for the current bound, run exactly one 25-page snapshot dry-run (no `--apply`, no `--override-gate`), record snapshot id/coverage/floor/`eligible_unseen`/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Otherwise record offline wait and re-arm wakeup ~24h after new bound.
3. Never rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

---

"

## Current state (re-verified 2027-01-01T23:56:26Z)

- Gate: **NOT ELIGIBLE** until bound `2027-01-02T10:49:29.847343Z` (~10h53m remaining). `eligible=False`, reason=24h refresh bound not elapsed. No provider call, no `--apply`.
- Wakeup: re-armed `wku_2d3af3f6b001Pn3FHvJmffvDB5` due `2027-01-02T10:54:29Z` (~5 min after bound). No wakeup was pending in this fresh session (`cron_list` empty).
- No code/data changes this pass; handoff/docs only.

## What the next agent must do

1. **NOTHING until `2027-01-02T10:49:29.847343Z`.** If read before the bound, wait for the wakeup. If read after, re-check the gate and continue at step 2.
2. After the bound elapses, re-check `gate_status(universe/last_scan.json)` with a datetime. If eligible and no post-bound dry-run exists for the current bound, run exactly one 25-page snapshot dry-run (no `--apply`, no `--override-gate`), record snapshot id/coverage/floor/`eligible_unseen`/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Otherwise record offline wait and re-arm wakeup ~24h after new bound.
3. Never rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

---

"

Read first: `README.md`, `AGENTS.md`, and the newest `## Gate-check row` / `CURRENT PASS` header in `TASK_FOR_NEXT_AGENT.md` / `NEXT_AGENT_TASK.md`.

## Current state (re-verified 2027-01-01T18:39:42Z)

- Gate: **NOT ELIGIBLE** until bound `2027-01-02T10:49:29.847343Z` (~16h10m remaining). `state=AWAITING_NEW_ELIGIBLE_CANDIDATES`, `eligible_unseen_below_floor_count=0`, `eligible_unseen_below_floor=[]`, `batch_selected=[]`, `coverage_reaches_below_floor=true`, floor GLMR/USDT $1,191,761, snapshot `mcap_snapshot_20270101_104929` (2500 entries, 25/25 pages, lowest rank 2500 $1,157,303, history_probe_failure_count=0).
- Wakeup: re-armed `wku_2d28fef78001XX5A9aaKRE2rfM` due `2027-01-02T10:54:29Z` (~5 min after the bound). No wakeup was pending in this fresh session (`cron_list` empty); the prior wakeup `wku_2d28a901a001Lb9Co2C5XjUQaL` was not visible/pending, so it was replaced.
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, updated_at `2026-12-28T03:00:58.958271Z`, snapshot_id `mcap_snapshot_20261228_025755` (unchanged — dry run only, no `--apply`).
- Grid `results/20261022_134500_grid`: `completed_cells=24354` across 369 symbols (369 × 66 pairs), `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, `n_symbols=370`. NS/USDT is listed but has 0 completed cells (no fixture) and is the only symbol not run. Do NOT rerun; do not chase NS/USDT without a separate bounded task + fixture.
- Maintenance: `results/20261021_172619_grid/progress.json` complete (17,556 cells, `next_cell=null`, `stopped=false`); `results/mutations.json` records `C_min_risk_atr` status=complete. No outstanding mutation work.
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 directory entries; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv absent; HTR_USDT.csv present.
- Tests: last full run 273 passed, 0 failed, 87.50s (2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; pytest/numpy/pandas are not installed in this session's default python (checked: no `pytest`, no `numpy`, no `pandas`), so no rerun was possible/needed (no code changes, so none required).
- No provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes this pass (handoff/docs only).

## Prior task status

COMPLETE (2027-01-01T18:35Z pass: offline wait; gate re-verified NOT ELIGIBLE; no wakeup pending in a fresh session, so this pass re-armed a fresh wakeup). This pass repeated the offline wait and re-armed `wku_2d28fef78001XX5A9aaKRE2rfM`.

## What the next agent must do (in order)

1. **NOTHING until `2027-01-02T10:49:29.847343Z`.** If this message is read before the bound, do nothing and wait for the wakeup. If read after the bound, re-check the gate and continue at step 2.
2. **After the bound elapses**, re-check `gate_status(universe/last_scan.json)` with a datetime (never a string — passing a string raises `TypeError`). If eligible, first check whether `universe/last_scan.json` already contains a post-bound dry-run for the current bound (`scanned_at`/`recorded_at` >= the new bound). If one exists, do **not** re-run the snapshot — record that and re-arm ~24h. If none exists, run **exactly one** 25-page snapshot dry-run (no `--apply`, no `--override-gate`), record snapshot id/coverage/floor/`eligible_unseen`/new bound, and only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND the candidate is not already applied+grid-tested. If there are no eligible unseen candidates with fixtures, record the offline wait and re-arm a wakeup ~24 h after the new bound.
3. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT, RWA_USDT or STREAM_USDT without a separate bounded task and a fixture.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

## Gate-check row — 2027-01-01T18:39Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-02T10:49:29.847343Z; no provider call)

- now ≈ `2027-01-01T18:39:42Z` (gate verified with a datetime, not a string) < bound `2027-01-02T10:49:29.847343+00:00` → gate NOT ELIGIBLE (~16h10m remaining at that check); offline-only, no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff/docs only).
- Prior task status: COMPLETE (2027-01-01T18:35Z pass: offline wait; gate re-verified NOT ELIGIBLE; wakeup `wku_2d28a901a001Lb9Co2C5XjUQaL` not visible/pending in this fresh session (`cancel_wakeup list` empty); this pass re-armed `wku_2d28fef78001XX5A9aaKRE2rfM` due `2027-01-02T10:54:29Z`, ~5 min after bound).
- gate_status: eligible=False, bound=`2027-01-02T10:49:29.847343+00:00`, now=`2027-01-01T18:39:42+00:00`, reason="the 24 h refresh bound 2027-01-02T10:49:29.847343+00:00 has not elapsed yet".
- State: `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `next_eligible_refresh_at=2027-01-02T10:49:29.847343+00:00`; `eligible_unseen_below_floor_count=0`; `eligible_unseen_below_floor=[]`; `batch_selected=[]`; `coverage_reaches_below_floor=true`; floor GLMR/USDT $1,191,761; snapshot `mcap_snapshot_20270101_104929` (2500 entries, 25/25 pages, lowest rank 2500 $1,157,303, history_probe_failure_count=0).
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, updated_at `2026-12-28T03:00:58.958271Z`, snapshot_id `mcap_snapshot_20261228_025755` (unchanged — dry run only, no `--apply`).
- Grid `results/20261022_134500_grid`: `completed_cells=24354` across 369 symbols (369 × 66 pairs); `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, `n_symbols=370`; NS/USDT is listed but has 0 completed cells (no fixture) and is the only symbol not run. Do NOT rerun; do not chase NS/USDT without a separate bounded task + fixture.
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 directory entries; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv absent; HTR_USDT.csv present.
- Maintenance: `results/20261021_172619_grid/progress.json` complete (17,556 cells, `next_cell=null`, `stopped=false`); `results/mutations.json` records `C_min_risk_atr` status=complete. No outstanding mutation work.
- Tests: last full suite 273 passed, 0 failed, 87.50s (last run 2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; pytest/numpy/pandas not installed in this session's default python (checked: no `pytest`, no `numpy`, no `pandas`); not rerun this pass (no code changes, so no rerun needed).
- Wakeup: no pending wakeup in this fresh session (`cancel_wakeup list` empty); re-armed `wku_2d28fef78001XX5A9aaKRE2rfM` due `2027-01-02T10:54:29Z` (~5 min after bound). On fire: re-verify `gate_status` with a datetime; if eligible AND no post-bound 25-page dry-run exists for the current bound, run exactly one 25-page dry-run (no `--apply`); if a post-bound dry-run already exists for the current bound, do NOT re-run; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (new CURRENT PASS header prepended; authoritative initial task message updated; new gate-check row), `TASK_FOR_NEXT_AGENT.md` (new header + this row), `NEXT_AGENT_TASK.md` (new header + this row); handoff/docs only; no code/data changes; no commit requested.
- next: do not touch the provider before `2027-01-02T10:49:29.847343Z`; on wakeup/after bound, re-verify `gate_status` with a datetime, then either run the single dry-run refresh (if eligible and no post-bound dry-run exists for the current bound) or record the offline wait and re-arm the wakeup. HTR/USDT already applied and rejected; NS_USDT, RWA_USDT and STREAM_USDT lack fixtures — do not chase without separate bounded task + fixture.

- Pass completed 2027-01-01T18:39Z: gate re-verified NOT ELIGIBLE (bound 2027-01-02T10:49:29.847343Z, ~16h10m remaining); no provider call, no --apply, no expansion, no grid rerun, no candle fetch, no code/data changes. Wakeup `wku_2d28fef78001XX5A9aaKRE2rfM` re-armed due `2027-01-02T10:54:29Z`. Handoff/docs only; initial task message above is authoritative.

## Gate-check row — 2027-01-01T18:35Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-02T10:49:29.847343Z; no provider call)

- now ≈ `2027-01-01T18:34:34Z` (gate verified with a datetime, not a string) < bound `2027-01-02T10:49:29.847343+00:00` → gate NOT ELIGIBLE (~16h14m remaining at that check); offline-only, no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff/docs only).
- Prior task status: COMPLETE (2027-01-01T18:31Z pass: offline wait; gate re-verified NOT ELIGIBLE; no wakeup pending in this fresh session (`cron_list` empty); this pass re-armed `wku_2d28a901a001Lb9Co2C5XjUQaL` due `2027-01-02T10:54:29Z`, ~5 min after bound).
- gate_status: eligible=False, bound=`2027-01-02T10:49:29.847343+00:00`, now=`2027-01-01T18:34:34.988610+00:00`, reason="the 24 h refresh bound 2027-01-02T10:49:29.847343+00:00 has not elapsed yet".
- State: `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `next_eligible_refresh_at=2027-01-02T10:49:29.847343+00:00`; `eligible_unseen_below_floor_count=0`; `eligible_unseen_below_floor=[]`; `batch_selected=[]`; `coverage_reaches_below_floor=true`; floor GLMR/USDT $1,191,761; snapshot `mcap_snapshot_20270101_104929` (2500 entries, 25/25 pages, lowest rank 2500 $1,157,303, history_probe_failure_count=0).
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, updated_at `2026-12-28T03:00:58.958271Z`, snapshot_id `mcap_snapshot_20261228_025755` (unchanged — dry run only, no `--apply`).
- Grid `results/20261022_134500_grid`: `completed_cells=24354` across 369 symbols (369 × 66 pairs); `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, `n_symbols=370`; NS/USDT is listed but has 0 completed cells (no fixture) and is the only symbol not run. Do NOT rerun; do not chase NS/USDT without a separate bounded task + fixture.
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 directory entries; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv absent; HTR_USDT.csv present.
- Maintenance: `results/20261021_172619_grid/progress.json` complete (17,556 cells, `next_cell=null`, `stopped=false`); `results/mutations.json` records `C_min_risk_atr` status=complete. No outstanding mutation work.
- Tests: last full suite 273 passed, 0 failed, 87.50s (last run 2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; pytest/numpy/pandas not installed in this session's default python (checked: no `pytest`, no `numpy`, no `pandas`); not rerun this pass (no code changes, so no rerun needed).
- Wakeup: no pending wakeup in this fresh session (`cancel_wakeup list` empty); re-armed `wku_2d28a901a001Lb9Co2C5XjUQaL` due `2027-01-02T10:54:29Z` (~5 min after bound). On fire: re-verify `gate_status` with a datetime; if eligible AND no post-bound 25-page dry-run exists for the current bound, run exactly one 25-page dry-run (no `--apply`); if a post-bound dry-run already exists for the current bound, do NOT re-run; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (rewritten as the clear authoritative initial task message), `TASK_FOR_NEXT_AGENT.md` (new header + this row), `NEXT_AGENT_TASK.md` (new header + this row); handoff/docs only; no code/data changes; no commit requested.
- next: do not touch the provider before `2027-01-02T10:49:29.847343Z`; on wakeup/after bound, re-verify `gate_status` with a datetime, then either run the single dry-run refresh (if eligible and no post-bound dry-run exists for the current bound) or record the offline wait and re-arm the wakeup. HTR/USDT already applied and rejected; NS_USDT, RWA_USDT and STREAM_USDT lack fixtures — do not chase without separate bounded task + fixture.

- Pass completed 2027-01-01T18:35Z: gate re-verified NOT ELIGIBLE (bound 2027-01-02T10:49:29.847343Z, ~16h14m remaining); no provider call, no --apply, no expansion, no grid rerun, no candle fetch, no code/data changes. Wakeup `wku_2d28a901a001Lb9Co2C5XjUQaL` re-armed due `2027-01-02T10:54:29Z`. Handoff/docs only; initial task message above is authoritative.

## Gate-check row — 2027-01-01T18:45Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-02T10:49:29.847343Z; no provider call)

- now ≈ `2027-01-01T18:45:05Z` (gate verified with a datetime, not a string) < bound `2027-01-02T10:49:29.847343+00:00` → gate NOT ELIGIBLE (~16h4m remaining at that check); offline-only, no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff/docs only).
- gate_status: eligible=False, bound=`2027-01-02T10:49:29.847343+00:00`, now=`2027-01-01T18:45:05.257277+00:00`, reason="the 24 h refresh bound 2027-01-02T10:49:29.847343+00:00 has not elapsed yet".
- Wakeup: re-armed `wku_2d2941ecb001GG6XI5CPKzPyG6` due `2027-01-02T10:54:29Z` (~5 min after bound).
- Pass completed 2027-01-01T18:45Z: gate re-verified NOT ELIGIBLE; no provider call, no --apply, no expansion, no grid rerun, no candle fetch, no code/data changes. Handoff/docs only.
