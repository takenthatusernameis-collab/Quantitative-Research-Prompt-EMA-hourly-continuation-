# TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

Prior task (offline gate check) COMPLETED at 2026-12-08T20:50Z. State unchanged.

Gate bound: 2026-12-09T09:02:55.832538+00:00. Offline-only until elapsed (~12h12m remaining at handoff). No provider calls, no --apply.

State: AWAITING_NEW_ELIGIBLE_CANDIDATES. Snapshot mcap_snapshot_20261208_090255 (2500 entries, 25/25 pages, coverage reaches below floor). Floor NUM/USDT $1,225,202. eligible_unseen=0. Universe 361 (applied mcap_snapshot_20261207_021914). Grid 19870/24024 cells, next F/USDT (8,34), 302 symbols. Fixtures 372.

Initial task for next agent:
1. If now < 2026-12-09T09:02:55.832538+00:00: offline-only. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state). Do not call provider. Resume grid if cells remain: PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 302 --max-cells 660. Update INITIAL_TASK_FOR_NEXT_AGENT.md.
2. If now >= bound: run exactly once PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING; resume grid with current n.
3. Run tests: PYTHONPATH=. python3 -m pytest tests/ -q (expect 248 passed, 1 failed pre-existing clock bug). Preserve negative results.

Validation: PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"; read progress.json; read last_scan.json and mcap_rank.json.
"