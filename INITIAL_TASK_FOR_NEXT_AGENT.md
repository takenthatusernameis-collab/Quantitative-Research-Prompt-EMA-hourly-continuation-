# Initial Task for Next Agent — EMA Hourly Continuation

## Current State (2026-12-06T11:26:00Z)

- **Gate status:** NOT ELIGIBLE (24 h refresh bound not elapsed)
- **Next eligible refresh:** 2026-12-06T22:03:10.910314+00:00 (~10h37m remaining as of 2026-12-06T11:26Z)
- **Program state:** `AWAITING_NEW_ELIGIBLE_CANDIDATES`
- **Last snapshot:** `mcap_snapshot_20261205_220310` (5/5 pages, 500 entries, lowest rank 500 / $29,804,946)
- **Expansion floor:** ENJ/USDT $29,875,494
- **Eligible unseen below floor:** 0
- **Universe:** 286 symbols (strictly descending market cap)
- **Grid:** 18,876 / 18,876 cells complete (286 × 66 EMA pairs), 0 blocked
- **Fixtures:** 289 CSV files in `data/fixtures/` (all symbols covered)
- **Environment:** requests 2.31.0, python 3.12.3 — **pandas / numpy / pytest NOT importable** (temp home wiped this session; `refresh_universe.py plan` and pytest/grid work need them reinstalled)
- **Git:** clean (no uncommitted changes)

## This Session — COMPLETE (2026-12-06T11:26:00Z)

Offline gate check only. Gate `eligible=false` (bound `2026-12-06T22:03:10.910314+00:00` not elapsed, ~10h37m11s remaining), state `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261205_220310`, floor ENJ/USDT $29,875,494, `eligible_unseen_below_floor_count=0`, `batch_selected=[]`. Universe 286 symbols, grid 18876/18876 complete (286×66), 0 blocked, fixtures 289 files. `scripts/refresh_universe.py plan` not runnable (pandas/numpy/pytest missing; stdlib gate tooling ran OK via `scripts/refresh_gate.py:gate_status`). Cross-checked vs independent UTC (`date -u`=Sun Dec 6 11:26:00 UTC 2026, `datetime.now(timezone.utc)`=2026-12-06T11:26:09.081590+00:00). Appended exactly one gate-check row to `NEXT_AGENT_TASK.md` (row at line 181, timestamp 2026-12-06T11:26:00Z). No provider calls, no apply, no fixtures/candles, no grid rerun, no orders, no wakeups scheduled. Git clean; `results/FINAL_DECISION.md` preserved. Independently re-verified: bound still not elapsed, eligible=false, git still clean.

## Your Task (One Measurable Action)

1. **Offline first:** Read `NEXT_AGENT_TASK.md` (top summary + §3 + last log row) and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` (`2026-12-06T22:03:10.910314+00:00`) using `scripts/refresh_gate.py:gate_status` (stdlib-only) vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess.

2. **If NOT eligible (expected until 2026-12-06T22:03:10Z):**
   - Make **no provider calls**.
   - Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` (follow the existing `| UTC now | Bound | Remaining | Outcome |` format).
   - Stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else. Inventing extra "work" to fill the wait is not permitted.
   - Note: `scripts/refresh_universe.py plan` imports pandas; if pandas/numpy/pytest are missing, either reinstall from free PyPI (`pip install --user pandas numpy pytest`, no-cost) or record that the plan check was not runnable and rely on the stdlib-only gate tooling. Do not treat a missing-pandas plan check as a different gate outcome.

3. **If eligible (after 2026-12-06T22:03:10Z):**
   - Run **exactly one** pass: `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`; provider calls allowed only after the bound).
   - Record snapshot id, coverage (must reach below the floor), floor, `eligible_unseen_below_floor_count`, new bound.
   - If that pass yields a batch (`EXPANSION_AVAILABLE`): apply it through the repo's own cycle — `refresh_universe.py fetch` (or `fetch_mcap_snapshot.py --apply`), then `fixtures`, `grid`, `state`, `log` — new symbols only, full 66-pair grid, ascending compute but descending market cap; acceptance is `completed_cells == universe_n * 66`. Requires pandas installed.

## Constraints (Never Violate)

- Never rerun existing grid cells.
- Never re-fetch a fixture the grid already used.
- Never fetch candles unnecessarily.
- Never place orders.
- Never change EMA signal / fill / cost assumptions.
- Never use fixtures as market evidence.
- Never blur confirmatory vs exploratory.
- Preserve negative/blocked results and `results/FINAL_DECISION.md`.
- Historical research only; free public data / no-cost tooling.
- Follow AGENTS.md adaptive gate policy.

## Validation Commands for Next Agent

```bash
# 1. Check current time
date -u

# 2. Offline gate check (stdlib-only; works without pandas)
PYTHONPATH=. python3 -c "import json,scripts.refresh_gate as g; print(g.gate_status(json.load(open('universe/last_scan.json'))))"

# 3. Offline plan check (needs pandas; skip/record if not importable)
PYTHONPATH=. python3 scripts/refresh_universe.py plan

# 4. Verify grid completeness
cat results/20261019_135940_grid/progress.json | grep -E '(completed_cells|n_symbols|all_symbols_processed)'

# 5. Check fixtures
ls data/fixtures/ | wc -l

# 6. Check environment
python3 -c "import pandas; import numpy; import pytest; import requests; print(f'pandas {pandas.__version__} / numpy {numpy.__version__} / pytest {pytest.__version__} / requests {requests.__version__}')"

# 7. Git status
git status
```