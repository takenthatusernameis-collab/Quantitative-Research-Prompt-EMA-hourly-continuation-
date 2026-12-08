# EMA Hourly Continuation — SYRUP/USDT P12_55

**Symbol:** SYRUP/USDT  |  **P_fast:** 12  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 524 |
| net_profit_factor | 0.5980 |
| net_win_rate | 0.4714 |
| gross_profit_factor | 0.9040 |
| gross_win_rate | 0.4771 |
| sharpe_ratio | -4.9630 |
| sortino_ratio | -2.1523 |
| max_drawdown | 0.7701 |
| cagr | -0.6448 |
| net_avg_win | 45.8079 |
| net_avg_loss | -68.3029 |
| avg_hold_time_bars | 9.8359 |
| exposure | 0.4260 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
