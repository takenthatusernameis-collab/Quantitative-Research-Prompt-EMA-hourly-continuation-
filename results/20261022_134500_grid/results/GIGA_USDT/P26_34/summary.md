# EMA Hourly Continuation — GIGA/USDT P26_34

**Symbol:** GIGA/USDT  |  **P_fast:** 26  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 595 |
| net_profit_factor | 0.3408 |
| net_win_rate | 0.3580 |
| gross_profit_factor | 0.6977 |
| gross_win_rate | 0.3933 |
| sharpe_ratio | -11.5831 |
| sortino_ratio | -5.4498 |
| max_drawdown | 0.9772 |
| cagr | -0.9340 |
| net_avg_win | 23.6990 |
| net_avg_loss | -38.7789 |
| avg_hold_time_bars | 2.8202 |
| exposure | 0.1387 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
