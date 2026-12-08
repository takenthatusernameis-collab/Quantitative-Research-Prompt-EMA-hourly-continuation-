# EMA Hourly Continuation — KAIA/USDT P34_144

**Symbol:** KAIA/USDT  |  **P_fast:** 34  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 303 |
| net_profit_factor | 0.4257 |
| net_win_rate | 0.4257 |
| gross_profit_factor | 0.7937 |
| gross_win_rate | 0.4356 |
| sharpe_ratio | -5.9225 |
| sortino_ratio | -1.9650 |
| max_drawdown | 0.7380 |
| cagr | -0.6162 |
| net_avg_win | 42.1469 |
| net_avg_loss | -73.4032 |
| avg_hold_time_bars | 14.3366 |
| exposure | 0.3590 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
