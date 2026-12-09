# EMA Hourly Continuation — BRISE/USDT P21_34

**Symbol:** BRISE/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 667 |
| net_profit_factor | 0.2061 |
| net_win_rate | 0.2504 |
| gross_profit_factor | 0.3979 |
| gross_win_rate | 0.2519 |
| sharpe_ratio | -16.0825 |
| sortino_ratio | -8.1788 |
| max_drawdown | 0.9950 |
| cagr | -0.9791 |
| net_avg_win | 15.4633 |
| net_avg_loss | -25.0645 |
| avg_hold_time_bars | 2.3718 |
| exposure | 0.1318 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
