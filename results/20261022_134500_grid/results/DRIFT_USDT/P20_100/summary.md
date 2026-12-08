# EMA Hourly Continuation — DRIFT/USDT P20_100

**Symbol:** DRIFT/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 315 |
| net_profit_factor | 0.6011 |
| net_win_rate | 0.4413 |
| gross_profit_factor | 0.8341 |
| gross_win_rate | 0.4508 |
| sharpe_ratio | -4.0978 |
| sortino_ratio | -1.3920 |
| max_drawdown | 0.6181 |
| cagr | -0.4830 |
| net_avg_win | 64.5045 |
| net_avg_loss | -84.7447 |
| avg_hold_time_bars | 16.6127 |
| exposure | 0.4361 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
