# EMA Hourly Continuation — VIRTUAL/USDT P20_50

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 20  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 548 |
| net_profit_factor | 0.4641 |
| net_win_rate | 0.4398 |
| gross_profit_factor | 0.8309 |
| gross_win_rate | 0.4562 |
| sharpe_ratio | -7.4155 |
| sortino_ratio | -3.2930 |
| max_drawdown | 0.8957 |
| cagr | -0.8023 |
| net_avg_win | 32.0982 |
| net_avg_loss | -54.2978 |
| avg_hold_time_bars | 4.4434 |
| exposure | 0.2013 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
