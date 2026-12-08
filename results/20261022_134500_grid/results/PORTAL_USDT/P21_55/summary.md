# EMA Hourly Continuation — PORTAL/USDT P21_55

**Symbol:** PORTAL/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 610 |
| net_profit_factor | 0.4848 |
| net_win_rate | 0.4574 |
| gross_profit_factor | 0.8349 |
| gross_win_rate | 0.4754 |
| sharpe_ratio | -6.8167 |
| sortino_ratio | -3.2273 |
| max_drawdown | 0.8825 |
| cagr | -0.7878 |
| net_avg_win | 29.6914 |
| net_avg_loss | -51.6235 |
| avg_hold_time_bars | 5.0377 |
| exposure | 0.2561 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
