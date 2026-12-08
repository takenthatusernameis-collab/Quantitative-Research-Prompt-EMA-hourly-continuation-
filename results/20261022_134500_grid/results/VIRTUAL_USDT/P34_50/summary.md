# EMA Hourly Continuation — VIRTUAL/USDT P34_50

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 34  |  **P_slow:** 50

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 514 |
| net_profit_factor | 0.3161 |
| net_win_rate | 0.3833 |
| gross_profit_factor | 0.6710 |
| gross_win_rate | 0.4086 |
| sharpe_ratio | -10.3405 |
| sortino_ratio | -4.4903 |
| max_drawdown | 0.9593 |
| cagr | -0.9015 |
| net_avg_win | 22.5052 |
| net_avg_loss | -44.2465 |
| avg_hold_time_bars | 2.6167 |
| exposure | 0.1112 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
