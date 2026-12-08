# EMA Hourly Continuation — ADX/USDT P20_50

**Symbol:** ADX/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.3982 |
| net_win_rate | 0.4614 |
| gross_profit_factor | 0.9882 |
| gross_win_rate | 0.4932 |
| sharpe_ratio | -7.4390 |
| sortino_ratio | -3.0052 |
| max_drawdown | 0.8727 |
| cagr | -0.7728 |
| net_avg_win | 28.3169 |
| net_avg_loss | -60.9080 |
| avg_hold_time_bars | 5.6886 |
| exposure | 0.2086 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
