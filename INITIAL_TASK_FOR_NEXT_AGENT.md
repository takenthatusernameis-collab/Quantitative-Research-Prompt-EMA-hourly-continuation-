# INITIAL TASK FOR NEXT AGENT

## Current pass (2026-12-27T07:42Z) — COMPLETE (offline wait; gate NOT ELIGIBLE until bound 2026-12-28T01:45:33.181953Z; no provider call).

Gate re-verified `gate_status(universe/last_scan.json)` with a datetime at 2026-12-27T07:42:11Z → NOT ELIGIBLE, bound `2026-12-28T01:45:33.181953+00:00` has not elapsed (~18h03m remaining). No provider call, no `--apply`, no grid rerun, no candle fetch, no code/data changes (handoff docs only).

Prior task (2026-12-27T01:50Z dry-run: STREAM/USDT eligible but no fixture → no expansion) complete; state `EXPANSION_AVAILABLE`, bound `2026-12-28T01:45:33.181953+00:00`. Wakeup `wku_2b6758fb7001yC5WOoC9uzh4j8` armed due `2026-12-28T01:50:33Z` (~5 min after the new bound; supersedes `wku_2b52fe1120012yt02q0rLEZPp7`). Authoritative current state: this `## Gate-check row` (appended to NEXT_AGENT_TASK.md) and this file.

State: `EXPANSION_AVAILABLE`. Eligible unseen candidate: STREAM/USDT (rank 2388, mcap $1,367,061) below floor BOSON/USDT $1,467,430. No fixture data/fixtures/STREAM_USDT.csv exists, so no expansion/apply permitted until a fixture is fetched in a separate bounded task.

Grid is fully complete (24,288 cells, next_cell=null). Tests last verified 273 passed, 0 failed.

## YOUR TASK (offline wait unless bound elapsed):

1. Re-verify gate: `PYTHONPATH=. python3 -c "import json,datetime; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json')), now=datetime.datetime.now(datetime.timezone.utc)))"`.
2. If eligible=False: record a gate-check row in NEXT_AGENT_TASK.md (no provider call, no --apply, no grid rerun), and arm a wakeup ~5 min after the new bound. Stop.
3. If eligible=True: run exactly one dry-run fetch `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. Only apply + resume grid if eligible_unseen>0 AND coverage_reaches_below_floor AND fixtures exist for new candidates; STREAM/USDT currently has no fixture, so do not apply without fetching it first in a separate bounded task.

Do not query the provider before the bound elapses. Do not commit unless asked.

## Wakeup

`wku_2b6758fb7001yC5WOoC9uzh4j8` due `2026-12-28T01:50:33Z` (~5 min after the bound `2026-12-28T01:45:33Z`). On fire: re-verify `gate_status` with a datetime; if eligible run exactly one 25-page dry-run (no `--apply`; ~17-24 min pacing/429 retries), record snapshot id/coverage/floor/eligible_unseen/new bound; expand+resume grid only if `eligible_unseen>0` AND `coverage_reaches_below_floor` AND fixtures exist for every new candidate; else record offline wait and re-arm ~24 h after new bound.

EOF
