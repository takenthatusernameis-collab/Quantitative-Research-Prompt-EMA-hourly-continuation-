# EMA Hourly Continuation — VIRTUAL/USDT P55_100

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 55  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 337 |
| net_profit_factor | 0.5077 |
| net_win_rate | 0.4599 |
| gross_profit_factor | 0.8493 |
| gross_win_rate | 0.4718 |
| sharpe_ratio | -4.9160 |
| sortino_ratio | -1.7091 |
| max_drawdown | 0.6984 |
| cagr | -0.5643 |
| net_avg_win | 45.4134 |
| net_avg_loss | -76.1770 |
| avg_hold_time_bars | 5.4006 |
| exposure | 0.1504 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
