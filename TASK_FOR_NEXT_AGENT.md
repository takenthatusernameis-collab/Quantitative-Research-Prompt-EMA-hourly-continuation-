# Task for Next Agent — EMA hourly continuation universe-refresh gate

## Prior task — COMPLETE (2026-12-04T07:56:59Z)

**Handoff received:** 2026-12-04T07:38:29Z. State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261203_122144` (20/20 pages, 2000 entries, lowest rank 2000 / $2,303,872), floor `ESE/USDT` $2,329,117, `eligible_unseen_below_floor_count=0`, universe 286. Env: python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable; apply cycle requires pandas. Git tree clean.

**Done this session:**
1. Installed `pandas 3.1.2` + `numpy 2.5.5` + `pytest 9.2.0` (`pip install --user`; requests 2.31.0 already present; python 3.12.3).
2. Gate verified closed: bound `2026-12-04T12:21:44.212958+00:00` not elapsed.
3. Completed offline diagnostics:
   - Full test suite: **263 passed** (all unit tests for backtest, signals, grid, mutation, robustness, refresh, etc.)
   - Grid verified complete: `results/20261019_135940_grid` — `completed_cells=18876`, `n_symbols=286`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked; `completed_cells == universe_n * 66` → `18876 == 286 * 66` (True).
   - Mutation evaluations reviewed: both `C_min_risk_atr` and `C_stricter_trend` are `NOT_PROMOTED` with full decision audit trail preserved in `results/mutations.json`.
   - Cost-drag, reproducibility, robustness, and refresh-audit tests all pass.
4. Scheduled wakeup for gate open: `wku_23ffe1a98001dmr3h6STpQjPcl` due `2026-12-04T12:21:44.212Z`.
5. **Offline gate check at 2026-12-04T07:56:59Z**: recomputed eligibility via `scripts/refresh_gate.py:gate_status` (eligible=false, bound not elapsed; `now`=2026-12-04T07:56:59.697852+00:00) and cross-checked vs independent UTC (`date -u`=Fri Dec 4 07:56:59 UTC 2026). State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261203_122144`, floor `ESE/USDT` $2,329,117, `eligible_unseen_below_floor_count=0`, batch none pending. Offline verify: `universe/mcap_rank.json` n_symbols=286 (first BTC/USDT, last ESE/USDT, updated_at 2026-12-03T12:21:44Z); grid `results/20261019_135940_grid/progress.json` `completed_cells=18876`, `n_symbols=286` (18876==286×66), `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; `data/fixtures` 289 CSV incl. `SUKU_USDT.csv`+`ESE_USDT.csv`; `results/FINAL_DECISION.md` preserved; git tree clean. Env: pandas 3.1.2 / numpy 2.5.5 / requests 2.31.0 importable, python 3.12.3. No provider calls, no apply, no fixtures/candles, no grid rerun, no orders, no wakeups (`cron_list` empty). Log appended to `NEXT_AGENT_TASK.md`.

**Acceptance met:** All offline checks pass; gate compliance verified; wakeup scheduled.

## Post-completion state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — the apply cycle is complete; the band below the floor is exhausted for this pass (0 eligible unseen below floor).
- **Snapshot applied:** `mcap_snapshot_20261203_122144` (20/20 pages, 2000 entries, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `ESE/USDT` $2,329,117 (lowest included mcap after the batch).
- **Eligible unseen below floor:** 0 (`batch_selected` consumed: SUKU/USDT, ESE/USDT).
- **Universe:** 286 symbols (`universe/mcap_rank.json`, last two `SUKU/USDT`, `ESE/USDT`).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18876`, `n_symbols=286`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked; `data/fixtures` now 289 CSV incl. `SUKU_USDT.csv`, `ESE_USDT.csv`.
- **Next eligible refresh:** `2026-12-04T12:21:44.212958+00:00` (24 h bound from the applied pass; gate closed until then).
- **Wakeup scheduled:** `wku_23ffe1a98001dmr3h6STpQjPcl` due `2026-12-04T12:21:44.212Z` (in ~4h 24m from this check at 2026-12-04T07:56:59Z).
- **Environment:** pandas 3.1.2 / numpy 2.5.5 / pytest 9.2.0 / requests 2.31.0, python 3.12.3 (pip --user, under `/home/runner/work/_temp/kilo-home/.local`). Re-verify imports at the start of the next session; temp home may be wiped.
- **Git tree:** clean (all changes committed).
- **Preserved:** `results/FINAL_DECISION.md` untouched; EMA signal / fill / cost assumptions unchanged; negative and blocked results preserved; no provider calls during this session; no orders.

**Constraints going forward:** historical research only; no orders/live/paper trading; free public data/no-cost tooling; do not rerun existing grid cells or re-fetch grid-used fixtures; do not change EMA signal/fill/cost assumptions; never describe fixtures as market evidence; keep confirmatory separate from exploratory; follow AGENTS.md adaptive gate policy — one ranking pass per 24 h, offline checks only inside the bound.

---

## Task for the Next Agent (when wakeup fires)

### Current wall-clock state (at wakeup)
- **Now (UTC):** ~2026-12-04T12:21:44Z (verify with `date -u`)
- **Gate opens at:** 2026-12-04T12:21:44.212958+00:00
- **Gate should now be OPEN** — the 24 h bound has elapsed.
- **This handoff recorded offline check at:** 2026-12-04T07:56:59Z (gate CLOSED, ~4h 24m remaining)

### Action required
**Run a full universe refresh cycle now that the gate is open.**

The 24-hour bound (PROMPT.md §2.1.5) is enforced by `scripts/refresh_gate.py` and recorded in `universe/last_scan.json`. The gate should now be **open** — provider calls are permitted.

### Steps when the gate opens

1. **Verify the gate is open** (offline):
   ```bash
   PYTHONPATH=. python3 -c "
   from scripts.refresh_gate import gate_status
   import json
   state = json.load(open('universe/last_scan.json'))
   print(gate_status(state))
   "
   ```
   Should show `"eligible": true` and `"reason": "the 24 h refresh bound ... has elapsed"`.

2. **Run the full refresh cycle** (`refresh_universe.py all`):
   ```bash
   PYTHONPATH=. python3 scripts/refresh_universe.py all --pages 20 --batch-size 10
   ```
   This executes the five phases in order:
   - `fetch`: One CoinGecko ranking pass (20 pages = 2000 entries). Freezes `universe/mcap_snapshot_<TS>.json`, appends selected batch to `universe/mcap_rank.json`, writes scan record.
   - `fixtures`: Hourly KuCoin fixtures for NEW symbols only (never re-fetches gridded symbols).
   - `grid`: Expands the grid with new symbols via `scripts/run_grid.py --resume` (66 EMA pairs each, descending mcap order).
   - `state`: Verifies the grid and rewrites `universe/last_scan.json`.
   - `log`: Appends the expansion to `universe/mcap_expansion_log.md`.

3. **Acceptance criterion**:
   - `completed_cells == universe_n * 66` in the final `progress.json`.
   - `universe/last_scan.json` state updated to one of:
     - `EXPANSION_AVAILABLE` (new eligible names found and appended)
     - `AWAITING_NEW_ELIGIBLE_CANDIDATES` (band exhausted, next refresh in 24 h)
     - `INCOMPLETE_SCAN` (pass did not reach below floor or probes failed — must re-fetch with more pages)

### If the gate is NOT yet open when wakeup fires (clock skew)
- **Do not override the gate** without a documented reason (per PROMPT.md §2.1.5 and AGENTS.md policy).
- Work on **offline artifacts only**: existing grid diagnostics, mutation evaluation, cost-drag analysis, reproducibility checks, test suite.
- Reschedule wakeup for the correct bound time from `universe/last_scan.json["next_eligible_refresh_at"]`.

### Key files to inspect before acting
- `universe/last_scan.json` — authoritative gate state, floor, eligible count, next refresh time.
- `universe/mcap_rank.json` — current working universe (286 symbols, descending mcap).
- `scripts/refresh_universe.py` — the single entry point for the gated cycle.
- `scripts/refresh_gate.py` — the 24 h bound logic (shared with `fetch_mcap_snapshot.py`).
- `PROMPT.md §2.1` — the expansion and refresh policy.

### What NOT to do
- Do not query CoinGecko/KuCoin before the bound elapses.
- Do not re-fetch fixtures for symbols that already have grid cells (would invalidate stored results).
- Do not change EMA periods, fill rule, cost model, or stop/target logic.
- Do not promote any candidate without the full §3.4 gates (net OOS PF > 1, Sharpe > 0, ≥30 OOS trades, 2× cost stress).
- Do not commit unless explicitly requested (the user will decide).

### Measurable next task for the agent after this one
- If `EXPANSION_AVAILABLE`: run fixtures → grid → state → log for the new batch.
- If `AWAITING_NEW_ELIGIBLE_CANDIDATES`: record the empty pass, next refresh bound, and stop cleanly.
- If `INCOMPLETE_SCAN`: fetch more pages (e.g., `--pages 30`) and re-run `fetch` phase.

---

**This handoff is the single source of truth for the next session.** All prior evidence (RESEARCH_CONCLUSION.md, MAINTENANCE_EXECUTION_BRIEF_20261021.md) is preserved but superseded by the state recorded above.