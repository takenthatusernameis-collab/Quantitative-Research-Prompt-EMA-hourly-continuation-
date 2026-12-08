# EMA Hourly Continuation — LUMIA/USDT P34_50

**Symbol:** LUMIA/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 430 |
| net_profit_factor | 0.4361 |
| net_win_rate | 0.4465 |
| gross_profit_factor | 0.8442 |
| gross_win_rate | 0.4674 |
| sharpe_ratio | -6.7068 |
| sortino_ratio | -2.6428 |
| max_drawdown | 0.8485 |
| cagr | -0.7282 |
| net_avg_win | 33.6130 |
| net_avg_loss | -62.1828 |
| avg_hold_time_bars | 8.4605 |
| exposure | 0.3007 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
