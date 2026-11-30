# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-11-30T01:18:03Z (this session)

## Current State (from NEXT_AGENT_TASK.md header)

- **State:** `AWAITING_NEW_ELIGIBLE_CANDIDATES`
- **Snapshot:** `mcap_snapshot_20261129_112009` (25/25 pages, 2500 entries, lowest rank 2500 / $1,316,104, `coverage_reaches_below_floor=true`)
- **Next refresh bound:** `2026-11-30T11:20:09.008496+00:00` (~10h02m remaining from this session)
- **Universe:** 284 symbols (BTC/USDT → TT/USDT), grid 18744/18744 complete (284×66)
- **Floor:** TT/USDT $1,328,551
- **Batch:** HEART/USDT + TT/USDT both applied (66 cells each, 0 blocked); `eligible_unseen_below_floor_count=0`
- **Fixtures:** 286 CSV + fetch_manifest.json (285 entries)
- **Git:** clean
- **Env:** python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable (temp home wiped)

## Your Task (one measurable task)

1. **Offline first:** Read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` (`2026-11-30T11:20:09.008496+00:00`) with `scripts/refresh_gate.py:gate_status` vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess. Note: `refresh_gate.py` has no `__main__` block, so invoke it via a small `import refresh_gate; refresh_gate.gate_status(state)` snippet rather than `python3 scripts/refresh_gate.py gate_status` (which prints nothing).

2. **If NOT eligible (expected until 2026-11-30T11:20:09Z):** Make **no provider calls**. Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` (section 4), then stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else.

3. **If eligible:** Run **exactly one** pass `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`; provider calls allowed only after the bound). Record snapshot id, coverage (must reach below the floor), floor, `eligible_unseen_below_floor_count`, new bound.

4. **If that pass yields a batch** (`EXPANSION_AVAILABLE`): Apply it through the repo's own cycle — `refresh_universe.py fetch` (or `fetch_mcap_snapshot.py --apply`), then `fixtures`, `grid`, `state`, `log` — new symbols only, full 66-pair grid, ascending compute but descending market cap; acceptance is `completed_cells == universe_n * 66`. Requires pandas installed (reinstall with `pip install --user pandas numpy` if the temp home was wiped).

5. **Never:** Rerun existing grid cells, re-fetch a fixture the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data/no-cost tooling; follow the AGENTS.md adaptive gate policy.

## Validation Commands

```bash
# Check gate status (stdlib-only, no pandas needed; script has no __main__, so use a snippet)
python3 - <<'EOF'
import json, sys
sys.path.insert(0, 'scripts')
import refresh_gate as rg
from datetime import datetime, timezone
state = json.load(open('universe/last_scan.json'))
now = datetime.now(timezone.utc)
print(json.dumps(rg.gate_status(state, now), indent=2))
EOF

# Verify universe/grid state (requires pandas)
PYTHONPATH=. python3 scripts/refresh_universe.py plan

# Check fixtures
ls data/fixtures/*.csv | wc -l

# Check grid progress
cat results/20261019_135940_grid/progress.json | jq '.completed_cells, .n_symbols, .all_symbols_processed'

# Git status
git status --short
```

## Expected Outcome

- One new row appended to the gate-check log table in `NEXT_AGENT_TASK.md`
- Header "Updated" timestamp refreshed
- No provider calls, no file modifications except the handoff
- Next agent will repeat until bound elapses (~10h02m from now)
