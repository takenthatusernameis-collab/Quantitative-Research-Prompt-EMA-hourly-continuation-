"""Tests for the baseline integrity audit (scripts/audit_baseline_integrity.py)."""
import json
from pathlib import Path

from scripts.audit_baseline_integrity import (
    BASELINE_DEFAULTS,
    PROMPT_PERIODS,
    check_config,
    check_cost_lines,
    check_grid_cells,
    check_period_set,
    check_progress,
    check_universe,
    cost_line,
    expected_pair_names,
)
from scripts.run_grid import CONFIG_DEFAULTS


def _write_cell(run_dir: Path, symbol: str, fast: int, slow: int,
                cost_line_text: str | None = None) -> None:
    cell = run_dir / 'results' / symbol.replace('/', '_') / f'P{fast}_{slow}'
    cell.mkdir(parents=True, exist_ok=True)
    (cell / 'summary.json').write_text(json.dumps(
        {'symbol': symbol, 'P_fast': fast, 'P_slow': slow}))
    line = cost_line_text if cost_line_text is not None else cost_line(CONFIG_DEFAULTS)
    (cell / 'summary.md').write_text(f'# cell\n\n{line}\n')


def test_cost_line_matches_documented_defaults():
    assert cost_line(CONFIG_DEFAULTS) == \
        '**Costs:** 10.0 bps taker + 2.0 bps slippage per side'


def test_check_config_passes_on_the_frozen_baseline(tmp_path):
    cfg_path = tmp_path / 'default.json'
    cfg_path.write_text(json.dumps(BASELINE_DEFAULTS))
    row = check_config(cfg_path, CONFIG_DEFAULTS)
    assert row['ok'] is True
    assert row['mismatches'] == {}
    assert row['engine_mismatches'] == {}


def test_check_config_flags_a_silent_drift(tmp_path):
    drifted = dict(BASELINE_DEFAULTS)
    drifted['slippage_bps'] = 5.0
    cfg_path = tmp_path / 'default.json'
    cfg_path.write_text(json.dumps(drifted))
    row = check_config(cfg_path, CONFIG_DEFAULTS)
    assert row['ok'] is False
    assert 'slippage_bps' in row['mismatches']


def test_check_period_set_is_the_prompt_grid():
    row = check_period_set()
    assert row['period_set_ok'] is True
    assert row['n_pairs'] == 66
    assert row['engine_periods'] == PROMPT_PERIODS
    assert row['ok'] is True


def test_check_grid_cells_accepts_a_complete_grid(tmp_path):
    run_dir = tmp_path / 'grid'
    symbols = ['AAA/USDT', 'BBB/USDT']
    pairs = sorted(expected_pair_names())
    for sym in symbols:
        for name in pairs:
            fast, slow = name[1:].split('_')
            _write_cell(run_dir, sym, int(fast), int(slow))
    row = check_grid_cells(run_dir / 'results', symbols, expected_pair_names())
    assert row['ok'] is True
    assert row['n_cells_on_disk'] == 2 * 66


def test_check_grid_cells_reports_a_missing_cell(tmp_path):
    run_dir = tmp_path / 'grid'
    symbols = ['AAA/USDT']
    pairs = sorted(expected_pair_names())
    for name in pairs[:-1]:  # drop one pair
        fast, slow = name[1:].split('_')
        _write_cell(run_dir, symbols[0], int(fast), int(slow))
    row = check_grid_cells(run_dir / 'results', symbols, expected_pair_names())
    assert row['ok'] is False
    assert len(row['symbols_with_missing_cells']) == 1
    assert row['symbols_with_missing_cells'][0]['missing'] == [pairs[-1]]


def test_check_universe_flags_missing_fixture(tmp_path):
    rank_path = tmp_path / 'mcap_rank.json'
    rank_path.write_text(json.dumps({'n_symbols': 1, 'symbols': ['AAA/USDT']}))
    fixtures = tmp_path / 'fixtures'
    fixtures.mkdir()
    row = check_universe(rank_path, fixtures, ['AAA/USDT'])
    assert row['ok'] is False
    assert row['missing_fixtures'] == ['AAA/USDT']


def test_check_universe_flags_duplicates(tmp_path):
    rank_path = tmp_path / 'mcap_rank.json'
    rank_path.write_text(json.dumps({'n_symbols': 2, 'symbols': ['AAA/USDT', 'AAA/USDT']}))
    fixtures = tmp_path / 'fixtures'
    fixtures.mkdir()
    (fixtures / 'AAA_USDT.csv').write_text('timestamp\n')
    row = check_universe(rank_path, fixtures, ['AAA/USDT'])
    assert row['ok'] is False
    assert row['duplicates'] == ['AAA/USDT']


def test_check_cost_lines_flags_a_drifted_cell(tmp_path):
    run_dir = tmp_path / 'grid'
    _write_cell(run_dir, 'AAA/USDT', 8, 12)
    _write_cell(run_dir, 'AAA/USDT', 8, 20, cost_line_text='**Costs:** 99.0 bps taker')
    row = check_cost_lines(run_dir / 'results', cost_line(CONFIG_DEFAULTS), ['AAA/USDT'])
    assert row['ok'] is False
    assert row['n_mismatch'] == 1
    assert row['mismatches'][0]['cell'] == 'P8_20'


def test_check_progress_requires_a_complete_grid(tmp_path):
    prog = tmp_path / 'progress.json'
    prog.write_text(json.dumps({
        'completed_cells': 132, 'n_symbols': 2, 'all_symbols_processed': True,
        'next_cell': None, 'stopped': False}))
    assert check_progress(prog, 2)['ok'] is True
    prog.write_text(json.dumps({
        'completed_cells': 131, 'n_symbols': 2, 'all_symbols_processed': False,
        'next_cell': ['BBB/USDT', 8, 12], 'stopped': False}))
    assert check_progress(prog, 2)['ok'] is False