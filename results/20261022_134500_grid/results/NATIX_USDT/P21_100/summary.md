# EMA Hourly Continuation — NATIX/USDT P21_100

**Symbol:** NATIX/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 379 |
| net_profit_factor | 0.4018 |
| net_win_rate | 0.3694 |
| gross_profit_factor | 0.6670 |
| gross_win_rate | 0.3773 |
| sharpe_ratio | -7.2982 |
| sortino_ratio | -2.7043 |
| max_drawdown | 0.8357 |
| cagr | -0.7290 |
| net_avg_win | 39.9506 |
| net_avg_loss | -58.2450 |
| avg_hold_time_bars | 12.3219 |
| exposure | 0.3892 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
