# INITIAL_TASK_FOR_NEXT_AGENT.md

Initial task for next agent (EMA hourly continuation universe-refresh gate):

## Current state (verified 2026-12-09T07:14Z)
- Refresh bound: 2026-12-09T09:02:55.832538+00:00 (24 h after last scan 2026-12-08T09:02:55Z).
- now (07:14Z) < bound (~1h48m remaining) → offline-only until bound elapses. Do not call provider, no --apply.
- Gate: eligible=False (24h bound not elapsed). State: AWAITING_NEW_ELIGIBLE_CANDIDATES.
- Grid: FULLY COMPLETE — 24,024/24,024 cells (364 symbols × 66 pairs), all_symbols_processed=true, next_cell=None, stopped=false. No grid resume needed.
- Universe: 361 symbols (mcap_rank.json, updated 2026-12-08T09:19:00Z); applied snapshot mcap_snapshot_20261207_021914; latest scan mcap_snapshot_20261208_090255 (2500 entries, 25/25 pages, coverage reaches below floor); expansion floor NUM/USDT $1,225,202; eligible_unseen=0; fixtures 371.
- Tests: 273 passed in 135.60s, 0 failed (ran this turn). All processed cells net PF < 1 (max ~1.04); no credible candidates. Negative results preserved.

## Task for next agent
1. Wait until now >= 2026-12-09T09:02:55.832538+00:00 (check with `date -u` and `gate_status`).
2. Once bound elapsed, run exactly once:
   `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply).
   Record snapshot id, coverage, floor, eligible_unseen, new bound.
3. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660.
   Else: state stays AWAITING (grid already complete; no resume needed).
4. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state).
5. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.

## Validation commands
- `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`
- read `results/20261022_134500_grid/progress.json` (confirm completed_cells=24024, n_symbols=364, all_symbols_processed=true)
- read `universe/last_scan.json` (confirm state=AWAITING_NEW_ELIGIBLE_CANDIDATES, eligible_unseen=0)
- read `universe/mcap_rank.json` (confirm n_symbols=361)

EOF

Initial task for next agent (EMA hourly continuation universe-refresh gate):

## Current state (verified 2026-12-09T07:06Z)
- Refresh bound: 2026-12-09T09:02:55.832538+00:00 (24 h after last scan 2026-12-08T09:02:55Z).
- now (07:06Z) < bound (~1h 56m remaining) → offline-only until bound elapses. Do not call provider, no --apply.
- Gate: eligible=False (24h bound not elapsed). State: AWAITING_NEW_ELIGIBLE_CANDIDATES.
- Grid: FULLY COMPLETE — 24,024/24,024 cells (364 symbols × 66 pairs), all_symbols_processed=true, next_cell=None, stopped=false. No grid resume needed.
- Universe: 361 symbols (mcap_rank.json, updated 2026-12-08T09:19:00Z); applied snapshot mcap_snapshot_20261207_021914; latest scan mcap_snapshot_20261208_090255 (2500 entries, 25/25 pages, coverage reaches below floor); expansion floor NUM/USDT $1,225,202; eligible_unseen=0; fixtures 371.
- Tests: 273 passed, 0 failed (ran this turn). All processed cells net PF < 1 (max ~1.04); no credible candidates. Negative results preserved.

## Task for next agent
1. Wait until now >= 2026-12-09T09:02:55.832538+00:00 (check with `date -u` and `gate_status`).
2. Once bound elapsed, run exactly once:
   `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply).
   Record snapshot id, coverage, floor, eligible_unseen, new bound.
3. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660.
   Else: state stays AWAITING (grid already complete; no resume needed).
4. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state).
5. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.

## Validation commands
- `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`
- read `results/20261022_134500_grid/progress.json` (confirm completed_cells=24024, n_symbols=364, all_symbols_processed=true)
- read `universe/last_scan.json` (confirm state=AWAITING_NEW_ELIGIBLE_CANDIDATES, eligible_unseen=0)
- read `universe/mcap_rank.json` (confirm n_symbols=361)

EOF
