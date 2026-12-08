# EMA Hourly Continuation — MAV/USDT P34_50

**Symbol:** MAV/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 390 |
| net_profit_factor | 0.4376 |
| net_win_rate | 0.4282 |
| gross_profit_factor | 0.9092 |
| gross_win_rate | 0.4615 |
| sharpe_ratio | -7.2921 |
| sortino_ratio | -2.7633 |
| max_drawdown | 0.8470 |
| cagr | -0.7412 |
| net_avg_win | 39.3878 |
| net_avg_loss | -67.4061 |
| avg_hold_time_bars | 4.9667 |
| exposure | 0.1601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
