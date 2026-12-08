# EMA Hourly Continuation — MBL/USDT P100_144

**Symbol:** MBL/USDT  |  **P_fast:** 100  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 356 |
| net_profit_factor | 0.2665 |
| net_win_rate | 0.3455 |
| gross_profit_factor | 0.6849 |
| gross_win_rate | 0.3764 |
| sharpe_ratio | -10.1587 |
| sortino_ratio | -3.7166 |
| max_drawdown | 0.9370 |
| cagr | -0.8609 |
| net_avg_win | 27.5952 |
| net_avg_loss | -54.6692 |
| avg_hold_time_bars | 4.6320 |
| exposure | 0.1363 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
