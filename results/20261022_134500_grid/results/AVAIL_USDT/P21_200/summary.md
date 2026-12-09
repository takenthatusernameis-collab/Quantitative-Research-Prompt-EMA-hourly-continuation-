# EMA Hourly Continuation — AVAIL/USDT P21_200

**Symbol:** AVAIL/USDT  |  **P_fast:** 21  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 248 |
| net_profit_factor | 0.4698 |
| net_win_rate | 0.4113 |
| gross_profit_factor | 0.6417 |
| gross_win_rate | 0.4113 |
| sharpe_ratio | -4.3611 |
| sortino_ratio | -1.2980 |
| max_drawdown | 0.6290 |
| cagr | -0.4631 |
| net_avg_win | 49.8096 |
| net_avg_loss | -74.0713 |
| avg_hold_time_bars | 29.3145 |
| exposure | 0.6058 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
