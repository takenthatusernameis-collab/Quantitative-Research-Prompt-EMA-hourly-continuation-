# EMA Hourly Continuation — TOSHI/USDT P34_55

**Symbol:** TOSHI/USDT  |  **P_fast:** 34  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 499 |
| net_profit_factor | 0.4828 |
| net_win_rate | 0.4369 |
| gross_profit_factor | 0.9789 |
| gross_win_rate | 0.4609 |
| sharpe_ratio | -8.5721 |
| sortino_ratio | -3.6453 |
| max_drawdown | 0.9238 |
| cagr | -0.8436 |
| net_avg_win | 39.5132 |
| net_avg_loss | -63.4959 |
| avg_hold_time_bars | 3.1162 |
| exposure | 0.1285 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
