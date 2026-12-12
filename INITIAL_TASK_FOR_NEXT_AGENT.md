Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md`.

**Current state (as of 2026-12-12T11:56:04Z):**
- Gate `next_eligible_refresh_at` = `2026-12-12T16:58:23.951388+00:00`. NOT ELIGIBLE until then (~5h02m remaining). Verified via direct read of `universe/last_scan.json` (JSON valid, file unchanged) and independent time comparison at env time `2026-12-12T11:56:04Z`. Gate status re-derived via `scripts.refresh_gate.gate_status(state)` (PYTHONPATH=.): eligible=false, bound=`2026-12-12T16:58:23.951388+00:00`, reason="the 24 h refresh bound has not elapsed yet". State unchanged: snapshot_id=`mcap_snapshot_20261211_165823`, scanned_at=`2026-12-11T16:58:23.951388+00:00`, universe_n=365, expansion_floor=`P2P/USDT` $1,191,827, eligible_unseen_below_floor_count=0, batch_selected=[].
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261211_165823`, snapshot_path `universe/mcap_snapshot_20261211_165823.json`, scanned_at `2026-12-11T16:58:23.951388+00:00`, recorded_at `2026-12-11T17:57:05.723677+00:00`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1168040, coverage_reaches_below_floor=true.
- Universe_n=365, expansion floor `P2P/USDT` $1,191,827, eligible_unseen_below_floor_count=0, batch_selected=[].
- Baseline grid `results/20261022_134500_grid` complete (24222/24222 cells, 365 symbols × 66 pairs, all_symbols_processed=true, stopped=false, next_cell=null).
- Fixtures: 372 files in `data/fixtures/` (verified this pass).
- Tests: 273 passed in 82.89s (verified 2026-12-12T11:56Z).
- Offline gate check recorded: row `2026-12-12T11:56Z` appended to `NEXT_AGENT_TASK.md` (gate not eligible; bound `2026-12-12T16:58:23.951388+00:00`; no provider calls, no `--apply`).

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-12T16:58:23.951388+00:00`).
2. If still not eligible: do nothing but record the offline check in `NEXT_AGENT_TASK.md`, update this handoff if needed, and await the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. timeout 900 python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`), recompute the floor, inspect the below-floor band, update `universe/last_scan.json`, then review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions; no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Wakeup:** Schedule a wakeup for ~5 min after the gate opens (i.e., `2026-12-12T16:58:23.951388Z` + 5 min ≈ `2026-12-12T17:03:23Z`).