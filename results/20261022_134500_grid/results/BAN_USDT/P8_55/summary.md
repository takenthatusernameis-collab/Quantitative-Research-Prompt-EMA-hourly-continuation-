# EMA Hourly Continuation — BAN/USDT P8_55

**Symbol:** BAN/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 585 |
| net_profit_factor | 0.4559 |
| net_win_rate | 0.4068 |
| gross_profit_factor | 0.7652 |
| gross_win_rate | 0.4308 |
| sharpe_ratio | -8.4893 |
| sortino_ratio | -3.8971 |
| max_drawdown | 0.9302 |
| cagr | -0.8516 |
| net_avg_win | 32.6248 |
| net_avg_loss | -49.0824 |
| avg_hold_time_bars | 9.4222 |
| exposure | 0.4593 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
