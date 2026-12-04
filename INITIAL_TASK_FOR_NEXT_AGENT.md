# Initial Task for Next Agent — EMA hourly continuation universe-refresh gate

## Context
You are continuing a quantitative research project implementing an EMA hourly continuation strategy on cryptocurrency markets. The project uses a gated universe refresh policy: the market-cap ranking is refreshed at most once per 24 hours, enforced by code in `scripts/refresh_gate.py` and recorded in `universe/last_scan.json`.

## Current State (verified 2026-12-04T17:05:04Z)
- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — the last refresh cycle completed with 0 eligible new names. Gate is **CLOSED** until **2026-12-05T16:45:18.137016+00:00** (~23h40m remaining). No provider calls permitted before the bound elapses.
- **Last snapshot:** `mcap_snapshot_20261204_164518` (10 pages, 1000 entries, lowest rank 1000 / $11,165,165).
- **Expansion floor:** `AGLD/USDT` $11,195,372.
- **Universe:** 286 symbols, grid complete (18876/18876 cells, 0 blocked).
- **Next eligible refresh:** **2026-12-05T16:45:18.137016+00:00** (gate currently CLOSED).
- **Test suite:** 263 passed (from this session).
- **Environment:** pandas 3.1.2, numpy 2.5.5, pytest 9.2.0, requests 2.31.0, python 3.12.3 — all verified importable this session.
- **Git tree:** clean.
- **Wakeup:** scheduled for gate-open time `2026-12-05T16:45:18.137016+00:00`.

## Prior task — COMPLETE (2026-12-04T16:45:48Z)
Full refresh cycle executed at gate-open time (`refresh_universe.py all --pages 20 --batch-size 10`): snapshot `mcap_snapshot_20261204_164518` frozen, 0 eligible unseen names below the floor, band exhausted, state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, new bound `2026-12-05T16:45:18.137016+00:00`. Grid verified complete (18876 == 286×66), test suite 263 passed, git tree clean. See `TASK_FOR_NEXT_AGENT.md` for full evidence.

## Your Task
**When the gate opens (on or after 2026-12-05T16:45:18Z), run a full universe refresh cycle.**

### Immediate Steps (at session start)
1. **Check current UTC time:** `date -u`
2. **Verify gate status:**
   ```bash
   PYTHONPATH=. python3 -c "
   from scripts.refresh_gate import gate_status
   import json
   state = json.load(open('universe/last_scan.json'))
   print(gate_status(state))
   "
   ```
3. **If gate is OPEN** (`"eligible": true`):
   - Run the full cycle: `PYTHONPATH=. python3 scripts/refresh_universe.py all --pages 20 --batch-size 10`
   - Verify acceptance: `completed_cells == universe_n * 66` in final `progress.json`
   - Run test suite: `PYTHONPATH=. python3 -m pytest tests/ -v`
4. **If gate is CLOSED** (clock skew):
   - Do NOT override the gate.
   - Work on offline artifacts only (grid diagnostics, mutation evaluation, test suite).
   - Reschedule wakeup for the correct bound time.

### Key Files
- `universe/last_scan.json` — authoritative gate state
- `scripts/refresh_universe.py` — entry point for the gated cycle
- `scripts/refresh_gate.py` — 24 h bound logic
- `PROMPT.md §2.1` — expansion and refresh policy

### Constraints
- Historical research only. No orders, no live/paper trading. Free public data only.
- Preserve EMA signal, fill logic, cost assumptions.
- Never re-fetch fixtures for gridded symbols.
- Do not promote candidates without full §3.4 gates.
- Do not commit unless explicitly requested.

### Expected Outcomes
- If `EXPANSION_AVAILABLE`: complete fixtures → grid → state → log for new batch.
- If `AWAITING_NEW_ELIGIBLE_CANDIDATES`: record empty pass, next refresh bound, stop cleanly.
- If `INCOMPLETE_SCAN`: fetch more pages (e.g., `--pages 30`) and re-run `fetch` phase.

## Handoff Reference
Full details in `TASK_FOR_NEXT_AGENT.md` (this directory).
