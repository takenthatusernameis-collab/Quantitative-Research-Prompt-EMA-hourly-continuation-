# EMA Hourly Continuation — PORTAL/USDT P21_34

**Symbol:** PORTAL/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 675 |
| net_profit_factor | 0.3726 |
| net_win_rate | 0.4356 |
| gross_profit_factor | 0.7841 |
| gross_win_rate | 0.4563 |
| sharpe_ratio | -9.7523 |
| sortino_ratio | -4.8458 |
| max_drawdown | 0.9650 |
| cagr | -0.9123 |
| net_avg_win | 19.4801 |
| net_avg_loss | -40.3426 |
| avg_hold_time_bars | 2.8459 |
| exposure | 0.1601 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
