Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-16T07:48Z`).

**Current state (verified 2026-12-16T07:48Z; re-checked direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=2026-12-16T07:49:42.082018+00:00)`; re-checked again 2026-12-16T07:53:06.826897Z; re-checked again 2026-12-16T07:58:07.018121Z):**
- Gate `next_eligible_refresh_at` = `2026-12-16T16:07:53.209266+00:00`. NOT ELIGIBLE until then (~8h10m remaining at 07:57Z). Re-verified via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=2026-12-16T07:49:42.082018+00:00)` (PYTHONPATH=.): eligible=False, bound=`2026-12-16T16:07:53.209266+00:00`, reason="the 24 h refresh bound 2026-12-16T16:07:53.209266+00:00 has not elapsed yet"; re-verified again `scripts.refresh_gate.gate_status(state, now=2026-12-16T07:53:06.826897+00:00)` (PYTHONPATH=.): eligible=False, same bound, same reason. No provider calls, no --apply, no grid work.
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0, batch_selected=[] (per `universe/last_scan.json`, recorded 2026-12-15T16:07:53.708984Z).
- Latest scan `mcap_snapshot_20261215_160753`, snapshot_path `universe/mcap_snapshot_20261215_160753.json`, snapshot_source `CoinGecko public API /api/v3/coins/markets (vs_currency=usd, order=market_cap_desc)`, scanned_at `2026-12-15T16:07:53.209266+00:00`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1175066, coverage_reaches_below_floor=true (lowest $1,175,066 < floor $1,198,385), history_probe_failure_count=0.
- Floor: NUM/USDT $1,198,385. Eligible unseen below floor: 0.
- Universe_n=366 (`universe/mcap_rank.json` updated_at=2026-12-14T05:17:09.192131Z, snapshot_id=`mcap_snapshot_20261214_051432`). Last 5: TT/USDT, NUM/USDT, NS/USDT, CERE/USDT, CWEB/USDT.
- Baseline grid `results/20261022_134500_grid` complete: progress.json completed_cells=24222, next_cell=null, all_symbols_processed=true, stopped=false (n_symbols=368 invocation list includes duplicates; invocation_symbols=366). No resume needed unless universe expands. Do NOT rerun grids.
- PF re-verified this pass (2026-12-16T07:34Z, direct scan of 24,222 `results/*/P*/summary.json` on `net_profit_factor`/`trade_count`/`sharpe_ratio`): 52 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55, 7 trades; 42 with trade_count>=30 and sharpe_ratio>0) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. (Earlier "all PF < 1 (max ~1.04)" wording was wrong and already corrected in NEXT_AGENT_TASK.md.)
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` (re-verified this pass) — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed in 144.70s, 0 failed (`PYTHONPATH=. python3 -m pytest tests -q`, verified this pass 2026-12-16T07:34Z; re-verified 144.16s at 07:43Z; re-verified 144.33s at 07:57Z; no rerun needed at 07:57Z, nothing changed).
- Prior eligible pass (already done, do not repeat): bound 2026-12-15T05:14:32Z elapsed, one 25-page pass ran 2026-12-15T16:07:53Z producing `mcap_snapshot_20261215_160753.json` with eligible_unseen=0; no apply (nothing new to apply). Do NOT fetch again until the 2026-12-16 bound.
- Offline gate check recorded this pass: detailed row `2026-12-16T07:34Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, no grid work.
- Offline gate check re-verified this pass (2026-12-16T07:43Z): `PYTHONPATH=. scripts.refresh_gate.gate_status(state, now=2026-12-16T07:43:49.760312+00:00)` → eligible=False, bound=`2026-12-16T16:07:53.209266+00:00`, reason="the 24 h refresh bound 2026-12-16T16:07:53.209266+00:00 has not elapsed yet"; detailed row `2026-12-16T07:43Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, no grid work. Tests re-verified: 273 passed in 144.16s, 0 failed (2026-12-16T07:43Z).
- Offline gate check re-verified again this pass (2026-12-16T07:48Z): `PYTHONPATH=. scripts.refresh_gate.gate_status(state, now=2026-12-16T07:49:42.082018+00:00)` → eligible=False, bound=`2026-12-16T16:07:53.209266+00:00`, reason="the 24 h refresh bound 2026-12-16T16:07:53.209266+00:00 has not elapsed yet"; detailed row `2026-12-16T07:48Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, no grid work.
- Offline gate check re-verified again this pass (2026-12-16T07:57Z): `PYTHONPATH=. scripts.refresh_gate.gate_status(state, now=2026-12-16T07:58:07.018121+00:00)` → eligible=False, bound=`2026-12-16T16:07:53.209266+00:00`, reason="the 24 h refresh bound 2026-12-16T16:07:53.209266+00:00 has not elapsed yet"; detailed row `2026-12-16T07:57Z` appended to `NEXT_AGENT_TASK.md`; no provider calls, no apply, no grid work. Tests re-verified: 273 passed in 144.33s, 0 failed (2026-12-16T07:57Z).

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-16T16:07:53.209266+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff + `TASK_FOR_NEXT_AGENT.md` if needed, and await/reschedule the scheduler wakeup. No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Validation commands:**
```bash
PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
PYTHONPATH=. python3 -m pytest tests -q
```

**Wakeup:** scheduled `wku_27a82d93b001YmiXq5JMHkXnI7` due `2026-12-16T16:12:53Z` (~5 min after the bound `2026-12-16T16:07:53.209266+00:00`; supersedes prior-session `wku_27a7f1f0c001Q3Q82P39s3gMwZ`, not pending in the 2026-12-15T16:18Z session). If rescheduling in a new session, keep that time (or ~5 min after the then-current bound).