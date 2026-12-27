# INITIAL TASK FOR NEXT AGENT

## Current pass (2026-12-27T15:02Z) — COMPLETE (offline wait; gate NOT ELIGIBLE until bound 2026-12-28T01:45:33.181953Z; no provider call)

Gate re-verified `gate_status(universe/last_scan.json)` with a datetime at 2026-12-27T15:02:55Z → NOT ELIGIBLE; bound `2026-12-28T01:45:33.181953+00:00` has not elapsed (~10h42m remaining). No provider call, no `--apply`, no grid rerun, no candle fetch, no code/data changes (handoff docs only). Prior task (2026-12-27T14:55Z offline-wait pass) complete; state `EXPANSION_AVAILABLE`, bound `2026-12-28T01:45:33.181953+00:00`. Fresh session had no pending wakeup (`cron_list` empty), so this pass re-arms `wku_2b7f924dc001aDrOK773rRdTnV` due `2026-12-28T01:50:33Z` (~5 min after the new bound; supersedes/not visible prior `wku_2b684e345001cITT4RNogEcsmC`). Authoritative current state: this file and the last `## Gate-check row` at the end of `TASK_FOR_NEXT_AGENT.md` / `NEXT_AGENT_TASK.md`.

State: `EXPANSION_AVAILABLE`. Eligible unseen candidate: STREAM/USDT (rank 2388, mcap $1,367,061) below floor BOSON/USDT $1,467,430. No fixture `data/fixtures/STREAM_USDT.csv`, so no expansion/apply is permitted until a fixture is fetched in a separate bounded task. Grid is fully complete (`results/20261022_134500_grid`: 24,288 cells, `next_cell=null`, `all_symbols_processed=true`, `stopped=false`; do NOT rerun). Fixtures: 372 entries in `data/fixtures/` (371 CSVs + `fetch_manifest.json`, 367 entries); HEART present; NS_USDT.csv, RWA_USDT.csv and STREAM_USDT.csv missing. Universe `universe/mcap_rank.json`: 367 entries / 364 unique, snapshot_id `mcap_snapshot_20261221_005538`, updated_at `2026-12-21T00:57:59.241534Z` (unchanged). Tests last run this pass: 273 passed, 0 failed, 60.52s (`PATH="$HOME/.local/bin:$PATH" PYTHONPATH=. python3 -m pytest tests -q`, completed 2026-12-27T14:52Z; pytest 9.2.0 / numpy 2.5.5 / pandas 3.1.2 installed to user site this fresh session); no code changes since 2026-12-21T01:18Z.

## YOUR TASK (offline wait unless the bound has elapsed):

1. Re-verify gate: `PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json')), now=datetime.datetime.now(datetime.timezone.utc)))"` (pass a datetime, never a string — a string raises `TypeError`).
2. If eligible=False: record a gate-check row in `NEXT_AGENT_TASK.md` (and update the header/current-pass line in `TASK_FOR_NEXT_AGENT.md` and this file); no provider call, no `--apply`, no grid rerun. If no wakeup is pending in this fresh session (`cron_list` empty), arm one ~5 min after the new bound. Stop.
3. If eligible=True: run exactly one dry-run fetch `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage, floor, eligible_unseen, new bound. Only apply + resume the grid if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for new candidates; STREAM/USDT currently has no fixture, so do not apply without fetching it first in a separate bounded task.

Do not query the provider before the bound elapses. Do not commit unless asked.

## Wakeup

`wku_2b7f924dc001aDrOK773rRdTnV` due `2026-12-28T01:50:33Z` (~5 min after the bound `2026-12-28T01:45:33Z`; supersedes/not visible prior `wku_2b684e345001cITT4RNogEcsmC`). On fire: re-verify `gate_status` with a datetime; if eligible and no post-bound dry-run exists, run exactly one 25-page dry-run (no `--apply`; ~17-24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate; else record offline wait and re-arm ~24 h after new bound. STREAM/USDT remains the only eligible unseen candidate and still lacks a fixture, so expect another offline wait unless a new eligible candidate with a fixture appears.

EOF