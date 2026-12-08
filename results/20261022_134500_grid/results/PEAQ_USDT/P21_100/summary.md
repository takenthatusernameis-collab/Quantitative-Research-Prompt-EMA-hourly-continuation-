# EMA Hourly Continuation — PEAQ/USDT P21_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 365 |
| net_profit_factor | 0.6345 |
| net_win_rate | 0.4877 |
| gross_profit_factor | 0.9055 |
| gross_win_rate | 0.4904 |
| sharpe_ratio | -3.2297 |
| sortino_ratio | -1.1719 |
| max_drawdown | 0.5640 |
| cagr | -0.4311 |
| net_avg_win | 52.4990 |
| net_avg_loss | -78.7554 |
| avg_hold_time_bars | 12.8356 |
| exposure | 0.3904 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
