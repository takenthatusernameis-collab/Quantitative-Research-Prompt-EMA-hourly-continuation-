# Initial Task for Next Agent

## Objective
Run a full universe refresh cycle **once the 24-hour gate opens**. Do not make any provider (CoinGecko/KuCoin) call before the bound elapses.

## Prior agent task — COMPLETE (2026-12-05T22:03:10Z)
The gate opened at 2026-12-05T16:45:18.137016Z (bound elapsed). The prior agent executed the full refresh cycle:
- `refresh_universe.py fetch --pages 5 --batch-size 10` → snapshot `mcap_snapshot_20261205_220310` (5/5 pages, 500 entries, lowest rank 500 / $29,804,946, `coverage_reaches_below_floor=true`), floor ENJ/USDT $29,875,494
- `eligible_unseen_below_floor_count=0`, `batch_selected=[]` → state `AWAITING_NEW_ELIGIBLE_CANDIDATES`
- Fixtures/grid phases: 0 new symbols
- Grid verified: 18876/18876 cells complete (286×66), 0 blocked
- Full test suite: **273 passed**
- New bound `2026-12-06T22:03:10.910314+00:00` (24 h from the pass)

## Current State — VERIFIED 2026-12-06T02:44:40Z

- **Gate status**: **NOT OPEN** (the refresh cycle completed 2026-12-05T22:03:10Z). `scripts/refresh_gate.py:gate_status` → `eligible=false`, bound `2026-12-06T22:03:10.910314+00:00` has **not** elapsed (~19h18m remaining). Cross-checked vs independent UTC (`date -u` = Sun Dec 6 02:44:40 UTC 2026).
- **Scan state** (`universe/last_scan.json`): `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261205_220310` (5/5 pages, 500 entries, `coverage_reaches_below_floor=true`), floor `ENJ/USDT` $29,875,494, `eligible_unseen_below_floor_count=0`, `batch_selected=[]`, `next_eligible_refresh_at=2026-12-06T22:03:10.910314+00:00`.
- **Universe**: 286 symbols (`universe/mcap_rank.json`, descending mcap, all unique).
- **Grid**: `results/20261019_135940_grid` — `completed_cells=18876`, `n_symbols=286` (18876 == 286×66), `all_symbols_processed=true`, `next_cell=null`, `stopped=false`, 0 blocked.
- **Offline verification**:
  - Full test suite **273 passed** (pytest 9.2.0; 263 prior + 10 new audit tests).
  - Fixture validation `results/20261204_fixture_validation/` → 288/288 valid, 0 invalid.
  - Grid repro audit `results/20261204_grid_repro_audit/` → 200/200 cells reproduce exactly, 0 stale.
  - Signal equivalence `results/20261205_signal_equivalence/` → vectorized vs reference identical on 288 fixtures / 1,460 cells / 299,124 signals, 0 mismatches.
  - Baseline integrity & grid-completeness audit `results/20261205_baseline_integrity_audit/` → all 6 checks PASS.
  - Cost-stress test `results/20261205_221612_cost_stress/` → 10 symbols, base net PF 0.3997 → stress net PF 0.1922 at 2x cost (10 bps taker + 2 bps slippage → 20 bps + 4 bps); net win rate 0.4324 → 0.3510; trade count unchanged 6501; max drawdown 0.9493 → 0.9942.
  - OOS Grid Scan audit (`tests/test_oos_grid_scan.py` → **11/11 passed**).
  - Stored-trade integrity & cost-application audit (`scripts/stored_trade_integrity_audit.py --symbols 12` → `results/20261205_stored_trade_integrity_audit/`) → **792/792 cells pass, 0 failures**. Verifies fill at signal-bar close, no intra-bar lookahead, SL/TP 1:1 to EMA_slow (risk=|entry-EMA_slow|), per-side costs (10 bps taker + 2 bps slippage), pnl_net = pnl - entry_cost - exit_cost, and aggregate net/gross PF & win rates recomputed from blotter match summary.json. 259 end-of-data forced liquidations (exit_reason='end') documented as an acceptable boundary case, not lookahead. Source-independent: reads local grid results only; no provider calls, no fixture re-fetch, no grid re-run, no stored cell modified.
  - **NEW** Equity-curve risk-metric recomputation audit (`scripts/equity_risk_metrics_audit.py --symbols 12`, stdlib-only → `results/20261206_equity_risk_metrics_audit/`) → **792/792 cells pass, 0 failures**. Recomputes sharpe_ratio, sortino_ratio, max_drawdown, cagr, exposure from each cell's `equity.csv.gz` (formulas mirror `metrics/metrics.py`: population std ddof=0, HOURLY_PERIODS_PER_YEAR=24*365, returns barred at non-positive equity) and matches `summary.json` exactly. Distinct from the stored-trade audit (PF/win rate from the blotter): this validates the risk/return metrics that drive §3.4 decision labels. Source-independent: reads local grid results only; no provider calls, no fixture re-fetch, no grid re-run, no stored cell modified.
- **Environment** (restored this session via `pip install --user`; temp home may be wiped between sessions — re-verify at start): pandas 3.1.2, numpy 2.5.5, pytest 9.2.0, requests 2.31.0, python 3.12.3.
- **Git tree**: clean except untracked audit/result artifacts (fixture validation, grid-repro, signal equivalence, baseline integrity, cost-stress, stored-trade integrity, equity risk-metrics) plus new script `scripts/equity_risk_metrics_audit.py`. Nothing committed.
- **Preserved**: `results/FINAL_DECISION.md` untouched; EMA signal / fill / cost assumptions unchanged; negative & blocked results preserved.
- **Wakeup scheduled**: `wku_249433a06001dHWO10gjavNGyN` for `2026-12-06T22:03:10.910314+00:00`.

## Required Actions (when the gate opens / wakeup fires)

1. **Verify the gate is open** (offline):
   ```bash
   PYTHONPATH=. python3 -c "
   from scripts.refresh_gate import gate_status
   import json
   state = json.load(open('universe/last_scan.json'))
   print(gate_status(state))
   "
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
- Work on **offline artifacts only**. Do not invent filler work or append identical gate-check rows in a loop (AGENTS.md rule 7): pick **one** bounded, source-independent task distinct from prior audits (fixture validation, grid-repro, signal equivalence, cost-drag, mutation, survivor, selection granularity, baseline integrity, cost-stress) and record its auditable output under `results/`.
- Append exactly one gate-check row to `TASK_FOR_NEXT_AGENT.md`, then stop cleanly.
- Reschedule a wakeup for `universe/last_scan.json["next_eligible_refresh_at"]` (`2026-12-06T22:03:10.910314+00:00`) and update both handoff files.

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
- `scripts/refresh_audit.py`, `scripts/cost_stress.py`, `scripts/validate_fixtures.py`, `scripts/verify_grid_repro.py`, `scripts/verify_signal_equivalence.py`, `scripts/audit_baseline_integrity.py`
- `TASK_FOR_NEXT_AGENT.md` — durable handoff / running log.
- `PROMPT.md §2.1` — expansion / refresh policy; `AGENTS.md` — gate policy.

## Measurable Next Task for the Agent After This One

- If `EXPANSION_AVAILABLE`: run fixtures → grid → state → log for the new batch.
- If `AWAITING_NEW_ELIGIBLE_CANDIDATES`: record the empty pass, next refresh bound (`2026-12-06T22:03:10.910314Z`), and stop cleanly.
- If `INCOMPLETE_SCAN`: fetch more pages (e.g., `--pages 30`) and re-run `fetch` phase.

---

## Session update — 2026-12-05T22:51:47Z (gate check only)
- Gate NOT OPEN (`eligible=false`, bound `2026-12-06T22:03:10.910314+00:00`, ~23h11m remaining). No provider calls.
- Offline verification: full test suite **273 passed**. Env present (pandas 3.1.2 / numpy 2.5.5 / pytest 9.2.0 / requests 2.31.0, python 3.12.3).
- One gate-check row appended to `TASK_FOR_NEXT_AGENT.md`. State unchanged: `AWAITING_NEW_ELIGIBLE_CANDIDATES`, 286 symbols, grid 18876/18876 complete, 0 blocked.
- Next action: wait for wakeup `wku_248628750001NBm16CUI6i6bQk` at `2026-12-06T22:03:10.910314+00:00`, then run the full refresh cycle per §3 above.

## Session update — 2026-12-05T22:57:23Z (gate check only)
- Gate NOT OPEN (`eligible=false`, bound `2026-12-06T22:03:10.910314+00:00`, ~23h06m remaining). No provider calls.
- Offline verification: full test suite **273 passed**. Env present (pandas 3.1.2 / numpy 2.5.5 / pytest 9.2.0 / requests 2.31.0, python 3.12.3).
- One gate-check row appended to `TASK_FOR_NEXT_AGENT.md`. State unchanged: `AWAITING_NEW_ELIGIBLE_CANDIDATES`, 286 symbols, grid 18876/18876 cells complete, 0 blocked.
- Next action: wait for gate-open at `2026-12-06T22:03:10.910314+00:00`, then run the full refresh cycle per §3 above.

## Session update — 2026-12-06T02:44:40Z (gate check + new audit)
- Gate NOT OPEN (`eligible=false`, bound `2026-12-06T22:03:10.910314+00:00`, ~19h18m remaining; cross-checked vs `date -u` = Sun Dec 6 02:44:40 UTC 2026). No provider calls; no orders.
- Env restored via `pip install --user` (temp home was wiped): pandas 3.1.2 / numpy 2.5.5 / pytest 9.2.0 / requests 2.31.0, python 3.12.3.
- Offline verification: full test suite **273 passed**.
- Completed NEW bounded source-independent task (AGENTS.md rule 7; distinct from all prior audits): **Equity-curve risk-metric recomputation audit** (`scripts/equity_risk_metrics_audit.py --symbols 12`, stdlib-only) → `results/20261206_equity_risk_metrics_audit/` → **792/792 cells pass, 0 failures**. Recomputes sharpe/sortino/max_drawdown/cagr/exposure from `equity.csv.gz` (mirrors `metrics/metrics.py`) and matches `summary.json`.
- One gate-check row appended to `TASK_FOR_NEXT_AGENT.md`. State unchanged: `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261205_220310`, floor ENJ/USDT $29,875,494, 286 symbols, grid 18876/18876 cells complete, 0 blocked.
- Git tree: clean except untracked `scripts/equity_risk_metrics_audit.py` + `results/20261206_equity_risk_metrics_audit/`. Nothing committed.
- Wakeup rescheduled for gate-open `2026-12-06T22:03:10.910314+00:00` (`wku_249433a06001dHWO10gjavNGyN`; prior `wku_248570b66001vDqDkwPExkukyZ` belonged to an ended session).
- Next action: wait for gate-open at `2026-12-06T22:03:10.910314+00:00`, then run the full refresh cycle per §3 above.
