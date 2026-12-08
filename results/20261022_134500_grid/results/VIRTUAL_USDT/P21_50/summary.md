# EMA Hourly Continuation — VIRTUAL/USDT P21_50

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 21  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 553 |
| net_profit_factor | 0.4522 |
| net_win_rate | 0.4358 |
| gross_profit_factor | 0.8162 |
| gross_win_rate | 0.4539 |
| sharpe_ratio | -7.6836 |
| sortino_ratio | -3.4292 |
| max_drawdown | 0.9056 |
| cagr | -0.8161 |
| net_avg_win | 30.9459 |
| net_avg_loss | -52.8625 |
| avg_hold_time_bars | 4.2676 |
| exposure | 0.1951 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
