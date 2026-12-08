# EMA Hourly Continuation — GLMR/USDT P55_89

**Symbol:** GLMR/USDT  |  **P_fast:** 55  |  **P_slow:** 89

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 458 |
| net_profit_factor | 0.3789 |
| net_win_rate | 0.3799 |
| gross_profit_factor | 0.7051 |
| gross_win_rate | 0.3952 |
| sharpe_ratio | -8.8309 |
| sortino_ratio | -3.6246 |
| max_drawdown | 0.9131 |
| cagr | -0.8297 |
| net_avg_win | 31.9598 |
| net_avg_loss | -51.6755 |
| avg_hold_time_bars | 4.3450 |
| exposure | 0.1658 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
