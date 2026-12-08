# EMA Hourly Continuation — SYRUP/USDT P8_21

**Symbol:** SYRUP/USDT  |  **P_fast:** 8  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 862 |
| net_profit_factor | 0.4331 |
| net_win_rate | 0.4374 |
| gross_profit_factor | 0.9052 |
| gross_win_rate | 0.4664 |
| sharpe_ratio | -10.4069 |
| sortino_ratio | -5.8220 |
| max_drawdown | 0.9814 |
| cagr | -0.9430 |
| net_avg_win | 19.8788 |
| net_avg_loss | -35.6759 |
| avg_hold_time_bars | 3.6427 |
| exposure | 0.2595 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
