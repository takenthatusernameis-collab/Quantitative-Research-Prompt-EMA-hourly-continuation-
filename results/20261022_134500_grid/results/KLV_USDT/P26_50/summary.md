# EMA Hourly Continuation — KLV/USDT P26_50

**Symbol:** KLV/USDT  |  **P_fast:** 26  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 469 |
| net_profit_factor | 0.2657 |
| net_win_rate | 0.3795 |
| gross_profit_factor | 0.6148 |
| gross_win_rate | 0.3923 |
| sharpe_ratio | -10.9413 |
| sortino_ratio | -4.5811 |
| max_drawdown | 0.9657 |
| cagr | -0.9131 |
| net_avg_win | 19.6091 |
| net_avg_loss | -45.1483 |
| avg_hold_time_bars | 5.5949 |
| exposure | 0.2187 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
