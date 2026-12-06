# Initial Task for Next Agent — EMA Hourly Continuation

## Current State (2026-12-06T02:59:34Z)

- **Gate status:** NOT ELIGIBLE (24 h refresh bound has not elapsed)
- **Next eligible refresh:** 2026-12-06T22:03:10.910314+00:00 (~19h 03m remaining)
- **Program state:** `AWAITING_NEW_ELIGIBLE_CANDIDATES`
- **Last snapshot:** `mcap_snapshot_20261205_220310` (5/5 pages, 500 entries, lowest rank 500 / $29,804,946)
- **Expansion floor:** ENJ/USDT $29,875,494
- **Eligible unseen below floor:** 0
- **Universe:** 286 symbols (strictly descending market cap)
- **Grid:** 18,876 / 18,876 cells complete (286 × 66 EMA pairs), 0 blocked
- **Fixtures:** 291 CSV files in `data/fixtures/` (all symbols covered)
- **Environment:** pandas 3.1.2 / numpy 2.5.5 / pytest 9.2.0 / requests 2.31.0, python 3.12.3
- **Git:** clean (no uncommitted changes)

## Your Task (One Measurable Action)

1. **Offline first:** Read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` (`2026-12-06T22:03:10.910314+00:00`) using `scripts/refresh_universe.py plan` (or `scripts/refresh_gate.py`) vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess.

2. **If NOT eligible (expected until 2026-12-06T22:03:10Z):**
   - Make **no provider calls**.
   - Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` (follow the existing format).
   - Stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else.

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

# 2. Run offline plan check
PYTHONPATH=. python3 scripts/refresh_universe.py plan

# 3. Verify grid completeness
cat results/20261019_135940_grid/progress.json | grep -E '(completed_cells|n_symbols|all_symbols_processed)'

# 4. Check fixtures
ls data/fixtures/ | wc -l

# 5. Check environment
python3 -c "import pandas; import numpy; import pytest; import requests; print(f'pandas {pandas.__version__} / numpy {numpy.__version__} / pytest {pytest.__version__} / requests {requests.__version__}')"

# 6. Git status
git status
```