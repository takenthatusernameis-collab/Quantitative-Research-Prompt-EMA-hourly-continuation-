# INITIAL_TASK_FOR_NEXT_AGENT.md — EMA hourly continuation universe-refresh gate

**Generated:** 2026-12-02T09:42:17Z (this session)

## Prior task — COMPLETE (2026-12-02T09:41:17Z)

**Handoff received:** `INITIAL_TASK_FOR_NEXT_AGENT.md` generated 2026-12-01T11:39:14Z. That handoff's task was the offline gate-check loop: re-check eligibility from `next_eligible_refresh_at` (then `2026-12-01T23:34:13.137648+00:00`) each activation, stay strictly offline inside the bound, and take exactly one 25-page ranking pass once the bound elapsed.

**What the prior session did:** The bound `2026-12-01T23:34:13.137648+00:00` had **elapsed** by this activation (current UTC 2026-12-02T09:23Z), so the gate was **ELIGIBLE** and the due pass was taken. Ran exactly ONE `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`, no `--override-*`). Result: snapshot `mcap_snapshot_20261202_094117`, 25/25 pages, 2500 entries, lowest covered rank 2500 / $1,335,622, `coverage_reaches_below_floor=true`; state `AWAITING_NEW_ELIGIBLE_CANDIDATES`; expansion floor `HEART/USDT` $1,378,303 (SHR/TT/AZERO/CWEB/CPOOL are now absent from the fresh snapshot → `None` mcap, so they no longer anchor the floor); `eligible_unseen_below_floor_count=0`; `batch_selected=[]`; new bound `2026-12-03T09:41:17.288858+00:00`. No `--apply`, no universe change, no fixtures/candles fetched, no grid rerun, no orders, no wakeups (`cron_list` empty). One gate-check row appended to `NEXT_AGENT_TASK.md` §4; header and §5 refreshed.

## Current state (source of truth)

- **Gate status:** `AWAITING_NEW_ELIGIBLE_CANDIDATES` — **NOT ELIGIBLE** until `2026-12-03T09:41:17.288858+00:00` (~23h58m59s / ~86,339s from this session).
- **Next eligible refresh:** `2026-12-03T09:41:17.288858+00:00`.
- **Snapshot:** `mcap_snapshot_20261202_094117` (25/25 pages, 2500 entries, lowest rank 2500 / $1,335,622, `coverage_reaches_below_floor=true`).
- **Expansion floor:** `HEART/USDT` $1,378,303; `eligible_unseen_below_floor_count=0`; `batch_selected=[]`.
- **Universe:** 284 symbols (`universe/mcap_rank.json`, first BTC/USDT, last TT/USDT, updated_at 2026-11-29T11:27:13.320123Z, unchanged).
- **Grid:** `results/20261019_135940_grid` — `completed_cells=18744` (=284×66), `n_symbols=284`, `all_symbols_processed=true`, `next_cell=null`, `stopped=false`; 0 blocked. `data/fixtures` 286 CSV. `results/FINAL_DECISION.md` preserved.
- **Env:** python 3.12.3 + requests 2.31.0 only — pandas/numpy/pytest NOT importable (temp home wiped). Gate tooling is stdlib-only.
- **Git tree:** only `universe/last_scan.json` modified + new `universe/mcap_snapshot_20261202_094117.json` (expected from the pass); handoff edits this session.

## Your task (one measurable task) — initial task message for the next agent

Repeat the offline gate check each activation until the bound `2026-12-03T09:41:17.288858+00:00` elapses:

1. **Offline first:** Read `NEXT_AGENT_TASK.md` and `universe/last_scan.json`. Recompute eligibility from `next_eligible_refresh_at` with `scripts/refresh_gate.py:gate_status(state)` vs independent UTC (`date -u`, `datetime.now(timezone.utc)`); never guess. `refresh_gate.py` has no `__main__`, so invoke via a snippet:
   ```bash
   python3 - <<'EOF'
   import json, sys
   sys.path.insert(0, 'scripts')
   import refresh_gate as rg
   from datetime import datetime, timezone
   state = json.load(open('universe/last_scan.json'))
   now = datetime.now(timezone.utc)
   print(json.dumps(rg.gate_status(state, now), indent=2))
   EOF
   ```

2. **If NOT eligible (expected until 2026-12-03T09:41:17Z):** Make **no provider calls**. Append exactly one gate-check row to the log table in `NEXT_AGENT_TASK.md` §4, refresh the header ("Updated" timestamp, remaining time, line count) and the §5 "Exact next task" current-UTC line, then stop. Do not schedule wakeups. Repeated activations inside the same bound stay strictly offline (no provider call, no fixture/candle fetch, no grid rerun, no apply); each activation records exactly one row and nothing else.

3. **If eligible (bound elapsed):** Run **exactly one** pass `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` (no `--apply`; provider calls allowed only after the bound). Record snapshot id, coverage (must reach below the floor), floor, `eligible_unseen_below_floor_count`, new bound. If `eligible_unseen_below_floor_count > 0` and a batch is selected, apply it through the repo's own cycle (`--apply`, then fixtures, grid, state, log; new symbols only, full 66-pair grid, acceptance `completed_cells == universe_n * 66`) — reinstall pandas (`pip install --user pandas numpy`) only if an apply cycle is needed.

4. **Never:** Rerun existing grid cells, re-fetch a fixture the grid already used, fetch candles unnecessarily, place orders, change EMA signal/fill/cost assumptions, use fixtures as market evidence, or blur confirmatory vs exploratory. Preserve negative/blocked results and `results/FINAL_DECISION.md`. Historical research only; free public data and no-cost tooling; follow the AGENTS.md adaptive gate policy.

## Validation Commands

```bash
# Independent UTC
date -u

# Gate status (stdlib-only; snippet, script has no __main__)
python3 - <<'EOF'
import json, sys
sys.path.insert(0, 'scripts')
import refresh_gate as rg
from datetime import datetime, timezone
state = json.load(open('universe/last_scan.json'))
now = datetime.now(timezone.utc)
print(json.dumps(rg.gate_status(state, now), indent=2))
EOF

# Git status (expect only last_scan.json + new snapshot + handoff)
git status --short
```

## Expected Outcome

- One new row appended to the gate-check log table in `NEXT_AGENT_TASK.md` §4 each activation while NOT eligible.
- Header "Updated" timestamp / remaining time / line count and §5 current-UTC line refreshed.
- No provider calls, no file modifications except the handoff (and `universe/last_scan.json` + new snapshot when the pass is taken).
- Next agent repeats until bound elapses (~23h59m from this session), then takes exactly one 25-page ranking pass.