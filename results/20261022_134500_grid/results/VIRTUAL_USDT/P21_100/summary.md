# EMA Hourly Continuation — VIRTUAL/USDT P21_100

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 21  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 361 |
| net_profit_factor | 0.6856 |
| net_win_rate | 0.4958 |
| gross_profit_factor | 0.9753 |
| gross_win_rate | 0.4958 |
| sharpe_ratio | -2.9765 |
| sortino_ratio | -1.0726 |
| max_drawdown | 0.5359 |
| cagr | -0.4014 |
| net_avg_win | 61.8394 |
| net_avg_loss | -88.7141 |
| avg_hold_time_bars | 13.0000 |
| exposure | 0.3879 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
