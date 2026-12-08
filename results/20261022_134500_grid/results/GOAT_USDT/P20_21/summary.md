# EMA Hourly Continuation — GOAT/USDT P20_21

**Symbol:** GOAT/USDT  |  **P_fast:** 20  |  **P_slow:** 21

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 679 |
| net_profit_factor | 0.1475 |
| net_win_rate | 0.3049 |
| gross_profit_factor | 0.5961 |
| gross_win_rate | 0.3800 |
| sharpe_ratio | -17.5799 |
| sortino_ratio | -9.3321 |
| max_drawdown | 0.9993 |
| cagr | -0.9944 |
| net_avg_win | 8.3494 |
| net_avg_loss | -24.8319 |
| avg_hold_time_bars | 2.0604 |
| exposure | 0.1156 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
