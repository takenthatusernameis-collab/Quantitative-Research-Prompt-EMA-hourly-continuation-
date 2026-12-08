# EMA Hourly Continuation — COW/USDT P8_89

**Symbol:** COW/USDT  |  **P_fast:** 8  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 347 |
| net_profit_factor | 0.6436 |
| net_win_rate | 0.4813 |
| gross_profit_factor | 0.9437 |
| gross_win_rate | 0.4841 |
| sharpe_ratio | -3.4042 |
| sortino_ratio | -1.2045 |
| max_drawdown | 0.5519 |
| cagr | -0.4357 |
| net_avg_win | 59.0717 |
| net_avg_loss | -85.1509 |
| avg_hold_time_bars | 22.1700 |
| exposure | 0.6359 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
