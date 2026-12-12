Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-12T13:52Z`).

**Current state (as of 2026-12-12T13:52:29Z):**
- Gate `next_eligible_refresh_at` = `2026-12-12T16:58:23.951388+00:00`. NOT ELIGIBLE until then (~3h08m remaining at 13:50:17Z verification). Verified via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=...)` (PYTHONPATH=.) at `2026-12-12T13:50:17.194379+00:00`: eligible=false, bound=`2026-12-12T16:58:23.951388+00:00`, reason="the 24 h refresh bound 2026-12-12T16:58:23.951388+00:00 has not elapsed yet". State unchanged: snapshot_id=`mcap_snapshot_20261211_165823`, scanned_at=`2026-12-11T16:58:23.951388+00:00`, recorded_at=`2026-12-11T17:57:05.723677+00:00`, universe_n=365, expansion_floor=`P2P/USDT` $1,191,827, eligible_unseen_below_floor_count=0, batch_selected=[].
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261211_165823`, snapshot_path `universe/mcap_snapshot_20261211_165823.json`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1168040, coverage_reaches_below_floor=true.
- Snapshot re-verified offline this pass: `scripts.fetch_mcap_snapshot.included_market_caps(snapshot, symbols, Path('data/fixtures'))`/`expansion_floor`/`select_expansion_candidates(snapshot, symbols, floor_mcap)` reproduce floor `(1191827, 'P2P/USDT')`, SHR/USDT and NS/USDT unmatched (None), eligible_unseen=[] (0).
- Universe_n=365 (`universe/mcap_rank.json` unchanged, applied snapshot `mcap_snapshot_20261209_092908`, updated 2026-12-09T09:34:24Z), expansion floor `P2P/USDT` $1,191,827, eligible_unseen_below_floor_count=0.
- Baseline grid `results/20261022_134500_grid` complete (24222 completed cells in progress.json, 365-symbol universe; n_symbols=368 in invocation list includes duplicates, all_symbols_processed=true, stopped=false, next_cell=null). No resume needed.
- Fixtures: 372 files in `data/fixtures/` incl. `fetch_manifest.json` = 371 CSVs on disk (verified this pass).
- Tests: 273 passed in 81.84s (verified this pass, ended 2026-12-12T13:51:49Z).
- Correction (carried, not re-scanned this pass): 52/24,222 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55, 7 trades; 42 with ≥30 trades and stored Sharpe > 0) — full-sample only, none credible without OOS + 2×cost candidate_check; do not promote; grid-dir aggregates stale (275/18,150).
- Offline gate check recorded: row `2026-12-12T13:52Z` appended to `NEXT_AGENT_TASK.md` (gate not eligible; no provider calls, no `--apply`).

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-12T16:58:23.951388+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff if needed, and await the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. timeout 900 python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`), recompute the floor offline, inspect the below-floor band, update `universe/last_scan.json`, then review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions; no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Wakeup:** scheduled `wku_26a84dec5001Iz4ZC9FzEpaMTC` due `2026-12-12T17:03:23Z` (~5 min after bound `2026-12-12T16:58:23.951388Z`). This supersedes prior-session `wku_26a74c464001aBMHGCw4ZyC5vC` (not visible in the 13:43Z session, which listed no pending wakeups at start). If rescheduling, keep that time.
