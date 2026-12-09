# INITIAL_TASK_FOR_NEXT_AGENT.md

Initial task for next agent:
1. If now < 2026-12-09T09:02:55.832538+00:00: offline-only. Let the running grid batch finish (bgp_258199e5a001GXYNVETn4y7mou) and confirm progress.json flushed; resume grid batch: `PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 361 --max-cells 660` (repeat until all_symbols_processed=true). Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state). Do not call provider.
2. If now >= bound: run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING; resume grid with current n.
3. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.
Validation: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`; read progress.json; read last_scan.json and mcap_rank.json.
EOF