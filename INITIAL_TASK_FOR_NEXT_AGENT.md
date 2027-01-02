# Initial task for next agent — EMA hourly continuation universe-refresh gate (updated 2027-01-02T04:22Z)

> **CURRENT PASS — 2027-01-02T04:22Z (offline wait; gate re-verified NOT ELIGIBLE until bound 2027-01-02T10:49:29.847343Z; wakeup re-armed `wku_2d4a251000013l62p8ON9LlsDm` due `2027-01-02T10:54:29Z`; no provider call).** Re-verified `gate_status(universe/last_scan.json)` with a datetime at `2027-01-02T04:21:42Z` -> NOT ELIGIBLE (~6h27m remaining until bound). No provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff/docs only). Prior task (2027-01-02T04:16Z) COMPLETE (offline wait; gate re-verified NOT ELIGIBLE at 04:16:19Z; its wakeup was not visible/pending in this fresh session, so this pass re-armed `wku_2d4a251000013l62p8ON9LlsDm` due `2027-01-02T10:54:29Z`). Authoritative current state: this header, `TASK_FOR_NEXT_AGENT.md`, `NEXT_AGENT_TASK.md`, and `universe/last_scan.json`.

Read first: `README.md`, `AGENTS.md`, and this file. This file is the clear authoritative initial task message; `TASK_FOR_NEXT_AGENT.md` and `NEXT_AGENT_TASK.md` are the append-only handoff history (including every prior gate-check row), and `universe/last_scan.json` is the machine-readable current state.

## Current pass — 2027-01-02T04:22Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-02T10:49:29.847343Z)

- now ≈ `2027-01-02T04:21:42Z` (gate verified with a datetime, not a string) < bound `2027-01-02T10:49:29.847343+00:00` → gate NOT ELIGIBLE (~6h27m remaining at that check). Offline-only: no provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff/docs only).
- Prior task status: COMPLETE (2027-01-02T04:16Z pass: offline wait; gate re-verified NOT ELIGIBLE at 04:16:19Z; wakeup `wku_2d49d2c51001Q7mWaOxUxxalsL` was not visible/pending in this fresh session (`cron_list` empty), so this pass re-armed `wku_2d4a251000013l62p8ON9LlsDm` due `2027-01-02T10:54:29Z`, ~5 min after bound). The 04:06Z pass is likewise COMPLETE.
- gate_status: eligible=False, bound=`2027-01-02T10:49:29.847343+00:00`, now=`2027-01-02T04:21:42.271543+00:00`, reason="the 24 h refresh bound 2027-01-02T10:49:29.847343+00:00 has not elapsed yet".
- State: `AWAITING_NEW_ELIGIBLE_CANDIDATES`; `next_eligible_refresh_at=2027-01-02T10:49:29.847343+00:00`; `eligible_unseen_below_floor_count=0`; `eligible_unseen_below_floor=[]`; `batch_selected=[]`; `coverage_reaches_below_floor=true`; floor GLMR/USDT $1,191,761; snapshot `mcap_snapshot_20270101_104929` (2500 entries, 25/25 pages, lowest rank 2500 $1,157,303, history_probe_failure_count=0). No post-bound dry-run exists for the current bound (`scanned_at` equals the 2027-01-01T10:49:29.847343Z bound).
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, updated_at `2026-12-28T03:00:58.958271Z`, snapshot_id `mcap_snapshot_20261228_025755` (unchanged — dry run only, no `--apply`).
- Grid `results/20261022_134500_grid`: `completed_cells=24354` across 369 symbols (369 × 66 pairs); `next_cell=null`, `all_symbols_processed=true`, `stopped=false`, `n_symbols=370`; NS/USDT is listed but has 0 completed cells (no fixture) and is the only symbol not run. Do NOT rerun; do not chase NS/USDT without a separate bounded task + fixture.
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 directory entries; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv absent; HTR_USDT.csv present.
- Maintenance: `results/20261021_172619_grid/progress.json` complete (17,556 cells, `next_cell=null`, `stopped=false`, all_symbols_processed=true, n_symbols=266); `results/mutations.json` records `C_min_risk_atr` and `C_stricter_trend` status=complete. No outstanding mutation work.
- Tests: last full suite 273 passed, 0 failed, 87.50s (last run 2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; `pytest`/`numpy`/`pandas` not installed in this session's default python (checked: no `pytest`; `pandas` missing, so `scripts/refresh_universe.py` fails at import); no rerun needed (no code changes).
- Wakeup: `cron_list` was empty in this fresh session; re-armed `wku_2d4a251000013l62p8ON9LlsDm` due `2027-01-02T10:54:29Z` (~5 min after bound `2027-01-02T10:49:29.847343Z`). On fire: re-verify `gate_status` with a datetime; if eligible AND no post-bound 25-page dry-run exists for the current bound, run exactly one 25-page dry-run (`python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`, no `--override-gate`); if a post-bound dry-run already exists for the current bound, do NOT re-run; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Else record offline wait and re-arm ~24 h after new bound.
- Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (rewritten as the clear authoritative initial task message), `TASK_FOR_NEXT_AGENT.md` (new CURRENT PASS header + this row), `NEXT_AGENT_TASK.md` (new CURRENT PASS header + this row); wakeup `wku_2d4a251000013l62p8ON9LlsDm` armed. Handoff/docs only; no code/data changes; no commit requested.

## What the next agent must do (in order)

1. **NOTHING until `2027-01-02T10:49:29.847343Z`.** If this message is read before the bound, do nothing and wait for the wakeup. If read after the bound, re-check the gate and continue at step 2.
2. After the bound elapses, re-check `gate_status(universe/last_scan.json)` with a **datetime** (never a string — passing a string raises `TypeError`). If eligible, first check whether `universe/last_scan.json` already contains a post-bound dry-run for the current bound (`scanned_at`/`recorded_at` >= the new bound). If one exists, do **not** re-run the snapshot — record that and re-arm ~24 h after the new bound. If none exists, ensure `pandas`/`requests` are importable in the interpreter used (install to user site with `pip` if missing; no-cost), then run **exactly one** 25-page snapshot dry-run (no `--apply`, no `--override-gate`):

   `python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`

   Record snapshot id/coverage/floor/`eligible_unseen`/new bound. Only expand+resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. Otherwise record the offline wait and re-arm ~24 h after the new bound.
3. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT, RWA_USDT or STREAM_USDT without a separate bounded task and a fixture. HTR/USDT was already applied and rejected.

## Validation command

```bash
PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"
```

## Bottom line

The gate is NOT ELIGIBLE until the bound `2027-01-02T10:49:29.847343Z`. The current task is a strict offline wait until then, then one gated dry-run refresh (if eligible and no post-bound dry-run exists) or another offline wait, and a re-arm ~24 h after the new bound. This pass (2027-01-02T04:22Z) re-verified the NOT ELIGIBLE state at `2027-01-02T04:21:42Z`, armed `wku_2d4a251000013l62p8ON9LlsDm` due `2027-01-02T10:54:29Z`, and made handoff/docs edits only. Authoritative current state: this file, `TASK_FOR_NEXT_AGENT.md`, `NEXT_AGENT_TASK.md`, and `universe/last_scan.json`.

Pass completed 2027-01-02T04:22Z: gate re-verified NOT ELIGIBLE (bound `2027-01-02T10:49:29.847343Z`, ~6h27m remaining at check 04:21:42Z); no provider call, no --apply, no expansion, no grid rerun, no candle fetch, no code/data changes. Wakeup `wku_2d4a251000013l62p8ON9LlsDm` armed due `2027-01-02T10:54:29Z`. Handoff/docs only.