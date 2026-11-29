# EMA Hourly Continuation — HEART/USDT P20_21

**Symbol:** HEART/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 983 |
| net_profit_factor | 0.1599 |
| net_win_rate | 0.2625 |
| gross_profit_factor | 0.5950 |
| gross_win_rate | 0.3123 |
| sharpe_ratio | -16.7342 |
| sortino_ratio | -8.0137 |
| max_drawdown | 1.0000 |
| cagr | -0.9897 |
| net_avg_win | 7.3782 |
| net_avg_loss | -16.4186 |
| avg_hold_time_bars | 2.2584 |
| exposure | 0.1009 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
