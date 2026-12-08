# EMA Hourly Continuation — POND/USDT P21_100

**Symbol:** POND/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 407 |
| net_profit_factor | 0.5079 |
| net_win_rate | 0.4029 |
| gross_profit_factor | 0.7707 |
| gross_win_rate | 0.4103 |
| sharpe_ratio | -6.2296 |
| sortino_ratio | -2.3894 |
| max_drawdown | 0.7977 |
| cagr | -0.6806 |
| net_avg_win | 49.7421 |
| net_avg_loss | -66.1024 |
| avg_hold_time_bars | 13.5012 |
| exposure | 0.4579 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
