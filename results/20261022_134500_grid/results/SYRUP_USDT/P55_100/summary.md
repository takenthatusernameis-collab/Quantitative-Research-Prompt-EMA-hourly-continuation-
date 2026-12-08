# EMA Hourly Continuation — SYRUP/USDT P55_100

**Symbol:** SYRUP/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 304 |
| net_profit_factor | 0.6161 |
| net_win_rate | 0.4967 |
| gross_profit_factor | 1.0315 |
| gross_win_rate | 0.5132 |
| sharpe_ratio | -3.4116 |
| sortino_ratio | -1.1373 |
| max_drawdown | 0.5546 |
| cagr | -0.4192 |
| net_avg_win | 56.0942 |
| net_avg_loss | -89.8606 |
| avg_hold_time_bars | 6.2993 |
| exposure | 0.1583 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
