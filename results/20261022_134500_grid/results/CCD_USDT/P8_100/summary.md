# EMA Hourly Continuation — CCD/USDT P8_100

**Symbol:** CCD/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 681 |
| net_profit_factor | 0.5215 |
| net_win_rate | 0.4581 |
| gross_profit_factor | 0.9585 |
| gross_win_rate | 0.4802 |
| sharpe_ratio | -4.6569 |
| sortino_ratio | -1.6777 |
| max_drawdown | 0.8814 |
| cagr | -0.5669 |
| net_avg_win | 30.7014 |
| net_avg_loss | -49.7767 |
| avg_hold_time_bars | 18.4361 |
| exposure | 0.5681 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
