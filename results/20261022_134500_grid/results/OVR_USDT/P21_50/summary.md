# EMA Hourly Continuation — OVR/USDT P21_50

**Symbol:** OVR/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 344 |
| net_profit_factor | 0.3184 |
| net_win_rate | 0.3953 |
| gross_profit_factor | 0.6926 |
| gross_win_rate | 0.4360 |
| sharpe_ratio | -7.7771 |
| sortino_ratio | -2.7986 |
| max_drawdown | 0.8486 |
| cagr | -0.7480 |
| net_avg_win | 29.1467 |
| net_avg_loss | -59.8576 |
| avg_hold_time_bars | 6.7006 |
| exposure | 0.1921 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
