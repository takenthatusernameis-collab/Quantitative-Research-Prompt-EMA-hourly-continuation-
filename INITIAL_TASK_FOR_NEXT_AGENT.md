# Initial task for next agent

> **CURRENT PASS — 2026-12-31T01:43Z (offline wait completion; gate NOT ELIGIBLE until bound 2026-12-31T07:07:01.433618Z; wakeup re-armed wku_2c9c6e55b001fHzhc7TNWdo5wN due 2026-12-31T07:12:28Z).** Re-verified `gate_status(universe/last_scan.json)` with a datetime at 2026-12-31T01:43:39Z -> NOT ELIGIBLE, bound `2026-12-31T07:07:01.433618+00:00` not elapsed (~5h23m remaining). No provider call, no --apply, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff docs only). Prior pass complete; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, bound `2026-12-31T07:07:01.433618Z`, floor CWEB/USDT $1,162,482, eligible_unseen=0, grid 24,354 cells complete. The prior pass's wakeup `wku_2c9c34950001Vt1NUXqS6MWFTx` (due `2026-12-31T07:12:28Z`) was not visible/pending in this fresh session (`cron_list`/cancel_wakeup empty), so this pass re-armed it as `wku_2c9c6e55b001fHzhc7TNWdo5wN` due `2026-12-31T07:12:28Z` (~5 min after bound). Last full suite: 273 passed, 0 failed, 87.50s (2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; not rerun this pass (pytest/numpy/pandas absent from this fresh session's default python; no code changes, so no rerun needed). Authoritative current state: this header and `INITIAL_TASK_FOR_NEXT_AGENT.md`.

Prior pass: 2026-12-31T01:42Z offline wait — gate re-verified at 2026-12-31T01:42:12Z -> NOT ELIGIBLE; no provider/--apply/expansion/grid rerun/candle fetch; wakeup `wku_2c9c34950001Vt1NUXqS6MWFTx` reported armed due `2026-12-31T07:12:28Z`, but not visible/pending in this fresh session (`cron_list` empty), so it was re-armed here (see Wakeup below).

Current verified state:
- State: `AWAITING_NEW_ELIGIBLE_CANDIDATES`
- Bound (next_eligible_refresh_at): `2026-12-31T07:07:01.433618+00:00` — NOT elapsed until then
- Floor: CWEB/USDT $1,162,482
- eligible_unseen_below_floor_count: 0 (none below floor)
- eligible_unseen_below_floor: []
- batch_selected: []
- coverage_reaches_below_floor: true
- Snapshot: `mcap_snapshot_20261230_070701` (2500 entries, 25/25 pages, all_requested_pages_returned=true, lowest rank 2500, lowest $1,147,674)
- Scanned at: `2026-12-30T07:07:01.433618+00:00`
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, snapshot_id `mcap_snapshot_20261228_025755`, updated_at `2026-12-28T03:00:58.958271Z` (unchanged — dry run only, no `--apply`)
- Grid `results/20261022_134500_grid`: 24,354 cells complete, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (do NOT rerun)
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 directory entries; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv missing (HTR_USDT.csv applied and rejected earlier)
- Maintenance: `results/20261021_172619_grid/progress.json` complete (17,556 cells, `next_cell=null`, `stopped=false`); `results/mutations.json` records `C_min_risk_atr` status=complete with 4 evaluations, including the 266-symbol/17,556-cell full evaluation. The 2026-10-21 maintenance brief's incomplete-child blocker is resolved; no outstanding mutation work. (Read-only re-check, 2026-12-31T01:34Z.)
- Tests: last full run 273 passed, 0 failed, 87.50s (`PATH="$HOME/.local/bin:$PATH" PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z. Not rerun this pass: pytest/numpy/pandas are absent from this fresh session's default python; no code changes, so no rerun was needed.
- git: working tree clean at pass start (HEAD `b6515c80cb` checkpoint); this pass adds handoff-doc edits only; no commit requested
- Wakeup: prior `wku_2c9c34950001Vt1NUXqS6MWFTx` (due `2026-12-31T07:12:28Z`) not visible/pending (`cron_list`/cancel_wakeup empty); re-armed `wku_2c9c6e55b001fHzhc7TNWdo5wN` due `2026-12-31T07:12:28Z` (~5 min after bound `2026-12-31T07:07:01Z`). On fire: re-verify `gate_status` with a datetime; if eligible AND no post-bound 25-page dry-run exists for the current bound, run exactly one 25-page dry-run (no `--apply`), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested. After any dry-run that advances `next_eligible_refresh_at`, re-arm ~5 min after the new bound. Else record offline wait and re-arm ~24 h after new bound.

Next agent: if the bound has not elapsed, record the offline wait and re-arm a wakeup ~5 min after the bound (if the previously armed wakeup is not visible/pending in a fresh session, arm a new one); do not touch the provider. If the bound has elapsed, follow 1-4 in order:
1. Re-check `gate_status(universe/last_scan.json)` with a `datetime` now (never a string — passing a string raises `TypeError`).
2. If eligible AND no post-bound 25-page dry-run exists for the current `next_eligible_refresh_at`, run exactly one 25-page dry-run (`python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`). Record snapshot id/coverage/floor/eligible_unseen/new bound.
3. Expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested.
4. If not eligible or no eligible candidates with fixtures: record the offline wait and re-arm a wakeup ~5 min after the new bound (24 h after the last scan).
5. Never rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT or any fixture-less candidate without a separate bounded task and a fixture.

After any dry-run that advances `next_eligible_refresh_at`, re-arm a wakeup ~5 min after the new bound (24 h after the last scan).

Validation commands:
- `PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"`
- `python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"`
- `python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'], len(set(u['symbols'])))"`
- `PATH="$HOME/.local/bin:$PATH" PYTHONPATH=. python3 -m pytest tests -q` — only if pytest/numpy/pandas are available in the runtime

Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (header/current-task rewrite at 2026-12-31T01:43Z, fixed the mangled prior-pass line, added Wakeup bullet and next-agent re-arm note, validation unchanged), `TASK_FOR_NEXT_AGENT.md` (header/current-pass/this gate-check row appended), `NEXT_AGENT_TASK.md` (header/current-pass/this gate-check row appended); handoff docs only; no code/data changes; working tree clean at pass start; no commit requested.
