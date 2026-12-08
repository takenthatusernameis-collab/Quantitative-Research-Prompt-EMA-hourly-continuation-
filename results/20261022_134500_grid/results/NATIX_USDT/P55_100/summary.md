# EMA Hourly Continuation — NATIX/USDT P55_100

**Symbol:** NATIX/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 320 |
| net_profit_factor | 0.3252 |
| net_win_rate | 0.3625 |
| gross_profit_factor | 0.5858 |
| gross_win_rate | 0.3625 |
| sharpe_ratio | -7.7250 |
| sortino_ratio | -2.6464 |
| max_drawdown | 0.8320 |
| cagr | -0.7281 |
| net_avg_win | 34.5639 |
| net_avg_loss | -60.4403 |
| avg_hold_time_bars | 6.7188 |
| exposure | 0.1792 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
