# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Handoff updated:** 2026-12-09T10:46Z (offline gate re-check completed; bound not elapsed). Read `README.md`, `AGENTS.md`, `PROMPT.md` (§2.1.2, §2.1.5), `NEXT_AGENT_TASK.md`, `universe/last_scan.json` and `universe/mcap_rank.json` first.

## 1. Status at handoff

- **Gate:** bound `2026-12-10T09:29:08.594146+00:00` NOT elapsed (~22h 43m remaining at handoff). Offline-only until elapsed. No provider calls, no --apply.
- **Prior task COMPLETED:** fetch (no --apply), apply (--apply-from), grid resumed with `--n 365 --max-cells 660` and completed all 4 new symbols (24,222/24,288 cells, all_symbols_processed=true).
- Grid was FULLY COMPLETE at 24,024/24,024 cells (364 symbols). Resumed batch for 4 new symbols completed.
- Tests: `PYTHONPATH=. python3 -m pytest tests/ -q` → **273 passed, 0 failed** (verified 2026-12-09T10:46Z).
- All processed cells net PF < 1 (max seen ~1.04); no credible candidates. Negative results preserved.
- Fixtures: 371 (existing) + 4 new symbols need fixture verification.

## 2. Your task (measurable, one item)

1. **Grid is complete** for current universe (365 symbols, all_symbols_processed=true). No grid resume needed.

2. **Wait for next bound** `2026-12-10T09:29:08.594146+00:00` (24h from last scan).

3. **When next bound elapsed:** run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING (grid already complete for current universe; no resume needed).

4. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.

Validation: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`; read progress.json; read last_scan.json and mcap_rank.json.
