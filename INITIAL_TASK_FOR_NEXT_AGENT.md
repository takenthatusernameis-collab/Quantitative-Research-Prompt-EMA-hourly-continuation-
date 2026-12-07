# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Current state (2026-12-07T02:24:11Z):** Gate **NOT ELIGIBLE** — 24 h refresh bound `2026-12-08T02:02:28.986675+00:00` not elapsed (~24h remaining). State `AWAITING_NEW_ELIGIBLE_CANDIDATES`, snapshot `mcap_snapshot_20261207_020228` (5 pages, 500 entries, lowest rank 500 / $30,869,768, `coverage_reaches_below_floor=true`), floor IO/USDT $31,026,751, `eligible_unseen_below_floor_count=0`, `batch_selected=[]`. Universe 286 symbols, grid 18876/18876 cells (286×66) complete, 0 blocked, 289 fixture files. Env: requests 2.31.0, python 3.12.3; pandas/numpy/pytest NOT importable (temp home wiped). One ranking pass executed this session (no --apply): snapshot `mcap_snapshot_20261207_020228`, new bound `2026-12-08T02:02:28.986675+00:00`. This session: offline gate check only, NOT ELIGIBLE, appended one row, no provider calls, no orders. No apply, no fixtures, no candles, no grid rerun.

## Your task (one measurable task)

1. **Offline first:** read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` (`2026-12-08T02:02:28.986675+00:00`) with `scripts/refresh_gate.py:gate_status` vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess.

2. **If NOT eligible (expected until 2026-12-08T02:02:28Z):** make **no provider calls**. Append exactly one gate-check row to the log in `NEXT_AGENT_TASK.md`, then stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else.

3. **If eligible:** run **exactly one** pass `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`; provider calls allowed only after the bound). Record snapshot id, coverage (must reach below the floor), floor, `eligible_unseen_below_floor_count`, new bound.

4. **If that pass yields a batch** (`EXPANSION_AVAILABLE`): apply it through the repo's own cycle — `refresh_universe.py fetch` (or `fetch_mcap_snapshot.py --apply`), then `fixtures`, `grid`, `state`, `log` — new symbols only, full 66-pair grid, ascending compute but descending market cap; acceptance is `completed_cells == universe_n * 66`. Requires pandas installed.

5. **Never:** rerun existing grid cells, re-fetch a fixture the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data/no-cost tooling; follow the AGENTS.md adaptive gate policy.

## Validation commands

```bash
# Check current UTC
date -u
python3 -c "from datetime import datetime, timezone; print(datetime.now(timezone.utc))"

# Check gate status (stdlib only)
PYTHONPATH=. python3 -c "
import json
from scripts.refresh_gate import gate_status
with open('universe/last_scan.json') as f:
    state = json.load(f)
print(gate_status(state))
"
```
