# EMA Hourly Continuation — DRIFT/USDT P21_55

**Symbol:** DRIFT/USDT  |  **P_fast:** 21  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 454 |
| net_profit_factor | 0.5990 |
| net_win_rate | 0.4626 |
| gross_profit_factor | 0.9302 |
| gross_win_rate | 0.4714 |
| sharpe_ratio | -5.1635 |
| sortino_ratio | -2.1154 |
| max_drawdown | 0.7728 |
| cagr | -0.6344 |
| net_avg_win | 53.2148 |
| net_avg_loss | -76.4556 |
| avg_hold_time_bars | 6.2599 |
| exposure | 0.2368 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
