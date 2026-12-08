# EMA Hourly Continuation — HMSTR/USDT P12_50

**Symbol:** HMSTR/USDT  |  **P_fast:** 12  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 542 |
| net_profit_factor | 0.3904 |
| net_win_rate | 0.4262 |
| gross_profit_factor | 0.7115 |
| gross_win_rate | 0.4373 |
| sharpe_ratio | -8.1478 |
| sortino_ratio | -3.6114 |
| max_drawdown | 0.9186 |
| cagr | -0.8329 |
| net_avg_win | 25.3343 |
| net_avg_loss | -48.1984 |
| avg_hold_time_bars | 9.5683 |
| exposure | 0.4322 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
