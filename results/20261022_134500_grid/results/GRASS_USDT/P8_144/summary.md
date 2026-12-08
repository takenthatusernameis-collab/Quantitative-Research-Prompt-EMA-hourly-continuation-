# EMA Hourly Continuation — GRASS/USDT P8_144

**Symbol:** GRASS/USDT  |  **P_fast:** 8  |  **P_slow:** 144

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 332 |
| net_profit_factor | 0.5581 |
| net_win_rate | 0.4398 |
| gross_profit_factor | 0.7599 |
| gross_win_rate | 0.4458 |
| sharpe_ratio | -3.9098 |
| sortino_ratio | -1.3525 |
| max_drawdown | 0.5896 |
| cagr | -0.4726 |
| net_avg_win | 50.5064 |
| net_avg_loss | -71.0294 |
| avg_hold_time_bars | 25.7108 |
| exposure | 0.7113 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
