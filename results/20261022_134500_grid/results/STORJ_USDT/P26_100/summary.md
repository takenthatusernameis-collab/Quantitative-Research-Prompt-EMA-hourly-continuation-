# EMA Hourly Continuation — STORJ/USDT P26_100

**Symbol:** STORJ/USDT  |  **P_fast:** 26  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 380 |
| net_profit_factor | 0.4635 |
| net_win_rate | 0.4289 |
| gross_profit_factor | 0.7799 |
| gross_win_rate | 0.4342 |
| sharpe_ratio | -5.8257 |
| sortino_ratio | -2.1731 |
| max_drawdown | 0.7556 |
| cagr | -0.6396 |
| net_avg_win | 39.8970 |
| net_avg_loss | -64.6634 |
| avg_hold_time_bars | 12.7316 |
| exposure | 0.4032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
