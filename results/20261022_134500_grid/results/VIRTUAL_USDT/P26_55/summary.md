# EMA Hourly Continuation — VIRTUAL/USDT P26_55

**Symbol:** VIRTUAL/USDT  |  **P_fast:** 26  |  **P_slow:** 55

**Costs:** 10.0 bps taker + 2.0 bps slippage per side

**RR:** 1.0  |  **Fill:** signal-bar close  |  **SL/TP:** 1:1 to EMA_slow

**Sizing:** risk-based, 1.00% of equity per trade (notional cap 10.0x equity)


## Metrics (net of costs)

| Metric | Value |
|---|---|
| trade_count | 521 |
| net_profit_factor | 0.3912 |
| net_win_rate | 0.4184 |
| gross_profit_factor | 0.6765 |
| gross_win_rate | 0.4261 |
| sharpe_ratio | -8.0197 |
| sortino_ratio | -3.4958 |
| max_drawdown | 0.9051 |
| cagr | -0.8182 |
| net_avg_win | 26.6806 |
| net_avg_loss | -49.0661 |
| avg_hold_time_bars | 3.9539 |
| exposure | 0.1703 |

Decision label: rejected


Bulk artifacts: `trades.csv.gz`, `equity.csv.gz` (gzip-compressed CSV). Read with `gzip -dc <file>` or `pandas.read_csv(file, compression="gzip")`.
