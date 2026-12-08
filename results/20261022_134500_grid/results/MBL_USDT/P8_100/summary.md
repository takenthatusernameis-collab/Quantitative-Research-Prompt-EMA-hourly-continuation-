# EMA Hourly Continuation — MBL/USDT P8_100

**Symbol:** MBL/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.3004 |
| net_win_rate | 0.3838 |
| gross_profit_factor | 0.6255 |
| gross_win_rate | 0.4051 |
| sharpe_ratio | -8.8245 |
| sortino_ratio | -3.6256 |
| max_drawdown | 0.9179 |
| cagr | -0.8355 |
| net_avg_win | 21.8803 |
| net_avg_loss | -45.3686 |
| avg_hold_time_bars | 16.4350 |
| exposure | 0.6371 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
