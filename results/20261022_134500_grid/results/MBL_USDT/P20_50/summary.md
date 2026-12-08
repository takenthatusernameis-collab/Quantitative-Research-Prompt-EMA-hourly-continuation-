# EMA Hourly Continuation — MBL/USDT P20_50

**Symbol:** MBL/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 587 |
| net_profit_factor | 0.1530 |
| net_win_rate | 0.3203 |
| gross_profit_factor | 0.4220 |
| gross_win_rate | 0.3526 |
| sharpe_ratio | -13.4735 |
| sortino_ratio | -6.3813 |
| max_drawdown | 0.9883 |
| cagr | -0.9598 |
| net_avg_win | 9.4929 |
| net_avg_loss | -29.2395 |
| avg_hold_time_bars | 6.6337 |
| exposure | 0.3218 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
