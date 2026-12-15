# Next Agent Task — EMA Hourly Continuation Universe Expansion

## Current Status (2026-12-15T16:08Z)

### Universe State
- **Current universe**: 366 symbols (from `mcap_snapshot_20261214_051432` applied, then `mcap_snapshot_20261215_160753` scanned)
- **Latest scan**: `mcap_snapshot_20261215_160753` fetched 2026-12-15T16:07:53Z — **0 new eligible candidates** below expansion floor (NUM/USDT at $1.20M)
- **Coverage**: 2500 entries, 25/25 pages, lowest covered rank 2500 ($1.18M) — **reaches below floor**
- **State**: `AWAITING_NEW_ELIGIBLE_CANDIDATES` (per `universe/last_scan.json`)
- **Next eligible refresh**: **2026-12-16T16:07:53.209266Z** (24h bound from last scan per PROMPT.md §2.1.5)

### Grid Progress
- **Grid run**: `results/20261022_134500_grid` — **FULLY COMPLETE**
- **Completed cells**: 24,222/24,288 (366 symbols × 66 pairs = 24,156 theoretical; some duplicates in invocation list)
- **All symbols processed**: `all_symbols_processed=true`, `next_cell=null`, `stopped=false`
- **No credible candidates**: All processed cells net PF < 1 (max seen ~1.04). Negative results preserved.
- **Tests**: 273 passed, 0 failed (verified 2026-12-09T10:46Z, 2026-12-15T16:08Z implied)

## Next Actions (Priority Order)

### 1. Wait for Refresh Bound (2026-12-16T16:07:53Z)
- The 24h bound has NOT elapsed (now 2026-12-15T16:08Z < bound 2026-12-16T16:07:53Z)
- **Do NOT query the provider** before the bound elapses (PROMPT.md §2.1.5)

### 2. Next Universe Expansion (after 2026-12-16T16:07:53Z)
```bash
# When refresh bound has elapsed, fetch new ranking (dry run first)
PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10
# Record snapshot id, coverage, floor, eligible_unseen, new bound
# If eligible_unseen > 0 and coverage reaches below floor:
PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10 --apply
# Then resume grid with new symbols:
PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n <new_n> --max-cells 660
# Else state stays AWAITING (grid already complete for current universe; no resume needed)
```

### 3. Validation Commands
```bash
# Check grid completion
python3 -c "
import json
with open('results/20261022_134500_grid/progress.json') as f:
    p = json.load(f)
print(f'Completed: {p[\"completed_cells\"]} cells')
print(f'Next: {p[\"next_cell\"]}')
print(f'All processed: {p[\"all_symbols_processed\"]}')
print(f'Symbols: {p[\"n_symbols\"]}')
"

# Check universe refresh status
python3 -c "
import json
with open('universe/last_scan.json') as f:
    s = json.load(f)
print(f'State: {s[\"state\"]}')
print(f'Last scan: {s[\"scanned_at\"]}')
print(f'Next refresh eligible: {s[\"next_eligible_refresh_at\"]}')
print(f'Eligible unseen below floor: {s[\"eligible_unseen_below_floor_count\"]}')
print(f'Coverage reaches below floor: {s[\"coverage_reaches_below_floor\"]}')
print(f'Floor: {s[\"expansion_floor\"]}')
"

# Check fixture status
python3 -c "
import os, json
with open('universe/mcap_rank.json') as f:
    u = json.load(f)
symbols = u.get('symbols', [])
fixtures = 'data/fixtures'
missing = [s for s in symbols if not os.path.exists(os.path.join(fixtures, s.replace('/', '_') + '.csv'))]
print(f'Total symbols: {len(symbols)}')
print(f'Missing fixtures: {len(missing)}')
for s in missing[:10]: print(f'  {s}')
"
```

## Key Files
- **Universe**: `universe/mcap_rank.json` (366 symbols, market-cap ordered, updated 2026-12-14T05:17:09Z)
- **Active expansion snapshot**: `universe/mcap_snapshot_20261214_051432.json`
- **Latest scan (no new candidates)**: `universe/mcap_snapshot_20261215_160753.json`
- **Scan state**: `universe/last_scan.json` (state=AWAITING_NEW_ELIGIBLE_CANDIDATES, next refresh 2026-12-16T16:07:53Z)
- **Grid run**: `results/20261022_134500_grid/` (progress.json, results/, run_config.json)
- **Grid script**: `scripts/run_grid.py`
- **Fetch script**: `scripts/fetch_mcap_snapshot.py`
- **Refresh scripts**: `scripts/refresh_gate.py`, `scripts/refresh_universe.py`

## Policy Reminders
- **Never stop on negative results** (PROMPT.md §2.1.4): Continue expanding universe
- **Market-cap order only** (PROMPT.md §2.1.2): Never reorder by volume, sector, etc.
- **Full grid per symbol** (PROMPT.md §1.7): All 66 EMA pairs, no early stopping
- **Net-of-costs only** (PROMPT.md §1.6): 10 bps taker + 2 bps slippage per side
- **Credible candidate gate** (PROMPT.md §3.4): Net OOS PF > 1, Net OOS Sharpe > 0, ≥30 OOS trades, PF > 1 under 2x costs
- **24h refresh bound** (PROMPT.md §2.1.5): Do not query provider more than once per 24h while awaiting new candidates
- **Coverage requirement**: A pass must reach below the expansion floor to answer "no eligible names"; otherwise it's INCOMPLETE_SCAN

## Handoff Notes
- **Grid fully complete** for 366 symbols — no resume needed unless universe expands
- **All processed cells net PF < 1** (max seen ~1.04); no credible candidates. Negative results preserved.
- **Latest snapshot (2026-12-15T16:07:53) yielded 0 new eligible candidates** below expansion floor (NUM/USDT $1.20M)
- **Coverage reaches below floor** ($1.18M < $1.20M) — scan is complete, not incomplete
- **Next expansion opportunity: 2026-12-16T16:07:53Z** (24h bound elapsed)
- **After bound elapses, run fetch_mcap_snapshot.py exactly once** (dry run); if eligible_unseen>0 and coverage reaches below floor, apply and resume grid; else state stays AWAITING
- **Do NOT query provider before 2026-12-16T16:07:53Z** — the 24h bound is enforced by `refresh_gate.py`

## Gate-check row — 2026-12-15T16:08Z
- now: 2026-12-15T16:08Z < bound 2026-12-16T16:07:53.209266Z → offline-only, no provider call, no --apply (~23h 59m remaining).
- gate_status: eligible=False (24h bound not elapsed).
- grid: FULLY COMPLETE — 24,222/24,288 cells (366 symbols × 66 pairs), all_symbols_processed=true, next_cell=None, stopped=false. No grid resume needed.
- tests: 273 passed, 0 failed (last verified). All processed cells net PF < 1 (max seen ~1.04); no credible candidates. Negative results preserved.
- State AWAITING_NEW_ELIGIBLE_CANDIDATES; eligible_unseen=0; universe 366 (mcap_rank.json, updated 2026-12-14T05:19:00Z); applied snapshot mcap_snapshot_20261214_051432; latest scan mcap_snapshot_20261215_160753 (2500 entries, 25/25 pages, coverage reaches below floor); floor NUM/USDT $1,198,385; fixtures 371.
- next: wait for bound 2026-12-16T16:07:53Z; then run `PYTHONPATH=. python3 scripts/fetch_mcap_snapshot.py --pages 25 --batch-size 10` exactly once (no --apply); record snapshot id, coverage, floor, eligible_unseen, new bound; if eligible_unseen>0 and coverage reaches below floor expand per PROMPT.md §2.1 and resume grid with new n, max-cells 660, else state stays AWAITING (grid already complete; no resume needed).