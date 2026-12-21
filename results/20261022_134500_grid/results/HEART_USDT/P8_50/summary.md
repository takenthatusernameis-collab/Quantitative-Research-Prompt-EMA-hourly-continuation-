# EMA Hourly Continuation — HEART/USDT P8_50

**Symbol:** HEART/USDT  |  **P_fast:** 8  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 870 |
| net_profit_factor | 0.4702 |
| net_win_rate | 0.4264 |
| gross_profit_factor | 0.7186 |
| gross_win_rate | 0.4333 |
| sharpe_ratio | -6.5911 |
| sortino_ratio | -2.7123 |
| max_drawdown | 0.9683 |
| cagr | -0.7401 |
| net_avg_win | 23.1148 |
| net_avg_loss | -36.5458 |
| avg_hold_time_bars | 11.9184 |
| exposure | 0.4713 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
