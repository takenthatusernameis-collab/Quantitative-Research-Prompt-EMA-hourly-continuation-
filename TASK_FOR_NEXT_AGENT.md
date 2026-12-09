# TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

Prior task (offline gate check) COMPLETED at 2026-12-09T10:38Z. State unchanged.

Gate bound: 2026-12-10T09:29:08.594146+00:00. Offline-only until elapsed (~22h 43m remaining at handoff). No provider calls, no --apply.

State: AWAITING_NEW_ELIGIBLE_CANDIDATES. Snapshot mcap_snapshot_20261209_092908 (2500 entries, 25/25 pages, coverage reaches below floor). Floor CERE/USDT $1,189,994. eligible_unseen=0. Universe 365 (applied mcap_snapshot_20261209_092908). Grid 24222/24288 cells complete (368 symbols × 66 pairs, includes duplicates in invocation list), all_symbols_processed=true. Fixtures 371.

Initial task for next agent:
1. If now < 2026-12-10T09:29:08.594146+00:00: offline-only. Append one gate-check row to NEXT_AGENT_TASK.md (grid progress, bound remaining, state). Grid is complete — no grid resume needed. Do not call provider. Update INITIAL_TASK_FOR_NEXT_AGENT.md.
2. If now >= bound: run exactly once PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 (no --apply). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING (grid already complete; no resume needed).
3. Run tests: PYTHONPATH=. python3 -m pytest tests/ -q (expect 273 passed, 0 failed). Preserve negative results.

Validation: PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"; read progress.json; read last_scan.json and mcap_rank.json.
