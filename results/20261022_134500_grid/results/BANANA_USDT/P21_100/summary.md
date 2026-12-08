# EMA Hourly Continuation — BANANA/USDT P21_100

**Symbol:** BANANA/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 348 |
| net_profit_factor | 0.6683 |
| net_win_rate | 0.4943 |
| gross_profit_factor | 1.0052 |
| gross_win_rate | 0.5000 |
| sharpe_ratio | -3.3324 |
| sortino_ratio | -1.1850 |
| max_drawdown | 0.5796 |
| cagr | -0.4285 |
| net_avg_win | 63.0369 |
| net_avg_loss | -92.1848 |
| avg_hold_time_bars | 15.6379 |
| exposure | 0.4499 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
