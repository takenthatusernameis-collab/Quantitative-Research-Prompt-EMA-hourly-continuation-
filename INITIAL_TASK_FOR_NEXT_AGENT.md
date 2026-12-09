# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Handoff updated:** 2026-12-09T08:34:29Z (offline gate re-check only; bound not yet elapsed; no provider calls; no --apply; no grid resume needed). Read `README.md`, `AGENTS.md`, `PROMPT.md` (§2.1.2, §2.1.5), `NEXT_AGENT_TASK.md`, `universe/last_scan.json` and `universe/mcap_rank.json` first.

## 1. Status at handoff

- **Gate:** bound `2026-12-09T09:02:55.832538+00:00` (`universe/last_scan.json` `next_eligible_refresh_at`). Recomputed offline at `2026-12-09T08:57:00Z` via `scripts/refresh_gate.gate_status` → **NOT ELIGIBLE** (~6m remaining). **No provider calls made this session.**
- **Prior task (offline gate check) COMPLETED at 2026-12-09T08:34Z.** Gate re-verified via validation command (`eligible=False`, bound not elapsed). Gate-check row appended to `NEXT_AGENT_TASK.md`. Tests: `PYTHONPATH=. python3 -m pytest tests/ -q` → **273 passed, 0 failed** (verified 2026-12-09T08:57:00Z).
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`; eligible_unseen=0; universe 361 (mcap_rank.json, updated 2026-12-08T09:19:00Z); applied snapshot mcap_snapshot_20261207_021914; latest scan mcap_snapshot_20261208_090255 (2500 entries, 25/25 pages, coverage reaches below floor); floor NUM/USDT $1,225,202; fixtures 371.
- Grid FULLY COMPLETE — 24,024/24,024 cells (364 symbols × 66 pairs), all_symbols_processed=true, next_cell=None, stopped=false. No grid resume needed.
- Tests: 273 passed, 0 failed. All processed cells net PF < 1 (max seen ~1.04); no credible candidates. Negative results preserved.

## 2. Your task (measurable, one item)

1. **Offline first.** Recompute eligibility from `next_eligible_refresh_at` (`2026-12-09T09:02:55.832538+00:00`) against independent UTC (`date -u`). Expected ELIGIBLE once bound elapsed (~28m from this handoff).

2. **If NOT eligible (now < bound):** make **no provider calls**. Append exactly one concise offline gate-check row to `NEXT_AGENT_TASK.md` (grid progress, bound remaining, state). Grid is complete — no grid resume needed. Update this handoff if needed. Stop. Do not schedule wakeups.

3. **If eligible (now >= bound):** run exactly once `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`). Record snapshot id, coverage, floor, eligible_unseen, new bound. If eligible_unseen>0 and coverage reaches below floor: expand per PROMPT.md §2.1, apply mcap_rank.json, resume grid with new n, max-cells 660. Else state stays AWAITING (grid already complete; no resume needed).

4. Run tests: `PYTHONPATH=. python3 -m pytest tests/ -q` (expect 273 passed, 0 failed). Preserve negative results.

Validation: `PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; print(gate_status(json.load(open('universe/last_scan.json'))))"`; read progress.json; read last_scan.json and mcap_rank.json.