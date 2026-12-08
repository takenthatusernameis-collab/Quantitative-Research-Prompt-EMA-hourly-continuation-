# EMA Hourly Continuation — DMTR/USDT P21_34

**Symbol:** DMTR/USDT  |  **P_fast:** 21  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 461 |
| net_profit_factor | 0.3350 |
| net_win_rate | 0.3861 |
| gross_profit_factor | 0.7471 |
| gross_win_rate | 0.4078 |
| sharpe_ratio | -9.8691 |
| sortino_ratio | -4.0887 |
| max_drawdown | 0.9462 |
| cagr | -0.8773 |
| net_avg_win | 26.7070 |
| net_avg_loss | -50.1369 |
| avg_hold_time_bars | 3.4230 |
| exposure | 0.1315 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
