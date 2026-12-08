# EMA Hourly Continuation — PEAQ/USDT P8_12

**Symbol:** PEAQ/USDT  |  **P_fast:** 8  |  **P_slow:** 12

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 929 |
| net_profit_factor | 0.3360 |
| net_win_rate | 0.3875 |
| gross_profit_factor | 0.9349 |
| gross_win_rate | 0.4327 |
| sharpe_ratio | -14.9272 |
| sortino_ratio | -8.7126 |
| max_drawdown | 0.9983 |
| cagr | -0.9902 |
| net_avg_win | 14.0333 |
| net_avg_loss | -26.4222 |
| avg_hold_time_bars | 2.2260 |
| exposure | 0.1723 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
