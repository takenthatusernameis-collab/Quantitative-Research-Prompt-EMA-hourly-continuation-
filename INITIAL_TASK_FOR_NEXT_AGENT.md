# Initial Task for Next Agent

## Objective
Run a full universe refresh cycle once the 24-hour gate bound has elapsed.

## Current State (2026-12-04T17:13Z)
- **Gate status**: NOT OPEN — bound `2026-12-05T16:45:18.137016+00:00` has not elapsed (clock skew vs expected 2026-12-05).
- **Universe**: 286 symbols, floor `AGLD/USDT` $11,195,372
- **Grid**: `results/20261019_135940_grid` — 18876/18876 cells complete, 0 blocked
- **Last scan**: `universe/last_scan.json` state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261204_164518`, `eligible_unseen_below_floor_count=0`
- **Offline verification**: full test suite passed (`263 passed`, pytest 9.2.0)
- **Wakeup**: scheduled for `2026-12-05T16:45:18Z` (id `wku_2420dbfbd001tLETBsaKyIpNNE`)
- **Environment**: pandas 3.1.2, numpy 2.5.5, pytest 9.2.0, requests 2.31.0, python 3.12.3

## Required Actions (when gate opens)

1. **Verify gate is open**:
   ```bash
   PYTHONPATH=. python3 -c "
   from scripts.refresh_gate import gate_status
   import json
   state = json.load(open('universe/last_scan.json'))
   print(gate_status(state))
   "
   ```

2. **Run full refresh cycle**:
   ```bash
   PYTHONPATH=. python3 scripts/refresh_universe.py all --pages 20 --batch-size 10
   ```

3. **Verify acceptance**:
   - `completed_cells == universe_n * 66` in final `progress.json`
   - `universe/last_scan.json` state updated to one of:
     - `EXPANSION_AVAILABLE` (new eligible names found)
     - `AWAITING_NEW_ELIGIBLE_CANDIDATES` (band exhausted)
     - `INCOMPLETE_SCAN` (re-fetch with more pages)

## If Gate NOT Open (Clock Skew)
- Do NOT override gate
- Work on offline artifacts only (tests, diagnostics, mutation, cost-drag)
- Reschedule wakeup for `universe/last_scan.json["next_eligible_refresh_at"]`

## Constraints
- Historical research only; no orders/live/paper trading
- Free public data/no-cost tooling only
- Do not re-fetch fixtures for gridded symbols
- Do not change EMA signal/fill/cost assumptions
- Do not promote candidates without full §3.4 gates
- Do not commit unless explicitly requested

## Files to Reference
- `universe/last_scan.json` — authoritative gate state
- `scripts/refresh_universe.py` — entry point for gated cycle
- `scripts/refresh_gate.py` — 24h bound logic
- `PROMPT.md §2.1` — expansion/refresh policy
