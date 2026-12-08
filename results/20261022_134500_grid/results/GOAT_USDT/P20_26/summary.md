# EMA Hourly Continuation — GOAT/USDT P20_26

**Symbol:** GOAT/USDT  |  **P_fast:** 20  |  **P_slow:** 26

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 680 |
| net_profit_factor | 0.2342 |
| net_win_rate | 0.3574 |
| gross_profit_factor | 0.6695 |
| gross_win_rate | 0.4044 |
| sharpe_ratio | -14.5414 |
| sortino_ratio | -7.4019 |
| max_drawdown | 0.9960 |
| cagr | -0.9810 |
| net_avg_win | 12.5315 |
| net_avg_loss | -29.7553 |
| avg_hold_time_bars | 2.2794 |
| exposure | 0.1281 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
