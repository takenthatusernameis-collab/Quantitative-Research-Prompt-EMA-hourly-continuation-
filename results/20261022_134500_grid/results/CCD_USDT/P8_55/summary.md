# EMA Hourly Continuation — CCD/USDT P8_55

**Symbol:** CCD/USDT  |  **P_fast:** 8  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 904 |
| net_profit_factor | 0.4211 |
| net_win_rate | 0.4303 |
| gross_profit_factor | 1.0066 |
| gross_win_rate | 0.4580 |
| sharpe_ratio | -7.2969 |
| sortino_ratio | -3.0392 |
| max_drawdown | 0.9802 |
| cagr | -0.7878 |
| net_avg_win | 18.3252 |
| net_avg_loss | -32.8703 |
| avg_hold_time_bars | 10.1726 |
| exposure | 0.4161 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
