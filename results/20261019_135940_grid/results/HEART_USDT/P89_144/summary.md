# EMA Hourly Continuation — HEART/USDT P89_144

**Symbol:** HEART/USDT  |  **P_fast:** 89  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 363 |
| net_profit_factor | 0.4928 |
| net_win_rate | 0.4325 |
| gross_profit_factor | 0.7571 |
| gross_win_rate | 0.4380 |
| sharpe_ratio | -4.0314 |
| sortino_ratio | -1.0800 |
| max_drawdown | 0.7583 |
| cagr | -0.4073 |
| net_avg_win | 45.2499 |
| net_avg_loss | -69.9789 |
| avg_hold_time_bars | 8.1295 |
| exposure | 0.1341 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
