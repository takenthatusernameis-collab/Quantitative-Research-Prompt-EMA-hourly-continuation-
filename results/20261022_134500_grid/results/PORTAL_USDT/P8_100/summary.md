# EMA Hourly Continuation — PORTAL/USDT P8_100

**Symbol:** PORTAL/USDT  |  **P_fast:** 8  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 440 |
| net_profit_factor | 0.5049 |
| net_win_rate | 0.4341 |
| gross_profit_factor | 0.7645 |
| gross_win_rate | 0.4455 |
| sharpe_ratio | -5.6771 |
| sortino_ratio | -2.2503 |
| max_drawdown | 0.7845 |
| cagr | -0.6627 |
| net_avg_win | 41.3364 |
| net_avg_loss | -62.8042 |
| avg_hold_time_bars | 17.3818 |
| exposure | 0.6373 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
