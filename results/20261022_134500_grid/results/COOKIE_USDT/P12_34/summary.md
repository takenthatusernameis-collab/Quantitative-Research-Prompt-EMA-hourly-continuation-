# EMA Hourly Continuation — COOKIE/USDT P12_34

**Symbol:** COOKIE/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 667 |
| net_profit_factor | 0.4988 |
| net_win_rate | 0.4423 |
| gross_profit_factor | 0.8574 |
| gross_win_rate | 0.4573 |
| sharpe_ratio | -8.0339 |
| sortino_ratio | -3.9352 |
| max_drawdown | 0.9351 |
| cagr | -0.8565 |
| net_avg_win | 31.3728 |
| net_avg_loss | -49.8782 |
| avg_hold_time_bars | 4.8621 |
| exposure | 0.2702 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
