# EMA Hourly Continuation — ADX/USDT P8_20

**Symbol:** ADX/USDT  |  **P_fast:** 8  |  **P_slow:** 20

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 699 |
| net_profit_factor | 0.2650 |
| net_win_rate | 0.3476 |
| gross_profit_factor | 0.7396 |
| gross_win_rate | 0.4134 |
| sharpe_ratio | -14.7490 |
| sortino_ratio | -7.6422 |
| max_drawdown | 0.9961 |
| cagr | -0.9823 |
| net_avg_win | 14.7773 |
| net_avg_loss | -29.7170 |
| avg_hold_time_bars | 3.5379 |
| exposure | 0.2061 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
