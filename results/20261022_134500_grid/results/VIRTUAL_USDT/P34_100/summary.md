# EMA Hourly Continuation — VIRTUAL/USDT P34_100

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 34  |  **P_slow:** 100

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 330 |
| net_profit_factor | 0.5860 |
| net_win_rate | 0.4667 |
| gross_profit_factor | 0.8997 |
| gross_win_rate | 0.4727 |
| sharpe_ratio | -4.0994 |
| sortino_ratio | -1.4027 |
| max_drawdown | 0.6244 |
| cagr | -0.4958 |
| net_avg_win | 56.2245 |
| net_avg_loss | -83.9462 |
| avg_hold_time_bars | 9.6182 |
| exposure | 0.2623 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
