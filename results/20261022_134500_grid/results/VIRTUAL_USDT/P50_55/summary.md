# EMA Hourly Continuation — VIRTUAL/USDT P50_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 50  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 455 |
| net_profit_factor | 0.1663 |
| net_win_rate | 0.3385 |
| gross_profit_factor | 0.5165 |
| gross_win_rate | 0.3846 |
| sharpe_ratio | -12.5232 |
| sortino_ratio | -5.3357 |
| max_drawdown | 0.9788 |
| cagr | -0.9387 |
| net_avg_win | 12.6808 |
| net_avg_loss | -39.0070 |
| avg_hold_time_bars | 1.8484 |
| exposure | 0.0695 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
