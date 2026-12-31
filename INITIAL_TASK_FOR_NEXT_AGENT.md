# Initial task for next agent

> **CURRENT PASS — 2026-12-31T09:10Z (offline wait; gate NOT ELIGIBLE until bound 2027-01-01T08:57:44.870760Z; wakeup wku_2cb58070e001nzQk192tEOiDP1 due 2027-01-01T09:02:44Z).** Re-verified gate_status with datetime at 2026-12-31T09:10:26Z -> NOT ELIGIBLE (~23h47m remaining). No provider call, no --apply, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff docs only). Prior pass complete. Authoritative current state: this header and universe/last_scan.json. Re-verified `gate_status(universe/last_scan.json)` with a datetime at 2026-12-31T09:06:24Z -> NOT ELIGIBLE, bound `2027-01-01T08:57:44.870760+00:00` not elapsed (~23h51m remaining). No provider call, no `--apply`, no expansion, no grid rerun, no candle fetch, no code/data changes (handoff docs only). Prior pass (2026-12-31T09:04Z) COMPLETE: gate ELIGIBLE at 2026-12-31T09:02:03Z (bound `2026-12-31T07:07:01.433618Z` elapsed), exactly one 25-page dry-run `mcap_snapshot_20261231_085744` (no `--apply`), `eligible_unseen=0`, state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, floor ZKJ/USDT $1,213,544, new bound `2027-01-01T08:57:44.870760Z`, wakeup `wku_2cb58070e001nzQk192tEOiDP1` due `2027-01-01T09:02:44Z` (~5 min after the new bound). Last full suite: 273 passed, 0 failed, 87.50s (2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z; no rerun needed this pass. Authoritative current state: this header and `universe/last_scan.json`.

Current verified state:
- State: `AWAITING_NEW_ELIGIBLE_CANDIDATES`
- Bound (next_eligible_refresh_at): `2027-01-01T08:57:44.870760+00:00` (24 h after scan `2026-12-31T08:57:44.870760Z`)
- Floor: ZKJ/USDT $1,213,544 (moved up from CWEB/USDT $1,162,482 on the fresh snapshot)
- eligible_unseen_below_floor_count: 0 (none below floor)
- eligible_unseen_below_floor: []
- batch_selected: []
- coverage_reaches_below_floor: true (scan reached below floor: lowest $1,170,409 < floor $1,213,544 — scan is complete, not incomplete)
- Snapshot: `mcap_snapshot_20261231_085744` (2500 entries, 25/25 pages, all_requested_pages_returned=true, lowest rank 2500, lowest $1,170,409)
- Scanned at: `2026-12-31T08:57:44.870760+00:00`
- Universe: `universe/mcap_rank.json` 368 entries / 365 unique, snapshot_id `mcap_snapshot_20261228_025755`, updated_at `2026-12-28T03:00:58.958271Z` (unchanged — dry run only, no `--apply`)
- Grid `results/20261022_134500_grid`: 24,354 cells complete, `next_cell=null`, `all_symbols_processed=true`, `stopped=false` (do NOT rerun)
- Fixtures: 371 CSVs + `fetch_manifest.json` (367 entries) = 372 directory entries; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv missing (HTR_USDT.csv applied and rejected earlier)
- Maintenance: `results/20261021_172619_grid/progress.json` complete (17,556 cells, `next_cell=null`, `stopped=false`); `results/mutations.json` records `C_min_risk_atr` status=complete with 4 evaluations, including the 266-symbol/17,556-cell full evaluation. No outstanding mutation work.
- Tests: last full run 273 passed, 0 failed, 87.50s (`PATH="$HOME/.local/bin:$PATH" PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-30T15:09Z); no code changes since 2026-12-21T01:18Z. Not rerun this pass: pytest/numpy/pandas are absent from this fresh session's default python; no code changes, so no rerun was needed.
- git: working tree clean at pass start (HEAD `b6515c80cb` checkpoint); this pass updates `universe/last_scan.json` and handoff docs only; no commit requested.
- Wakeup: `wku_2cb58070e001nzQk192tEOiDP1` due `2027-01-01T09:02:44Z` (~5 min after bound `2027-01-01T08:57:44Z`); if not visible/pending in a fresh session, (re-)arm an equivalent one ~5 min after the bound.

Next agent task (in order):

1. **Do nothing until `2027-01-01T08:57:44.870760Z`.** The gate is not eligible before that bound. No provider call, no `--apply`, no grid rerun, no candle fetch, no cost/fill/EMA change before the bound unless using `--override-gate` with a written reason.
2. **After the bound elapses**, re-check `gate_status(universe/last_scan.json)` with a `datetime` (never a string — passing a string raises `TypeError`). If eligible AND no post-bound 25-page dry-run exists for the current `next_eligible_refresh_at`, run exactly one 25-page dry-run (`python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`). Record snapshot id/coverage/floor/eligible_unseen/new bound in `universe/last_scan.json`.
3. **Expand+resume grid only if** `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate AND candidate not already applied+grid-tested.
4. **If not eligible or no eligible candidates with fixtures:** record the offline wait in `last_scan.json`/handoff and re-arm a wakeup ~5 min after the new bound (24 h after the last scan).
5. **Never:** rerun the existing grid, fetch candles, change costs/fills/EMA signal, blur confirmatory vs exploratory, or place orders/deploy trading. Do not rerun the completed grid to chase NS/USDT or any fixture-less candidate without a separate bounded task and a fixture.

After any dry-run that advances `next_eligible_refresh_at`, re-arm a wakeup ~5 min after the new bound (24 h after the last scan).

Validation commands:
- `PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s, now=datetime.datetime.now(datetime.timezone.utc)))"`
- `python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"`
- `python3 -c "import json; u=json.load(open('universe/mcap_rank.json')); print(u['n_symbols'], u['updated_at'], u['snapshot_id'], len(set(u['symbols'])))"`
- `cat universe/last_scan.json` — inspect state, floor, eligible_unseen, next_eligible_refresh_at
- `PATH="$HOME/.local/bin:$PATH" PYTHONPATH=. python3 -m pytest tests -q` — only if pytest/numpy/pandas are available in the runtime

Wakeup: (re-)arm ~`2027-01-01T09:02:44Z` (~5 min after bound `2027-01-01T08:57:44Z`). On fire: re-verify `gate_status` with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate; else record offline wait and re-arm ~24 h after new bound.

Files changed this pass: `INITIAL_TASK_FOR_NEXT_AGENT.md` (this header/current-task rewrite), `TASK_FOR_NEXT_AGENT.md` (gate-check row appended), `NEXT_AGENT_TASK.md` (gate-check row appended); handoff/docs only; no code/data changes; wakeup due `2027-01-01T09:02:44Z`; no commit requested.
