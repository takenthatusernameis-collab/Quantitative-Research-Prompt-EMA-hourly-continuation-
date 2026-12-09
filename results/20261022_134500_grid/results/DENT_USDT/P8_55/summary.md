# EMA Hourly Continuation — DENT/USDT P8_55

**Symbol:** DENT/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 765 |
| net_profit_factor | 0.3974 |
| net_win_rate | 0.3359 |
| gross_profit_factor | 0.6141 |
| gross_win_rate | 0.3412 |
| sharpe_ratio | -11.8710 |
| sortino_ratio | -6.2381 |
| max_drawdown | 0.9840 |
| cagr | -0.9504 |
| net_avg_win | 25.2389 |
| net_avg_loss | -32.1323 |
| avg_hold_time_bars | 7.9660 |
| exposure | 0.5078 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
