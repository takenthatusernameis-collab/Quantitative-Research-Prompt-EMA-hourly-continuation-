# EMA Hourly Continuation — LMWR/USDT P50_55

**Symbol:** LMWR/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 483 |
| net_profit_factor | 0.1494 |
| net_win_rate | 0.3126 |
| gross_profit_factor | 0.5461 |
| gross_win_rate | 0.3934 |
| sharpe_ratio | -13.6329 |
| sortino_ratio | -5.9544 |
| max_drawdown | 0.9885 |
| cagr | -0.9611 |
| net_avg_win | 11.4970 |
| net_avg_loss | -34.9971 |
| avg_hold_time_bars | 3.1139 |
| exposure | 0.1253 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
