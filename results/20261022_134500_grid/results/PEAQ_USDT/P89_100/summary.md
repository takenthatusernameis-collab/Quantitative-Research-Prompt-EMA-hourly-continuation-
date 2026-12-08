# EMA Hourly Continuation — PEAQ/USDT P89_100

**Symbol:** PEAQ/USDT  |  **P_fast:** 89  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 303 |
| net_profit_factor | 0.3386 |
| net_win_rate | 0.4389 |
| gross_profit_factor | 0.7728 |
| gross_win_rate | 0.4620 |
| sharpe_ratio | -7.2130 |
| sortino_ratio | -2.4081 |
| max_drawdown | 0.8290 |
| cagr | -0.7195 |
| net_avg_win | 31.7433 |
| net_avg_loss | -73.3451 |
| avg_hold_time_bars | 2.4389 |
| exposure | 0.0616 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
