# EMA Hourly Continuation — VIRTUAL/USDT P12_34

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 12  |  **P_slow:** 34

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 706 |
| net_profit_factor | 0.4294 |
| net_win_rate | 0.4419 |
| gross_profit_factor | 0.7829 |
| gross_win_rate | 0.4533 |
| sharpe_ratio | -8.6873 |
| sortino_ratio | -4.3754 |
| max_drawdown | 0.9511 |
| cagr | -0.8857 |
| net_avg_win | 22.9110 |
| net_avg_loss | -42.2541 |
| avg_hold_time_bars | 4.1841 |
| exposure | 0.2442 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
