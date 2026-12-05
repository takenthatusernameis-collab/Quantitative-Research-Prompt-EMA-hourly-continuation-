# Signal Equivalence — vectorized vs reference generator

**Generated:** 2026-12-05T13:46:50Z (UTC)
**Source:** `scripts/verify_signal_equivalence.py`
**Scope:** all 288 local fixtures in `data/fixtures/`; 5 EMA pairs per fixture (8:12, 20:26, 50:100, 89:144, 144:200), first 4000 bars each, plus 10 symbols on full series for 2 pairs.

## Result

| Check | Value |
|---|---|
| Symbols checked | 288 |
| Cells compared | 1,460 |
| Signals compared | 299,124 |
| Mismatches | 0 |
| Identical | true |

The vectorized signal generator (`generate_signals_vectorized`) matches the reference (`generate_signals`) exactly on signal, entry price, and both EMA columns across every fixture and pair tested. No source-independent artifact previously recorded this check.

## Notes

- Historical research only; local fixtures; no provider calls.
- EMA signal assumptions unchanged (per README fill assumption: confirmed closed-bar only).
- Artifact: `results/20261205_signal_equivalence/summary.json`
