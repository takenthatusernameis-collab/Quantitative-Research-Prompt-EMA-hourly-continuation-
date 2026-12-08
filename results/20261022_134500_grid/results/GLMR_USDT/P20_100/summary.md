# EMA Hourly Continuation — GLMR/USDT P20_100

**Symbol:** GLMR/USDT  |  **P_fast:** 20  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 462 |
| net_profit_factor | 0.4925 |
| net_win_rate | 0.4221 |
| gross_profit_factor | 0.7672 |
| gross_win_rate | 0.4286 |
| sharpe_ratio | -6.4875 |
| sortino_ratio | -2.6473 |
| max_drawdown | 0.8329 |
| cagr | -0.7254 |
| net_avg_win | 41.2935 |
| net_avg_loss | -61.2327 |
| avg_hold_time_bars | 11.3874 |
| exposure | 0.4384 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
