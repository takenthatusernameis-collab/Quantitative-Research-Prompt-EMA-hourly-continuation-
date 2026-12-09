# EMA Hourly Continuation — AVAIL/USDT P55_100

**Symbol:** AVAIL/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 332 |
| net_profit_factor | 0.2809 |
| net_win_rate | 0.3675 |
| gross_profit_factor | 0.5833 |
| gross_win_rate | 0.4006 |
| sharpe_ratio | -8.1958 |
| sortino_ratio | -2.8632 |
| max_drawdown | 0.8664 |
| cagr | -0.7623 |
| net_avg_win | 27.5497 |
| net_avg_loss | -56.9705 |
| avg_hold_time_bars | 7.5542 |
| exposure | 0.2090 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
