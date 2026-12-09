# EMA Hourly Continuation — COQ/USDT P55_144

**Symbol:** COQ/USDT  |  **P_fast:** 55  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 338 |
| net_profit_factor | 0.3869 |
| net_win_rate | 0.3491 |
| gross_profit_factor | 0.5483 |
| gross_win_rate | 0.3491 |
| sharpe_ratio | -7.3219 |
| sortino_ratio | -2.5622 |
| max_drawdown | 0.8263 |
| cagr | -0.7101 |
| net_avg_win | 43.6680 |
| net_avg_loss | -60.5403 |
| avg_hold_time_bars | 7.3905 |
| exposure | 0.2082 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
