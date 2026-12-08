# EMA Hourly Continuation — SYRUP/USDT P21_100

**Symbol:** SYRUP/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 312 |
| net_profit_factor | 0.6887 |
| net_win_rate | 0.4840 |
| gross_profit_factor | 0.9631 |
| gross_win_rate | 0.4904 |
| sharpe_ratio | -2.7453 |
| sortino_ratio | -0.9253 |
| max_drawdown | 0.4770 |
| cagr | -0.3523 |
| net_avg_win | 66.0800 |
| net_avg_loss | -89.9922 |
| avg_hold_time_bars | 18.7532 |
| exposure | 0.4836 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
