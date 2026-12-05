# Initial Task for Next Agent

## Objective
Run a full universe refresh cycle **once the 24-hour gate opens**. Do not make any provider (CoinGecko/KuCoin) call before the bound elapses.

## Current State — VERIFIED 2026-12-05T13:46:19Z

- **Gate status**: **NOT OPEN**. `scripts/refresh_gate.py:gate_status` → `eligible=false`, bound `2026-12-05T16:45:18.137016+00:00` has **not** elapsed (~2h58m remaining). Cross-checked vs independent UTC (`date -u` = Sat Dec 5 13:46:50 UTC 2026).
- **Wakeup scheduled**: `wku_2467a3410001pR9vbKks36xKDf` for gate-open time `2026-12-05T16:45:18.137016+00:00`. When it fires, the gate should be open and this task begins.
- **Scan state** (`universe/last_scan.json`): `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261204_164518` (10/10 pages, 1000 entries, `coverage_reaches_below_floor=true`), floor `AGLD/USDT` $11,195,372, `eligible_unseen_below_floor_count=0`, `batch_selected=[]`, `next_eligible_refresh_at=2026-12-05T16:45:18.137016+00:00`.
- **Universe**: 286 symbols (`universe/mcap_rank.json`, descending mcap).
- **Grid**: `results/20261019_135940_grid` — `completed_cells=18876`, `n_symbols=286` (18876 == 286×66), `all_symbols_processed=true`, `next_cell=null`, `stopped=false`, 0 blocked.
- **Offline verification**: full test suite **263 passed** (pytest 9.2.0). Fixture validation `results/20261204_fixture_validation/` → 288/288 valid, 0 invalid. Grid repro audit `results/20261204_grid_repro_audit/` → 200/200 cells reproduce exactly, 0 stale. Signal equivalence `results/20261205_signal_equivalence/` → vectorized vs reference identical on 288 fixtures / 1,460 cells / 299,124 signals, 0 mismatches.
- **Environment** (restored this session via `pip install --user`; temp home may be wiped between sessions — re-verify at start): pandas 3.1.2, numpy 2.5.5, pytest 9.2.0, requests 2.31.0, python 3.12.3.
- **Git tree**: clean except the untracked `results/20261204_grid_repro_audit/`, `results/20261204_fixture_validation/`, and `results/20261205_signal_equivalence/`.
- **Preserved**: `results/FINAL_DECISION.md` (rejection) untouched; EMA signal / fill / cost assumptions unchanged; negative & blocked results preserved.

## Required Actions (when the gate opens / wakeup fires)

1. **Verify the gate is open** (offline):
   ```bash
   PYTHONPATH=. python3 -c "
   from scripts.refresh_gate import gate_status
   import json
   state = json.load(open('universe/last_scan.json'))
   print(gate_status(state))
   ```
   Expect `"eligible": true` and reason that the 24 h bound has elapsed.

2. **Re-verify the toolchain** (temp home may have been wiped):
   ```bash
   PYTHONPATH=. python3 -c "import pandas, numpy, pytest, requests; print('ok')"
   ```

3. **Run the full refresh cycle**:
   ```bash
   PYTHONPATH=. python3 scripts/refresh_universe.py all --pages 20 --batch-size 10
   ```
   Phases in order: `fetch` (one CoinGecko ranking pass) → `fixtures` (new symbols only) → `grid` (66 EMA pairs per new symbol, descending mcap) → `state` (verify + rewrite `last_scan.json`) → `log` (append expansion).

4. **Verify acceptance**:
   - `completed_cells == universe_n * 66` in the final `progress.json`.
   - `universe/last_scan.json` state is one of:
     - `EXPANSION_AVAILABLE` (new eligible names appended)
     - `AWAITING_NEW_ELIGIBLE_CANDIDATES` (band exhausted; next refresh +24 h)
     - `INCOMPLETE_SCAN` (did not reach below floor — re-fetch with more pages)

## If the Gate is NOT Yet Open (clock skew / early activation)

- **Do NOT override the gate** and do **not** call any provider.
- Work on **offline artifacts only**. Do not invent filler work or append identical gate-check rows in a loop (AGENTS.md rule 7): pick **one** bounded, source-independent task and record its auditable output.
- Reschedule a wakeup for `universe/last_scan.json["next_eligible_refresh_at"]`.

## Constraints

- Historical research only; no orders / live / paper trading.
- Free public data / no-cost tooling only.
- Do not re-fetch fixtures for gridded symbols; do not rerun stored grid cells.
- Do not change EMA signal / fill / cost / stop-target assumptions.
- Do not promote candidates without the full §3.4 gates.
- Keep confirmatory runs separate from exploratory pilots; never call a current rank snapshot point-in-time truth.
- Do not commit unless explicitly requested.

## Files to Reference

- `universe/last_scan.json` — authoritative gate state, floor, next refresh.
- `scripts/refresh_universe.py` — entry point for the gated cycle.
- `scripts/refresh_gate.py` — 24 h bound logic.
- `scripts/verify_grid_repro.py` — reproducibility audit.
- `scripts/validate_fixtures.py` — fixture data-integrity sweep.
- `TASK_FOR_NEXT_AGENT.md` — durable handoff / running log.
- `PROMPT.md §2.1` — expansion / refresh policy; `AGENTS.md` — gate policy.

## Measurable Next Task for the Agent After This One

- If `EXPANSION_AVAILABLE`: run fixtures → grid → state → log for the new batch.
- If `AWAITING_NEW_ELIGIBLE_CANDIDATES`: record the empty pass, next refresh bound, and stop cleanly.
- If `INCOMPLETE_SCAN`: fetch more pages (e.g., `--pages 30`) and re-run `fetch` phase.
