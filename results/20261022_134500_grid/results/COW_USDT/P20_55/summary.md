# EMA Hourly Continuation — COW/USDT P20_55

**Symbol:** COW/USDT  |  **P_fast:** 20  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.4310 |
| net_win_rate | 0.4396 |
| gross_profit_factor | 0.7705 |
| gross_win_rate | 0.4549 |
| sharpe_ratio | -6.6664 |
| sortino_ratio | -2.7012 |
| max_drawdown | 0.8415 |
| cagr | -0.7320 |
| net_avg_win | 31.7226 |
| net_avg_loss | -57.7323 |
| avg_hold_time_bars | 8.2923 |
| exposure | 0.3119 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
