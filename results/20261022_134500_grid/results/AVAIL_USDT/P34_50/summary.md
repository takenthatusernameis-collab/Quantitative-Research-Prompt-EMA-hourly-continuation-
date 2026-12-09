# EMA Hourly Continuation — AVAIL/USDT P34_50

**Symbol:** AVAIL/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 505 |
| net_profit_factor | 0.2038 |
| net_win_rate | 0.3347 |
| gross_profit_factor | 0.5493 |
| gross_win_rate | 0.3782 |
| sharpe_ratio | -12.8137 |
| sortino_ratio | -5.6279 |
| max_drawdown | 0.9834 |
| cagr | -0.9499 |
| net_avg_win | 14.8928 |
| net_avg_loss | -36.7594 |
| avg_hold_time_bars | 3.5881 |
| exposure | 0.1510 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
