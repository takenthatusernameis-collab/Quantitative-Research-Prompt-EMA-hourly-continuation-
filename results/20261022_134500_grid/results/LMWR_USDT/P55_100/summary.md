# EMA Hourly Continuation — LMWR/USDT P55_100

**Symbol:** LMWR/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 417 |
| net_profit_factor | 0.3939 |
| net_win_rate | 0.4365 |
| gross_profit_factor | 0.7508 |
| gross_win_rate | 0.4508 |
| sharpe_ratio | -7.0255 |
| sortino_ratio | -2.7387 |
| max_drawdown | 0.8514 |
| cagr | -0.7369 |
| net_avg_win | 29.9806 |
| net_avg_loss | -58.9399 |
| avg_hold_time_bars | 5.8465 |
| exposure | 0.2032 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
