# EMA Hourly Continuation — ORAI/USDT P34_89

**Symbol:** ORAI/USDT  |  **P_fast:** 34  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 388 |
| net_profit_factor | 0.6282 |
| net_win_rate | 0.4562 |
| gross_profit_factor | 0.9046 |
| gross_win_rate | 0.4588 |
| sharpe_ratio | -4.2977 |
| sortino_ratio | -1.6157 |
| max_drawdown | 0.6691 |
| cagr | -0.5348 |
| net_avg_win | 62.0060 |
| net_avg_loss | -82.7955 |
| avg_hold_time_bars | 7.7912 |
| exposure | 0.2519 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
