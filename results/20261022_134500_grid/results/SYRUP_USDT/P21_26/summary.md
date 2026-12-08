# EMA Hourly Continuation — SYRUP/USDT P21_26

**Symbol:** SYRUP/USDT  |  **P_fast:** 21  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 659 |
| net_profit_factor | 0.2598 |
| net_win_rate | 0.3885 |
| gross_profit_factor | 0.6946 |
| gross_win_rate | 0.4127 |
| sharpe_ratio | -13.1219 |
| sortino_ratio | -6.5525 |
| max_drawdown | 0.9914 |
| cagr | -0.9677 |
| net_avg_win | 13.5873 |
| net_avg_loss | -33.2281 |
| avg_hold_time_bars | 2.2716 |
| exposure | 0.1237 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
