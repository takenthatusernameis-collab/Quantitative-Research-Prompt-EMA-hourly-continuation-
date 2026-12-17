Resume the EMA hourly continuation universe-refresh gate.

**Read first:** `README.md`, `AGENTS.md`, `NEXT_AGENT_TASK.md` (latest gate-check row at end, `2026-12-17T00:32Z`).

**Current state (verified 2026-12-17T00:32Z via direct read of `universe/last_scan.json` and `scripts.refresh_gate.gate_status(state, now=2026-12-17T00:32:25.390402+00:00)`):**
- Gate bound `next_eligible_refresh_at` = `2026-12-17T18:55:32.584114+00:00`. NOT ELIGIBLE until then (~18h23m at 00:32Z). No provider calls, no `--apply`, no grid work until the bound elapses.
- This pass (2026-12-17T00:32:25Z): offline gate re-check only; gate NOT ELIGIBLE until `2026-12-17T18:55:32.584114+00:00` (~18h23m remaining); no provider call, no `--apply`, no grid work; state unchanged (AWAITING_NEW_ELIGIBLE_CANDIDATES, eligible_unseen=0). Wakeup wku_2816c8fe9001xlzHZ5oskJ4h2B due 2026-12-17T19:00:32Z; on fire, re-verify the gate before any provider call. Stale .bak/.bak2/.bak3 handoff copies (2026-12-13 content) deleted.
- Prior agent task complete: ran exactly one 25-page dry-run fetch (no `--apply`) after bound 2026-12-16T16:07:53Z elapsed → snapshot `mcap_snapshot_20261216_185532` fetched 2026-12-16T18:55:32.584114Z; eligible_unseen=0; state stays AWAITING_NEW_ELIGIBLE_CANDIDATES; `universe/mcap_rank.json` unchanged (366 symbols).
- State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, eligible_unseen=0, batch_selected=[] (per `universe/last_scan.json`, recorded 2026-12-16T18:55:33.149527Z).
- Latest scan `mcap_snapshot_20261216_185532`, snapshot_path `universe/mcap_snapshot_20261216_185532.json`, scanned_at `2026-12-16T18:55:32.584114+00:00`.
- Coverage: pages_requested=25, pages_fetched=25, all_requested_pages_returned=true, entries_count=2500, lowest_rank_covered=2500, lowest_market_cap_usd=1148730, coverage_reaches_below_floor=true ($1,148,730 < floor $1,171,778).
- Floor: CWEB/USDT $1,171,778 (moved from NUM/USDT $1,198,385 on this pass — floor is re-read from the fresh snapshot).
- Eligible unseen below floor: 0. **No new eligible candidates; state stays AWAITING.**
- Universe n=366 (`universe/mcap_rank.json` updated_at=2026-12-14T05:17:09.192131Z, snapshot_id=`mcap_snapshot_20261214_051432`). Last 5: TT/USDT, NUM/USDT, NS/USDT, CERE/USDT, CWEB/USDT.
- Dry run only (no `--apply`): `universe/mcap_rank.json` unchanged (366 symbols). Do NOT apply — eligible_unseen=0.
- Baseline grid `results/20261022_134500_grid` complete: progress.json completed_cells=24222, next_cell=null, all_symbols_processed=true, stopped=false (n_symbols=368 invocation list includes duplicates; invocation_symbols=366). No resume needed unless universe expands. Do NOT rerun grids.
- PF re-verified (direct scan of 24,222 `results/*/P*/summary.json`): 52 stored cells have net PF > 1 (max 2.227366213741068, BABYDOGE/USDT P50_55) — full-sample only, none credible without OOS + 2x-cost candidate_check; do not promote. Negative results preserved.
- Fixtures: 371 CSVs in `data/fixtures/`; `fetch_manifest.json` present (367 entries). NS/USDT is the only universe symbol with no `data/fixtures/NS_USDT.csv` — check fixture coverage before any future `--apply` involving new symbols.
- Tests: 273 passed in 147.55s, 0 failed (`PYTHONPATH=. python3 -m pytest tests -q`, verified 2026-12-16T08:07Z); no code changed this pass, no rerun needed.

**What to do:**
1. Re-verify gate eligibility at start (NOT ELIGIBLE until `2026-12-17T18:55:32.584114+00:00`).
2. If still not eligible: record the offline check in `NEXT_AGENT_TASK.md`, update this handoff + `TASK_FOR_NEXT_AGENT.md`, and await/reschedule the scheduler wakeup (~5 min after the bound). No provider calls.
3. If eligible: run at most one 25-page snapshot pass (`PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10`, no `--apply`; allow ~17 min for the script's built-in pacing — do not let a short shell timeout kill it), recompute the floor offline, inspect the below-floor band, review any new candidate(s) for fixture/grid coverage before any `--apply`. Do NOT apply without coverage. Expand+resume grid only if eligible_unseen>0 AND coverage reaches below floor. Do not retry more than once per bound.
4. Never: rerun grids, fetch candles, change costs/fills, or blur confirmatory vs exploratory.

**Constraints:** historical research only; no orders/live/paper trading; preserve EMA signal/fill/cost assumptions (10 bps taker + 2 bps slippage per side); no fixtures as market evidence; separate exploratory from confirmatory; preserve negative/blocked results; follow AGENTS.md gate policy.

**Validation commands:**
```bash
PYTHONPATH=. python3 -c "import json; from scripts.refresh_gate import gate_status; s=json.load(open('universe/last_scan.json')); print(gate_status(s))"
python3 -c "import json; p=json.load(open('results/20261022_134500_grid/progress.json')); print(p['completed_cells'], p['next_cell'], p['all_symbols_processed'], p['stopped'])"
PYTHONPATH=. python3 -m pytest tests -q
```

**Wakeup:** scheduled this session as `wku_2816c8fe9001xlzHZ5oskJ4h2B` due `2026-12-17T19:00:32Z` (~5 min after the bound). The earlier `wku_28164e1c4001nloGqzL34VNn4u` is not pending in this session (cancel_wakeup list returned none), so it is superseded. If rescheduling in a new session, keep that time (or ~5 min after the then-current bound).
