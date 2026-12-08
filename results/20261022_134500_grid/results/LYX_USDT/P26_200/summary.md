# EMA Hourly Continuation — LYX/USDT P26_200

**Symbol:** LYX/USDT  |  **P_fast:** 26  |  **P_slow:** 200

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 287 |
| net_profit_factor | 0.6662 |
| net_win_rate | 0.4704 |
| gross_profit_factor | 0.8601 |
| gross_win_rate | 0.4739 |
| sharpe_ratio | -2.6782 |
| sortino_ratio | -0.8656 |
| max_drawdown | 0.4508 |
| cagr | -0.3362 |
| net_avg_win | 63.4832 |
| net_avg_loss | -84.6395 |
| avg_hold_time_bars | 23.1324 |
| exposure | 0.5533 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
