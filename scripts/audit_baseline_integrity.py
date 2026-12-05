#!/usr/bin/env python3
"""Baseline integrity & grid-completeness audit (source-independent).

Why this exists
---------------
The frozen baseline (EMA 50/100 default, 1:1 RR to EMAslow, 10 bps taker +
2 bps slippage per side, signal-bar-close fill) and the mandatory 66-pair EMA
grid (PROMPT.md §1.1) are the reference every leg of the program compares
against. A silent drift in the config, a missing or extra grid cell, a universe
symbol without a fixture, or a cell whose recorded cost line no longer matches
the config would invalidate that reference without any stored result changing.

This audit re-derives the expected baseline from the sources of truth
(`config/default.json`, `scripts.run_grid`, `universe/mcap_rank.json`) and
checks the on-disk grid against it. It reads local files only: no provider
calls, no fixture re-fetch, no grid re-run, and no stored cell is modified.

Checks
  1. config-defaults consistency   - config/default.json equals the frozen
     baseline and the grid engine defaults (the values the grid ran with).
  2. period-set & grid completeness - the engine period set is exactly
     PROMPT.md §1.1 and the on-disk grid holds exactly the 66 expected pairs
     for every universe symbol (no missing, no extra).
  3. universe integrity            - mcap_rank.json is N unique symbols and
     every one has a fixture on disk.
  4. cost-line uniformity          - every cell's summary.md records the config
     cost line (no silent per-cell cost drift).
  5. progress consistency          - progress.json completed_cells == N * 66.

Usage:
    PYTHONPATH=. python3 scripts/audit_baseline_integrity.py
    PYTHONPATH=. python3 scripts/audit_baseline_integrity.py --out results/<ID>
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from scripts.run_grid import CONFIG_DEFAULTS, GRID_PAIRS, PERIOD_GRID
from universe.universe import load_mcap_ranking

# PROMPT.md §1.1 registered candidate periods (authoritative).
PROMPT_PERIODS = [8, 12, 20, 21, 26, 34, 50, 55, 89, 100, 144, 200]

# Frozen baseline documented in README (Cost Model) and PROMPT.md §1.1/§1.6.
BASELINE_DEFAULTS = {
    'ema_fast': 50,
    'ema_slow': 100,
    'rr': 1.0,
    'taker_fee_bps': 10.0,
    'slippage_bps': 2.0,
    'warmup_bars': 100,
}


def expected_pairs():
    """All (P_fast, P_slow) with P_fast < P_slow from the registered set."""
    return list(GRID_PAIRS)


def expected_pair_names():
    """The on-disk cell directory names, e.g. {'P8_12', ...}."""
    return {f'P{fast}_{slow}' for fast, slow in expected_pairs()}


def cost_line(config):
    """The exact '**Costs:**' line a cell summary.md must contain."""
    return (f'**Costs:** {config["taker_fee_bps"]} bps taker + '
            f'{config["slippage_bps"]} bps slippage per side')


def check_config(config_path, engine_defaults):
    """config/default.json must equal the frozen baseline and engine defaults."""
    cfg = json.loads(Path(config_path).read_text())
    mismatches = {}
    for key, want in BASELINE_DEFAULTS.items():
        got = cfg.get(key)
        if got != want:
            mismatches[key] = {'config': got, 'expected': want}
    engine_map = {
        'taker_fee_bps': engine_defaults['taker_fee_bps'],
        'slippage_bps': engine_defaults['slippage_bps'],
        'rr': engine_defaults['rr'],
    }
    engine_mismatches = {}
    for key, want in engine_map.items():
        if cfg.get(key) != want:
            engine_mismatches[key] = {'config': cfg.get(key), 'engine': want}
    return {
        'config_path': str(config_path),
        'config': cfg,
        'mismatches': mismatches,
        'engine_mismatches': engine_mismatches,
        'ok': not mismatches and not engine_mismatches,
    }


def check_period_set():
    """The engine period set must be exactly PROMPT.md §1.1 and yield 66 pairs."""
    set_ok = list(PERIOD_GRID) == list(PROMPT_PERIODS)
    n_pairs = len(GRID_PAIRS)
    return {
        'engine_periods': list(PERIOD_GRID),
        'prompt_periods': list(PROMPT_PERIODS),
        'period_set_ok': set_ok,
        'n_pairs': n_pairs,
        'expected_pairs': 66,
        'pairs_ok': n_pairs == 66,
        'ok': set_ok and n_pairs == 66,
    }


def check_grid_cells(grid_results_dir, symbols, pair_names):
    """Every universe symbol must have exactly the expected pair directories."""
    results_dir = Path(grid_results_dir)
    present_symbols = sorted(p.name for p in results_dir.iterdir() if p.is_dir())
    expected_dirs = sorted(sym.replace('/', '_') for sym in symbols)
    missing_symbols = sorted(set(expected_dirs) - set(present_symbols))
    extra_symbols = sorted(set(present_symbols) - set(expected_dirs))

    missing_cells = []
    extra_cells = []
    n_cells = 0
    for sym in symbols:
        d = results_dir / sym.replace('/', '_')
        if not d.is_dir():
            continue
        present = {p.name for p in d.iterdir() if p.is_dir()}
        n_cells += len(present)
        miss = sorted(pair_names - present)
        extra = sorted(present - pair_names)
        if miss:
            missing_cells.append({'symbol': sym, 'missing': miss})
        if extra:
            extra_cells.append({'symbol': sym, 'extra': extra})

    return {
        'n_symbol_dirs': len(present_symbols),
        'n_expected_symbols': len(expected_dirs),
        'missing_symbols': missing_symbols,
        'extra_symbols': extra_symbols,
        'symbols_with_missing_cells': missing_cells,
        'symbols_with_extra_cells': extra_cells,
        'n_cells_on_disk': n_cells,
        'expected_cells': len(symbols) * len(pair_names),
        'ok': (not missing_symbols and not extra_symbols
               and not missing_cells and not extra_cells),
    }


def check_universe(mcap_rank_path, fixture_base, symbols):
    """mcap_rank.json must be N unique symbols and each must have a fixture."""
    rank = json.loads(Path(mcap_rank_path).read_text())
    ranked = rank.get('symbols', [])
    seen = {}
    for sym in ranked:
        seen[sym] = seen.get(sym, 0) + 1
    duplicates = sorted(s for s, c in seen.items() if c > 1)
    missing_fixtures = []
    for sym in symbols:
        if not (Path(fixture_base) / f"{sym.replace('/', '_')}.csv").exists():
            missing_fixtures.append(sym)
    return {
        'mcap_rank_path': str(mcap_rank_path),
        'n_symbols_field': rank.get('n_symbols'),
        'n_symbols_listed': len(ranked),
        'n_unique': len(seen),
        'duplicates': duplicates,
        'n_symbols_used': len(symbols),
        'missing_fixtures': missing_fixtures,
        'ok': (rank.get('n_symbols') == len(ranked) == len(seen) == len(symbols)
               and not duplicates and not missing_fixtures),
    }


def check_cost_lines(grid_results_dir, expected_line, symbols):
    """Every cell's summary.md must contain the config cost line."""
    results_dir = Path(grid_results_dir)
    n_checked = 0
    mismatches = []
    for sym in symbols:
        d = results_dir / sym.replace('/', '_')
        if not d.is_dir():
            continue
        for cell in sorted(d.iterdir()):
            if not cell.is_dir():
                continue
            md = cell / 'summary.md'
            if not md.exists():
                mismatches.append({'symbol': sym, 'cell': cell.name,
                                   'reason': 'missing summary.md'})
                continue
            n_checked += 1
            if expected_line not in md.read_text():
                mismatches.append({'symbol': sym, 'cell': cell.name,
                                   'reason': 'cost line mismatch'})
    return {
        'n_cells_checked': n_checked,
        'expected_line': expected_line,
        'n_mismatch': len(mismatches),
        'mismatches': mismatches[:50],
        'ok': not mismatches,
    }


def check_progress(progress_path, universe_n):
    """progress.json must show a complete, unstopped grid of N * 66 cells."""
    p = json.loads(Path(progress_path).read_text())
    expected = universe_n * 66
    completed = p.get('completed_cells')
    return {
        'progress_path': str(progress_path),
        'completed_cells': completed,
        'expected_cells': expected,
        'n_symbols': p.get('n_symbols'),
        'all_symbols_processed': p.get('all_symbols_processed'),
        'next_cell': p.get('next_cell'),
        'stopped': p.get('stopped'),
        'ok': (completed == expected and p.get('all_symbols_processed') is True
               and p.get('next_cell') is None and p.get('stopped') is False),
    }


def write_report(out_dir, payload):
    """The human-readable report of the audit."""
    lines = []
    lines.append('# Baseline Integrity & Grid-Completeness Audit — EMA Hourly Continuation\n')
    lines.append(f"**Grid run:** `{payload['grid_run']}`")
    lines.append(f"**Universe:** `{payload['mcap_rank']}` ({payload['n_symbols']} symbols)")
    lines.append(f"**Generated:** {payload['generated_at']}")
    lines.append(f"**Source:** `scripts/audit_baseline_integrity.py`\n")
    lines.append('## Result\n')
    lines.append('| Check | Value |')
    lines.append('|---|---|')
    for key, label in [
        ('config', 'Config-defaults consistency'),
        ('period_set', 'Period-set & grid completeness'),
        ('universe', 'Universe integrity'),
        ('cost_lines', 'Cost-line uniformity'),
        ('progress', 'Progress consistency'),
    ]:
        row = payload['checks'][key]
        lines.append(f"| {label} | {'PASS' if row['ok'] else 'FAIL'} |")
    lines.append(f"| **Overall** | **{'PASS' if payload['ok'] else 'FAIL'}** |")
    lines.append('')
    lines.append('## Detail\n')
    cfg = payload['checks']['config']
    lines.append(f"- Config engine-default mismatches: {len(cfg['engine_mismatches'])}")
    ps = payload['checks']['period_set']
    lines.append(f"- Engine periods: {ps['engine_periods']} -> {ps['n_pairs']} pairs "
                 f"(expected {ps['expected_pairs']})")
    gc = payload['checks']['grid']
    lines.append(f"- Grid cells on disk: {gc['n_cells_on_disk']} "
                 f"(expected {gc['expected_cells']}); "
                 f"missing symbols: {len(gc['missing_symbols'])}, "
                 f"extra symbols: {len(gc['extra_symbols'])}, "
                 f"symbols with missing cells: {len(gc['symbols_with_missing_cells'])}, "
                 f"symbols with extra cells: {len(gc['symbols_with_extra_cells'])}")
    uni = payload['checks']['universe']
    lines.append(f"- Universe unique: {uni['n_unique']}/{uni['n_symbols_listed']}; "
                 f"missing fixtures: {len(uni['missing_fixtures'])}")
    cl = payload['checks']['cost_lines']
    lines.append(f"- Cost-line cells checked: {cl['n_cells_checked']}; "
                 f"mismatches: {cl['n_mismatch']}")
    pr = payload['checks']['progress']
    lines.append(f"- Progress completed_cells: {pr['completed_cells']} "
                 f"(expected {pr['expected_cells']})")
    lines.append('')
    lines.append('## Notes\n')
    lines.append('- Historical research only; local files only; no provider calls, '
                 'no fixture re-fetch, no grid re-run, no stored cell modified.')
    lines.append('- EMA signal / fill / cost assumptions unchanged; this audit only '
                 'confirms the frozen baseline and the mandatory grid are intact.')
    lines.append('- Artifact: `results/20261205_baseline_integrity_audit/summary.json`')
    (out_dir / 'summary.md').write_text('\n'.join(lines) + '\n')


def main():
    parser = argparse.ArgumentParser(description='Baseline integrity & grid audit')
    parser.add_argument('--grid-run', type=str, default='results/20261019_135940_grid')
    parser.add_argument('--mcap-rank', type=str, default='universe/mcap_rank.json')
    parser.add_argument('--fixture-base', type=str, default='data/fixtures')
    parser.add_argument('--config', type=str, default='config/default.json')
    parser.add_argument('--out', type=str, default='results/20261205_baseline_integrity_audit')
    args = parser.parse_args()

    grid_run = args.grid_run
    results_dir = Path(grid_run) / 'results'
    progress_path = Path(grid_run) / 'progress.json'
    symbols = load_mcap_ranking(args.mcap_rank)
    pair_names = expected_pair_names()
    expected_line = cost_line(CONFIG_DEFAULTS)

    checks = {
        'config': check_config(args.config, CONFIG_DEFAULTS),
        'period_set': check_period_set(),
        'grid': check_grid_cells(results_dir, symbols, pair_names),
        'universe': check_universe(args.mcap_rank, args.fixture_base, symbols),
        'cost_lines': check_cost_lines(results_dir, expected_line, symbols),
        'progress': check_progress(progress_path, len(symbols)),
    }
    payload = {
        'generated_at': datetime.now(timezone.utc).isoformat(),
        'grid_run': grid_run,
        'mcap_rank': args.mcap_rank,
        'fixture_base': args.fixture_base,
        'n_symbols': len(symbols),
        'checks': checks,
        'ok': all(row['ok'] for row in checks.values()),
    }

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / 'summary.json', 'w') as fh:
        json.dump(payload, fh, indent=2, default=str)
    write_report(out_dir, payload)

    print(json.dumps({
        'ok': payload['ok'],
        'checks': {k: v['ok'] for k, v in checks.items()},
        'n_cells_on_disk': checks['grid']['n_cells_on_disk'],
        'cost_line_mismatches': checks['cost_lines']['n_mismatch'],
    }, indent=2))
    print(f'Wrote {out_dir}/summary.md and summary.json')
    if not payload['ok']:
        raise SystemExit('baseline integrity audit FAILED')


if __name__ == '__main__':
    main()