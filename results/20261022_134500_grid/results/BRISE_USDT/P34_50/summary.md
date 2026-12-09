# EMA Hourly Continuation — BRISE/USDT P34_50

**Symbol:** BRISE/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 510 |
| net_profit_factor | 0.2298 |
| net_win_rate | 0.2667 |
| gross_profit_factor | 0.4495 |
| gross_win_rate | 0.2667 |
| sharpe_ratio | -13.5292 |
| sortino_ratio | -6.0275 |
| max_drawdown | 0.9809 |
| cagr | -0.9434 |
| net_avg_win | 21.5125 |
| net_avg_loss | -34.0377 |
| avg_hold_time_bars | 2.6373 |
| exposure | 0.1121 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
