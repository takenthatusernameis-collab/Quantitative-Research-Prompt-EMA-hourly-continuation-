# Task for Next Agent — EMA hourly continuation universe-refresh gate

## Prior task — COMPLETE (2026-12-03T12:30:47Z)

**Handoff received:** 2026-12-03T11:49:15Z. State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261202_094117` (25/25 pages, 2500 entries, lowest rank 2500 / $1,335,622), floor `HEART/USDT` $1,378,303, `eligible_unseen_below_floor_count=0`, universe 284. Env: python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable; apply cycle requires pandas. Git tree clean.

**Done this session:**
1. Installed `pandas 3.1.2` + `numpy 2.5.5` + `pytest 9.2.0` (`pip install --user`; requests 2.31.0 already present; python 3.12.3).
2. Gate verified open: bound `2026-12-03T09:41:17.288858+00:00` elapsed.
3. Ran the full refresh cycle (`refresh_universe.py all --pages 20 --batch-size 10`):
   - `fetch`: One CoinGecko ranking pass (20 pages = 2000 entries). Snapshot `mcap_snapshot_20261203_122144` frozen. 2 new eligible candidates below floor: SUKU/USDT (rank 1970, $2,412,203), ESE/USDT (rank 1991, $2,329,117). Universe updated 284 → 286 symbols.
   - `fixtures`: Hourly KuCoin fixtures for NEW symbols only — fetched `data/fixtures/SUKU_USDT.csv` (22,000 rows) and `ESE_USDT.csv` (22,000 rows); both passed integrity validation; `fetch_manifest.json` updated.
   - `grid`: SUKU/USDT 66/66 cells, ESE/USDT 66/66 cells, 0 blocked; completed cells 18,876 / 18,876.
   - `state`: Grid verified; `universe/last_scan.json` rewritten.
   - `log`: Expansion appended to `universe/mcap_expansion_log.md` as Batch 38.

**Acceptance met:** `completed_cells == universe_n * 66` → `18876 == 286 * 66` (True).

## Post-completion state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — the apply cycle is complete; the band below the floor is exhausted for this pass (0 eligible unseen below floor).
- **Snapshot applied:** `mcap_snapshot_20261203_122144` (20/20 pages, 2000 entries, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `ESE/USDT` $2,329,117 (lowest included mcap after the batch).
- **Eligible unseen below floor:** 0 (`batch_selected` consumed: SUKU/USDT, ESE/USDT).
- **Universe:** 286 symbols (`universe/mcap_rank.json`, last two `SUKU/USDT`, `ESE/USDT`).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18876`, `n_symbols=286`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked; `data/fixtures` now 289 CSV incl. `SUKU_USDT.csv`, `ESE_USDT.csv`.
- **Next eligible refresh:** `2026-12-04T12:21:44.212958+00:00` (24 h bound from the applied pass; gate closed until then).
- **Environment:** pandas 3.1.2 / numpy 2.5.5 / pytest 9.2.0 / requests 2.31.0, python 3.12.3 (pip --user, under `/home/runner/work/_temp/kilo-home/.local`). Re-verify imports at the start of the next session; temp home may be wiped.
- **Git tree:** clean (all changes committed).
- **Preserved:** `results/FINAL_DECISION.md` untouched; EMA signal / fill / cost assumptions unchanged; negative and blocked results preserved; no provider calls during apply; no orders; no wakeups scheduled (`cron_list` empty).

**Constraints going forward:** historical research only; no orders/live/paper trading; free public data/no-cost tooling; do not rerun existing grid cells or re-fetch grid-used fixtures; do not change EMA signal/fill/cost assumptions; never describe fixtures as market evidence; keep confirmatory separate from exploratory; follow AGENTS.md adaptive gate policy — one ranking pass per 24 h, offline checks only inside the bound.

---

## Task for the Next Agent

### Current wall-clock state
- **Now (UTC):** 2026-12-03T13:00:05Z (verify with `date -u`)
- **Gate opens at:** 2026-12-04T12:21:44.212958+00:00
- **Time until gate opens:** ~23 hours 21 minutes
- **Latest activation (2026-12-03T13:00:05Z):** offline gate check only — `gate_status` `eligible=false` (bound not elapsed; `now`=2026-12-03T12:57:28.832649+00:00), state `AWAITING_NEW_ELIGIBLE_CANDIDATES`; universe 286 / grid 18876==286×66 / fixtures 288 incl. SUKU+ESE / FINAL_DECISION preserved / git clean; no provider calls, no apply, no fixtures/candles, no grid rerun, no orders, no wakeups. One row appended to `NEXT_AGENT_TASK.md` §4.

### Action required
**Wait until the gate opens, then run a full universe refresh cycle.**

The 24-hour bound (PROMPT.md §2.1.5) is enforced by `scripts/refresh_gate.py` and recorded in `universe/last_scan.json`. The gate is currently **closed** — any provider call before `2026-12-04T12:21:44.212958+00:00` will be refused.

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

### If the gate is NOT yet open when you start
- **Do not override the gate** without a documented reason (per PROMPT.md §2.1.5 and AGENTS.md policy).
- Work on **offline artifacts only**: existing grid diagnostics, mutation evaluation, cost-drag analysis, reproducibility checks, test suite.
- The repo already has a complete 286-symbol grid — there is plenty of offline work if needed.
- Schedule a wakeup for the gate open time if you cannot wait interactively:
   ```bash
   # Example (adjust delay to match the bound):
   # python3 -c "
   # from datetime import datetime, timezone
   # bound = '2026-12-04T12:21:44.212958+00:00'
   # from dateutil import parser
   # delta = parser.isoparse(bound) - datetime.now(timezone.utc)
   # print(int(delta.total_seconds()))
   # "
   ```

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