# EMA Hourly Continuation — STORJ/USDT P21_100

**Symbol:** STORJ/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 377 |
| net_profit_factor | 0.4326 |
| net_win_rate | 0.4218 |
| gross_profit_factor | 0.7046 |
| gross_win_rate | 0.4218 |
| sharpe_ratio | -6.0077 |
| sortino_ratio | -2.2299 |
| max_drawdown | 0.7698 |
| cagr | -0.6512 |
| net_avg_win | 36.6211 |
| net_avg_loss | -61.7441 |
| avg_hold_time_bars | 14.4642 |
| exposure | 0.4544 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
