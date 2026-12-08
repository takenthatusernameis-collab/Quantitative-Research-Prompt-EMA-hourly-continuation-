# Next Agent Task — EMA Hourly Continuation Universe Expansion

## Current Status (2026-12-08, ~10:45 UTC)

### Universe Expansion Completed
- **Previous universe**: 275 symbols (grid run `20261022_134500_grid`, 18,150 cells complete)
- **New universe**: 361 symbols (from `mcap_snapshot_20261207_021914`, CoinGecko, 2500 entries)
- **Expansion**: +89 symbols added, -6 symbols no longer eligible
- **Grid run resumed**: `results/20261022_134500_grid` now at 19,206 completed cells (+1,056 new cells)

### Background Processes Running (as of ~10:45 UTC)
1. **Grid run (batch 3+)**: `bgp_255446377001tBSIrbyP6DNDWS` (PID 6361) — processing 660 cells, currently on BAN/USDT (batch 2 symbol)
2. **Fetch batch 4**: `bgp_255448d9a001hioybB5EbUzFIA` (PID 6380) — fetching DRIFT, DYM, ELA, F, FORT, GHX, GIGA, GLMR, GODS, HFT

### Symbols Processed in This Expansion
| Batch | Symbols | Status | Cells |
|-------|---------|--------|-------|
| Original 6 | CCD, SUKU, ESE, GMEE, SHR, P2P | ✅ Done | 396 |
| Batch 1 (10) | MORPHO, SPX, GRASS, VIRTUAL, KAIA, SYRUP, NPC, QTUM, PEAQ, GAS | ✅ Done | 660 |
| Batch 2 (10) | ACS, ACT, ADX, AGI, ALEPH, ALICE, AVAIL, BAN, BANANA, BRISE | 🔄 In grid | 660 (next) |
| Batch 3 (10) | C98, CAT, CHILLGUY, COOKIE, COQ, COW, CVC, DAO, DENT, DMTR | 🔄 Fixtures ready | 660 (queued) |
| Batch 4 (10) | DRIFT, DYM, ELA, F, FORT, GHX, GIGA, GLMR, GODS, HFT | 🔄 Fetching | — |
| Remaining (34) | HMSTR, HSK, KAIA*, KLV, KRL, LMWR, LRC, LUMIA, LYX, MAV, MAVIA, MBL, MAPO, NAKA, NATIX, NAVX, NPC*, ORAI, ORDER, OVR, PEAQ*, PNUT, POLS, POND, PONKE, PORTAL, PRCL, QTUM*, SCR, SD, SPA, SPX*, STORJ, SUPRA, SWELL, SYRUP*, TLM, TLOS, TOKEN, TOSHI, VERONA, VIRTUAL*, WELL, WILD, WOD, XAVA, XRD, ZEUS | ⏳ Pending | 2,244 |

*Already fetched in earlier batches

### Symbols Missing Fixtures (34 remaining after batch 4)
```
HMSTR/USDT, HSK/USDT, KLV/USDT, KRL/USDT, LMWR/USDT, LRC/USDT, LUMIA/USDT,
LYX/USDT, MAV/USDT, MAVIA/USDT, MBL/USDT, MAPO/USDT, NAKA/USDT, NATIX/USDT,
NAVX/USDT, ORAI/USDT, ORDER/USDT, OVR/USDT, PNUT/USDT, POLS/USDT, POND/USDT,
PONKE/USDT, PORTAL/USDT, PRCL/USDT, SCR/USDT, SD/USDT, SPA/USDT, STORJ/USDT,
SUPRA/USDT, SWELL/USDT, TLM/USDT, TLOS/USDT, TOKEN/USDT, TOSHI/USDT,
VERONA/USDT, WELL/USDT, WILD/USDT, WOD/USDT, XAVA/USDT, XRD/USDT, ZEUS/USDT
```
(Note: 43 originally remaining minus 10 in batch 4 = 33, plus some duplicates in list above)

### No Longer Eligible (6 symbols removed)
- XMR/USDT, CPOOL/USDT, ACE/USDT, ALEX/USDT, CWEB/USDT, TRADE/USDT

## Next Actions (Priority Order)

### 1. Monitor Background Processes
- Grid batch 3+ will complete ~660 cells (batch 2 + start of batch 3 symbols)
- Fetch batch 4 will complete 10 more symbols
- Then resume grid for batch 3+4 symbols (1,320 cells)
- Continue fetch batches (5, 6, 7) for remaining 34 symbols

### 2. Continue Fetch Batches
```bash
# Batch 5 (10 symbols)
python scripts/fetch_kucoin.py --symbols HMSTR/USDT HSK/USDT KLV/USDT KRL/USDT LMWR/USDT LRC/USDT LUMIA/USDT LYX/USDT MAV/USDT MAVIA/USDT --target-bars 12000

# Batch 6 (10 symbols)
python scripts/fetch_kucoin.py --symbols MBL/USDT MAPO/USDT NAKA/USDT NATIX/USDT NAVX/USDT ORAI/USDT ORDER/USDT OVR/USDT PNUT/USDT POLS/USDT --target-bars 12000

# Batch 7 (10 symbols)
python scripts/fetch_kucoin.py --symbols POND/USDT PONKE/USDT PORTAL/USDT PRCL/USDT SCR/USDT SD/USDT SPA/USDT STORJ/USDT SUPRA/USDT SWELL/USDT --target-bars 12000

# Batch 8 (4 symbols)
python scripts/fetch_kucoin.py --symbols TLM/USDT TLOS/USDT TOKEN/USDT TOSHI/USDT --target-bars 12000

# Batch 9 (5 symbols)
python scripts/fetch_kucoin.py --symbols VERONA/USDT WELL/USDT WILD/USDT WOD/USDT XAVA/USDT --target-bars 12000

# Batch 10 (3 symbols)
python scripts/fetch_kucoin.py --symbols XRD/USDT ZEUS/USDT --target-bars 12000
```

### 3. Resume Grid After Each Fetch Batch
```bash
PYTHONPATH=. python scripts/run_grid.py --resume results/20261022_134500_grid --n 361 --max-cells 660
```

### 4. Next Universe Expansion
- Current snapshot: `mcap_snapshot_20261207_021914` (fetched 2026-12-07T02:19:14Z)
- 24h refresh bound: **2026-12-08T02:19:14Z** (PASSED — can fetch new ranking)
- After current batches complete, fetch new CoinGecko ranking and expand further per PROMPT.md §2.1

## Key Files
- **Universe**: `universe/mcap_rank.json` (361 symbols, market-cap ordered)
- **Latest snapshot**: `universe/mcap_snapshot_20261207_021914.json`
- **Grid run**: `results/20261022_134500_grid/` (progress.json, results/, run_config.json)
- **Grid script**: `scripts/run_grid.py`
- **Fetch script**: `scripts/fetch_kucoin.py`

## Validation Commands
```bash
# Check grid progress
python3 -c "
import json
with open('results/20261022_134500_grid/progress.json') as f:
    p = json.load(f)
print(f'Completed: {p[\"completed_cells\"]} cells')
print(f'Next: {p[\"next_cell\"]}')
print(f'Symbols: {p[\"n_symbols\"]}')
"

# Check fixture status
python3 -c "
import os, json
with open('universe/mcap_rank.json') as f:
    u = json.load(f)
new_syms = u.get('added_in_this_expansion', [])
fixtures = 'data/fixtures'
missing = [s for s in new_syms if not os.path.exists(os.path.join(fixtures, s.replace('/', '_') + '.csv'))]
print(f'Missing fixtures: {len(missing)}')
for s in missing[:10]: print(f'  {s}')
"
```

## Policy Reminders
- **Never stop on negative results** (PROMPT.md §2.1.4): Continue expanding universe
- **Market-cap order only** (PROMPT.md §2.1.2): Never reorder by volume, sector, etc.
- **Full grid per symbol** (PROMPT.md §1.7): All 66 EMA pairs, no early stopping
- **Net-of-costs only** (PROMPT.md §1.6): 10 bps taker + 2 bps slippage per side
- **Credible candidate gate** (PROMPT.md §3.4): Net OOS PF > 1, Net OOS Sharpe > 0, ≥30 OOS trades, PF > 1 under 2x costs

## Handoff Notes
- Background processes are running — grid on batch 2/3 symbols, fetch on batch 4
- All processed symbols so far show negative net PF (consistent with prior results)
- No credible candidates expected from any batch
- Primary blocker: 34 symbols still lack hourly OHLCV data
- Next market-cap refresh available NOW (24h window passed)
